"""Import a reviewed upstream Git snapshot as ordinary inert files.

No files, hooks, or commands from the upstream tree are executed. Source symlinks
become regular files containing their target text; original modes are recorded.
"""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atlaslib import ROOT,UPSTREAM,safe_archive_path,write_catalog

def git(cache,*args):
    return subprocess.check_output(['git','--git-dir='+str(cache),*args])

def import_snapshot(cache:Path,ref:str,root:Path=ROOT):
    commit=git(cache,'rev-parse',ref+'^{commit}').decode().strip()
    if not re.fullmatch(r'[a-f0-9]{40}',commit):raise ValueError('Expected a full Git commit SHA.')
    source_date=git(cache,'show','-s','--format=%cI',commit).decode().strip()
    raw=git(cache,'ls-tree','-rz',commit)
    manifest=[]
    for record in raw.split(b'\0'):
        if not record:continue
        info,path=record.split(b'\t',1);mode,kind,blob=info.decode().split();path=path.decode('utf-8')
        if kind!='blob' or mode not in ('100644','100755','120000'):raise ValueError('Unexpected source object mode.')
        safe_archive_path(root,path)
        manifest.append({'path':path,'blob':blob,'mode':mode})
    if not manifest or len(manifest)>20000:raise ValueError('Unexpected snapshot file count.')
    local=root/'.local';local.mkdir(exist_ok=True)
    staging=Path(tempfile.mkdtemp(prefix='snapshot-',dir=local));(staging/'archive').mkdir();(staging/'sources').mkdir()
    process=subprocess.Popen(['git','--git-dir='+str(cache),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    try:
        for record in manifest:
            process.stdin.write((record['blob']+'\n').encode());process.stdin.flush()
            header=process.stdout.readline().decode().strip().split()
            if len(header)!=3 or header[0]!=record['blob'] or header[1]!='blob':raise ValueError('Unexpected Git object response.')
            size=int(header[2])
            if size>10_000_000:raise ValueError('A source file exceeds the reviewed 10 MB import limit.')
            data=process.stdout.read(size)
            if len(data)!=size or process.stdout.read(1)!=b'\n':raise ValueError('Incomplete Git object.')
            if hashlib.sha1(b'blob '+str(size).encode()+b'\0'+data).hexdigest()!=record['blob']:raise ValueError('Git blob identity mismatch.')
            target=safe_archive_path(staging,record['path']);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        process.stdin.close();process.wait(timeout=30)
        if process.returncode:raise ValueError('Git object reader failed.')
        license_text=(staging/'archive/LICENSE').read_text(encoding='utf-8')
        if 'CC0 1.0 Universal' not in license_text:raise ValueError('Expected source CC0 notice is missing. Review the new license before importing.')
        source={'repository':UPSTREAM,'commit':commit,'commitDate':source_date,'importedAt':datetime.now(timezone.utc).isoformat(timespec='seconds'),'sourceUrl':f'https://github.com/{UPSTREAM}/tree/{commit}','licenseFile':'archive/LICENSE','licenseLabel':'Upstream CC0-1.0; nested notices retained','symlinkPolicy':'Git symlink blobs stored as ordinary target-text files; original modes recorded','authenticity':'Upstream-reported material; not independently authenticated by this project'}
        (staging/'sources/upstream.json').write_text(json.dumps(source,indent=2)+'\n',encoding='utf-8')
        # Keep independently imported collections when refreshing the primary source.
        primary_count=len(manifest)
        existing_manifest=root/'sources/manifest.json'
        if existing_manifest.exists():
            manifest.extend(r for r in json.loads(existing_manifest.read_text(encoding='utf-8')) if r.get('sourceId') not in (None,'asgeirtj'))
        for name in ('collections.json','additions-plan.json'):
            if (root/'sources'/name).exists():shutil.copy2(root/'sources'/name,staging/'sources'/name)
        if (root/'collections').exists():shutil.copytree(root/'collections',staging/'collections')
        (staging/'sources/manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        index=write_catalog(staging)
        # Complete identity/coverage checks happen before any existing data is moved.
        backup=local/'backups'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');backup.mkdir(parents=True)
        moved=[];installed=[]
        try:
            for name in ('archive','sources','catalog'):
                existing=root/name
                if existing.exists():existing.rename(backup/name);moved.append(name)
                (staging/name).rename(existing);installed.append(name)
        except BaseException:
            for name in reversed(installed):(root/name).rename(staging/name)
            for name in moved:(backup/name).rename(root/name)
            raise
        print(f"Imported {primary_count:,} primary source blobs at {commit}; preserved {len(manifest)-primary_count:,} additional-source records. Prior data preserved in {backup.relative_to(root)}.")
        print(json.dumps(index['stats'],indent=2))
        return index
    finally:
        if process.poll() is None:process.kill();process.wait()
        if process.stdin and not process.stdin.closed:process.stdin.close()
        if process.stdout and not process.stdout.closed:process.stdout.close()
        # Only the verified task-created staging directory is removed.
        if staging.parent.resolve()==local.resolve() and staging.name.startswith('snapshot-'):shutil.rmtree(staging)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--ref',required=True,help='A reviewed full 40-character commit SHA');parser.add_argument('--cache',type=Path,default=ROOT/'.local/upstream.git');args=parser.parse_args()
    if not re.fullmatch(r'[a-f0-9]{40}',args.ref):parser.error('--ref must be a reviewed full commit SHA')
    cache=args.cache.resolve()
    if not cache.exists():cache.parent.mkdir(parents=True,exist_ok=True);subprocess.run(['git','clone','--bare','--depth','1','https://github.com/'+UPSTREAM+'.git',str(cache)],check=True)
    try:git(cache,'cat-file','-e',args.ref+'^{commit}')
    except subprocess.CalledProcessError:subprocess.run(['git','--git-dir='+str(cache),'fetch','--depth','1','origin',args.ref],check=True)
    import_snapshot(cache,args.ref)

if __name__=='__main__':main()
