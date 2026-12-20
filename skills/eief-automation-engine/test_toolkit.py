"""End-to-end exercises with temporary repositories and fabricated evidence."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

TOOL=Path(__file__).with_name('toolkit.py').resolve()


class Toolkit(unittest.TestCase):
    def git(self,*args):
        return subprocess.check_output(['git','-C',str(self.root),*args],text=True).strip()

    def cmd(self,*args,code=0):
        r=subprocess.run([sys.executable,str(TOOL),'--root',self.root,'--state',self.state,*args],
                         capture_output=True,text=True)
        self.assertEqual(r.returncode,code,(r.stdout,r.stderr))
        return json.loads(r.stdout) if r.stdout else r.stderr

    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/'repo'
        self.root.mkdir()
        self.state=self.root.parent/'private'
        self.git('init','-q')
        self.git('config','user.name','Fixture')
        self.git('config','user.email','test@example.invalid')
        (self.root/'SECURITY.md').write_text('example')
        self.git('add','SECURITY.md')
        self.git('commit','-qm','example')
        self.sha=self.cmd('init','demo')['candidate']
        self.p=self.state/'policy.json'
        self.policy=json.loads(self.p.read_text())

    def report(self):
        checks={}
        for name in self.policy['required']:
            (self.state/name).write_text('synthetic '+name)
            checks[name]=dict(status='pass',artifact=name)
        return dict(candidate=self.sha,project='demo',checks=checks,findings=[])

    def gate(self,data,code):
        (self.state/'report.json').write_text(json.dumps(data))
        return self.cmd('gate',code=code)

    def test_baseline(self):
        data=[dict(id=f'V{i:03}',status='pending') for i in range(1,171)]
        (self.state/'register.json').write_text(json.dumps(data))
        b=self.cmd('baseline')
        self.assertEqual(b['v4']['declared']['pending'],170)
        self.assertIn('tests',b['gaps'])
        self.assertTrue(b['indicators']['security contact'])
        self.cmd('init','demo',code=2)

    def test_reports(self):
        self.cmd('gate',code=2)
        data=self.report()
        self.assertEqual(len(self.gate(data,0)['artifacts']),3)
        data['findings']=[dict(id='F01',severity='high')]
        self.assertIn('F01',self.gate(data,1)['blocked'])
        data['findings']=[]
        data['checks'].pop('security')
        self.gate(data,1)
        data=self.report()
        data['checks']['tests']['status']='skipped'
        self.gate(data,1)
        data['checks']['tests']['artifact']='../file'
        self.gate(data,2)
        data=self.report()
        data['candidate']='stale'
        self.gate(data,2)
        self.assertEqual(len(self.cmd('history')),7)

    def test_policy(self):
        self.policy['jobs'].remove('gate')
        self.p.write_text(json.dumps(self.policy))
        self.gate(self.report(),2)
        self.cmd('enqueue','test','gate',code=2)
        self.cmd('enqueue','bad','shell',code=2)
        self.policy['minimum_free_mb']=10**15
        self.p.write_text(json.dumps(self.policy))
        self.assertFalse(self.cmd('monitor',code=1)['admitted'])
        self.cmd('tick',code=2)

    def test_jobs(self):
        self.cmd('enqueue','a','baseline')
        self.cmd('enqueue','a','baseline',code=2)
        self.cmd('enqueue','b','monitor','--after','a','--priority','10')
        self.cmd('enqueue','later','monitor','--delay','3600')
        self.assertEqual(self.cmd('tick')['job'],'a')
        self.assertEqual(self.cmd('tick')['job'],'b')
        self.assertFalse(self.cmd('tick')['claimed'])
        self.cmd('enqueue','fail','gate')
        self.cmd('enqueue','blocked','dashboard','--after','fail')
        self.cmd('tick',code=2)
        self.assertFalse(self.cmd('tick')['claimed'])

    def test_concurrent(self):
        self.cmd('enqueue','once','monitor')
        args=[sys.executable,str(TOOL),'--state',self.state,'--root',self.root,'tick']
        workers=[subprocess.Popen(args,stdout=subprocess.PIPE) for _ in range(3)]
        self.assertEqual(sum(json.loads(w.communicate()[0]).get('job')=='once' for w in workers),1)
        self.assertTrue(all(w.returncode==0 for w in workers))

    def test_handoff(self):
        self.cmd('enqueue','work','baseline')
        self.cmd('handoff','work','external',code=2)
        request=self.cmd('handoff','work','local')
        self.assertNotIn(str(self.root),json.dumps(request))
        reply=self.state/'reply.json'
        reply.write_text(json.dumps(dict(id=request['id'],candidate=self.sha,provider='local',
                                         recommendation='review',evidence='REV1')))
        self.cmd('receive',reply)
        self.cmd('receive',reply,code=2)

    def test_recovery(self):
        self.cmd('monitor')
        b=self.cmd('backup')
        f=self.state/b['file']
        self.assertEqual(self.cmd('verify',f,b['sha256'])['events'],1)
        f.write_bytes(b'damaged')
        self.cmd('verify',f,b['sha256'],code=2)

    def test_worker(self):
        self.cmd('enqueue','sample','monitor')
        result=subprocess.check_output([sys.executable,str(TOOL.with_name('worker.py')),
                                        '--state',self.state,'--root',self.root,'--ticks','1'])
        self.assertEqual(json.loads(result)['job'],'sample')

    def test_dashboard(self):
        self.gate(self.report(),0)
        self.cmd('dashboard')
        file=self.state/'dashboard.html'
        self.assertIn('<strong>Pass',file.read_text())
        self.cmd('enqueue','old','monitor')
        self.git('commit','--allow-empty','-qm','new revision')
        self.cmd('dashboard')
        self.assertIn('<strong>Unknown',file.read_text())
        self.assertFalse(self.cmd('tick')['claimed'])


if __name__=='__main__':
    unittest.main()
