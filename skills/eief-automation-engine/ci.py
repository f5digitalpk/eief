"""Run toolkit regression suite and committed secret scan; write candidate-bound gate evidence."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import toolkit as t
import integrations as i

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path.cwd())
    ap.add_argument('--state',type=Path,required=True)
    ap.add_argument('--review',type=Path,help='trusted independently supplied candidate-bound review JSON')
    ap.add_argument('--checks-only',action='store_true',help='report local checks without treating them as release approval')
    args=ap.parse_args()
    root=args.root.resolve(); state=args.state.resolve()
    t.require(state!=root and root not in state.parents,"state outside source required")
    sha=t.git(root,'rev-parse','HEAD')
    t.require(not t.git(root,'status','--porcelain'),'clean committed checkout required')
    tool=Path(__file__).resolve().parent
    t.require(not state.exists(),'use a fresh run-specific state directory')
    subprocess.run([sys.executable,str(tool/'toolkit.py'),'--root',str(root),'--state',str(state),'init','ci'],check=True)
    with (state/'tests.log').open('wb') as file:
        r=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(tool),'-p','test_*.py','-v'],
                         stdout=file,stderr=subprocess.STDOUT,timeout=300)
    scan=i.static_scan(root,sha)
    (state/'security.json').write_text(t.encode(scan),encoding='utf8')
    review={'candidate':sha,'status':'skipped'}
    if args.review:
        review=t.load(args.review)
        t.require(review.get('candidate')==sha and review.get('status') in ('pass','fail'),'invalid independent review')
    (state/'review.json').write_text(t.encode(review),encoding='utf8')
    report={'project':'ci','candidate':sha,'checks':{
        'tests':{'status':'pass' if r.returncode==0 else 'fail','artifact':'tests.log'},
        'security':{'status':'pass' if scan['passed'] else 'fail','artifact':'security.json'},
        'independent-review':{'status':review['status'],'artifact':'review.json'}},
        'findings':[{k:f[k] for k in ('id','severity')} for f in scan['findings']]}
    (state/'report.json').write_text(t.encode(report),encoding='utf8')
    gate=subprocess.run([sys.executable,str(tool/'toolkit.py'),'--root',str(root),'--state',str(state),'gate']).returncode
    if args.checks_only and gate in (0,1):
        return 0 if r.returncode==0 and scan['passed'] else 1
    return gate
if __name__=='__main__':
    sys.exit(main())
