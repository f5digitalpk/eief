"""Run the private queue for a bounded window using the current interpreter."""
import argparse
from pathlib import Path
import subprocess
import sys
import time

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--root',type=Path,default=Path.cwd())
    cli.add_argument('--state',type=Path,required=True)
    cli.add_argument('--ticks',type=int,default=60)
    cli.add_argument('--interval',type=int,default=30)
    args=cli.parse_args()
    if not 1<=args.ticks<=86400 or not 1<=args.interval<=86400:
        cli.error('ticks and interval must be between 1 and 86400')
    for i in range(args.ticks):
        if i:
            time.sleep(args.interval)
        run=subprocess.run([sys.executable,str(Path(__file__).with_name('toolkit.py')),
                            '--root',args.root,'--state',args.state,'tick'])
        if run.returncode:
            sys.exit(run.returncode)
