"""Export portable Markdown or create a task packet. No network access."""
from pathlib import Path
import argparse, re, subprocess, sys
root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--modules', default='all', help='all or comma-separated module numbers, e.g. 2,7,8')
p.add_argument('--folder', type=Path, help='write a fresh portable eief-core folder here')
a = p.parse_args()
subprocess.run([sys.executable,str(root/'scripts/check.py')],check=True,stdout=sys.stderr)
entry = (root/'SKILL.md').read_text(encoding='utf8').split('Use scripts/register.py')[0].rstrip()
paths = re.findall(r'\b(references/[\w-]+\.md)',entry)
try:
    ids = set(range(1,19)) if a.modules == 'all' else {int(x) for x in a.modules.split(',')}
except ValueError:
    p.error('Use module numbers 1 through 18')
if not ids or not ids <= set(range(1,19)):
    p.error('Module outside 1 through 18')
chosen = [s for s in paths if s.endswith('templates.md') or int(Path(s).name[:2]) in ids]
if a.folder:
    if len(ids)!=18:
        p.error('Folder exports require all modules')
    target = a.folder/'eief-core'
    target.mkdir(parents=True,exist_ok=False)
    (target/'references').mkdir()
    (target/'SKILL.md').write_text(entry+'\n',encoding='utf8')
    for name in chosen:
        (target/name).write_bytes((root/name).read_bytes())
else:
    sys.stdout.reconfigure(encoding='utf8')
    print(entry)
    print('\nIncluded modules:',sorted(ids))
    if len(ids)!=18:
        print('Partial task packet. Obtain omitted modules before relying on them.')
    for name in chosen:
        print('\n#',name,'\n')
        print((root/name).read_text(encoding='utf8'))
