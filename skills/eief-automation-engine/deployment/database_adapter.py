"""Native PostgreSQL/MySQL dump and isolated restore helper for approved adapters.

Use separate client configuration for the source and an empty disposable restore DB.
SQL Server uses operator-reviewed sqlcmd scripts and shared backup storage.
"""
import os
from pathlib import Path
import re
import subprocess
import sys

def env(name):
    value=os.environ.get(name)
    if not value: raise ValueError('missing '+name)
    return value

def identifier(name):
    value=env(name)
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,62}',value): raise ValueError('invalid identifier')
    return value

def tool(name):
    path=Path(env(name))
    if not path.is_absolute() or not path.is_file(): raise ValueError('absolute executable required')
    return str(path)

def clientfile(name):
    path=Path(env(name))
    if not path.is_absolute() or not path.is_file(): raise ValueError('private client config required')
    return str(path)

def run(argv,**kwargs):
    return subprocess.run(argv,check=True,timeout=600,**kwargs)

def main():
    engine,mode=sys.argv[1:]
    if mode not in ('backup','restore'): raise ValueError('unknown mode')
    backup=Path(env('FT_BACKUP_PATH'))
    if mode=='restore':
        # Required by outer isolated restore contract. DB endpoint isolation is operator-owned.
        env('FT_RESTORE_DIR')
        if env('FT_RESTORE_DISPOSABLE')!='yes': raise ValueError('disposable target required')
    if engine=='postgresql':
        source=identifier('FT_SOURCE_DB')
        if mode=='backup':
            run([tool('FT_PG_DUMP'),'--no-password','--format=custom','--file',str(backup),'--dbname',source],
                env={**os.environ,'PGSERVICEFILE':clientfile('FT_SOURCE_SERVICEFILE'),'PGSERVICE':env('FT_SOURCE_SERVICE')})
        else:
            target=identifier('FT_RESTORE_DB')
            if not target.startswith('ft_restore_') or source==target: raise ValueError('distinct disposable database required')
            e={**os.environ,'PGSERVICEFILE':clientfile('FT_RESTORE_SERVICEFILE'),'PGSERVICE':env('FT_RESTORE_SERVICE')}
            check=run([tool('FT_PSQL'),'-X','--no-password','-At','--dbname',target,'-c',
                       "SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname NOT IN ('pg_catalog','information_schema') AND n.nspname NOT LIKE 'pg_toast%' AND c.relkind IN ('r','v','m','S','f')"],
                       env=e,capture_output=True,text=True)
            if check.stdout.strip()!='0': raise ValueError('restore database is not empty')
            run([tool('FT_PG_RESTORE'),'--no-password','--exit-on-error','--no-owner','--no-privileges','--dbname',target,str(backup)],env=e)
            run([tool('FT_PSQL'),'-X','--no-password','--dbname',target,'-v','ON_ERROR_STOP=1','-c','SELECT 1'],env=e)
    elif engine=='mysql':
        source=identifier('FT_SOURCE_DB')
        if mode=='backup':
            with backup.open('xb') as f:
                run([tool('FT_MYSQLDUMP'),'--defaults-extra-file='+clientfile('FT_SOURCE_CLIENTFILE'),
                     '--single-transaction','--no-tablespaces',source],stdout=f)
        else:
            target=identifier('FT_RESTORE_DB')
            if not target.startswith('ft_restore_') or source==target: raise ValueError('distinct disposable database required')
            cmd=[tool('FT_MYSQL'),'--defaults-extra-file='+clientfile('FT_RESTORE_CLIENTFILE'),'--batch','--skip-column-names',target]
            check=run([*cmd,'-e','SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=DATABASE()'],capture_output=True,text=True)
            if check.stdout.strip()!='0': raise ValueError('restore database is not empty')
            with backup.open('rb') as f: run(cmd,stdin=f)
            run([*cmd,'-e','SELECT 1'])
    elif engine=='sqlserver':
        # Server-side path mapping and MOVE statements are deployment-specific.
        # Scripts must use only the approved DB and restore to an isolated server/database.
        script=clientfile('FT_SQL_BACKUP_SCRIPT' if mode=='backup' else 'FT_SQL_RESTORE_SCRIPT')
        if any(x in str(backup) for x in ('"',"'","\n","\r")): raise ValueError('unsafe backup path')
        run([tool('FT_SQLCMD'),'-b','-S',env('FT_SQL_SOURCE_SERVER' if mode=='backup' else 'FT_SQL_RESTORE_SERVER'),
             '-i',script,'-v','BackupPath='+str(backup)])
    else: raise ValueError('unknown engine')
if __name__=='__main__': main()
