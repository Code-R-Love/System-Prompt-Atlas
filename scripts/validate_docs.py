"""Check local links in Atlas-owned docs and generated indexes, not source claims."""
from pathlib import Path
import re
from urllib.parse import unquote,urlsplit
ROOT=Path(__file__).resolve().parents[1]
files=list(ROOT.glob('*.md'))+list((ROOT/'docs').glob('*.md'))+list((ROOT/'catalog').glob('*.md'))
errors=[];checked=0
for file in files:
    for target in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
        if target.startswith(('http:','https:','#','mailto:')):continue
        relative=unquote(urlsplit(target).path)
        if not relative:continue
        checked+=1
        if not (file.parent/relative).exists():errors.append(f'{file.relative_to(ROOT)} → {target}')
if errors:raise SystemExit('\n'.join(errors))
print(f'Checked {checked:,} local navigation links across {len(files)} Atlas documentation files.')
