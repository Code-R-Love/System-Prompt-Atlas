"""System Prompt Atlas metadata and search. Archive contents are inert source data."""
from __future__ import annotations
from collections import Counter, defaultdict
import csv
from datetime import date
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
UPSTREAM = 'asgeirtj/system_prompts_leaks'
REPO = 'Code-R-Love/System-Prompt-Atlas'
PROVIDERS = ('Anthropic','Cursor','DeepSeek','GLM','Google','Kimi','Meta','Microsoft','MiniMax','Misc','Mistral','Notion','OpenAI','Perplexity','Pi','Qwen','xAI')
CODE_EXTENSIONS = {'.py','.js','.mjs','.ts','.tsx','.jsx','.sh','.ps1','.html','.jinja'}
DATA_EXTENSIONS = {'.json','.yaml','.yml','.xml','.xsd','.tsv','.tex'}

def safe_archive_path(root: Path, relative: str) -> Path:
    """Reject traversal and Windows-special path syntax before any file access."""
    parts=PurePosixPath(relative).parts
    if not parts or relative.startswith('/') or any(p in ('.','..') for p in parts) or re.search(r'[<>:"\\|?*\x00-\x1f]', relative):
        raise ValueError('Unsafe archive path')
    base=(root/'archive').resolve()
    target=base.joinpath(*parts)
    if not target.resolve().is_relative_to(base):
        raise ValueError('Path escapes archive')
    return target

def classify(path: str, mode: str, text: bool) -> str:
    p=PurePosixPath(path); name=p.name.lower(); lower=path.lower()
    if mode=='120000': return 'link-target'
    if name in ('license','license.md','license.txt','copying','notice','copyright'): return 'license'
    if p.parts[0] not in PROVIDERS: return 'repository-metadata'
    if not text: return 'asset'
    if name=='skill.md': return 'skill'
    if p.suffix.lower() in CODE_EXTENSIONS: return 'support-code'
    if p.suffix.lower() in DATA_EXTENSIONS: return 'structured-data'
    if '/skills/' in lower or '/references/' in lower or name in ('readme.md','readme.txt'): return 'reference-document'
    if '/tools/' in lower or 'tool-' in name or name.startswith('tool_'): return 'tool-document'
    return 'prompt-document'

def filename_date(path: str) -> str | None:
    match=re.search(r'(?<!\d)(20\d{2})[-_](\d{2})[-_](\d{2})(?!\d)',PurePosixPath(path).name)
    if match:
        try: return date(*(int(v) for v in match.groups())).isoformat()
        except ValueError: pass
    return None

def make_entry(path: str, blob: bytes, source: dict, git_meta: dict) -> dict:
    try: text=blob.decode('utf-8'); textual='\0' not in text
    except UnicodeDecodeError: text=''; textual=False
    provider=PurePosixPath(path).parts[0] if PurePosixPath(path).parts[0] in PROVIDERS else 'Repository'
    title=PurePosixPath(path).stem.replace('_',' ').replace('-',' ')
    return {
        'id':hashlib.sha256(path.encode('utf-8')).hexdigest()[:16],
        'provider':provider,'title':title,'path':path,'archivePath':'archive/'+path,
        'kind':classify(path,git_meta['mode'],textual),'text':textual,
        'bytes':len(blob),'lines':len(text.splitlines()) if textual else None,
        'words':len(text.split()) if textual else None,
        'sha256':hashlib.sha256(blob).hexdigest(),
        'upstreamBlob':git_meta['blob'],'upstreamMode':git_meta['mode'],
        'filenameDate':filename_date(path),
        'sourceUrl':f"https://github.com/{UPSTREAM}/blob/{source['commit']}/{quote(path,safe='/')}",
        'historyUrl':f"https://github.com/{UPSTREAM}/commits/main/{quote(path,safe='/')}",
    }

def build_index(root: Path=ROOT) -> dict:
    source=json.loads((root/'sources/upstream.json').read_text(encoding='utf-8'))
    manifest=json.loads((root/'sources/manifest.json').read_text(encoding='utf-8'))
    entries=[]
    for record in manifest:
        path=record['path']; target=safe_archive_path(root,path)
        if target.is_symlink(): raise ValueError(f'Symlinks are not permitted in the archive: {path}')
        blob=target.read_bytes()
        # This verifies source identity, not authenticity of a claimed provider prompt.
        git_blob=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()
        if git_blob!=record['blob']: raise ValueError(f'Source blob mismatch: {path}')
        entries.append(make_entry(path,blob,source,record))
    entries.sort(key=lambda x:x['path'].casefold())
    paths={x['path'] for x in entries}
    actual={p.relative_to(root/'archive').as_posix() for p in (root/'archive').rglob('*') if p.is_file()}
    if paths!=actual: raise ValueError('Archive coverage differs from manifest')
    groups=defaultdict(list)
    for entry in entries: groups[entry['sha256']].append(entry['id'])
    duplicates=[{'sha256':sha,'ids':ids} for sha,ids in sorted(groups.items()) if len(ids)>1]
    stats={'artifacts':len(entries),'providers':len({x['provider'] for x in entries if x['provider']!='Repository'}),
           'uniqueBlobs':len(groups),'duplicateGroups':len(duplicates),
           'duplicateCopies':sum(len(g['ids'])-1 for g in duplicates),
           'textArtifacts':sum(e['text'] for e in entries),
           'bytes':sum(e['bytes'] for e in entries),
           'byProvider':dict(sorted(Counter(e['provider'] for e in entries).items())),
           'byKind':dict(sorted(Counter(e['kind'] for e in entries).items()))}
    return {'schemaVersion':1,'source':source,'stats':stats,'entries':entries,'duplicates':duplicates}

