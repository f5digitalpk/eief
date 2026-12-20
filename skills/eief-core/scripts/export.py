"""Export portable Markdown or a module packet. No network access."""
import argparse
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--modules', default='all', help='all or comma-separated module numbers, e.g. 2,7,8')
parser.add_argument('--folder', type=Path, help='write a fresh portable eief-core folder here')
args = parser.parse_args()
subprocess.run([sys.executable, str(root / 'scripts/check.py')], check=True, stdout=sys.stderr)
entry = (root / 'SKILL.md').read_text(encoding='utf-8').rstrip()
modules = re.findall(r'^\| \d+–\d+ \| [^|]+ \| (references/[\w-]+\.md) \|$', entry, re.M)
all_ids = set(range(1, len(modules) + 1))
try:
    ids = all_ids if args.modules == 'all' else {int(x) for x in args.modules.split(',')}
except ValueError:
    parser.error('Use module numbers 1 through 18')
if not ids or not ids <= all_ids:
    parser.error('Module outside 1 through 18')
chosen = [path for index, path in enumerate(modules, 1) if index in ids]
chosen.extend(['references/task-routing.md', 'references/templates.md'])
if args.folder:
    if ids != all_ids:
        parser.error('Folder exports require all modules')
    target = args.folder / 'eief-core'
    target.mkdir(parents=True, exist_ok=False)
    (target / 'references').mkdir()
    (target / 'SKILL.md').write_bytes((root / 'SKILL.md').read_bytes())
    for name in chosen:
        (target / name).write_bytes((root / name).read_bytes())
else:
    output = [entry, 'Included modules: ' + str(sorted(ids))]
    if ids != all_ids:
        output.append('Partial task packet. Obtain omitted modules before relying on them.')
    for name in chosen:
        output.extend(['# ' + name, (root / name).read_text(encoding='utf-8').rstrip()])
    sys.stdout.buffer.write(('\n\n'.join(output) + '\n').encode('utf-8'))
