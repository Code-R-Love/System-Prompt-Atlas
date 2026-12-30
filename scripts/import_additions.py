"""Import an explicitly reviewed, commit-pinned selection without executing it."""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
from urllib.parse import quote
import urllib.request
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atlaslib import ROOT, build_index, catalog_files, safe_archive_path

def fetch(url):
    request=urllib.request.Request(url,headers={'User-Agent':'System-Prompt-Atlas-source-import'})
    with urllib.request.urlopen(request,timeout=45) as response:return response.read()

def main():
    plan=json.loads((ROOT/'sources/additions-plan.json').read_text(encoding='utf-8'))['collections']
    if len({item['id'] for item in plan})!=len(plan):raise ValueError('Duplicate collection ID')
    local=ROOT/'.local';local.mkdir(exist_ok=True)
    cache=local/'source-downloads';cache.mkdir(exist_ok=True)
    staging=Path(tempfile.mkdtemp(prefix='additions-',dir=local));(staging/'collections').mkdir()
    records=[];registry=[]
    try:
        for spec in plan:
            commit=json.loads(fetch(f"https://api.github.com/repos/{spec['repository']}/git/commits/{spec['commit']}"))
            if commit['sha']!=spec['commit']:raise ValueError('Source commit mismatch')
            def download(item):
                alias=f"Sources/{spec['id']}/{item['sourcePath']}";target=safe_archive_path(staging,alias)
                if item['mode'] not in ('100644','100755') or item['bytes']>2_000_000:raise ValueError('Unexpected selected file mode or size')
                cached=cache/item['blob']
                data=cached.read_bytes() if cached.exists() else fetch(f"https://raw.githubusercontent.com/{spec['repository']}/{spec['commit']}/{quote(item['sourcePath'],safe='/')}")
                identity=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
                if identity!=item['blob'] or len(data)!=item['bytes']:raise ValueError(f'Source identity mismatch: {alias}')
                data.decode('utf-8')
                try:
                    with cached.open('xb') as output:output.write(data)
                except FileExistsError:pass
                target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
                return {'path':alias,'sourcePath':item['sourcePath'],'sourceId':spec['id'],'blob':item['blob'],'mode':item['mode'],'provider':item['provider'],'kind':item['kind']}
            with ThreadPoolExecutor(max_workers=6) as pool:downloaded=list(pool.map(download,spec['files']))
            for license_index,license_path in enumerate(spec['licenses']):
                text=safe_archive_path(staging,f"Sources/{spec['id']}/{license_path}").read_text(encoding='utf-8')
                signature='GNU GENERAL PUBLIC LICENSE' if spec['license']=='GPL-3.0' else 'Apache License'
                if not text.strip() or (license_index==0 and signature not in text):raise ValueError(f"License notice did not match reviewed terms: {spec['id']}")
            records.extend(downloaded)
            registry.append({key:spec[key] for key in ('id','repository','commit','defaultBranch','sourceType','license','selectionNotes')}|{
                'commitDate':commit['committer']['date'],'importedAt':datetime.now(timezone.utc).isoformat(timespec='seconds'),
                'sourceUrl':f"https://github.com/{spec['repository']}/tree/{spec['commit']}",
                'licensePaths':[f"collections/{spec['id']}/{p}" for p in spec['licenses']]})
            print(f"Validated {spec['id']}: {len(downloaded)} exact source files.",flush=True)
        old_records=json.loads((ROOT/'sources/manifest.json').read_text(encoding='utf-8'))
        imported_ids={spec['id'] for spec in plan}
        merged=[r for r in old_records if r.get('sourceId') not in imported_ids]+records
        if len({r['path'] for r in merged})!=len(merged):raise ValueError('Duplicate archive paths')
        previous_registry=ROOT/'sources/collections.json'
        if previous_registry.exists():registry=[r for r in json.loads(previous_registry.read_text(encoding='utf-8'))['collections'] if r['id'] not in imported_ids]+registry
        (staging/'sources').mkdir()
        for name,data in [('manifest.json',merged),('collections.json',{'schemaVersion':1,'collections':registry})]:
            (staging/'sources'/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
        backup=local/'backups'/datetime.now(timezone.utc).strftime('additions-%Y%m%dT%H%M%S%fZ');backup.mkdir(parents=True)
        targets=[f"collections/{spec['id']}" for spec in plan]+['sources/manifest.json','sources/collections.json']
        moved=[];installed=[]
        try:
            for relative in targets:
                destination=ROOT/relative;origin=staging/relative;saved=backup/relative
                if not destination.resolve().is_relative_to(ROOT.resolve()):raise ValueError('Install path escapes checkout')
                destination.parent.mkdir(parents=True,exist_ok=True)
                if destination.exists():saved.parent.mkdir(parents=True,exist_ok=True);destination.rename(saved);moved.append(relative)
                origin.rename(destination);installed.append(relative)
            index=build_index(ROOT);(staging/'catalog').mkdir()
            for name,text in catalog_files(index).items():(staging/'catalog'/name).write_text(text,encoding='utf-8',newline='\n')
            (ROOT/'catalog').rename(backup/'catalog');moved.append('catalog');(staging/'catalog').rename(ROOT/'catalog');installed.append('catalog')
        except BaseException:
            for relative in reversed(installed):
                destination=staging/relative;destination.parent.mkdir(parents=True,exist_ok=True);(ROOT/relative).rename(destination)
            for relative in reversed(moved):(backup/relative).rename(ROOT/relative)
            raise
        print(json.dumps(index['stats'],indent=2));print(f'Prior metadata preserved in {backup.relative_to(ROOT)}')
    finally:
        if staging.parent.resolve()==local.resolve() and staging.name.startswith('additions-'):shutil.rmtree(staging)

if __name__=='__main__':main()
