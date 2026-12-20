"""Offline package check. Python 3.9+, standard library only."""
from pathlib import Path
import re, hashlib
root = Path(__file__).resolve().parents[1]
entry = (root/'SKILL.md').read_text(encoding='utf8')
def require(ok, message):
    if not ok:
        raise SystemExit(message)
require(entry.startswith('---\nname: eief-core\ndescription: '), 'Invalid entry')
rows = re.findall(r'^\| (\d+)–(\d+) \| [^|]+ \| (references/[\w-]+\.md) \|$', entry, re.M)
require(len(rows)==18, 'Module count mismatch')
all_ids = []
for start, end, name in rows:
    raw = (root/name).read_bytes()
    if start == '1':
        require(hashlib.sha256(raw).hexdigest()=='e3cf5413d8b9a6b2fb186ff3cdceb7ff7826d0385ad352ead21f6498ec8278b7','V2 reference changed')
    items = re.findall(r'^(?:\*\*|## )(\d+)\. .+?\n+([^\n]+)',raw.decode('utf8'),re.M)
    ids = [int(n) for n, body in items if len(body.strip()) > 25]
    require(ids==list(range(int(start),int(end)+1)), 'Section mismatch in '+name)
    all_ids.extend(ids)
require(all_ids==list(range(1,154)), 'Coverage error')
require((root/'references/templates.md').is_file(), 'Templates missing')
import sys
sys.dont_write_bytecode=True
from register import catalogue
require(len(catalogue())==170,'Register incomplete')
print('PASS: 153 ordered sections, 18 modules, V2 digest and templates')
