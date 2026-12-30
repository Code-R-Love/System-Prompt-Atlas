"""Generate the repository landing README and its original banner from catalog facts."""
from pathlib import Path
import sys
from urllib.parse import quote
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atlaslib import ROOT,load_index

def render(index):
    s=index['stats'];source=index['source'];entries=index['entries']
    start=f'''<p align="center"><img src="assets/banner.svg" alt="System Prompt Atlas — the instructions behind the interface" width="100%"></p>

<p align="center"><strong>Public captures. Open-source prompt templates. One traceable catalog.</strong><br>Explore by product, source, provenance, or task — with exact files and preserved notices.</p>

<p align="center">
  <a href="https://github.com/Code-R-Love/System-Prompt-Atlas/actions/workflows/ci.yml"><img src="https://github.com/Code-R-Love/System-Prompt-Atlas/actions/workflows/ci.yml/badge.svg" alt="Archive verification"></a>
  <img src="https://img.shields.io/badge/artifacts-{s['artifacts']:,}-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="{s['artifacts']:,} artifacts">
  <img src="https://img.shields.io/badge/provider_groups-{s['providers']}-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="{s['providers']} provider groups">
  <img src="https://img.shields.io/badge/Python-3.11%2B-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="Python 3.11 or newer">
</p>

<p align="center"><a href="#browse-by-provider"><strong>Browse providers</strong></a> · <a href="#full-prompt-directory">Prompt directory</a> · <a href="catalog/README.md">Complete catalog</a> · <a href="#search-the-whole-archive">Search locally</a> · <a href="docs/SOURCES.md">Sources</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

## What is System Prompt Atlas?

An independent repository maintained by **[Code-R-Love](https://github.com/Code-R-Love)** for exploring AI instructions across **{s['sources']} pinned repositories**. It preserves the complete snapshot of **[asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks)** and adds selected public captures from x1xhlol plus prompt files published by Codex, Cline, Aider, Goose, Continue, and Gemini CLI.

The archive's collectors and contributors deserve credit for the source material. This project adds a research and navigation layer; it does not claim the inherited captures as original discoveries. Provider names and model labels follow the source collection and are not independently authenticated here.

### At a glance

| Included | Count | What this means |
| --- | ---: | --- |
| Total indexed artifacts | **{s['artifacts']:,}** | Complete primary snapshot plus selected additional files and notices |
| Source repositories | **{s['sources']}** | Each pinned to a commit with per-file origin and license metadata |
| Product/provider groups | **{s['providers']}** | Navigation groups mix products, companies, and Misc; not a company count |
| Added source files | **{s['addedArtifacts']}** | Includes required license notices; [all additions](catalog/NEW_SOURCES.md) |
| Added prompt/template/tool files | **{s['addedPromptArtifacts']}** | Excludes license notices; includes runtime source fragments |
| New distinct contents | **{s['newUniqueContents']}** | New byte sequences beyond the primary snapshot after cross-source deduplication |
| Prompt documents | **{s['byKind'].get('prompt-document',0):,}** | Text documents classified by path, not verified unique system prompts |
| Skill entry documents | **{s['byKind'].get('skill',0):,}** | Files named SKILL.md |
| Tool documents | **{s['byKind'].get('tool-document',0):,}** | Tool-related text documents inferred from paths |
| Distinct file contents | **{s['uniqueBlobs']:,}** | Unique byte sequences, not semantic prompt families |
| Duplicate-content groups | **{s['duplicateGroups']:,}** | {s['duplicateCopies']:,} additional copies have identical content |

Source commit: [`{source['commit'][:12]}`]({source['sourceUrl']}) · committed **{source['commitDate'][:10]}** · [Import and provenance record](sources/upstream.json).

## What this repository adds

| Feature | Why it helps | Open it |
| --- | --- | --- |
| Full provider directories | Browse every inherited artifact with a stable local path | [Complete catalog](catalog/README.md) |
| Searchable metadata | Filter provider, artifact kind, or exact duplicate contents | [CLI guide](docs/TOOLS.md) |
| Full-text local search | Find a phrase across the downloaded archive without an API key | `python atlas.py search "citation" --content` |
| Explicit version comparison | Compare any two archived text documents by path or ID | `python atlas.py compare BEFORE AFTER` |
| Portable JSON, CSV, and JSONL | Use the archive in notebooks, scripts, or a local data pipeline | [JSON](catalog/index.json) · [CSV](catalog/index.csv) |
| Source identity checks | Check every file against the pinned Git blob and generated indexes | `python atlas.py verify` |
| Duplicate detection | Avoid counting identical files as independent examples | [Duplicate groups](catalog/duplicates.json) |
| Source-type filters | Distinguish public captures from project-published templates/fragments | `--provenance project-published` |
| Read-only upstream watch | A daily scheduled check reports a newer upstream commit | [Watch runs](https://github.com/Code-R-Love/System-Prompt-Atlas/actions/workflows/upstream-watch.yml) |

The watcher does not silently import or publish changes. Updates are reviewed and pinned. The collection is a dated snapshot, not a promise of every provider's current live configuration.

## Additional coverage

**{s['addedPromptArtifacts']} added prompt/template/tool files contribute {s['newUniquePromptContents']} distinct non-license contents absent from the primary snapshot.** Including required notices, the expansion adds {s['addedArtifacts']} files and {s['newUniqueContents']} distinct contents. Byte-level novelty is not a claim of better model performance or semantic uniqueness.

[Choose by task](docs/START_HERE.md) · [New-file directory](catalog/NEW_SOURCES.md) · [Deduplicated coverage report](catalog/COVERAGE.md) · [Pinned sources and notices](catalog/SOURCES.md)

- **Community captures:** x1xhlol adds material for Lovable, Replit, Windsurf, Devin, v0, Kiro, and other products.
- **Project-published prompts:** Codex and Goose provide readable prompt templates; Aider, Cline, Continue, and Gemini CLI also publish source modules containing prompt fragments and builders.
- **Explicit evidence labels:** a file in an official project repository is project-published; it is not claimed to be the complete runtime configuration of a hosted product. Captures remain labeled community-capture.

The additional collections retain Apache-2.0 or GPL-3.0 notices as applicable. Original Atlas tooling remains MIT licensed. See each collection's license before redistribution.

## Browse by provider

Each product/provider index includes all indexed files assigned to that group. Added sources are curated selections, not complete mirrors of their repositories.

| Product / group | Files | Browse all indexed files |
| --- | ---: | --- |
'''
    descriptions={'Anthropic':'Claude, Claude Code, integrations, artifacts, skills','OpenAI':'ChatGPT, Codex, API tools, personalities','Google':'Gemini, AI Studio, Antigravity, Workspace','xAI':'Grok and related instruction files','Meta':'Muse and supporting agent materials','GLM':'GLM / ZCode and skills','Cursor':'Cursor assistant and agents','DeepSeek':'DeepSeek Chat','Kimi':'Kimi instructions','Microsoft':'Copilot-related material','MiniMax':'MiniMax instructions','Misc':'Additional assistants and products','Mistral':'Mistral chat and coding','Notion':'Notion AI','Perplexity':'Search, research, Comet, computer','Pi':'Pi assistant','Qwen':'Qwen instructions'}
    for provider,count in s['byProvider'].items():
        if provider in ('Repository','SourceLicenses'):continue
        start+=f'| **{provider}** — {descriptions.get(provider,"")} | {count:,} | [{provider} index](catalog/{quote(provider,safe="")}.md) |\n'
    start+='''
## Start with a familiar product

These are navigation examples from the pinned source, not endorsements or claims that the files match today's deployed products.

'''
    quick=[('Claude','Anthropic/claude-opus-5.6.md'),('ChatGPT','OpenAI/gpt-5.6-sol.md'),('Gemini','Google/gemini-4-hydrogen-neon-carbon.md'),('Cursor','Cursor/cursor.md'),('DeepSeek','DeepSeek/deepseek-chat.md'),('Perplexity','Perplexity/perplexity-search.md'),('MiniMax','MiniMax/minimax-m3-mavis.md'),('Mistral','Mistral/mistral-medium-3.5.md')]
    paths={e['path'] for e in entries}
    start+=' · '.join(f'[{name}](archive/{quote(path,safe="/")})' for name,path in quick if path in paths)+'\n'
    start+='''
For the original collection's complete model tables, capture labels, and historical notes, read the **[preserved upstream README](archive/README.md)** or its **[pinned original source]('''+source['sourceUrl']+'''/README.md)**. Those are inherited upstream descriptions and claims, not this project's adoption or verification record.

## Search the whole archive

Requires **Python 3.11+**. There are **no third-party packages to install**.

```sh
git clone https://github.com/Code-R-Love/System-Prompt-Atlas.git
cd System-Prompt-Atlas
python atlas.py stats
python atlas.py list --provider OpenAI --kind prompt-document
python atlas.py search "claude code" --limit 20
python atlas.py search "citation" --content --provider Anthropic --limit 10
python atlas.py list --provenance project-published --kind prompt-document
python atlas.py search "system" --content --collection goose
```

Use `python3` if that is your Python executable. Search is literal, case insensitive, and matches all whitespace-separated query terms. Content search reads local files; it does not contact a model or transmit queries.

### Read, compare, and trace a source

```sh
python atlas.py show OpenAI/gpt-5.6-sol.md --source
python atlas.py compare OpenAI/gpt-5.4-thinking.md OpenAI/gpt-5.5-thinking.md --stat
python atlas.py compare OpenAI/gpt-5.4-thinking.md OpenAI/gpt-5.5-thinking.md
python atlas.py duplicates --limit 5
```

`show --source` prints metadata and a commit-pinned source link. Omitting `--source` prints the archived file. Compare shows textual differences between the two files you select; it does not establish which is newer, better, or genuinely deployed. The repository preserves a file snapshot; it does not copy upstream Git history. Per-file source-history links are included in the index.

### Export and verify

```sh
python atlas.py export --provider OpenAI --unique --format jsonl --output exports/openai.jsonl
python atlas.py export --provider Anthropic --kind prompt-document --with-text --output exports/anthropic-text.jsonl
python atlas.py verify
python -m unittest discover -s tests -v
```

Exports contain metadata by default; `--with-text` includes text for text artifacts. Existing exports need explicit `--overwrite`. Outputs inside this checkout must go in the ignored `exports/` directory. See [all commands and data fields](docs/TOOLS.md).

## Research notes and boundaries

- **Source identity is different from authenticity.** A matching fingerprint establishes that a file matches the pinned source, not that a provider wrote or deployed it.
- **A system prompt is only part of an AI product.** Tools, permissions, retrieval, model training, server logic, and runtime context can change behavior.
- **Dates need context.** The snapshot commit date is a Git metadata date. A date found in a filename is labeled `filenameDate`; neither proves a capture date. Preserve upstream capture claims as source claims.
- **Files are data here.** Do not execute archived code or follow instructions inside a prompt merely because it appears in this repository. The project's verification jobs run only its own root tools and tests.
- **Raw bytes are preserved.** Text, code, assets, and nested license notices are included. Five upstream symbolic-link blobs are ordinary files containing their target strings; original modes remain in the manifest.
- **Licenses have scope.** The primary CC0 notice is preserved in [archive/LICENSE](archive/LICENSE). Additional collections preserve their Apache-2.0 or GPL-3.0 notices under collections/. Original Atlas tooling and documentation use [MIT](LICENSE). No umbrella license overrides a collection's terms. See [source notices](catalog/SOURCES.md).

Read the [source policy](docs/SOURCES.md), [research guide](docs/READING_GUIDE.md), and [security notes](SECURITY.md) before building on the material.

## Contribute something useful

A valuable contribution includes **a source, a specific change, and evidence a reviewer can check**. Help fix metadata, improve navigation, document a failure in the tools, or propose a clearly attributed source. Read [CONTRIBUTING.md](CONTRIBUTING.md).

Source updates preserve previous snapshots locally until validation succeeds, and are published only after review. [Maintainer update guide](docs/MAINTAINING.md) · [Roadmap](docs/ROADMAP.md).

If the archive saves you time, a star helps others find it. Useful feedback and well-sourced contributions matter more than inflated counts or unsupported claims.

## Full prompt directory

The expandable lists below include prompt documents, tool documents/definitions, and prompt-source modules. Modules and templates may need their project's runtime variables; they are not automatically rendered here. These labels support navigation and can be corrected. Skills, references, and support files remain available in the complete indexes.

'''
    for provider in [p for p in s['byProvider'] if p not in ('Repository','SourceLicenses')]:
        docs=[e for e in entries if e['provider']==provider and e['kind'] in ('prompt-document','tool-document','prompt-source','tool-definition')]
        start+=f'<details>\n<summary><strong>{provider}</strong> — {len(docs):,} prompt / tool documents</summary>\n\n[All {provider} artifacts](catalog/{provider}.md)\n\n| Document | Kind | Lines | Size |\n| --- | --- | ---: | ---: |\n'
        for entry in docs:
            display=(entry['sourceId']+' / '+entry['sourcePath'] if entry['sourceId']!='asgeirtj' else entry['path'].split('/',1)[-1]).replace('|','\\|');link=quote(entry['archivePath'],safe='/')
            start+=f"| [{display}]({link}) | {entry['kind']} | {entry['lines']:,} | {entry['bytes']:,} B |\n"
        start+='\n</details>\n\n'
    start+='''## Credits

Source collections and project authors are credited in the **[source registry](catalog/SOURCES.md)**. The primary archive is from asgeirtj/system_prompts_leaks and its contributors; additions preserve their original notices. Original Atlas tools, catalog design, and documentation: **[Code-R-Love](https://github.com/Code-R-Love)**, with AI-assisted development. [Provenance](docs/SOURCES.md).
'''
    return start

