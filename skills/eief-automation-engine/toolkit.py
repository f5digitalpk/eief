"""EIEF Automation Engine 1.0. Python 3.10+, standard library."""
import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import uuid

HERE = Path(__file__).resolve().parent
JOBS = {'baseline','monitor','gate','backup','dashboard'}
LEVELS = {'critical','high','medium','low','info'}
TABLES = ('project','events','jobs','handoffs')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def encode(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    def unique(pairs):
        require(len(pairs) == len(dict(pairs)), 'duplicate JSON key')
        return dict(pairs)
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def token(value):
    return isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,79}', value)


def policy(path):
    p = load(path)
    require(isinstance(p,dict) and set(p) == {'version','jobs','providers','required','blocking','minimum_free_mb','minimum_available_ram_mb','indicators'} and p['version']==1, 'invalid policy')
    for key in ('jobs','providers','required','blocking'):
        values = p[key]
        require(isinstance(values,list) and values and all(map(token,values))
                and len(values)==len(set(values)), 'invalid policy list '+key)
    require(set(p['jobs']) <= JOBS and set(p['blocking']) <= LEVELS, 'unknown job or severity')
    for key in ('minimum_free_mb','minimum_available_ram_mb'):
        require(type(p[key]) is int and p[key]>=0, 'invalid threshold')
    require(isinstance(p['indicators'],dict) and p['indicators'], 'missing indicators')
    for paths in p['indicators'].values():
        require(isinstance(paths,list) and paths and all(isinstance(s,str) and s and
                not Path(s).is_absolute() and '..' not in Path(s).parts for s in paths), 'invalid indicator')
    return p


def git(root, *args):
    return subprocess.check_output(['git','-C',str(root),*args], timeout=30).decode().strip()


def baseline(root, sha, p):
    files = git(root,'ls-tree','-r','--name-only','-z',sha).split(chr(0))
    found = {}
    for name, paths in p['indicators'].items():
        found[name] = any(f==s or f.startswith(s+'/') for s in paths for f in files)
    return dict(tracked=sum(bool(f) for f in files), indicators=found,
                gaps=[k for k,v in found.items() if not v])


def register_summary(path):
    """Summarise declarations without exposing personnel or raw evidence."""
    if not path.exists():
        return {'state':'unavailable'}
    rows=load(path)
    require(isinstance(rows,list) and len(rows)==170,'expected 170 V4 rows')
    counts=dict(pending=0,failed=0,verified=0,excluded=0)
    unresolved=[]
    for i,row in enumerate(rows,1):
        require(isinstance(row,dict) and row.get('id')==f'V{i:03}' and row.get('status') in counts,
                'invalid V4 declarations')
        counts[row['status']]+=1
        if row['status'] in ('pending','failed'):
            unresolved.append(row['id'])
    return dict(declared=counts,open_ids=unresolved)


def monitor(state, p):
    ram = None
    if Path('/proc/meminfo').exists():
        for line in Path('/proc/meminfo').read_text().splitlines():
            if line.startswith('MemAvailable:'):
                ram = int(line.split()[1])//1024
    disk = shutil.disk_usage(state).free//1048576
    floor = p['minimum_available_ram_mb']
    return dict(free_mb=disk, available_ram_mb=ram, cpu_count=os.cpu_count(),
                load_1m=os.getloadavg()[0] if hasattr(os,'getloadavg') else None,
                admitted=disk>=p['minimum_free_mb'] and (floor==0 or (ram is not None and ram>=floor)))


def gate(report, sha, project, p):
    require(not report.is_symlink(),'report links denied')
    data = load(report)
    require(isinstance(data,dict) and set(data)=={'candidate','project','checks','findings'}
            and data['candidate']==sha and data['project']==project, 'report scope mismatch')
    checks, findings = data['checks'], data['findings']
    require(isinstance(checks,dict) and isinstance(findings,list), 'invalid report')
    blocked = sorted(set(p['required'])-set(checks))
    hashes = {}
    for name, item in checks.items():
        require(token(name) and isinstance(item,dict) and set(item)=={'status','artifact'}
                and item['status'] in ('pass','fail','skipped') and token(item['artifact']), 'invalid check')
        path = report.parent/item['artifact']
        require(not path.is_symlink() and path.is_file() and path.stat().st_size>0
                and path.resolve()!=report.resolve(), 'invalid evidence file')
        with path.open('rb') as f:
            h = hashlib.sha256()
            for block in iter(lambda:f.read(65536),b''):
                h.update(block)
        hashes[name] = h.hexdigest()
        if item['status']!='pass':
            blocked.append(name)
    for item in findings:
        require(isinstance(item,dict) and set(item)=={'id','severity'} and token(item['id'])
                and item['severity'] in LEVELS, 'invalid open finding')
        if item['severity'] in p['blocking']:
            blocked.append(item['id'])
    return dict(passed=not blocked, blocked=blocked, artifacts=hashes,
                statuses={k:v['status'] for k,v in checks.items()},
                report_digest=digest(encode(data).encode()), open_count=len(findings))


