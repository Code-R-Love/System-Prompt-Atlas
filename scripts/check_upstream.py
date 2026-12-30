"""Read-only upstream watcher. Never imports files or changes repository data."""
import json
import os
from pathlib import Path
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
source=json.loads((ROOT/'sources/upstream.json').read_text(encoding='utf-8'))
sources=[{**source,'id':'asgeirtj','defaultBranch':'main'}]
if (ROOT/'sources/collections.json').exists():sources.extend(json.loads((ROOT/'sources/collections.json').read_text(encoding='utf-8'))['collections'])
headers={'Accept':'application/vnd.github+json','User-Agent':'System-Prompt-Atlas-upstream-watch'}
token=os.environ.get('GITHUB_TOKEN')
if token:headers['Authorization']='Bearer '+token
results=[]
for item in sources:
    url=f"https://api.github.com/repos/{item['repository']}/commits/{item.get('defaultBranch','main')}"
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as response:upstream=json.load(response)
    results.append({'sourceId':item['id'],'snapshot':item['commit'],'upstreamHead':upstream['sha'],'updateAvailable':upstream['sha']!=item['commit'],'upstreamCommitDate':upstream['commit']['committer']['date']})
print(json.dumps({'sources':results},indent=2))
summary='## Source snapshot checks\n\n| Source | Pinned | Upstream | Update available |\n| --- | --- | --- | --- |\n'
summary+=''.join(f"| {item['sourceId']} | `{item['snapshot'][:12]}` | `{item['upstreamHead'][:12]}` | {item['updateAvailable']} |\n" for item in results)
summary+='\nThese read-only checks do not authenticate source content or import changes.\n'
if os.environ.get('GITHUB_STEP_SUMMARY'):Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(summary,encoding='utf-8')