def load_index(root: Path=ROOT) -> dict:
    return json.loads((root/'catalog/index.json').read_text(encoding='utf-8'))

def select(index: dict, *, provider: str | None=None, kind: str | None=None, unique: bool=False) -> list[dict]:
    entries=index['entries']
    if provider:
        names={e['provider'].casefold():e['provider'] for e in entries}
        if provider.casefold() not in names: raise ValueError('Unknown provider. Use stats to see names.')
        entries=[e for e in entries if e['provider'].casefold()==provider.casefold()]
    if kind:
        if kind not in {e['kind'] for e in index['entries']}: raise ValueError('Unknown artifact kind.')
        entries=[e for e in entries if e['kind']==kind]
    if unique:
        seen=set(); filtered=[]
        for e in entries:
            if e['sha256'] not in seen: filtered.append(e);seen.add(e['sha256'])
        entries=filtered
    return entries

def resolve(index: dict, identifier: str) -> dict:
    normalized=identifier.removeprefix('archive/').replace('\\','/')
    entries=[e for e in index['entries'] if e['id']==identifier or e['path']==normalized]
    if len(entries)!=1: raise ValueError('Unknown artifact. Use list or search to find its ID or exact path.')
    return entries[0]

def search(index: dict, query: str, *, content: bool=False, provider: str | None=None, kind: str | None=None, unique: bool=False, root: Path=ROOT) -> list[dict]:
    terms=query.casefold().split()
    if not terms: raise ValueError('Search needs at least one non-whitespace term.')
    results=[]
    for entry in select(index,provider=provider,kind=kind,unique=False):
        haystack=' '.join(str(entry[k]) for k in ('provider','title','path','kind')).casefold()
        if content and entry['text']: haystack+='\n'+safe_archive_path(root,entry['path']).read_text(encoding='utf-8').casefold()
        if all(term in haystack for term in terms): results.append(entry)
    if unique:
        seen=set();results=[e for e in results if not (e['sha256'] in seen or seen.add(e['sha256']))]
    return results

def catalog_files(index: dict) -> dict[str,str]:
    """Generate deterministic, readable GitHub navigation and machine-readable exports."""
    entries=index['entries']; stats=index['stats']; output={}
    output['index.json']=json.dumps(index,ensure_ascii=False,indent=2)+'\n'
    output['duplicates.json']=json.dumps({'schemaVersion':1,'groups':index['duplicates']},indent=2)+'\n'
    stream=io.StringIO(newline=''); fields=['id','provider','kind','title','path','text','bytes','lines','words','sha256','upstreamBlob','upstreamMode','filenameDate','sourceUrl','historyUrl']
    writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore',lineterminator='\n');writer.writeheader();writer.writerows(entries);output['index.csv']=stream.getvalue()
    lines=['# Complete catalog','',f"{stats['artifacts']:,} source artifacts · {stats['providers']} provider groups · {stats['uniqueBlobs']:,} distinct file contents.",'','Counts include prompt documents, skills, references, supporting code, data, and assets. They are not a count of distinct provider system prompts. Kind labels are inferred from paths; provider attribution follows upstream folders.','','| Provider | All artifacts | Browse |','| --- | ---: | --- |']
    for provider,count in stats['byProvider'].items():
        lines.append(f'| {provider} | {count:,} | [{provider} index]({provider}.md) |')
        rows=[f'# {provider} — artifact index','',f'{count:,} source artifacts. [Complete catalog](README.md) · [Source and limits](../docs/SOURCES.md)','','Artifact kinds are path-based navigation labels, not independent verification of origin. `filenameDate` is a date found in a filename, not a verified capture or modification date.','','| Artifact | Kind | Size | ID |','| --- | --- | ---: | --- |']
        for e in entries:
            if e['provider']!=provider: continue
            label=e['path'].replace('|','\\|'); link='../archive/'+quote(e['path'],safe='/');rows.append(f"| [{label}]({link}) | {e['kind']} | {e['bytes']:,} B | `{e['id']}` |")
        output[provider+'.md']='\n'.join(rows)+'\n'
    lines+=['','## Artifact kinds','','| Kind | Count |','| --- | ---: |']+[f'| {kind} | {count:,} |' for kind,count in stats['byKind'].items()]
    lines+=['','## Duplicate contents','',f"{stats['duplicateGroups']:,} groups share identical bytes, representing {stats['duplicateCopies']:,} additional copies. These are content duplicates, not an assessment of prompt equivalence.",'','[Duplicate groups](duplicates.json) · [JSON index](index.json) · [CSV index](index.csv)']
    output['README.md']='\n'.join(lines)+'\n';return output

def write_catalog(root: Path=ROOT) -> dict:
    index=build_index(root);destination=root/'catalog';destination.mkdir(exist_ok=True)
    for name,text in catalog_files(index).items(): (destination/name).write_text(text,encoding='utf-8',newline='\n')
    return index