def event(db, sha, name, body, p):
    db.execute('INSERT INTO events(at,sha,kind,data,policy) VALUES(?,?,?,?,?)',
               (int(time.time()),sha,name,encode(body),digest(encode(p).encode())))


def create(db, project, root):
    require(token(project),'use an opaque project ID')
    db.executescript("""
    CREATE TABLE project(id TEXT PRIMARY KEY, root TEXT);
    CREATE TABLE events(id INTEGER PRIMARY KEY, at INTEGER, sha TEXT, kind TEXT, data TEXT, policy TEXT);
    CREATE TABLE jobs(id TEXT PRIMARY KEY, sha TEXT, kind TEXT, due INTEGER, priority INTEGER,
      dep TEXT, status TEXT, changed INTEGER);
    CREATE TABLE handoffs(id TEXT PRIMARY KEY, sha TEXT, provider TEXT, request TEXT, status TEXT);
    """)
    db.execute('INSERT INTO project VALUES(?,?)',(project,str(root)))
    db.commit()


def schedule(db, sha, args, p):
    require(token(args.id) and args.kind in p['jobs'] and args.delay>=0,'job denied')
    if args.after:
        require(db.execute('SELECT 1 FROM jobs WHERE id=? AND sha=?',(args.after,sha)).fetchone(),
                'dependency must already exist for this revision')
    now = int(time.time())
    db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)',
               (args.id,sha,args.kind,now+args.delay,args.priority,args.after,'queued',now))
    return dict(queued=args.id)


def claim(db, sha, p):
    db.execute('BEGIN IMMEDIATE')
    row=db.execute("""SELECT id,kind FROM jobs j WHERE status='queued' AND sha=? AND due<=?
        AND (dep IS NULL OR EXISTS (SELECT 1 FROM jobs d WHERE d.id=j.dep AND d.status='done'))
        AND NOT EXISTS (SELECT 1 FROM jobs WHERE status='running')
        ORDER BY priority DESC,due,id LIMIT 1""",(sha,int(time.time()))).fetchone()
    if row:
        require(row[1] in p['jobs'],'queued job denied by current policy')
        db.execute("UPDATE jobs SET status='running',changed=? WHERE id=?",(int(time.time()),row[0]))
    db.commit()
    return row


def restore_check(file, expected, project):
    require(file.is_file() and not file.is_symlink(),'invalid backup')
    with tempfile.TemporaryDirectory() as tmp:
        copy=Path(tmp)/'restore.db'
        shutil.copyfile(file,copy)
        with copy.open('rb') as f:
            h=hashlib.sha256()
            for block in iter(lambda:f.read(65536),b''):
                h.update(block)
        require(h.hexdigest()==expected,'backup digest mismatch')
        db=sqlite3.connect(copy.as_uri()+'?mode=ro&immutable=1',uri=True)
        try:
            db.execute('PRAGMA trusted_schema=OFF')
            require(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'database damaged')
            require(db.execute('SELECT id FROM project').fetchall()==[(project,)],'wrong project')
            return {t:db.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in TABLES}
        finally:
            db.close()


def backup(db,state,project):
    path=state/(uuid.uuid4().hex+'.sqlite')
    out=sqlite3.connect(path)
    try:
        db.backup(out)
    finally:
        out.close()
    with path.open('rb') as f:
        h=hashlib.sha256()
        for block in iter(lambda:f.read(65536),b''):
            h.update(block)
    return dict(file=path.name,sha256=h.hexdigest(),restored=restore_check(path,h.hexdigest(),project))


def handoff(db,sha,project,args,p):
    require(args.provider in p['providers'] and token(args.task),'handoff denied')
    job=db.execute('SELECT kind,status FROM jobs WHERE id=? AND sha=?',(args.task,sha)).fetchone()
    require(job and job[1]!='running','unknown or active task')
    packet=dict(project=project,candidate=sha,provider=args.provider,task=args.task,
                kind=job[0],status=job[1],id=uuid.uuid4().hex,
                request='Review current evidence and propose a next action. No execution authority.')
    db.execute('INSERT INTO handoffs VALUES(?,?,?,?,?)',
               (packet['id'],sha,args.provider,encode(packet),'pending'))
    return packet


