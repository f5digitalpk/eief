"""EIEF Automation Engine 2.0 orchestration; Python 3.10+."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import time
import uuid
import integrations as i
import toolkit as t

HERE=Path(__file__).resolve().parent
LOCAL={'baseline','monitor','security','documentation','toolkit-backup','gate'}
EXTERNAL={'probe','ai','database','command','webhook','email'}
RETRYABLE={'baseline','monitor','security','documentation'}
DEFAULT_CONFIG=HERE/'automation.json'

def config(state):
    path=state/'automation.json'
    t.require(path.is_file() and not path.is_symlink() and path.stat().st_size<=256*1024,'invalid private configuration')
    c=t.load(path)
    t.require(set(c)==set(t.load(DEFAULT_CONFIG)) and c['version']==2,'invalid automation schema')
    for name,low,high in [('max_attempts',1,5),('max_ai_requests_per_day',0,1000),
                          ('max_output_tokens',1,4096),('max_state_mb',16,1000000)]:
        t.require(type(c[name]) is int and low<=c[name]<=high,'invalid '+name)
    t.require(type(c['max_load_per_cpu']) in (int,float) and 0<=c['max_load_per_cpu']<=100,'invalid load threshold')
    t.require(isinstance(c['intervals'],dict) and all(valid_op(k,c) and type(v) is int and 10<=v<=2592000
                   for k,v in c['intervals'].items()),'invalid recurring operation')
    return c

def valid_op(op,c):
    if op in LOCAL: return True
    kind,_,name=op.partition(':')
    if kind=='probe': return name.isdecimal() and int(name)<len(c['targets'])
    if kind=='ai': return name in i.PROVIDERS and name in c['providers']
    if kind=='database': return t.token(name) and name in c['databases']
    if kind in {'command','scan'}: return t.token(name) and name in c['commands']
    return op in {'webhook','email'}

def approved(op,c):
    if op in LOCAL: return
    a=c['approval']
    t.require(t.token(a['id']) and op in a['operations'],'operation not approved')
    expiry=datetime.fromisoformat(a['expires_utc'].replace('Z','+00:00'))
    t.require(expiry.tzinfo is not None and expiry>datetime.now(timezone.utc),'approval expired')

def save(path,data):
    tmp=path.with_name(uuid.uuid4().hex+'.tmp')
    with tmp.open('x',encoding='utf8') as f: json.dump(data,f,ensure_ascii=True,indent=2,allow_nan=False)
    tmp.replace(path)

def open_state(root,state):
    t.require(root!=state and root not in state.parents,'state must be outside checkout')
    t.require((state/'programme.db').is_file() and not (state/'programme.db').is_symlink(),'initialize toolkit first')
    with closing(sqlite3.connect(state/'programme.db')) as base:
        project,location=base.execute('SELECT id,root FROM project').fetchone()
        t.require(location==str(root),'project root mismatch')
    path=state/'automation.db'
    t.require(not path.is_symlink(),'state link denied')
    db=sqlite3.connect(path,timeout=10)
    db.executescript("""
      CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, sha TEXT, op TEXT, due INTEGER,
        status TEXT, attempts INTEGER, dep TEXT, policy TEXT, result TEXT, ended INTEGER);
      CREATE TABLE IF NOT EXISTS recurrence(op TEXT PRIMARY KEY, next_due INTEGER, sha TEXT);
      CREATE TABLE IF NOT EXISTS ai_usage(id TEXT PRIMARY KEY, day TEXT, provider TEXT);
    """)
    return db,project

def insert(db,sha,op,due,pid,dep=None):
    if dep:
        t.require(db.execute('SELECT 1 FROM runs WHERE id=? AND sha=?',(dep,sha)).fetchone(),'unknown dependency')
    job=uuid.uuid4().hex
    db.execute('INSERT INTO runs VALUES(?,?,?,?,?,?,?,?,?,?)',(job,sha,op,due,'queued',0,dep,pid,None,None))
    return job

def summary(db,sha):
    rows=db.execute('SELECT id,op,status,attempts,ended FROM runs WHERE sha=? ORDER BY rowid DESC LIMIT 100',(sha,)).fetchall()
    counts=dict(db.execute('SELECT status,count(*) FROM runs WHERE sha=? GROUP BY status',(sha,)))
    metrics={}
    for op in ('monitor','security','gate','toolkit-backup'):
        record=db.execute('SELECT result FROM runs WHERE sha=? AND op=? AND result IS NOT NULL ORDER BY ended DESC,rowid DESC LIMIT 1',(sha,op)).fetchone()
        if record:
            data=json.loads(record[0])
            metrics[op]={k:data[k] for k in ('passed','admitted','free_mb','available_ram_mb','load_1m','state_mb','scanned','skipped','open_count','error') if k in data}
            if 'findings' in data: metrics[op]['findings']=len(data['findings'])
    return {'candidate':sha,'counts':counts,'metrics':metrics,'jobs':[dict(zip(('id','operation','status','attempts','ended'),r)) for r in rows]}

def resources(state,p,c):
    result=t.monitor(state,p)
    used=0
    for path in state.rglob('*'):
        if not path.is_symlink() and path.is_file(): used+=path.stat().st_size
    result['state_mb']=round(used/1048576,2)
    load=result['load_1m']; cores=result['cpu_count']
    result['admitted']=result['admitted'] and used<c['max_state_mb']*1048576 and (load is None or not cores or load/cores<=c['max_load_per_cpu'])
    return result

def execute(db,root,state,sha,project,op,c,job):
    approved(op,c)
    kind,_,name=op.partition(':')
    p=t.policy(state/'policy.json')
    if op=='monitor': return resources(state,p,c)
    if op=='baseline':
        result=t.baseline(root,sha,p); result['v4']=t.register_summary(state/'register.json'); return result
    if op=='security':
        result=i.static_scan(root,sha)
        save(state/(job+'.security.json'),result)
        return result
    if op=='gate': return t.gate(state/'report.json',sha,project,p)
    if op=='toolkit-backup':
        with closing(sqlite3.connect(state/'programme.db')) as base:
            result=t.backup(base,state,project)
        snapshot=state/(job+'.automation.sqlite')
        with closing(sqlite3.connect(snapshot)) as dest: db.backup(dest)
        checksum=i.checksum(snapshot)
        result['automation']={'file':snapshot.name,'sha256':checksum,'verified':i.sqlite_verify(snapshot,checksum)}
        return result
    if op=='documentation':
        report=summary(db,sha)
        gaps=t.baseline(root,sha,p)['gaps']
        path=state/(job+'.status.md')
        path.write_text('# Project status\n\nCandidate '+sha+'\n\nBaseline gaps\n\n'+'\n'.join('- '+x for x in gaps)
                        +'\n\nJob counts\n\n'+'\n'.join(f'- {k} {v}' for k,v in report['counts'].items())
                        +'\n\nRelease approval remains separate.\n',encoding='utf8')
        return {'artifact':path.name,'sha256':i.checksum(path)}
    if kind=='command':
        # No commands from repository data, AI responses or untrusted PRs.
        t.require(not t.git(root,'status','--porcelain'),'approved command requires clean checkout')
        return i.run_command(c['commands'][name],root,state/(job+'.log'))
    if kind=='scan':
        t.require(not t.git(root,'status','--porcelain'),'approved scanner requires clean checkout')
        return i.scan_adapter(c['commands'][name],root,state,job,p['blocking'])
    if kind=='probe': return i.probe(c['targets'][int(name)])
    if kind=='database':
        spec=c['databases'][name]; dest=state/(job+'.dbbackup')
        if spec['engine']=='sqlite': result=i.sqlite_backup(spec['source'],dest)
        else:
            t.require(spec['engine'] in {'postgresql','mysql','sqlserver'},'unknown database engine')
            result=i.external_backup(spec,root,dest)
        result['file']=dest.name; return result
    if kind=='ai':
        day=time.strftime('%Y-%m-%d',time.gmtime())
        db.execute('BEGIN IMMEDIATE')
        calls=db.execute('SELECT count(*) FROM ai_usage WHERE day=?',(day,)).fetchone()[0]
        t.require(calls<c['max_ai_requests_per_day'],'AI request budget exhausted')
        db.execute('INSERT INTO ai_usage VALUES(?,?,?)',(job,day,name)); db.commit()
        # Only counts and fixed operation labels, no source code, filenames, secrets or raw evidence.
        result=i.ai(name,c['providers'][name]['model'],{'counts':summary(db,sha)['counts']},c['max_output_tokens'])
        save(state/(job+'.advice.json'),result)
        return {'artifact':job+'.advice.json','sha256':i.checksum(state/(job+'.advice.json')),'usage':result['usage'],'advisory':True}
    if op in {'webhook','email'}:
        packet={'event':'operational status','counts':summary(db,sha)['counts']}
        return i.notify(c['webhook'],packet) if op=='webhook' else i.mail(c['smtp'],packet)
    raise ValueError('unknown operation')

def policy_id(state,c):
    return t.digest(t.encode([c,t.policy(state/'policy.json')]).encode())

def tick(db,root,state,sha,project,c):
    pid=policy_id(state,c); now=int(time.time())
    db.execute('BEGIN IMMEDIATE')
    # An interrupted operation remains held until explicit reconciliation.
    if db.execute("SELECT 1 FROM runs WHERE status='running'").fetchone():
        db.commit(); return {'hold':'running or interrupted operation'}
    db.execute("UPDATE runs SET status='stale',ended=? WHERE status='queued' AND (sha!=? OR policy!=?)",(now,sha,pid))
    db.execute("""UPDATE runs SET status='blocked',ended=? WHERE status='queued' AND dep IN
               (SELECT id FROM runs WHERE status IN ('failed','stale','blocked'))""",(now,))
    for op,seconds in c['intervals'].items():
        row=db.execute('SELECT next_due,sha FROM recurrence WHERE op=?',(op,)).fetchone()
        if row is None or row[0]<=now or row[1]!=sha:
            previous=db.execute("SELECT status FROM runs WHERE op=? ORDER BY rowid DESC LIMIT 1",(op,)).fetchone()
            held=op not in LOCAL and previous and previous[0] in ('failed','blocked','running')
            if not held and not db.execute("SELECT 1 FROM runs WHERE sha=? AND op=? AND status='queued'",(sha,op)).fetchone():
                insert(db,sha,op,now,pid)
            db.execute('INSERT OR REPLACE INTO recurrence VALUES(?,?,?)',(op,now+seconds,sha))
    if not resources(state,t.policy(state/'policy.json'),c)['admitted']:
        db.commit(); return {'hold':'resource thresholds'}
    row=db.execute("""SELECT id,op,attempts FROM runs r WHERE sha=? AND status='queued' AND due<=?
       AND (dep IS NULL OR EXISTS (SELECT 1 FROM runs d WHERE d.id=r.dep AND d.status='done'))
       ORDER BY due,rowid LIMIT 1""",(sha,now)).fetchone()
    if not row: db.commit(); return {'idle':True}
    job,op,attempts=row
    db.execute("UPDATE runs SET status='running',attempts=attempts+1 WHERE id=?",(job,)); db.commit()
    try:
        t.require(valid_op(op,c),'operation removed')
        t.require(t.git(root,'rev-parse','HEAD')==sha and policy_id(state,config(state))==pid,'candidate or policy changed')
        result=execute(db,root,state,sha,project,op,c,job)
        t.require(t.git(root,'rev-parse','HEAD')==sha,'candidate changed during operation')
        ok=result.get('passed',True) and result.get('admitted',True)
        status='done' if ok else 'failed'
    except (OSError,ValueError,KeyError,TypeError,sqlite3.Error,IndexError,RuntimeError,subprocess.SubprocessError) as err:
        db.rollback()
        # Only classified local I/O failures can retry. Never retry external effects.
        status='queued' if isinstance(err,OSError) and op in RETRYABLE and attempts+1<c['max_attempts'] else 'failed'
        result={'error':type(err).__name__,'retry':status=='queued'}
    db.execute('UPDATE runs SET status=?,due=?,ended=?,result=? WHERE id=? AND status=\'running\'',
               (status,now+min(300,30*2**attempts),int(time.time()),t.encode(result),job))
    if status=='failed' and op not in {'webhook','email'}:
        for notice in ('webhook','email'):
            if notice in c['approval']['operations']:
                try:
                    approved(notice,c)
                    if not db.execute("SELECT 1 FROM runs WHERE op=? AND status IN ('queued','running')",(notice,)).fetchone():
                        insert(db,sha,notice,int(time.time()),pid)
                except (ValueError,KeyError,TypeError): pass
    db.commit()
    return {'job':job,'op':op,'status':status}

def serve(root,state,port):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.headers.get('Host') not in {f'127.0.0.1:{port}',f'localhost:{port}'}:
                self.send_error(403); return
            if self.path=='/':
                body=(HERE/'live.html').read_bytes(); mime='text/html; charset=utf-8'
            elif self.path=='/status':
                with closing(open_state(root,state)[0]) as db:
                    body=t.encode(summary(db,t.git(root,'rev-parse','HEAD'))).encode()
                mime='application/json'
            else: self.send_error(404); return
            self.send_response(200); self.send_header('Content-Type',mime)
            self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
        def log_message(self,*args): pass
    with ThreadingHTTPServer(('127.0.0.1',port),Handler) as server: server.serve_forever()

def main():
    os.umask(0o077)
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path.cwd()); ap.add_argument('--state',required=True,type=Path)
    sub=ap.add_subparsers(dest='cmd',required=True)
    for cmd in ('init','tick','status'): sub.add_parser(cmd)
    daemon=sub.add_parser('daemon'); daemon.add_argument('--interval',type=int,default=15)
    enqueue=sub.add_parser('enqueue'); enqueue.add_argument('operation'); enqueue.add_argument('--after')
    resolve=sub.add_parser('resolve'); resolve.add_argument('job'); resolve.add_argument('evidence')
    server=sub.add_parser('serve'); server.add_argument('--port',type=int,default=8765)
    args=ap.parse_args(); root=args.root.resolve(); state=args.state.resolve()
    t.require(Path(t.git(root,'rev-parse','--show-toplevel')).resolve()==root,'use repository root')
    with closing(open_state(root,state)[0]) as db:
        with closing(sqlite3.connect(state/'programme.db')) as base: project=base.execute('SELECT id FROM project').fetchone()[0]
        sha=t.git(root,'rev-parse','HEAD')
        if args.cmd=='init':
            with (state/'automation.json').open('xb') as f: f.write(DEFAULT_CONFIG.read_bytes())
            print(t.encode({'initialized':True})); return
        c=config(state)
        if args.cmd=='serve': serve(root,state,args.port); return
        if args.cmd=='daemon':
            t.require(1<=args.interval<=3600,'invalid interval')
            while True:
                try: print(t.encode(tick(db,root,state,t.git(root,'rev-parse','HEAD'),project,config(state))),flush=True)
                except (ValueError,OSError,sqlite3.Error,KeyError,TypeError): db.rollback(); print('{"hold":"configuration or runtime error"}',flush=True)
                time.sleep(args.interval)
        elif args.cmd=='tick': result=tick(db,root,state,sha,project,c)
        elif args.cmd=='status': result=summary(db,sha)
        elif args.cmd=='enqueue':
            t.require(valid_op(args.operation,c),'unknown operation'); approved(args.operation,c)
            with db: result={'job':insert(db,sha,args.operation,int(time.time()),policy_id(state,c),args.after)}
        elif args.cmd=='resolve':
            t.require(t.token(args.evidence),'reconciliation evidence ID required')
            with db:
                t.require(db.execute("UPDATE runs SET status='failed',ended=?,result=? WHERE id=? AND status='running'",
                         (int(time.time()),t.encode({'reconciliation':args.evidence}),args.job)).rowcount==1,'no running job')
            result={'resolved':args.job}
        print(t.encode(result))

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: sys.exit(130)
    except (ValueError,OSError,sqlite3.Error,KeyError,TypeError,IndexError) as error:
        print(t.encode({'error':type(error).__name__,'message':str(error) if type(error) is ValueError else 'operation failed'}),file=sys.stderr)
        sys.exit(2)
