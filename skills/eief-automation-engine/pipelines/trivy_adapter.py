"""Approved local vulnerability and secret scan adapter. Requires trusted Trivy + offline cached DB."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys

def main():
    output=Path(os.environ['FT_SCAN_PATH'])
    tool=Path(sys.argv[1])
    if not tool.is_absolute() or not tool.is_file(): raise ValueError('absolute Trivy path required')
    with tempfile.TemporaryDirectory() as tmp:
        report=Path(tmp)/'trivy.json'
        r=subprocess.run([str(tool),'fs','--skip-db-update','--skip-java-db-update','--offline-scan',
                          '--skip-check-update','--scanners','vuln,secret','--format','json',
                          '--output',str(report),'.'],timeout=600)
        if r.returncode or not report.is_file() or report.stat().st_size>32*1024*1024: return 2
        data=json.loads(report.read_bytes())
        if not isinstance(data.get('Results'),list): return 2
        matches=[]
        for target in data['Results']:
            for key in ('Vulnerabilities','Secrets'):
                for row in target.get(key) or []:
                    severity=str(row.get('Severity','UNKNOWN')).lower()
                    if severity not in ('critical','high','medium','low','info'): severity='high'
                    identity=str(target.get('Target',''))+str(row.get('VulnerabilityID',row.get('RuleID','')))+str(row.get('PkgName',''))+str(row.get('StartLine',''))
                    matches.append({'id':hashlib.sha256(identity.encode()).hexdigest()[:24],'severity':severity})
        with output.open('x',encoding='utf8') as f: json.dump({'complete':True,'findings':matches},f)
    return 0
if __name__=='__main__': sys.exit(main())