def receive(db,sha,args,p):
    reply=load(args.reply)
    require(isinstance(reply,dict) and set(reply)=={'id','candidate','provider','evidence','recommendation'}
            and all(map(token,reply.values())) and reply['candidate']==sha
            and reply['provider'] in p['providers'] and reply['recommendation'] in ('review','hold'),
            'invalid response')
    db.execute('BEGIN IMMEDIATE')
    row=db.execute("SELECT request FROM handoffs WHERE id=? AND sha=? AND provider=? AND status='pending'",
                   (reply['id'],sha,reply['provider'])).fetchone()
    require(row,'unknown, stale or replayed handoff')
    packet=json.loads(row[0])
    require(db.execute('SELECT status FROM jobs WHERE id=?',(packet['task'],)).fetchone()==(packet['status'],),
            'job changed since handoff')
    db.execute("UPDATE handoffs SET status='received' WHERE id=?",(reply['id'],))
    return reply


def dashboard(db,state,sha,project,p):
    esc=html.escape
    events=db.execute('SELECT at,kind,data,policy FROM events WHERE sha=? ORDER BY id DESC LIMIT 50',(sha,)).fetchall()
    jobs=db.execute('SELECT id,kind,status,dep FROM jobs WHERE sha=? ORDER BY changed DESC',(sha,)).fetchall()
    pending=db.execute("SELECT count(*) FROM handoffs WHERE sha=? AND status='pending'",(sha,)).fetchone()[0]
    recent={}
    for _,kind,data,policy_id in events:
        if policy_id==digest(encode(p).encode()):
            recent.setdefault(kind,json.loads(data))
    passed=recent.get('gate',{}).get('passed')
    stats=[('Reported gate',{True:'Pass',False:'Hold',None:'Unknown'}[passed]),
           ('Baseline gaps',len(recent['baseline']['gaps']) if 'baseline' in recent else '—'),
           ('Jobs',len(jobs)),('Pending handoffs',pending)]
    def cells(items):
        return '<tr>'+''.join('<td>'+esc(str(v))+'</td>' for v in items)+'</tr>'
    page="""<!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Fast Track | Programme</title>
    <style>body{font:16px/1.5 system-ui;color:#143337;background:#f3f6f6;margin:4% auto;padding:0 4%;max-width:1120px;overflow-wrap:anywhere}
    header{color:#12625d;font-weight:700}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px}
    div,table,details{background:white;border:1px solid #d4e1df;border-radius:10px;padding:16px}
    strong{display:block;font-size:28px}table{width:100%;text-align:left}td,th{padding:7px}summary{cursor:pointer}
    pre{white-space:pre-wrap;overflow-wrap:anywhere}small{color:#44616a}</style>
    <header>FAST TRACK / PROGRAMME SNAPSHOT</header>"""
    page+=f'<h1>{esc(project)}</h1><p>{sha} · {time.strftime("%Y-%m-%d %H:%M UTC",time.gmtime())}</p>'
    page+='<section>'+''.join(f'<div>{k}<strong>{v}</strong></div>' for k,v in stats)+'</section>'
    page+='<p>Cards use the latest matching checks within the 50 events below. A pass covers supplied evidence only.</p>'
    summary=recent.get('baseline',{}).get('v4',{}).get('declared')
    if summary:
        page+='<h2>V4 declarations</h2><section>'+''.join(f'<div>{esc(k)}<strong>{v}</strong></div>' for k,v in summary.items())+'</section>'
    page+='<h2>Work queue</h2><table><tr><th>ID</th><th>Task</th><th>State</th><th>After</th></tr>'
    page+=''.join(cells([*j[:3],j[3] or '—']) for j in jobs)+'</table><h2>Evidence history</h2>'
    for at,kind,data,pid in events:
        stamp=time.strftime('%Y-%m-%d %H:%M:%S UTC',time.gmtime(at))
        page+=f'<details><summary>{esc(kind)} · {stamp}</summary><small>Policy {esc(pid)}</small><pre>{esc(json.dumps(json.loads(data),indent=2))}</pre></details>'
    tmp=state/(uuid.uuid4().hex+'.tmp')
    tmp.write_text(page+'</html>',encoding='utf8')
    tmp.replace(state/'dashboard.html')
    return dict(snapshot='dashboard.html')


