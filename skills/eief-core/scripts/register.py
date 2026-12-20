"""Offline declaration review. Never contacts targets or fetches evidence."""
from pathlib import Path
from datetime import date
import argparse, json, os, re, sys

def catalogue():
    rows = {}
    for line in (Path(__file__).resolve().parents[1]/'references/18-register.md').read_text(encoding='utf8').splitlines():
        if not line.startswith('| V'):
            continue
        key, first, label, owner, action = [v.strip() for v in line.strip('|').split('|')]
        if key != f'V{len(rows)+1:03}' or not all([label,owner,action]):
            raise ValueError('invalid source row')
        if first != key and (first not in rows or rows[first]['label'] != label or rows[first]['canonical'] != first):
            raise ValueError('invalid duplicate')
        rows[key] = dict(canonical=first,label=label,role=owner,check=action)
    if len(rows)!=170 or len({r['canonical'] for r in rows.values()})!=160:
        raise ValueError('coverage mismatch')
    return rows

fields='owner scope period revision test expected actual evidence reviewer reviewed_on clarification rationale approval issue due'.split()
def review(records):
    rows=catalogue()
    if not isinstance(records,list) or len(records)!=len(rows):
        raise ValueError('expected 170 records')
    pending=[]
    for (key,spec),record in zip(rows.items(),records):
        if not isinstance(record,dict) or record.get('id')!=key or any(record.get(k)!=v for k,v in spec.items()):
            raise ValueError('row identity or source mismatch at '+key)
        if any(not isinstance(record.get(k),str) for k in fields):
            raise ValueError('missing or invalid fields at '+key)
        status=record.get('status')
        if status not in ('pending','failed','verified','excluded'):
            raise ValueError('invalid status at '+key)
        required='owner scope period reviewer reviewed_on'.split()
        if status=='verified':
            required+='revision test expected actual evidence'.split()
        if status=='excluded':
            required+='rationale approval'.split()
        if '[' in spec['label']:
            required.append('clarification')
        reasons=[k for k in required if not record[k].strip()]
        if status in ('pending','failed'):
            reasons=[status]
            if status=='failed':
                reasons += [k for k in ('issue','owner','due') if not record[k].strip()]
        else:
            if record['owner'].strip().casefold()==record['reviewer'].strip().casefold() and status=='verified':
                reasons.append('independent review')
            try:
                if date.fromisoformat(record['reviewed_on'])>date.today():
                    reasons.append('future review')
            except ValueError:
                reasons.append('review date')
        if reasons:
            pending.append((key,reasons))
    return pending

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation',choices=['init','check'])
    p.add_argument('file',type=Path)
    args=p.parse_args()
    try:
        if args.operation=='init':
            rows=[dict(id=k,**v,status='pending',**dict.fromkeys(fields,'')) for k,v in catalogue().items()]
            with open(args.file,'x',encoding='utf8',opener=lambda path, flags: os.open(path, flags, 0o600)) as f:
                json.dump(rows,f,indent=2,ensure_ascii=False)
        else:
            issues=review(json.loads(args.file.read_text(encoding='utf8')))
            for k,reasons in issues:
                print(k,', '.join(reasons))
            print(len(issues),'open rows of 170. Evidence authenticity and release authority require separate review.')
            sys.exit(int(bool(issues)))
    except (OSError,ValueError) as e:
        print('Register error:',e,file=sys.stderr)
        sys.exit(2)
