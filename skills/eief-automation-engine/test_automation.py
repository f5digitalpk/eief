"""Offline integration and denial tests. All remote interfaces are mocked."""
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import automation as a
import integrations as i
import toolkit as t

class Automation(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/'repo'; self.root.mkdir()
        self.state=self.root.parent/'state'
        subprocess.run(['git','init','-q',str(self.root)],check=True)
        (self.root/'sample.txt').write_text('fixture')
        t.git(self.root,'add','.')
        t.git(self.root,'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture')
        self.sha=t.git(self.root,'rev-parse','HEAD')
        self.state.mkdir()
        (self.state/'policy.json').write_bytes((a.HERE/'policy.json').read_bytes())
        with closing(sqlite3.connect(self.state/'programme.db')) as db: t.create(db,'demo',self.root)
        self.c=json.loads(a.DEFAULT_CONFIG.read_text()); self.c['intervals']={}
        self.c['max_load_per_cpu']=100
        self.write()
        self.db,self.project=a.open_state(self.root,self.state); self.addCleanup(self.db.close)
    def write(self): (self.state/'automation.json').write_text(json.dumps(self.c))
    def enqueue(self,op,dep=None):
        with self.db: return a.insert(self.db,self.sha,op,0,a.policy_id(self.state,self.c),dep)
    def tick(self): return a.tick(self.db,self.root,self.state,self.sha,self.project,self.c)
    def authorize(self,op):
        self.c['approval']={'id':'fixture','expires_utc':'2099-01-01T00:00:00Z','operations':[op]}; self.write()
    def test_scheduler_dependency_recurrence(self):
        parent=self.enqueue('baseline'); child=self.enqueue('documentation',parent)
        self.assertEqual(self.tick()['job'],parent); self.assertEqual(self.tick()['job'],child)
        self.c['intervals']={'monitor':60}; self.write()
        self.assertEqual(self.tick()['status'],'done'); self.assertTrue(self.tick()['idle'])
    def test_interrupted_and_policy_change(self):
        job=self.enqueue('baseline')
        with self.db: self.db.execute("UPDATE runs SET status='running' WHERE id=?",(job,))
        self.assertIn('hold',self.tick())
        with self.db: self.db.execute("UPDATE runs SET status='failed' WHERE id=?",(job,))
        self.enqueue('monitor'); self.c['max_attempts']=3; self.write()
        self.assertTrue(self.tick()['idle'])
        self.assertEqual(a.summary(self.db,self.sha)['counts']['stale'],1)
    def test_expired_and_unapproved(self):
        self.c['targets']=['https://example.invalid']; self.write()
        self.enqueue('probe:0')
        with patch.object(i,'probe') as remote:
            self.assertEqual(self.tick()['status'],'failed'); remote.assert_not_called()
        self.authorize('probe:0'); self.c['approval']['expires_utc']='2000-01-01T00:00:00Z'; self.write()
        self.enqueue('probe:0')
        with patch.object(i,'probe') as remote:
            self.assertEqual(self.tick()['status'],'failed'); remote.assert_not_called()
    def test_resource_hold(self):
        self.enqueue('baseline')
        with patch.object(a,'resources',return_value={'admitted':False}):
            self.assertIn('hold',self.tick())
        self.assertEqual(a.summary(self.db,self.sha)['counts']['queued'],1)
    def test_retry_local_only(self):
        job=self.enqueue('monitor')
        with patch.object(a,'execute',side_effect=OSError):
            self.assertEqual(self.tick()['status'],'queued')
            with self.db: self.db.execute('UPDATE runs SET due=0 WHERE id=?',(job,))
            self.assertEqual(self.tick()['status'],'failed')
    def test_ai_budget_and_no_raw_data(self):
        self.c['providers']={'openai':{'model':'fixture'}}; self.c['max_ai_requests_per_day']=1
        self.authorize('ai:openai')
        self.enqueue('ai:openai'); self.enqueue('ai:openai')
        with patch.object(i,'ai',return_value={'advice':'advice','usage':{'tokens':42}}) as remote:
            self.assertEqual(self.tick()['status'],'done'); self.assertEqual(self.tick()['status'],'failed')
            self.assertEqual(remote.call_count,1); self.assertEqual(set(remote.call_args.args[2]),{'counts'})
    def test_backup_both_databases(self):
        self.enqueue('toolkit-backup'); self.assertEqual(self.tick()['status'],'done')
        result=json.loads(self.db.execute("SELECT result FROM runs").fetchone()[0])
        self.assertTrue(result['automation']['verified'])
        path=self.state/result['automation']['file']; path.write_bytes(b'damaged')
        with self.assertRaises(ValueError): i.sqlite_verify(path,result['automation']['sha256'])
    def test_application_sqlite(self):
        source=self.state.parent/'app.sqlite'
        with closing(sqlite3.connect(source)) as db: db.execute('CREATE TABLE synthetic(id INTEGER)'); db.commit()
        self.c['databases']={'fixture':{'engine':'sqlite','source':str(source)}}; self.authorize('database:fixture')
        job=self.enqueue('database:fixture')
        self.assertEqual(self.tick()['status'],'done')
        self.assertTrue((self.state/(job+'.dbbackup')).exists())
    def test_command_failure_blocks_dependency(self):
        self.c['commands']={'fixture':{'argv':[sys.executable,'-c','raise SystemExit(1)']}}; self.authorize('command:fixture')
        job=self.enqueue('command:fixture'); self.enqueue('documentation',job)
        self.assertEqual(self.tick()['status'],'failed'); self.assertTrue(self.tick()['idle'])
        self.assertEqual(a.summary(self.db,self.sha)['counts']['blocked'],1)
    def test_scanner_blocks_high_findings(self):
        code='import os,json; from pathlib import Path; Path(os.environ["FT_SCAN_PATH"]).write_text(json.dumps({"complete":True,"findings":[{"id":"fixture","severity":"high"}]}))'
        self.c['commands']={'fixture':{'argv':[sys.executable,'-c',code]}}; self.authorize('scan:fixture')
        self.enqueue('scan:fixture')
        self.assertEqual(self.tick()['status'],'failed')
    def test_failed_external_not_repeated_automatically(self):
        self.c['targets']=['https://example.invalid']; self.c['intervals']={'probe:0':10}; self.authorize('probe:0')
        with patch.object(i,'probe',side_effect=ValueError):
            self.assertEqual(self.tick()['status'],'failed')
            with self.db: self.db.execute('UPDATE recurrence SET next_due=0')
            self.assertTrue(self.tick()['idle'])
    def test_static_scan(self):
        (self.root/'sample.txt').write_text('AK'+'IA'+'Z'*16)
        t.git(self.root,'add','.'); t.git(self.root,'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','synthetic')
        result=i.static_scan(self.root,t.git(self.root,'rev-parse','HEAD'))
        self.assertFalse(result['passed']); self.assertNotIn('Z'*16,json.dumps(result))

class Adapters(unittest.TestCase):
    def test_all_providers(self):
        responses={'claude':{'content':[{'type':'text','text':'yes'}]},'gemini':{'candidates':[{'content':{'parts':[{'text':'yes'}]}}]},
                   'openai':{'choices':[{'message':{'content':'yes'}}]},'deepseek':{'choices':[{'message':{'content':'yes'}}]}}
        for provider,response in responses.items():
            with self.subTest(provider=provider),patch.dict(os.environ,{i.PROVIDERS[provider][1]:'fixture-key'}):
                def transport(url,body,headers):
                    self.assertTrue(url.startswith(i.PROVIDERS[provider][0]))
                    self.assertNotIn('fixture-key',json.dumps(body)); return 200,{},json.dumps(response).encode()
                self.assertEqual(i.ai(provider,'fixture',{'counts':{}},128,transport)['advice'],'yes')
    def test_probe_and_notify_mock(self):
        def transport(url,body=None,headers=None,method='POST'):
            self.assertEqual(url,'https://example.invalid')
            return 200,{},b'{}'
        self.assertFalse(i.probe('https://example.invalid',transport)['passed'])
        self.assertEqual(i.notify({'url':'https://example.invalid'},{'counts':{}},transport)['status'],200)
        with self.assertRaises(ValueError): i.probe('http://example.invalid',transport)
    def test_command_and_backup_adapter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); dest=root/'backup'
            spec={'backup':{'argv':[sys.executable,'-c','import os; from pathlib import Path; Path(os.environ["FT_BACKUP_PATH"]).write_text("synthetic")']},
                  'restore_check':{'argv':[sys.executable,'-c','import os; from pathlib import Path; assert Path(os.environ["FT_BACKUP_PATH"]).read_text()=="synthetic"']}}
            self.assertTrue(i.external_backup(spec,root,dest)['verified_by_adapter'])
            with self.assertRaises(ValueError): i.run_command({'argv':['echo','bad']},root,root/'log')
if __name__=='__main__': unittest.main()