def parser():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path.cwd())
    ap.add_argument('--state',type=Path,required=True)
    sub=ap.add_subparsers(dest='cmd',required=True)
    sub.add_parser('init').add_argument('project')
    for cmd in sorted(JOBS|{'tick','history'}):
        sub.add_parser(cmd)
    s=sub.add_parser('enqueue')
    s.add_argument('id')
    s.add_argument('kind',choices=sorted(JOBS))
    s.add_argument('--priority',type=int,default=0)
    s.add_argument('--delay',type=int,default=0)
    s.add_argument('--after')
    s=sub.add_parser('resolve')
    s.add_argument('id')
    s.add_argument('evidence')
    s=sub.add_parser('handoff')
    s.add_argument('task')
    s.add_argument('provider')
    sub.add_parser('receive').add_argument('reply',type=Path)
    s=sub.add_parser('verify')
    s.add_argument('file',type=Path)
    s.add_argument('digest')
    return ap


def run(args):
    os.umask(0o077)
    state=args.state.resolve()
    root=args.root.resolve()
    require(Path(git(root,'rev-parse','--show-toplevel')).resolve()==root,'use repository root')
    require(root!=state and root not in state.parents,'keep state outside source tree')
    sha=git(root,'rev-parse','--verify','HEAD^{commit}')
    path=state/'programme.db'
    cmd=args.cmd
    if cmd=='init':
        state.mkdir(parents=True,exist_ok=False,mode=0o700)
        shutil.copyfile(HERE/'policy.json',state/'policy.json')
        create(sqlite3.connect(path),args.project,root)
        return {'project':args.project,'candidate':sha},0
    require(path.is_file() and not path.is_symlink(),'initialise private state first')
    db=sqlite3.connect(path,timeout=10)
    project,location=db.execute('SELECT id,root FROM project').fetchone()
    require(location==str(root),'project root mismatch')
    p=policy(state/'policy.json')
    job=None
    if cmd=='history':
        return db.execute('SELECT id,at,sha,kind,data,policy FROM events ORDER BY id').fetchall(),0
    if cmd=='tick':
        require(monitor(state,p)['admitted'],'resource hold')
        job=claim(db,sha,p)
        if not job:
            running=db.execute("SELECT id FROM jobs WHERE status='running'").fetchone()
            return {'claimed':False,'running':running[0] if running else None},0
        cmd=job[1]
    try:
        if cmd in JOBS:
            require(cmd in p['jobs'],'policy denied')
        if cmd=='baseline':
            result=baseline(root,sha,p)
            result['v4']=register_summary(state/'register.json')
        elif cmd=='gate':
            result=gate(state/'report.json',sha,project,p)
        elif cmd=='monitor':
            result=monitor(state,p)
        elif cmd=='backup':
            result=backup(db,state,project)
        elif cmd=='verify':
            result=restore_check(args.file,args.digest,project)
        elif cmd=='dashboard':
            result=dashboard(db,state,sha,project,p)
        elif cmd=='enqueue':
            result=schedule(db,sha,args,p)
        elif cmd=='resolve':
            require(token(args.evidence),'supply reconciliation evidence ID')
            n=db.execute("UPDATE jobs SET status='failed',changed=? WHERE id=? AND status='running'",
                         (int(time.time()),args.id)).rowcount
            require(n==1,'no running job')
            result=dict(reconciled=args.id,evidence=args.evidence)
        elif cmd=='handoff':
            result=handoff(db,sha,project,args,p)
        elif cmd=='receive':
            result=receive(db,sha,args,p)
        else:
            raise ValueError('unknown action')
        ok=result.get('passed',True) and result.get('admitted',True)
        if cmd=='gate':
            require(git(root,'rev-parse','HEAD')==sha,'revision changed during gate')
    except (ValueError,OSError,sqlite3.Error,TypeError,subprocess.SubprocessError,KeyError) as err:
        db.rollback()
        result={'error':str(err) if type(err) is ValueError else type(err).__name__,'passed':False}
        ok=False
    if cmd!='handoff':
        result['candidate']=sha
    if job:
        result['job']=job[0]
        n=db.execute("UPDATE jobs SET status=?,changed=? WHERE id=? AND status='running'",
                     ('done' if ok else 'failed',int(time.time()),job[0])).rowcount
        require(n==1,'job reconciled during run')
    event(db,sha,cmd,result,p)
    db.commit()
    return result,0 if ok else (2 if 'error' in result else 1)


if __name__=='__main__':
    try:
        body,code=run(parser().parse_args())
        print(encode(body))
        sys.exit(code)
    except (ValueError,OSError,sqlite3.Error,TypeError,subprocess.SubprocessError,KeyError) as error:
        print(encode({'error':str(error)}),file=sys.stderr)
        sys.exit(2)