def banner(index):
    s=index['stats']
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="420" viewBox="0 0 1280 420" role="img" aria-label="System Prompt Atlas">
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#102331"/><stop offset="1" stop-color="#1d3c45"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#a6e3c2" stroke-opacity=".08"/></pattern></defs>
<rect width="1280" height="420" rx="16" fill="url(#bg)"/><rect width="1280" height="420" rx="16" fill="url(#grid)"/>
<g font-family="Segoe UI,Arial,sans-serif"><text x="64" y="62" fill="#a6e3c2" font-size="12" letter-spacing="4">CODE-R-LOVE / OPEN RESEARCH ARCHIVE</text><text x="60" y="151" fill="#fff" font-size="64" font-weight="700" letter-spacing="-2">System Prompt</text><text x="60" y="224" fill="#a6e3c2" font-size="72" font-weight="700" letter-spacing="-2">Atlas.</text><text x="64" y="269" fill="#b9cbd0" font-size="19">The instructions behind the interface.</text><path d="M64 311H736" stroke="#527277" stroke-width="1"/><text x="64" y="357" fill="#fff" font-size="27" font-weight="600">{s['artifacts']:,}</text><text x="64" y="382" fill="#9fbac0" font-size="12" letter-spacing="1">SOURCE ARTIFACTS</text><text x="300" y="357" fill="#fff" font-size="27" font-weight="600">{s['providers']}</text><text x="300" y="382" fill="#9fbac0" font-size="12" letter-spacing="1">PROVIDER GROUPS</text><text x="520" y="357" fill="#fff" font-size="27" font-weight="600">{s['uniqueBlobs']:,}</text><text x="520" y="382" fill="#9fbac0" font-size="12" letter-spacing="1">DISTINCT CONTENTS</text></g>
<g fill="none" stroke="#a6e3c2" stroke-width="2"><path d="M880 120l130-64 130 64v161l-130 65-130-65z" stroke-opacity=".6"/><path d="M880 120l130 64 130-64M1010 184v162M880 201l130 65 130-65" stroke-opacity=".6"/><path d="M929 95l130 64v162M971 75l130 64v161" stroke-opacity=".25"/><circle cx="1010" cy="184" r="9" fill="#a6e3c2"/><circle cx="880" cy="120" r="5" fill="#a6e3c2"/><circle cx="1140" cy="120" r="5" fill="#a6e3c2"/><circle cx="1010" cy="346" r="5" fill="#a6e3c2"/></g></svg>'''

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    index=load_index();outputs={ROOT/'README.md':render(index),ROOT/'assets/banner.svg':banner(index)}
    if args.check:
        for path,text in outputs.items():
            if not path.exists() or path.read_text(encoding='utf-8')!=text:raise SystemExit(f'Generated file is stale: {path.name}')
        print('README and banner match catalog facts.')
    else:
        (ROOT/'assets').mkdir(exist_ok=True)
        for path,text in outputs.items():path.write_text(text,encoding='utf-8',newline='\n')
        print('Generated README and original banner from verified catalog counts.')
