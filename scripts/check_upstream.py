"""Read-only upstream watcher. Never imports files or changes repository data."""
import json
import os
from pathlib import Path
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
source=json.loads((ROOT/'sources/upstream.json').read_text(encoding='utf-8'))
url='https://api.github.com/repos/asgeirtj/system_prompts_leaks/commits/main'
headers={'Accept':'application/vnd.github+json','User-Agent':'System-Prompt-Atlas-upstream-watch'}
token=os.environ.get('GITHUB_TOKEN')
if token:headers['Authorization']='Bearer '+token
with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as response:upstream=json.load(response)
current=upstream['sha'];changed=current!=source['commit']
result={'snapshot':source['commit'],'upstreamHead':current,'updateAvailable':changed,'upstreamCommitDate':upstream['commit']['committer']['date']}
print(json.dumps(result,indent=2))
summary=f"## Upstream snapshot check\n\nPinned: `{source['commit']}`\n\nUpstream: `{current}`\n\n{'An update is available. Review it before importing.' if changed else 'Snapshot matches upstream main.'}\n\nThis read-only check does not authenticate source content or update the archive.\n"
if os.environ.get('GITHUB_STEP_SUMMARY'):Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(summary,encoding='utf-8')
