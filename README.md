<p align="center"><img src="assets/banner.svg" alt="System Prompt Atlas — the instructions behind the interface" width="100%"></p>

<p align="center"><strong>Public captures. Open-source prompt templates. One traceable catalog.</strong><br>Explore by product, source, provenance, or task — with exact files and preserved notices.</p>

<p align="center">
  <a href="https://github.com/Code-R-Love/System-Prompt-Atlas/actions/workflows/ci.yml"><img src="https://github.com/Code-R-Love/System-Prompt-Atlas/actions/workflows/ci.yml/badge.svg" alt="Archive verification"></a>
  <img src="https://img.shields.io/badge/artifacts-3,502-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="3,502 artifacts">
  <img src="https://img.shields.io/badge/provider_groups-56-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="56 provider groups">
  <img src="https://img.shields.io/badge/Python-3.11%2B-a6e3c2?style=flat-square&amp;labelColor=172a3a" alt="Python 3.11 or newer">
</p>

<p align="center"><a href="#browse-by-provider"><strong>Browse providers</strong></a> · <a href="#full-prompt-directory">Prompt directory</a> · <a href="catalog/README.md">Complete catalog</a> · <a href="#search-the-whole-archive">Search locally</a> · <a href="docs/SOURCES.md">Sources</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

## What is System Prompt Atlas?

An independent repository maintained by **[Code-R-Love](https://github.com/Code-R-Love)** for exploring AI instructions across **8 pinned repositories**. It preserves the complete snapshot of **[asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks)** and adds selected public captures from x1xhlol plus prompt files published by Codex, Cline, Aider, Goose, Continue, and Gemini CLI.

The archive's collectors and contributors deserve credit for the source material. This project adds a research and navigation layer; it does not claim the inherited captures as original discoveries. Provider names and model labels follow the source collection and are not independently authenticated here.

### At a glance

| Included | Count | What this means |
| --- | ---: | --- |
| Total indexed artifacts | **3,502** | Complete primary snapshot plus selected additional files and notices |
| Source repositories | **8** | Each pinned to a commit with per-file origin and license metadata |
| Product/provider groups | **56** | Navigation groups mix products, companies, and Misc; not a company count |
| Added source files | **199** | Includes required license notices; [all additions](catalog/NEW_SOURCES.md) |
| Added prompt/template/tool files | **189** | Excludes license notices; includes runtime source fragments |
| New distinct contents | **193** | New byte sequences beyond the primary snapshot after cross-source deduplication |
| Prompt documents | **753** | Text documents classified by path, not verified unique system prompts |
| Skill entry documents | **428** | Files named SKILL.md |
| Tool documents | **29** | Tool-related text documents inferred from paths |
| Distinct file contents | **3,296** | Unique byte sequences, not semantic prompt families |
| Duplicate-content groups | **120** | 206 additional copies have identical content |

Source commit: [`b805324127e6`](https://github.com/asgeirtj/system_prompts_leaks/tree/b805324127e6ba43fda2d1d39b4c8633d6ffe3dd) · committed **2026-12-27** · [Import and provenance record](sources/upstream.json).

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

**189 added prompt/template/tool files contribute 187 distinct non-license contents absent from the primary snapshot.** Including required notices, the expansion adds 199 files and 193 distinct contents. Byte-level novelty is not a claim of better model performance or semantic uniqueness.

[Choose by task](docs/START_HERE.md) · [New-file directory](catalog/NEW_SOURCES.md) · [Deduplicated coverage report](catalog/COVERAGE.md) · [Pinned sources and notices](catalog/SOURCES.md)

- **Community captures:** x1xhlol adds material for Lovable, Replit, Windsurf, Devin, v0, Kiro, and other products.
- **Project-published prompts:** Codex and Goose provide readable prompt templates; Aider, Cline, Continue, and Gemini CLI also publish source modules containing prompt fragments and builders.
- **Explicit evidence labels:** a file in an official project repository is project-published; it is not claimed to be the complete runtime configuration of a hosted product. Captures remain labeled community-capture.

The additional collections retain Apache-2.0 or GPL-3.0 notices as applicable. Original Atlas tooling remains MIT licensed. See each collection's license before redistribution.

## Browse by provider

Each product/provider index includes all indexed files assigned to that group. Added sources are curated selections, not complete mirrors of their repositories.

| Product / group | Files | Browse all indexed files |
| --- | ---: | --- |
| **Aider** —  | 19 | [Aider index](catalog/Aider.md) |
| **Anthropic** — Claude, Claude Code, integrations, artifacts, skills | 1,621 | [Anthropic index](catalog/Anthropic.md) |
| **AugmentCode** —  | 4 | [AugmentCode index](catalog/AugmentCode.md) |
| **Bolt** —  | 1 | [Bolt index](catalog/Bolt.md) |
| **Cline** —  | 6 | [Cline index](catalog/Cline.md) |
| **Cluely** —  | 2 | [Cluely index](catalog/Cluely.md) |
| **CodeBuddy** —  | 2 | [CodeBuddy index](catalog/CodeBuddy.md) |
| **Codex** —  | 34 | [Codex index](catalog/Codex.md) |
| **Comet** —  | 2 | [Comet index](catalog/Comet.md) |
| **Continue** —  | 8 | [Continue index](catalog/Continue.md) |
| **Cursor** — Cursor assistant and agents | 17 | [Cursor index](catalog/Cursor.md) |
| **DeepSeek** — DeepSeek Chat | 1 | [DeepSeek index](catalog/DeepSeek.md) |
| **DevinAI** —  | 2 | [DevinAI index](catalog/DevinAI.md) |
| **Dia** —  | 1 | [Dia index](catalog/Dia.md) |
| **Emergent** —  | 2 | [Emergent index](catalog/Emergent.md) |
| **GLM** — GLM / ZCode and skills | 272 | [GLM index](catalog/GLM.md) |
| **GeminiCLI** —  | 4 | [GeminiCLI index](catalog/GeminiCLI.md) |
| **Google** — Gemini, AI Studio, Antigravity, Workspace | 108 | [Google index](catalog/Google.md) |
| **Goose** —  | 11 | [Goose index](catalog/Goose.md) |
| **Hermes** —  | 1 | [Hermes index](catalog/Hermes.md) |
| **Junie** —  | 1 | [Junie index](catalog/Junie.md) |
| **KiloCode** —  | 1 | [KiloCode index](catalog/KiloCode.md) |
| **Kimi** — Kimi instructions | 2 | [Kimi index](catalog/Kimi.md) |
| **Kiro** —  | 3 | [Kiro index](catalog/Kiro.md) |
| **Leapnew** —  | 2 | [Leapnew index](catalog/Leapnew.md) |
| **Lovable** —  | 2 | [Lovable index](catalog/Lovable.md) |
| **Lumo** —  | 1 | [Lumo index](catalog/Lumo.md) |
| **Manus** —  | 4 | [Manus index](catalog/Manus.md) |
| **Meta** — Muse and supporting agent materials | 713 | [Meta index](catalog/Meta.md) |
| **MiMoCode** —  | 1 | [MiMoCode index](catalog/MiMoCode.md) |
| **Microsoft** — Copilot-related material | 5 | [Microsoft index](catalog/Microsoft.md) |
| **MiniMax** — MiniMax instructions | 2 | [MiniMax index](catalog/MiniMax.md) |
| **Misc** — Additional assistants and products | 27 | [Misc index](catalog/Misc.md) |
| **Mistral** — Mistral chat and coding | 2 | [Mistral index](catalog/Mistral.md) |
| **Notion** — Notion AI | 3 | [Notion index](catalog/Notion.md) |
| **OpenAI** — ChatGPT, Codex, API tools, personalities | 458 | [OpenAI index](catalog/OpenAI.md) |
| **OpenCode** —  | 7 | [OpenCode index](catalog/OpenCode.md) |
| **Orchidsapp** —  | 2 | [Orchidsapp index](catalog/Orchidsapp.md) |
| **Perplexity** — Search, research, Comet, computer | 9 | [Perplexity index](catalog/Perplexity.md) |
| **Pi** — Pi assistant | 1 | [Pi index](catalog/Pi.md) |
| **Poke** —  | 7 | [Poke index](catalog/Poke.md) |
| **Qoder** —  | 3 | [Qoder index](catalog/Qoder.md) |
| **Qwen** — Qwen instructions | 3 | [Qwen index](catalog/Qwen.md) |
| **QwenCode** —  | 1 | [QwenCode index](catalog/QwenCode.md) |
| **Replit** —  | 2 | [Replit index](catalog/Replit.md) |
| **RooCode** —  | 1 | [RooCode index](catalog/RooCode.md) |
| **Samedev** —  | 2 | [Samedev index](catalog/Samedev.md) |
| **Trae** —  | 3 | [Trae index](catalog/Trae.md) |
| **TraycerAI** —  | 3 | [TraycerAI index](catalog/TraycerAI.md) |
| **VSCode** —  | 9 | [VSCode index](catalog/VSCode.md) |
| **Warpdev** —  | 1 | [Warpdev index](catalog/Warpdev.md) |
| **Windsurf** —  | 2 | [Windsurf index](catalog/Windsurf.md) |
| **Xcode** —  | 6 | [Xcode index](catalog/Xcode.md) |
| **ZaiCode** —  | 1 | [ZaiCode index](catalog/ZaiCode.md) |
| **v0** —  | 2 | [v0 index](catalog/v0.md) |
| **xAI** — Grok and related instruction files | 76 | [xAI index](catalog/xAI.md) |

## Start with a familiar product

These are navigation examples from the pinned source, not endorsements or claims that the files match today's deployed products.

[Claude](archive/Anthropic/claude-opus-5.6.md) · [ChatGPT](archive/OpenAI/gpt-5.6-sol.md) · [Gemini](archive/Google/gemini-4-hydrogen-neon-carbon.md) · [Cursor](archive/Cursor/cursor.md) · [DeepSeek](archive/DeepSeek/deepseek-chat.md) · [Perplexity](archive/Perplexity/perplexity-search.md) · [MiniMax](archive/MiniMax/minimax-m3-mavis.md) · [Mistral](archive/Mistral/mistral-medium-3.5.md)

For the original collection's complete model tables, capture labels, and historical notes, read the **[preserved upstream README](archive/README.md)** or its **[pinned original source](https://github.com/asgeirtj/system_prompts_leaks/tree/b805324127e6ba43fda2d1d39b4c8633d6ffe3dd/README.md)**. Those are inherited upstream descriptions and claims, not this project's adoption or verification record.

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

<details>
<summary><strong>Aider</strong> — 19 prompt / tool documents</summary>

[All Aider artifacts](catalog/Aider.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [aider / aider/coders/architect_prompts.py](collections/aider/aider/coders/architect_prompts.py) | prompt-source | 40 | 1,469 B |
| [aider / aider/coders/ask_prompts.py](collections/aider/aider/coders/ask_prompts.py) | prompt-source | 41 | 1,395 B |
| [aider / aider/coders/base_prompts.py](collections/aider/aider/coders/base_prompts.py) | prompt-source | 60 | 2,384 B |
| [aider / aider/coders/context_prompts.py](collections/aider/aider/coders/context_prompts.py) | prompt-source | 75 | 3,082 B |
| [aider / aider/coders/editblock_fenced_prompts.py](collections/aider/aider/coders/editblock_fenced_prompts.py) | prompt-source | 143 | 4,415 B |
| [aider / aider/coders/editblock_func_prompts.py](collections/aider/aider/coders/editblock_func_prompts.py) | prompt-source | 27 | 886 B |
| [aider / aider/coders/editblock_prompts.py](collections/aider/aider/coders/editblock_prompts.py) | prompt-source | 172 | 5,723 B |
| [aider / aider/coders/editor_diff_fenced_prompts.py](collections/aider/aider/coders/editor_diff_fenced_prompts.py) | prompt-source | 11 | 272 B |
| [aider / aider/coders/editor_editblock_prompts.py](collections/aider/aider/coders/editor_editblock_prompts.py) | prompt-source | 18 | 547 B |
| [aider / aider/coders/editor_whole_prompts.py](collections/aider/aider/coders/editor_whole_prompts.py) | prompt-source | 10 | 279 B |
| [aider / aider/coders/help_prompts.py](collections/aider/aider/coders/help_prompts.py) | prompt-source | 46 | 1,524 B |
| [aider / aider/coders/patch_prompts.py](collections/aider/aider/coders/patch_prompts.py) | prompt-source | 159 | 6,012 B |
| [aider / aider/coders/single_wholefile_func_prompts.py](collections/aider/aider/coders/single_wholefile_func_prompts.py) | prompt-source | 27 | 867 B |
| [aider / aider/coders/udiff_prompts.py](collections/aider/aider/coders/udiff_prompts.py) | prompt-source | 113 | 3,320 B |
| [aider / aider/coders/udiff_simple_prompts.py](collections/aider/aider/coders/udiff_simple_prompts.py) | prompt-source | 25 | 888 B |
| [aider / aider/coders/wholefile_func_prompts.py](collections/aider/aider/coders/wholefile_func_prompts.py) | prompt-source | 27 | 868 B |
| [aider / aider/coders/wholefile_prompts.py](collections/aider/aider/coders/wholefile_prompts.py) | prompt-source | 64 | 1,869 B |
| [aider / aider/prompts.py](collections/aider/aider/prompts.py) | prompt-source | 61 | 2,354 B |
| [aider / aider/watch_prompts.py](collections/aider/aider/watch_prompts.py) | prompt-source | 12 | 556 B |

</details>

<details>
<summary><strong>Anthropic</strong> — 329 prompt / tool documents</summary>

[All Anthropic artifacts](catalog/Anthropic.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [anthropic-interviewer.md](archive/Anthropic/anthropic-interviewer.md) | prompt-document | 116 | 11,711 B |
| [anthropic-reminders.md](archive/Anthropic/anthropic-reminders.md) | prompt-document | 114 | 11,235 B |
| [artifact-guide/capabilities.md](archive/Anthropic/artifact-guide/capabilities.md) | prompt-document | 20 | 2,758 B |
| [artifact-guide/capabilities/artifact.md](archive/Anthropic/artifact-guide/capabilities/artifact.md) | prompt-document | 340 | 20,378 B |
| [artifact-guide/capabilities/assets.md](archive/Anthropic/artifact-guide/capabilities/assets.md) | prompt-document | 372 | 22,576 B |
| [artifact-guide/capabilities/comments.md](archive/Anthropic/artifact-guide/capabilities/comments.md) | prompt-document | 371 | 18,835 B |
| [artifact-guide/capabilities/db.md](archive/Anthropic/artifact-guide/capabilities/db.md) | prompt-document | 598 | 36,824 B |
| [artifact-guide/capabilities/desktop.md](archive/Anthropic/artifact-guide/capabilities/desktop.md) | prompt-document | 809 | 40,046 B |
| [artifact-guide/capabilities/dictation.md](archive/Anthropic/artifact-guide/capabilities/dictation.md) | prompt-document | 164 | 11,068 B |
| [artifact-guide/capabilities/downloads.md](archive/Anthropic/artifact-guide/capabilities/downloads.md) | prompt-document | 153 | 10,454 B |
| [artifact-guide/capabilities/files.md](archive/Anthropic/artifact-guide/capabilities/files.md) | prompt-document | 183 | 10,931 B |
| [artifact-guide/capabilities/mcp.md](archive/Anthropic/artifact-guide/capabilities/mcp.md) | prompt-document | 827 | 49,083 B |
| [artifact-guide/capabilities/room.md](archive/Anthropic/artifact-guide/capabilities/room.md) | prompt-document | 636 | 39,926 B |
| [artifact-guide/capabilities/sample.md](archive/Anthropic/artifact-guide/capabilities/sample.md) | prompt-document | 766 | 45,790 B |
| [artifact-guide/capabilities/self.md](archive/Anthropic/artifact-guide/capabilities/self.md) | prompt-document | 31 | 4,280 B |
| [artifact-guide/capabilities/tts.md](archive/Anthropic/artifact-guide/capabilities/tts.md) | prompt-document | 361 | 23,664 B |
| [artifact-guide/capabilities/ui.md](archive/Anthropic/artifact-guide/capabilities/ui.md) | prompt-document | 155 | 9,621 B |
| [artifact-guide/capabilities/user.md](archive/Anthropic/artifact-guide/capabilities/user.md) | prompt-document | 323 | 22,989 B |
| [artifact-guide/guide.md](archive/Anthropic/artifact-guide/guide.md) | prompt-document | 7 | 659 B |
| [artifact-guide/intents/design.md](archive/Anthropic/artifact-guide/intents/design.md) | prompt-document | 1 | 1,732 B |
| [artifact-guide/intents/other.md](archive/Anthropic/artifact-guide/intents/other.md) | prompt-document | 76 | 6,791 B |
| [artifact-guide/intents/slides.md](archive/Anthropic/artifact-guide/intents/slides.md) | prompt-document | 1 | 1,445 B |
| [artifact-guide/topics/design.md](archive/Anthropic/artifact-guide/topics/design.md) | prompt-document | 90 | 9,937 B |
| [artifact-guide/topics/diagrams.md](archive/Anthropic/artifact-guide/topics/diagrams.md) | prompt-document | 22 | 3,683 B |
| [artifact-guide/topics/editorial.md](archive/Anthropic/artifact-guide/topics/editorial.md) | prompt-document | 13 | 1,877 B |
| [artifact-guide/topics/embedding.md](archive/Anthropic/artifact-guide/topics/embedding.md) | prompt-document | 27 | 4,838 B |
| [artifact-guide/topics/pages.md](archive/Anthropic/artifact-guide/topics/pages.md) | prompt-document | 87 | 15,317 B |
| [artifact-types/dashboard/artifact-type/reference/admin-setup.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/admin-setup.md) | prompt-document | 66 | 7,774 B |
| [artifact-types/dashboard/artifact-type/reference/certified.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/certified.md) | prompt-document | 5 | 1,448 B |
| [artifact-types/dashboard/artifact-type/reference/dependent-calls.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/dependent-calls.md) | prompt-document | 31 | 3,354 B |
| [artifact-types/dashboard/artifact-type/reference/design-defaults.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/design-defaults.md) | prompt-document | 71 | 12,520 B |
| [artifact-types/dashboard/artifact-type/reference/design-system.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/design-system.md) | prompt-document | 65 | 8,156 B |
| [artifact-types/dashboard/artifact-type/reference/exporting.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/exporting.md) | prompt-document | 23 | 2,789 B |
| [artifact-types/dashboard/artifact-type/reference/features.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/features.md) | prompt-document | 79 | 11,805 B |
| [artifact-types/dashboard/artifact-type/reference/files.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/files.md) | prompt-document | 11 | 3,199 B |
| [artifact-types/dashboard/artifact-type/reference/loaders.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/loaders.md) | prompt-document | 39 | 6,251 B |
| [artifact-types/dashboard/artifact-type/reference/looks.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/looks.md) | prompt-document | 55 | 2,991 B |
| [artifact-types/dashboard/artifact-type/reference/one-writer.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/one-writer.md) | prompt-document | 51 | 5,683 B |
| [artifact-types/dashboard/artifact-type/reference/questions.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/questions.md) | prompt-document | 45 | 6,275 B |
| [artifact-types/dashboard/artifact-type/reference/read-aloud.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/read-aloud.md) | prompt-document | 61 | 8,686 B |
| [artifact-types/dashboard/artifact-type/reference/remix.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/remix.md) | prompt-document | 75 | 10,059 B |
| [artifact-types/dashboard/artifact-type/reference/scheduled-refresh-routine.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/scheduled-refresh-routine.md) | prompt-document | 14 | 719 B |
| [artifact-types/dashboard/artifact-type/reference/sharing.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/sharing.md) | prompt-document | 23 | 6,624 B |
| [artifact-types/dashboard/artifact-type/reference/sources.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/sources.md) | prompt-document | 28 | 3,822 B |
| [artifact-types/dashboard/artifact-type/reference/visual-short-script.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/visual-short-script.md) | prompt-document | 150 | 12,765 B |
| [artifact-types/dashboard/artifact-type/reference/visual-short-skeleton.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/visual-short-skeleton.md) | prompt-document | 138 | 13,458 B |
| [artifact-types/dashboard/artifact-type/reference/visual-short.md](archive/Anthropic/artifact-types/dashboard/artifact-type/reference/visual-short.md) | prompt-document | 63 | 9,641 B |
| [artifact-types/design-system/artifact-type/reference/cover.md](archive/Anthropic/artifact-types/design-system/artifact-type/reference/cover.md) | prompt-document | 108 | 6,710 B |
| [artifact-types/design-system/artifact-type/reference/craft.md](archive/Anthropic/artifact-types/design-system/artifact-type/reference/craft.md) | prompt-document | 181 | 12,236 B |
| [artifact-types/design-system/artifact-type/reference/format.md](archive/Anthropic/artifact-types/design-system/artifact-type/reference/format.md) | prompt-document | 213 | 16,669 B |
| [artifact-types/design-system/artifact-type/reference/from-code.md](archive/Anthropic/artifact-types/design-system/artifact-type/reference/from-code.md) | prompt-document | 200 | 13,404 B |
| [artifact-types/design-system/artifact-type/reference/from-design-tool.md](archive/Anthropic/artifact-types/design-system/artifact-type/reference/from-design-tool.md) | prompt-document | 240 | 16,181 B |
| [artifact-types/design/artifact-type/reference/brand-colors.md](archive/Anthropic/artifact-types/design/artifact-type/reference/brand-colors.md) | prompt-document | 51 | 2,248 B |
| [artifact-types/design/artifact-type/reference/brand-typography.md](archive/Anthropic/artifact-types/design/artifact-type/reference/brand-typography.md) | prompt-document | 36 | 1,544 B |
| [artifact-types/design/artifact-type/reference/craft.md](archive/Anthropic/artifact-types/design/artifact-type/reference/craft.md) | prompt-document | 305 | 16,514 B |
| [artifact-types/design/artifact-type/reference/design-system-components.md](archive/Anthropic/artifact-types/design/artifact-type/reference/design-system-components.md) | prompt-document | 177 | 14,017 B |
| [artifact-types/design/artifact-type/reference/diagrams.md](archive/Anthropic/artifact-types/design/artifact-type/reference/diagrams.md) | prompt-document | 46 | 10,770 B |
| [artifact-types/design/artifact-type/reference/format.md](archive/Anthropic/artifact-types/design/artifact-type/reference/format.md) | prompt-document | 206 | 11,405 B |
| [artifact-types/design/artifact-type/reference/make-from-this.md](archive/Anthropic/artifact-types/design/artifact-type/reference/make-from-this.md) | prompt-document | 5 | 2,156 B |
| [artifact-types/design/artifact-type/reference/print.md](archive/Anthropic/artifact-types/design/artifact-type/reference/print.md) | prompt-document | 99 | 5,891 B |
| [artifact-types/design/artifact-type/reference/questions.md](archive/Anthropic/artifact-types/design/artifact-type/reference/questions.md) | prompt-document | 76 | 4,627 B |
| [artifact-types/design/artifact-type/reference/sections.md](archive/Anthropic/artifact-types/design/artifact-type/reference/sections.md) | prompt-document | 7 | 1,024 B |
| [artifact-types/design/artifact-type/reference/tables.md](archive/Anthropic/artifact-types/design/artifact-type/reference/tables.md) | prompt-document | 16 | 2,403 B |
| [artifact-types/design/artifact-type/reference/view-state.md](archive/Anthropic/artifact-types/design/artifact-type/reference/view-state.md) | prompt-document | 158 | 10,432 B |
| [artifact-types/motion/artifact-type/reference/film-api.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/film-api.md) | prompt-document | 278 | 16,029 B |
| [artifact-types/motion/artifact-type/reference/finalize.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/finalize.md) | prompt-document | 220 | 15,954 B |
| [artifact-types/motion/artifact-type/reference/motion.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/motion.md) | prompt-document | 261 | 16,110 B |
| [artifact-types/motion/artifact-type/reference/plan.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/plan.md) | prompt-document | 239 | 13,861 B |
| [artifact-types/motion/artifact-type/reference/questions.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/questions.md) | prompt-document | 248 | 16,008 B |
| [artifact-types/motion/artifact-type/reference/recreate-ui.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/recreate-ui.md) | prompt-document | 140 | 8,367 B |
| [artifact-types/motion/artifact-type/reference/render-offline.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/render-offline.md) | prompt-document | 126 | 14,363 B |
| [artifact-types/motion/artifact-type/reference/rough-cut.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/rough-cut.md) | prompt-document | 251 | 15,991 B |
| [artifact-types/motion/artifact-type/reference/sound.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/sound.md) | prompt-document | 106 | 6,772 B |
| [artifact-types/motion/artifact-type/reference/styles.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/styles.md) | prompt-document | 230 | 14,905 B |
| [artifact-types/motion/artifact-type/reference/walkthrough.md](archive/Anthropic/artifact-types/motion/artifact-type/reference/walkthrough.md) | prompt-document | 83 | 4,653 B |
| [artifact-types/slides/artifact-type/reference/craft.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/craft.md) | prompt-document | 186 | 11,711 B |
| [artifact-types/slides/artifact-type/reference/deck-files.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/deck-files.md) | prompt-document | 47 | 17,955 B |
| [artifact-types/slides/artifact-type/reference/diagram-recipes.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/diagram-recipes.md) | prompt-document | 60 | 14,293 B |
| [artifact-types/slides/artifact-type/reference/diagrams.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/diagrams.md) | prompt-document | 99 | 16,329 B |
| [artifact-types/slides/artifact-type/reference/fonts.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/fonts.md) | prompt-document | 91 | 14,659 B |
| [artifact-types/slides/artifact-type/reference/format.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/format.md) | prompt-document | 57 | 22,527 B |
| [artifact-types/slides/artifact-type/reference/images.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/images.md) | prompt-document | 76 | 9,350 B |
| [artifact-types/slides/artifact-type/reference/layout.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/layout.md) | prompt-document | 99 | 11,198 B |
| [artifact-types/slides/artifact-type/reference/photo-library.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/photo-library.md) | prompt-document | 32 | 3,442 B |
| [artifact-types/slides/artifact-type/reference/questions.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/questions.md) | prompt-document | 74 | 4,477 B |
| [artifact-types/slides/artifact-type/reference/styles.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/styles.md) | prompt-document | 53 | 7,198 B |
| [artifact-types/slides/artifact-type/reference/view-state.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/view-state.md) | prompt-document | 85 | 11,481 B |
| [artifact-types/slides/artifact-type/reference/viewer.md](archive/Anthropic/artifact-types/slides/artifact-type/reference/viewer.md) | prompt-document | 58 | 4,286 B |
| [artifact-types/types-listing.md](archive/Anthropic/artifact-types/types-listing.md) | prompt-document | 71 | 3,037 B |
| [artifact-types/whiteboard/artifact-type/reference/drawing.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/drawing.md) | prompt-document | 33 | 6,237 B |
| [artifact-types/whiteboard/artifact-type/reference/embeds.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/embeds.md) | prompt-document | 18 | 3,245 B |
| [artifact-types/whiteboard/artifact-type/reference/live.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/live.md) | prompt-document | 53 | 7,348 B |
| [artifact-types/whiteboard/artifact-type/reference/pages.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/pages.md) | prompt-document | 3 | 596 B |
| [artifact-types/whiteboard/artifact-type/reference/sketch.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/sketch.md) | prompt-document | 3 | 1,614 B |
| [artifact-types/whiteboard/artifact-type/reference/storyboard-rows.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/storyboard-rows.md) | prompt-document | 15 | 2,480 B |
| [artifact-types/whiteboard/artifact-type/reference/storyboard.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/storyboard.md) | prompt-document | 9 | 2,415 B |
| [artifact-types/whiteboard/artifact-type/reference/what-people-can-do.md](archive/Anthropic/artifact-types/whiteboard/artifact-type/reference/what-people-can-do.md) | prompt-document | 23 | 3,553 B |
| [claude-code/agents/claude-code-guide.md](archive/Anthropic/claude-code/agents/claude-code-guide.md) | prompt-document | 182 | 43,497 B |
| [claude-code/agents/claude.md](archive/Anthropic/claude-code/agents/claude.md) | prompt-document | 21 | 2,016 B |
| [claude-code/agents/Explore.md](archive/Anthropic/claude-code/agents/Explore.md) | prompt-document | 42 | 3,200 B |
| [claude-code/agents/fork.md](archive/Anthropic/claude-code/agents/fork.md) | prompt-document | 27 | 1,232 B |
| [claude-code/agents/general-purpose.md](archive/Anthropic/claude-code/agents/general-purpose.md) | prompt-document | 20 | 1,763 B |
| [claude-code/agents/Plan.md](archive/Anthropic/claude-code/agents/Plan.md) | prompt-document | 58 | 2,702 B |
| [claude-code/agents/shared-notes.md](archive/Anthropic/claude-code/agents/shared-notes.md) | prompt-document | 9 | 1,669 B |
| [claude-code/agents/statusline-setup.md](archive/Anthropic/claude-code/agents/statusline-setup.md) | prompt-document | 231 | 13,214 B |
| [claude-code/agents/web-fetch.md](archive/Anthropic/claude-code/agents/web-fetch.md) | prompt-document | 31 | 6,481 B |
| [claude-code/claude-code-cloud-fable-5.2.md](archive/Anthropic/claude-code/claude-code-cloud-fable-5.2.md) | prompt-document | 6,394 | 378,923 B |
| [claude-code/claude-code-code-mode-fable-5.2.md](archive/Anthropic/claude-code/claude-code-code-mode-fable-5.2.md) | prompt-document | 752 | 89,135 B |
| [claude-code/claude-code-desktop-fable-5.2.md](archive/Anthropic/claude-code/claude-code-desktop-fable-5.2.md) | prompt-document | 8,398 | 486,120 B |
| [claude-code/claude-code-docs-assistant.md](archive/Anthropic/claude-code/claude-code-docs-assistant.md) | prompt-document | 139 | 18,587 B |
| [claude-code/claude-code-fable-5.1.md](archive/Anthropic/claude-code/claude-code-fable-5.1.md) | prompt-document | 10,380 | 534,469 B |
| [claude-code/claude-code-fable-5.2.md](archive/Anthropic/claude-code/claude-code-fable-5.2.md) | prompt-document | 10,367 | 533,033 B |
| [claude-code/claude-code-fable-5.md](archive/Anthropic/claude-code/claude-code-fable-5.md) | prompt-document | 10,369 | 532,709 B |
| [claude-code/claude-code-for-vs-code.md](archive/Anthropic/claude-code/claude-code-for-vs-code.md) | prompt-document | 28 | 3,450 B |
| [claude-code/claude-code-haiku-4.5.md](archive/Anthropic/claude-code/claude-code-haiku-4.5.md) | prompt-document | 10,976 | 561,191 B |
| [claude-code/claude-code-haiku-5.5.md](archive/Anthropic/claude-code/claude-code-haiku-5.5.md) | prompt-document | 10,301 | 526,818 B |
| [claude-code/claude-code-headless-fable-5.2.md](archive/Anthropic/claude-code/claude-code-headless-fable-5.2.md) | prompt-document | 5,663 | 293,121 B |
| [claude-code/claude-code-opus-4.6.md](archive/Anthropic/claude-code/claude-code-opus-4.6.md) | prompt-document | 11,002 | 571,727 B |
| [claude-code/claude-code-opus-4.7.md](archive/Anthropic/claude-code/claude-code-opus-4.7.md) | prompt-document | 11,002 | 571,688 B |
| [claude-code/claude-code-opus-4.8.md](archive/Anthropic/claude-code/claude-code-opus-4.8.md) | prompt-document | 10,345 | 528,338 B |
| [claude-code/claude-code-opus-5.5.md](archive/Anthropic/claude-code/claude-code-opus-5.5.md) | prompt-document | 10,344 | 528,681 B |
| [claude-code/claude-code-opus-5.6.md](archive/Anthropic/claude-code/claude-code-opus-5.6.md) | prompt-document | 10,346 | 529,673 B |
| [claude-code/claude-code-opus-5.md](archive/Anthropic/claude-code/claude-code-opus-5.md) | prompt-document | 10,360 | 531,788 B |
| [claude-code/claude-code-sonnet-4.6.md](archive/Anthropic/claude-code/claude-code-sonnet-4.6.md) | prompt-document | 11,002 | 562,898 B |
| [claude-code/claude-code-sonnet-5.5.md](archive/Anthropic/claude-code/claude-code-sonnet-5.5.md) | prompt-document | 10,339 | 528,222 B |
| [claude-code/claude-code-sonnet-5.6.md](archive/Anthropic/claude-code/claude-code-sonnet-5.6.md) | prompt-document | 10,349 | 530,714 B |
| [claude-code/claude-code-sonnet-5.md](archive/Anthropic/claude-code/claude-code-sonnet-5.md) | prompt-document | 10,742 | 566,695 B |
| [claude-code/output-styles/Concise.md](archive/Anthropic/claude-code/output-styles/Concise.md) | prompt-document | 19 | 1,621 B |
| [claude-code/output-styles/Explanatory.md](archive/Anthropic/claude-code/output-styles/Explanatory.md) | prompt-document | 22 | 1,343 B |
| [claude-code/output-styles/Learning.md](archive/Anthropic/claude-code/output-styles/Learning.md) | prompt-document | 74 | 4,484 B |
| [claude-code/output-styles/Proactive.md](archive/Anthropic/claude-code/output-styles/Proactive.md) | prompt-document | 18 | 1,868 B |
| [claude-code/prompts/advisor-tool.md](archive/Anthropic/claude-code/prompts/advisor-tool.md) | prompt-document | 75 | 7,839 B |
| [claude-code/prompts/auto-mode-classifier.md](archive/Anthropic/claude-code/prompts/auto-mode-classifier.md) | prompt-document | 377 | 141,909 B |
| [claude-code/prompts/btw.md](archive/Anthropic/claude-code/prompts/btw.md) | prompt-document | 23 | 1,349 B |
| [claude-code/prompts/compact.md](archive/Anthropic/claude-code/prompts/compact.md) | prompt-document | 121 | 6,410 B |
| [claude-code/prompts/plan-mode.md](archive/Anthropic/claude-code/prompts/plan-mode.md) | prompt-document | 57 | 4,911 B |
| [claude-code/prompts/prompt-suggestion.md](archive/Anthropic/claude-code/prompts/prompt-suggestion.md) | prompt-document | 32 | 1,378 B |
| [claude-code/prompts/session-recap.md](archive/Anthropic/claude-code/prompts/session-recap.md) | prompt-document | 1 | 254 B |
| [claude-code/prompts/session-rename.md](archive/Anthropic/claude-code/prompts/session-rename.md) | prompt-document | 5 | 474 B |
| [claude-code/prompts/session-title.md](archive/Anthropic/claude-code/prompts/session-title.md) | prompt-document | 17 | 3,309 B |
| [claude-code/prompts/side-chat.md](archive/Anthropic/claude-code/prompts/side-chat.md) | prompt-document | 6 | 884 B |
| [claude-code/prompts/you-should-know.md](archive/Anthropic/claude-code/prompts/you-should-know.md) | prompt-document | 502 | 32,902 B |
| [claude-design/claude-design.md](archive/Anthropic/claude-design/claude-design.md) | prompt-document | 2,625 | 143,284 B |
| [claude-docs/guide/chart-definition.md](archive/Anthropic/claude-docs/guide/chart-definition.md) | prompt-document | 41 | 7,686 B |
| [claude-docs/guide/charts.md](archive/Anthropic/claude-docs/guide/charts.md) | prompt-document | 57 | 20,790 B |
| [claude-docs/guide/comments.md](archive/Anthropic/claude-docs/guide/comments.md) | prompt-document | 58 | 6,414 B |
| [claude-docs/guide/diagram.md](archive/Anthropic/claude-docs/guide/diagram.md) | prompt-document | 93 | 30,025 B |
| [claude-docs/guide/editing.md](archive/Anthropic/claude-docs/guide/editing.md) | prompt-document | 118 | 10,964 B |
| [claude-docs/guide/imports.md](archive/Anthropic/claude-docs/guide/imports.md) | prompt-document | 3 | 296 B |
| [claude-docs/guide/index.md](archive/Anthropic/claude-docs/guide/index.md) | prompt-document | 352 | 36,382 B |
| [claude-docs/guide/instructions.md](archive/Anthropic/claude-docs/guide/instructions.md) | prompt-document | 3 | 1,926 B |
| [claude-docs/guide/refusals.md](archive/Anthropic/claude-docs/guide/refusals.md) | prompt-document | 879 | 162,091 B |
| [claude-docs/guide/sharing.md](archive/Anthropic/claude-docs/guide/sharing.md) | prompt-document | 9 | 1,340 B |
| [claude-docs/guide/sheets-building.md](archive/Anthropic/claude-docs/guide/sheets-building.md) | prompt-document | 65 | 9,363 B |
| [claude-docs/guide/sheets-charts.md](archive/Anthropic/claude-docs/guide/sheets-charts.md) | prompt-document | 89 | 20,236 B |
| [claude-docs/guide/sheets-conditional-formats.md](archive/Anthropic/claude-docs/guide/sheets-conditional-formats.md) | prompt-document | 193 | 9,940 B |
| [claude-docs/guide/sheets-dropdowns.md](archive/Anthropic/claude-docs/guide/sheets-dropdowns.md) | prompt-document | 28 | 3,929 B |
| [claude-docs/guide/sheets-formats.md](archive/Anthropic/claude-docs/guide/sheets-formats.md) | prompt-document | 43 | 8,952 B |
| [claude-docs/guide/sheets-functions.md](archive/Anthropic/claude-docs/guide/sheets-functions.md) | prompt-document | 30 | 16,134 B |
| [claude-docs/guide/sheets-import.md](archive/Anthropic/claude-docs/guide/sheets-import.md) | prompt-document | 45 | 8,029 B |
| [claude-docs/guide/sheets-rows-and-columns.md](archive/Anthropic/claude-docs/guide/sheets-rows-and-columns.md) | prompt-document | 39 | 6,981 B |
| [claude-docs/guide/sheets-whole-sheets.md](archive/Anthropic/claude-docs/guide/sheets-whole-sheets.md) | prompt-document | 30 | 3,781 B |
| [claude-docs/guide/sheets.md](archive/Anthropic/claude-docs/guide/sheets.md) | prompt-document | 162 | 16,489 B |
| [claude-docs/guide/suggestions.md](archive/Anthropic/claude-docs/guide/suggestions.md) | prompt-document | 128 | 21,211 B |
| [claude-docs/guide/tabs.md](archive/Anthropic/claude-docs/guide/tabs.md) | prompt-document | 63 | 4,700 B |
| [claude-docs/guide/uploads.md](archive/Anthropic/claude-docs/guide/uploads.md) | prompt-document | 54 | 4,522 B |
| [claude-docs/tools.md](archive/Anthropic/claude-docs/tools.md) | prompt-document | 478 | 9,407 B |
| [claude-duet/claude-duet-check-in.md](archive/Anthropic/claude-duet/claude-duet-check-in.md) | prompt-document | 192 | 19,837 B |
| [claude-duet/claude-duet-morning-brief.md](archive/Anthropic/claude-duet/claude-duet-morning-brief.md) | prompt-document | 358 | 114,693 B |
| [claude-duet/claude-duet-thread.md](archive/Anthropic/claude-duet/claude-duet-thread.md) | prompt-document | 13,167 | 1,046,609 B |
| [claude-duet/claude-duet.md](archive/Anthropic/claude-duet/claude-duet.md) | prompt-document | 16,210 | 1,347,606 B |
| [claude-fable-5.1.md](archive/Anthropic/claude-fable-5.1.md) | prompt-document | 10,110 | 630,160 B |
| [claude-fable-5.2.md](archive/Anthropic/claude-fable-5.2.md) | prompt-document | 10,192 | 645,718 B |
| [claude-fable-5.md](archive/Anthropic/claude-fable-5.md) | prompt-document | 10,066 | 626,512 B |
| [claude-for-google-workspace/claude-in-google-docs.md](archive/Anthropic/claude-for-google-workspace/claude-in-google-docs.md) | prompt-document | 1,337 | 79,856 B |
| [claude-for-google-workspace/claude-in-google-sheets.md](archive/Anthropic/claude-for-google-workspace/claude-in-google-sheets.md) | prompt-document | 2,256 | 147,367 B |
| [claude-for-google-workspace/claude-in-google-slides.md](archive/Anthropic/claude-for-google-workspace/claude-in-google-slides.md) | prompt-document | 1,781 | 145,880 B |
| [claude-for-microsoft-365/claude-for-excel.md](archive/Anthropic/claude-for-microsoft-365/claude-for-excel.md) | prompt-document | 2,702 | 176,396 B |
| [claude-for-microsoft-365/claude-for-outlook.md](archive/Anthropic/claude-for-microsoft-365/claude-for-outlook.md) | prompt-document | 2,041 | 156,247 B |
| [claude-for-microsoft-365/claude-for-powerpoint.md](archive/Anthropic/claude-for-microsoft-365/claude-for-powerpoint.md) | prompt-document | 5,187 | 310,568 B |
| [claude-for-microsoft-365/claude-for-word.md](archive/Anthropic/claude-for-microsoft-365/claude-for-word.md) | prompt-document | 3,123 | 232,567 B |
| [claude-haiku-5.5.md](archive/Anthropic/claude-haiku-5.5.md) | prompt-document | 9,250 | 591,161 B |
| [claude-in-chrome/claude-in-chrome-side-panel.md](archive/Anthropic/claude-in-chrome/claude-in-chrome-side-panel.md) | prompt-document | 647 | 34,838 B |
| [claude-in-chrome/claude-in-chrome.md](archive/Anthropic/claude-in-chrome/claude-in-chrome.md) | prompt-document | 1,339 | 71,432 B |
| [claude-mobile-ios.md](archive/Anthropic/claude-mobile-ios.md) | prompt-document | 1,812 | 53,451 B |
| [claude-opus-3.md](archive/Anthropic/claude-opus-3.md) | prompt-document | 9,714 | 572,496 B |
| [claude-opus-4.6.md](archive/Anthropic/claude-opus-4.6.md) | prompt-document | 10,256 | 627,995 B |
| [claude-opus-4.7.md](archive/Anthropic/claude-opus-4.7.md) | prompt-document | 10,236 | 625,070 B |
| [claude-opus-4.8.md](archive/Anthropic/claude-opus-4.8.md) | prompt-document | 10,035 | 616,217 B |
| [claude-opus-5.5.md](archive/Anthropic/claude-opus-5.5.md) | prompt-document | 10,145 | 641,099 B |
| [claude-opus-5.6.md](archive/Anthropic/claude-opus-5.6.md) | prompt-document | 11,271 | 714,289 B |
| [claude-opus-5.md](archive/Anthropic/claude-opus-5.md) | prompt-document | 10,020 | 618,657 B |
| [claude-projects/claude-projects-coordinator.md](archive/Anthropic/claude-projects/claude-projects-coordinator.md) | prompt-document | 5,940 | 322,731 B |
| [claude-projects/claude-projects-thread-claude.md](archive/Anthropic/claude-projects/claude-projects-thread-claude.md) | prompt-document | 10,070 | 562,078 B |
| [claude-science/agents/reader.md](archive/Anthropic/claude-science/agents/reader.md) | prompt-document | 12 | 558 B |
| [claude-science/claude-science.md](archive/Anthropic/claude-science/claude-science.md) | prompt-document | 3,357 | 144,198 B |
| [claude-sonnet-5.5.md](archive/Anthropic/claude-sonnet-5.5.md) | prompt-document | 10,121 | 635,389 B |
| [claude-sonnet-5.6.md](archive/Anthropic/claude-sonnet-5.6.md) | prompt-document | 11,269 | 719,352 B |
| [claude-sonnet-5.md](archive/Anthropic/claude-sonnet-5.md) | prompt-document | 10,285 | 639,583 B |
| [claude-tag.md](archive/Anthropic/claude-tag.md) | prompt-document | 4,455 | 384,801 B |
| [claude-voice-mode.md](archive/Anthropic/claude-voice-mode.md) | prompt-document | 124 | 11,011 B |
| [official/2024-03-04-claude-opus-3.md](archive/Anthropic/official/2024-03-04-claude-opus-3.md) | prompt-document | 15 | 1,337 B |
| [official/2024-07-12-claude-haiku-3.md](archive/Anthropic/official/2024-07-12-claude-haiku-3.md) | prompt-document | 1 | 737 B |
| [official/2024-07-12-claude-opus-3.md](archive/Anthropic/official/2024-07-12-claude-opus-3.md) | prompt-document | 19 | 2,152 B |
| [official/2024-07-12-claude-sonnet-3.5-text-and-images.md](archive/Anthropic/official/2024-07-12-claude-sonnet-3.5-text-and-images.md) | prompt-document | 36 | 5,784 B |
| [official/2024-09-09-claude-sonnet-3.5-text-and-images.md](archive/Anthropic/official/2024-09-09-claude-sonnet-3.5-text-and-images.md) | prompt-document | 36 | 5,978 B |
| [official/2024-09-09-claude-sonnet-3.5-text-only.md](archive/Anthropic/official/2024-09-09-claude-sonnet-3.5-text-only.md) | prompt-document | 31 | 4,879 B |
| [official/2024-10-22-claude-haiku-3.5-text-only.md](archive/Anthropic/official/2024-10-22-claude-haiku-3.5-text-only.md) | prompt-document | 50 | 9,581 B |
| [official/2024-10-22-claude-sonnet-3.5-text-and-images.md](archive/Anthropic/official/2024-10-22-claude-sonnet-3.5-text-and-images.md) | prompt-document | 76 | 13,214 B |
| [official/2024-10-22-claude-sonnet-3.5-text-only.md](archive/Anthropic/official/2024-10-22-claude-sonnet-3.5-text-only.md) | prompt-document | 73 | 12,144 B |
| [official/2024-11-22-claude-sonnet-3.5-text-and-images.md](archive/Anthropic/official/2024-11-22-claude-sonnet-3.5-text-and-images.md) | prompt-document | 77 | 13,354 B |
| [official/2024-11-22-claude-sonnet-3.5-text-only.md](archive/Anthropic/official/2024-11-22-claude-sonnet-3.5-text-only.md) | prompt-document | 73 | 12,286 B |
| [official/2025-02-24-claude-haiku-3.5-text-and-images.md](archive/Anthropic/official/2025-02-24-claude-haiku-3.5-text-and-images.md) | prompt-document | 85 | 11,745 B |
| [official/2025-02-24-claude-sonnet-3.7.md](archive/Anthropic/official/2025-02-24-claude-sonnet-3.7.md) | prompt-document | 96 | 12,861 B |
| [official/2025-05-22-claude-opus-4.md](archive/Anthropic/official/2025-05-22-claude-opus-4.md) | prompt-document | 82 | 10,865 B |
| [official/2025-05-22-claude-sonnet-4.md](archive/Anthropic/official/2025-05-22-claude-sonnet-4.md) | prompt-document | 82 | 10,867 B |
| [official/2025-07-31-claude-opus-4.md](archive/Anthropic/official/2025-07-31-claude-opus-4.md) | prompt-document | 106 | 16,549 B |
| [official/2025-07-31-claude-sonnet-4.md](archive/Anthropic/official/2025-07-31-claude-sonnet-4.md) | prompt-document | 106 | 16,552 B |
| [official/2025-08-05-claude-opus-4.1.md](archive/Anthropic/official/2025-08-05-claude-opus-4.1.md) | prompt-document | 122 | 18,571 B |
| [official/2025-08-05-claude-opus-4.md](archive/Anthropic/official/2025-08-05-claude-opus-4.md) | prompt-document | 106 | 16,549 B |
| [official/2025-08-05-claude-sonnet-4.md](archive/Anthropic/official/2025-08-05-claude-sonnet-4.md) | prompt-document | 106 | 16,552 B |
| [official/2025-09-29-claude-sonnet-4.5.md](archive/Anthropic/official/2025-09-29-claude-sonnet-4.5.md) | prompt-document | 100 | 12,815 B |
| [official/2025-10-15-claude-haiku-4.5.md](archive/Anthropic/official/2025-10-15-claude-haiku-4.5.md) | prompt-document | 100 | 12,807 B |
| [official/2025-11-19-claude-haiku-4.5.md](archive/Anthropic/official/2025-11-19-claude-haiku-4.5.md) | prompt-document | 116 | 13,940 B |
| [official/2025-11-19-claude-sonnet-4.5.md](archive/Anthropic/official/2025-11-19-claude-sonnet-4.5.md) | prompt-document | 116 | 13,952 B |
| [official/2025-11-24-claude-opus-4.5.md](archive/Anthropic/official/2025-11-24-claude-opus-4.5.md) | prompt-document | 121 | 15,375 B |
| [official/2026-01-18-claude-haiku-4.5.md](archive/Anthropic/official/2026-01-18-claude-haiku-4.5.md) | prompt-document | 118 | 14,951 B |
| [official/2026-01-18-claude-opus-4.5.md](archive/Anthropic/official/2026-01-18-claude-opus-4.5.md) | prompt-document | 121 | 16,187 B |
| [official/2026-01-18-claude-sonnet-4.5.md](archive/Anthropic/official/2026-01-18-claude-sonnet-4.5.md) | prompt-document | 118 | 14,957 B |
| [official/2026-02-05-claude-opus-4.6.md](archive/Anthropic/official/2026-02-05-claude-opus-4.6.md) | prompt-document | 129 | 18,520 B |
| [official/2026-02-17-claude-sonnet-4.6.md](archive/Anthropic/official/2026-02-17-claude-sonnet-4.6.md) | prompt-document | 131 | 18,884 B |
| [official/2026-04-16-claude-opus-4.7.md](archive/Anthropic/official/2026-04-16-claude-opus-4.7.md) | prompt-document | 162 | 23,824 B |
| [official/2026-05-28-claude-opus-4.8.md](archive/Anthropic/official/2026-05-28-claude-opus-4.8.md) | prompt-document | 189 | 22,370 B |
| [official/2026-05-29-claude-opus-3.md](archive/Anthropic/official/2026-05-29-claude-opus-3.md) | prompt-document | 21 | 2,322 B |
| [official/2026-06-09-claude-fable-5.md](archive/Anthropic/official/2026-06-09-claude-fable-5.md) | prompt-document | 156 | 21,780 B |
| [official/2026-06-30-claude-sonnet-5.md](archive/Anthropic/official/2026-06-30-claude-sonnet-5.md) | prompt-document | 157 | 23,075 B |
| [official/2026-07-24-claude-opus-5.md](archive/Anthropic/official/2026-07-24-claude-opus-5.md) | prompt-document | 163 | 21,624 B |
| [official/2026-09-01-claude-fable-5.1.md](archive/Anthropic/official/2026-09-01-claude-fable-5.1.md) | prompt-document | 205 | 27,700 B |
| [official/2026-09-22-claude-opus-5.5.md](archive/Anthropic/official/2026-09-22-claude-opus-5.5.md) | prompt-document | 190 | 26,881 B |
| [official/2026-09-28-claude-sonnet-5.5.md](archive/Anthropic/official/2026-09-28-claude-sonnet-5.5.md) | prompt-document | 144 | 20,029 B |
| [official/2026-10-07-claude-haiku-4.5.md](archive/Anthropic/official/2026-10-07-claude-haiku-4.5.md) | prompt-document | 182 | 27,020 B |
| [official/2026-10-07-claude-haiku-5.5.md](archive/Anthropic/official/2026-10-07-claude-haiku-5.5.md) | prompt-document | 178 | 27,234 B |
| [official/2026-10-07-claude-sonnet-4.6.md](archive/Anthropic/official/2026-10-07-claude-sonnet-4.6.md) | prompt-document | 161 | 20,027 B |
| [official/2026-10-07-claude-sonnet-5.5.md](archive/Anthropic/official/2026-10-07-claude-sonnet-5.5.md) | prompt-document | 151 | 21,272 B |
| [official/2026-10-14-claude-sonnet-4.6.md](archive/Anthropic/official/2026-10-14-claude-sonnet-4.6.md) | prompt-document | 161 | 20,261 B |
| [official/2026-10-23-claude-haiku-4.5.md](archive/Anthropic/official/2026-10-23-claude-haiku-4.5.md) | prompt-document | 182 | 27,292 B |
| [official/2026-10-26-claude-haiku-5.5.md](archive/Anthropic/official/2026-10-26-claude-haiku-5.5.md) | prompt-document | 178 | 29,247 B |
| [official/2026-10-27-claude-opus-5.5.md](archive/Anthropic/official/2026-10-27-claude-opus-5.5.md) | prompt-document | 203 | 30,949 B |
| [official/2026-10-27-claude-sonnet-5.5.md](archive/Anthropic/official/2026-10-27-claude-sonnet-5.5.md) | prompt-document | 157 | 24,184 B |
| [official/2026-10-30-claude-fable-5.1.md](archive/Anthropic/official/2026-10-30-claude-fable-5.1.md) | prompt-document | 218 | 31,200 B |
| [official/2026-10-30-claude-fable-5.md](archive/Anthropic/official/2026-10-30-claude-fable-5.md) | prompt-document | 163 | 24,788 B |
| [official/2026-10-30-claude-opus-4.6.md](archive/Anthropic/official/2026-10-30-claude-opus-4.6.md) | prompt-document | 166 | 20,279 B |
| [official/2026-10-30-claude-opus-4.7.md](archive/Anthropic/official/2026-10-30-claude-opus-4.7.md) | prompt-document | 169 | 21,791 B |
| [official/2026-10-30-claude-opus-4.8.md](archive/Anthropic/official/2026-10-30-claude-opus-4.8.md) | prompt-document | 204 | 26,082 B |
| [official/2026-10-30-claude-opus-5.md](archive/Anthropic/official/2026-10-30-claude-opus-5.md) | prompt-document | 180 | 25,929 B |
| [official/2026-10-30-claude-sonnet-5.md](archive/Anthropic/official/2026-10-30-claude-sonnet-5.md) | prompt-document | 166 | 25,670 B |
| [official/2026-11-09-claude-fable-5.2.md](archive/Anthropic/official/2026-11-09-claude-fable-5.2.md) | prompt-document | 194 | 31,650 B |
| [official/2026-11-09-claude-fable-5.md](archive/Anthropic/official/2026-11-09-claude-fable-5.md) | prompt-document | 165 | 25,849 B |
| [official/2026-11-09-claude-haiku-4.5.md](archive/Anthropic/official/2026-11-09-claude-haiku-4.5.md) | prompt-document | 182 | 27,282 B |
| [official/2026-11-09-claude-haiku-5.5.md](archive/Anthropic/official/2026-11-09-claude-haiku-5.5.md) | prompt-document | 180 | 30,298 B |
| [official/2026-11-09-claude-opus-4.5.md](archive/Anthropic/official/2026-11-09-claude-opus-4.5.md) | prompt-document | 121 | 16,486 B |
| [official/2026-11-09-claude-opus-4.6.md](archive/Anthropic/official/2026-11-09-claude-opus-4.6.md) | prompt-document | 166 | 20,269 B |
| [official/2026-11-09-claude-opus-4.7.md](archive/Anthropic/official/2026-11-09-claude-opus-4.7.md) | prompt-document | 169 | 21,781 B |
| [official/2026-11-09-claude-opus-4.8.md](archive/Anthropic/official/2026-11-09-claude-opus-4.8.md) | prompt-document | 204 | 26,093 B |
| [official/2026-11-09-claude-opus-5.5.md](archive/Anthropic/official/2026-11-09-claude-opus-5.5.md) | prompt-document | 209 | 33,075 B |
| [official/2026-11-09-claude-opus-5.md](archive/Anthropic/official/2026-11-09-claude-opus-5.md) | prompt-document | 182 | 27,001 B |
| [official/2026-11-09-claude-sonnet-4.6.md](archive/Anthropic/official/2026-11-09-claude-sonnet-4.6.md) | prompt-document | 161 | 20,251 B |
| [official/2026-11-09-claude-sonnet-5.5.md](archive/Anthropic/official/2026-11-09-claude-sonnet-5.5.md) | prompt-document | 159 | 25,235 B |
| [official/2026-11-09-claude-sonnet-5.md](archive/Anthropic/official/2026-11-09-claude-sonnet-5.md) | prompt-document | 166 | 25,660 B |
| [official/2026-11-13-claude-fable-5.1.md](archive/Anthropic/official/2026-11-13-claude-fable-5.1.md) | prompt-document | 220 | 32,333 B |
| [official/2026-12-21-claude-opus-5.6.md](archive/Anthropic/official/2026-12-21-claude-opus-5.6.md) | prompt-document | 217 | 40,017 B |
| [official/2026-12-21-claude-sonnet-5.6.md](archive/Anthropic/official/2026-12-21-claude-sonnet-5.6.md) | prompt-document | 221 | 45,470 B |
| [official/all.md](archive/Anthropic/official/all.md) | prompt-document | 9,882 | 1,410,100 B |
| [official/anthropic-usage-policies/2023-09-15-usage-policy.md](archive/Anthropic/official/anthropic-usage-policies/2023-09-15-usage-policy.md) | prompt-document | 95 | 7,426 B |
| [official/anthropic-usage-policies/2024-06-06-usage-policy.md](archive/Anthropic/official/anthropic-usage-policies/2024-06-06-usage-policy.md) | prompt-document | 167 | 16,014 B |
| [official/anthropic-usage-policies/2025-09-15-usage-policy.md](archive/Anthropic/official/anthropic-usage-policies/2025-09-15-usage-policy.md) | prompt-document | 197 | 18,235 B |
| [official/anthropic-usage-policies/2026-11-12-usage-policy.md](archive/Anthropic/official/anthropic-usage-policies/2026-11-12-usage-policy.md) | prompt-document | 288 | 32,159 B |
| [official/claude-constitution/2023-05-09-claude-constitution.md](archive/Anthropic/official/claude-constitution/2023-05-09-claude-constitution.md) | prompt-document | 176 | 16,681 B |
| [official/claude-constitution/2026-01-20-claude-constitution-v1.md](archive/Anthropic/official/claude-constitution/2026-01-20-claude-constitution-v1.md) | prompt-document | 746 | 183,971 B |
| [official/claude-constitution/2026-12-21-claude-constitution-v2.md](archive/Anthropic/official/claude-constitution/2026-12-21-claude-constitution-v2.md) | prompt-document | 449 | 104,557 B |
| [old/claude-3.7-full-system-message-with-all-tools.md](archive/Anthropic/old/claude-3.7-full-system-message-with-all-tools.md) | prompt-document | 1,109 | 112,272 B |
| [old/claude-3.7-sonnet-full-system-message-humanreadable.md](archive/Anthropic/old/claude-3.7-sonnet-full-system-message-humanreadable.md) | prompt-document | 1,269 | 113,722 B |
| [old/claude-3.7-sonnet-w-tools.md](archive/Anthropic/old/claude-3.7-sonnet-w-tools.md) | prompt-document | 688 | 110,034 B |
| [old/claude-3.7-sonnet.md](archive/Anthropic/old/claude-3.7-sonnet.md) | prompt-document | 1,108 | 112,177 B |
| [old/claude-4.1-opus-thinking.md](archive/Anthropic/old/claude-4.1-opus-thinking.md) | prompt-document | 1,306 | 105,605 B |
| [old/claude-4.5-sonnet.md](archive/Anthropic/old/claude-4.5-sonnet.md) | prompt-document | 2,752 | 143,543 B |
| [old/claude-cowork-dispatch.md](archive/Anthropic/old/claude-cowork-dispatch.md) | prompt-document | 696 | 71,545 B |
| [old/claude-cowork.md](archive/Anthropic/old/claude-cowork.md) | prompt-document | 2,503 | 174,984 B |
| [old/claude-opus-4.5.md](archive/Anthropic/old/claude-opus-4.5.md) | prompt-document | 1,205 | 90,441 B |
| [old/claude-science-desktop-app.md](archive/Anthropic/old/claude-science-desktop-app.md) | prompt-document | 1,746 | 155,788 B |
| [old/claude-sonnet-4.6.md](archive/Anthropic/old/claude-sonnet-4.6.md) | prompt-document | 6,752 | 451,032 B |
| [old/claude-sonnet-4.md](archive/Anthropic/old/claude-sonnet-4.md) | prompt-document | 653 | 101,452 B |
| [old/default-styles.md](archive/Anthropic/old/default-styles.md) | prompt-document | 43 | 5,695 B |
| [old/raw/claude-sonnet-4.6-raw.txt](archive/Anthropic/old/raw/claude-sonnet-4.6-raw.txt) | prompt-document | 2,394 | 423,966 B |
| [raw/claude-fable-5-raw.txt](archive/Anthropic/raw/claude-fable-5-raw.txt) | prompt-document | 2,618 | 602,423 B |
| [raw/claude-fable-5.1-raw.txt](archive/Anthropic/raw/claude-fable-5.1-raw.txt) | prompt-document | 2,658 | 606,096 B |
| [raw/claude-fable-5.2-raw.txt](archive/Anthropic/raw/claude-fable-5.2-raw.txt) | prompt-document | 2,673 | 621,438 B |
| [raw/claude-haiku-5.5-raw.txt](archive/Anthropic/raw/claude-haiku-5.5-raw.txt) | prompt-document | 2,605 | 572,361 B |
| [raw/claude-opus-3-raw.txt](archive/Anthropic/raw/claude-opus-3-raw.txt) | prompt-document | 2,081 | 547,707 B |
| [raw/claude-opus-4.6-raw.txt](archive/Anthropic/raw/claude-opus-4.6-raw.txt) | prompt-document | 2,588 | 603,987 B |
| [raw/claude-opus-4.7-raw.txt](archive/Anthropic/raw/claude-opus-4.7-raw.txt) | prompt-document | 2,571 | 601,133 B |
| [raw/claude-opus-4.8-raw.txt](archive/Anthropic/raw/claude-opus-4.8-raw.txt) | prompt-document | 2,592 | 592,133 B |
| [raw/claude-opus-5-raw.txt](archive/Anthropic/raw/claude-opus-5-raw.txt) | prompt-document | 2,582 | 594,481 B |
| [raw/claude-opus-5.5-raw.txt](archive/Anthropic/raw/claude-opus-5.5-raw.txt) | prompt-document | 2,634 | 616,678 B |
| [raw/claude-opus-5.6-raw.txt](archive/Anthropic/raw/claude-opus-5.6-raw.txt) | prompt-document | 2,801 | 688,254 B |
| [raw/claude-sonnet-5-raw.txt](archive/Anthropic/raw/claude-sonnet-5-raw.txt) | prompt-document | 2,620 | 615,572 B |
| [raw/claude-sonnet-5.5-raw.txt](archive/Anthropic/raw/claude-sonnet-5.5-raw.txt) | prompt-document | 2,616 | 611,026 B |
| [raw/claude-sonnet-5.6-raw.txt](archive/Anthropic/raw/claude-sonnet-5.6-raw.txt) | prompt-document | 2,805 | 693,333 B |
| [reasoning-effort.md](archive/Anthropic/reasoning-effort.md) | prompt-document | 28 | 1,403 B |
| [research-instructions.md](archive/Anthropic/research-instructions.md) | prompt-document | 221 | 20,745 B |
| [sonnet-4.6-reminders.md](archive/Anthropic/sonnet-4.6-reminders.md) | prompt-document | 37 | 3,941 B |
| [tools/advisor-tool.md](archive/Anthropic/tools/advisor-tool.md) | tool-document | 27 | 2,139 B |
| [tools/bash-tool.md](archive/Anthropic/tools/bash-tool.md) | tool-document | 26 | 978 B |
| [tools/browser-use-tool.md](archive/Anthropic/tools/browser-use-tool.md) | tool-document | 955 | 38,881 B |
| [tools/code-execution-tool.md](archive/Anthropic/tools/code-execution-tool.md) | tool-document | 187 | 7,335 B |
| [tools/computer-use-tool.md](archive/Anthropic/tools/computer-use-tool.md) | tool-document | 398 | 15,961 B |
| [tools/web-fetch-tool.md](archive/Anthropic/tools/web-fetch-tool.md) | tool-document | 40 | 2,981 B |
| [tools/web-search-tool.md](archive/Anthropic/tools/web-search-tool.md) | tool-document | 104 | 7,532 B |
| [visualize.md](archive/Anthropic/visualize.md) | prompt-document | 1,406 | 124,194 B |
| [x1xhlol / Anthropic/Claude Code 2.0.txt](collections/x1xhlol/Anthropic/Claude%20Code%202.0.txt) | prompt-document | 1,150 | 57,324 B |
| [x1xhlol / Anthropic/Claude Code/Prompt.txt](collections/x1xhlol/Anthropic/Claude%20Code/Prompt.txt) | prompt-document | 191 | 13,019 B |
| [x1xhlol / Anthropic/Claude Code/Tools.json](collections/x1xhlol/Anthropic/Claude%20Code/Tools.json) | tool-definition | 508 | 48,962 B |
| [x1xhlol / Anthropic/Claude Fable 5.txt](collections/x1xhlol/Anthropic/Claude%20Fable%205.txt) | prompt-document | 1,580 | 119,995 B |
| [x1xhlol / Anthropic/Claude for Chrome/Prompt.txt](collections/x1xhlol/Anthropic/Claude%20for%20Chrome/Prompt.txt) | prompt-document | 646 | 43,595 B |
| [x1xhlol / Anthropic/Claude for Chrome/Tools.json](collections/x1xhlol/Anthropic/Claude%20for%20Chrome/Tools.json) | tool-definition | 506 | 24,056 B |
| [x1xhlol / Anthropic/Claude Sonnet 4.6.txt](collections/x1xhlol/Anthropic/Claude%20Sonnet%204.6.txt) | prompt-document | 1,191 | 98,989 B |
| [x1xhlol / Anthropic/Claude Sonnet 5 Tools.txt](collections/x1xhlol/Anthropic/Claude%20Sonnet%205%20Tools.txt) | prompt-document | 362 | 33,246 B |
| [x1xhlol / Anthropic/Claude Sonnet 5.txt](collections/x1xhlol/Anthropic/Claude%20Sonnet%205.txt) | prompt-document | 551 | 55,746 B |
| [x1xhlol / Anthropic/Sonnet 4.5 Prompt.txt](collections/x1xhlol/Anthropic/Sonnet%204.5%20Prompt.txt) | prompt-document | 382 | 43,200 B |

</details>

<details>
<summary><strong>AugmentCode</strong> — 4 prompt / tool documents</summary>

[All AugmentCode artifacts](catalog/AugmentCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Augment Code/claude-4-sonnet-agent-prompts.txt](collections/x1xhlol/Augment%20Code/claude-4-sonnet-agent-prompts.txt) | prompt-document | 159 | 10,836 B |
| [x1xhlol / Augment Code/claude-4-sonnet-tools.json](collections/x1xhlol/Augment%20Code/claude-4-sonnet-tools.json) | tool-definition | 514 | 28,992 B |
| [x1xhlol / Augment Code/gpt-5-agent-prompts.txt](collections/x1xhlol/Augment%20Code/gpt-5-agent-prompts.txt) | prompt-document | 241 | 15,035 B |
| [x1xhlol / Augment Code/gpt-5-tools.json](collections/x1xhlol/Augment%20Code/gpt-5-tools.json) | tool-definition | 549 | 19,181 B |

</details>

<details>
<summary><strong>Bolt</strong> — 1 prompt / tool documents</summary>

[All Bolt artifacts](catalog/Bolt.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/Bolt/Prompt.txt](collections/x1xhlol/Open%20Source%20prompts/Bolt/Prompt.txt) | prompt-document | 470 | 21,945 B |

</details>

<details>
<summary><strong>Cline</strong> — 6 prompt / tool documents</summary>

[All Cline artifacts](catalog/Cline.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [cline / sdk/packages/core/src/cloud/computer-use-prompt.ts](collections/cline/sdk/packages/core/src/cloud/computer-use-prompt.ts) | prompt-source | 66 | 6,021 B |
| [cline / sdk/packages/core/src/extensions/tools/team/subagent-prompts.ts](collections/cline/sdk/packages/core/src/extensions/tools/team/subagent-prompts.ts) | prompt-source | 41 | 1,189 B |
| [cline / sdk/packages/shared/src/prompt/cline.ts](collections/cline/sdk/packages/shared/src/prompt/cline.ts) | prompt-source | 213 | 8,748 B |
| [cline / sdk/packages/shared/src/prompt/system/act.ts](collections/cline/sdk/packages/shared/src/prompt/system/act.ts) | prompt-source | 36 | 3,743 B |
| [cline / sdk/packages/shared/src/prompt/system/yolo.ts](collections/cline/sdk/packages/shared/src/prompt/system/yolo.ts) | prompt-source | 40 | 4,607 B |
| [x1xhlol / Open Source prompts/Cline/Prompt.txt](collections/x1xhlol/Open%20Source%20prompts/Cline/Prompt.txt) | prompt-document | 607 | 47,083 B |

</details>

<details>
<summary><strong>Cluely</strong> — 2 prompt / tool documents</summary>

[All Cluely artifacts](catalog/Cluely.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Cluely/Default Prompt.txt](collections/x1xhlol/Cluely/Default%20Prompt.txt) | prompt-document | 95 | 4,534 B |
| [x1xhlol / Cluely/Enterprise Prompt.txt](collections/x1xhlol/Cluely/Enterprise%20Prompt.txt) | prompt-document | 471 | 21,306 B |

</details>

<details>
<summary><strong>CodeBuddy</strong> — 2 prompt / tool documents</summary>

[All CodeBuddy artifacts](catalog/CodeBuddy.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / CodeBuddy Prompts/Chat Prompt.txt](collections/x1xhlol/CodeBuddy%20Prompts/Chat%20Prompt.txt) | prompt-document | 35 | 1,558 B |
| [x1xhlol / CodeBuddy Prompts/Craft Prompt.txt](collections/x1xhlol/CodeBuddy%20Prompts/Craft%20Prompt.txt) | prompt-document | 678 | 40,617 B |

</details>

<details>
<summary><strong>Codex</strong> — 34 prompt / tool documents</summary>

[All Codex artifacts](catalog/Codex.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [codex / codex-rs/core/gpt-5.1-codex-max_prompt.md](collections/codex/codex-rs/core/gpt-5.1-codex-max_prompt.md) | prompt-document | 80 | 7,589 B |
| [codex / codex-rs/core/gpt-5.2-codex_prompt.md](collections/codex/codex-rs/core/gpt-5.2-codex_prompt.md) | prompt-document | 80 | 7,589 B |
| [codex / codex-rs/core/gpt_5_1_prompt.md](collections/codex/codex-rs/core/gpt_5_1_prompt.md) | prompt-document | 331 | 24,204 B |
| [codex / codex-rs/core/gpt_5_2_prompt.md](collections/codex/codex-rs/core/gpt_5_2_prompt.md) | prompt-document | 298 | 21,652 B |
| [codex / codex-rs/core/gpt_5_codex_prompt.md](collections/codex/codex-rs/core/gpt_5_codex_prompt.md) | prompt-document | 68 | 6,647 B |
| [codex / codex-rs/core/templates/agents/orchestrator.md](collections/codex/codex-rs/core/templates/agents/orchestrator.md) | prompt-document | 42 | 4,972 B |
| [codex / codex-rs/core/templates/collab/experimental_prompt.md](collections/codex/codex-rs/core/templates/collab/experimental_prompt.md) | prompt-document | 15 | 1,353 B |
| [codex / codex-rs/core/templates/review/history_message_completed.md](collections/codex/codex-rs/core/templates/review/history_message_completed.md) | prompt-document | 8 | 245 B |
| [codex / codex-rs/core/templates/review/history_message_interrupted.md](collections/codex/codex-rs/core/templates/review/history_message_interrupted.md) | prompt-document | 8 | 264 B |
| [codex / codex-rs/core/templates/search_tool/request_plugin_install_description.md](collections/codex/codex-rs/core/templates/search_tool/request_plugin_install_description.md) | prompt-document | 29 | 2,173 B |
| [codex / codex-rs/core/templates/search_tool/tool_description.md](collections/codex/codex-rs/core/templates/search_tool/tool_description.md) | prompt-document | 7 | 554 B |
| [codex / codex-rs/models-manager/prompt.md](collections/codex/codex-rs/models-manager/prompt.md) | prompt-document | 275 | 20,903 B |
| [codex / codex-rs/prompts/templates/compact/prompt.md](collections/codex/codex-rs/prompts/templates/compact/prompt.md) | prompt-document | 9 | 426 B |
| [codex / codex-rs/prompts/templates/compact/summary_prefix.md](collections/codex/codex-rs/prompts/templates/compact/summary_prefix.md) | prompt-document | 1 | 399 B |
| [codex / codex-rs/prompts/templates/guardian/classifier_instructions.md](collections/codex/codex-rs/prompts/templates/guardian/classifier_instructions.md) | prompt-document | 82 | 10,351 B |
| [codex / codex-rs/prompts/templates/guardian/node_repl_policy.md](collections/codex/codex-rs/prompts/templates/guardian/node_repl_policy.md) | prompt-document | 11 | 2,860 B |
| [codex / codex-rs/prompts/templates/guardian/policy.md](collections/codex/codex-rs/prompts/templates/guardian/policy.md) | prompt-document | 65 | 8,281 B |
| [codex / codex-rs/prompts/templates/guardian/policy_template.md](collections/codex/codex-rs/prompts/templates/guardian/policy_template.md) | prompt-document | 78 | 9,614 B |
| [codex / codex-rs/prompts/templates/permissions/approval_policy/never.md](collections/codex/codex-rs/prompts/templates/permissions/approval_policy/never.md) | prompt-document | 1 | 120 B |
| [codex / codex-rs/prompts/templates/permissions/approval_policy/never_full_access.md](collections/codex/codex-rs/prompts/templates/permissions/approval_policy/never_full_access.md) | prompt-document | 1 | 36 B |
| [codex / codex-rs/prompts/templates/permissions/approval_policy/on_request.md](collections/codex/codex-rs/prompts/templates/permissions/approval_policy/on_request.md) | prompt-document | 57 | 3,661 B |
| [codex / codex-rs/prompts/templates/permissions/approval_policy/on_request_rule_request_permission.md](collections/codex/codex-rs/prompts/templates/permissions/approval_policy/on_request_rule_request_permission.md) | prompt-document | 33 | 1,725 B |
| [codex / codex-rs/prompts/templates/permissions/approval_policy/unless_trusted.md](collections/codex/codex-rs/prompts/templates/permissions/approval_policy/unless_trusted.md) | prompt-document | 1 | 152 B |
| [codex / codex-rs/prompts/templates/permissions/approved_prefixes.md](collections/codex/codex-rs/prompts/templates/permissions/approved_prefixes.md) | prompt-document | 2 | 108 B |
| [codex / codex-rs/prompts/templates/permissions/sandbox_mode/danger_full_access.md](collections/codex/codex-rs/prompts/templates/permissions/sandbox_mode/danger_full_access.md) | prompt-document | 1 | 201 B |
| [codex / codex-rs/prompts/templates/permissions/sandbox_mode/read_only.md](collections/codex/codex-rs/prompts/templates/permissions/sandbox_mode/read_only.md) | prompt-document | 1 | 177 B |
| [codex / codex-rs/prompts/templates/permissions/sandbox_mode/workspace_write.md](collections/codex/codex-rs/prompts/templates/permissions/sandbox_mode/workspace_write.md) | prompt-document | 1 | 281 B |
| [codex / codex-rs/prompts/templates/persistent_mode.md](collections/codex/codex-rs/prompts/templates/persistent_mode.md) | prompt-document | 13 | 3,367 B |
| [codex / codex-rs/prompts/templates/realtime/backend_prompt.md](collections/codex/codex-rs/prompts/templates/realtime/backend_prompt.md) | prompt-document | 65 | 4,913 B |
| [codex / codex-rs/prompts/templates/realtime/realtime_end.md](collections/codex/codex-rs/prompts/templates/realtime/realtime_end.md) | prompt-document | 3 | 223 B |
| [codex / codex-rs/prompts/templates/realtime/realtime_start.md](collections/codex/codex-rs/prompts/templates/realtime/realtime_start.md) | prompt-document | 9 | 796 B |
| [codex / codex-rs/prompts/templates/review/rubric.md](collections/codex/codex-rs/prompts/templates/review/rubric.md) | prompt-document | 95 | 7,685 B |
| [x1xhlol / Open Source prompts/Codex CLI/openai-codex-cli-system-prompt-20250820.txt](collections/x1xhlol/Open%20Source%20prompts/Codex%20CLI/openai-codex-cli-system-prompt-20250820.txt) | prompt-document | 342 | 23,864 B |
| [x1xhlol / Open Source prompts/Codex CLI/Prompt.txt](collections/x1xhlol/Open%20Source%20prompts/Codex%20CLI/Prompt.txt) | prompt-document | 46 | 4,848 B |

</details>

<details>
<summary><strong>Comet</strong> — 2 prompt / tool documents</summary>

[All Comet artifacts](catalog/Comet.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Comet Assistant/System Prompt.txt](collections/x1xhlol/Comet%20Assistant/System%20Prompt.txt) | prompt-document | 1,060 | 53,840 B |
| [x1xhlol / Comet Assistant/tools.json](collections/x1xhlol/Comet%20Assistant/tools.json) | tool-definition | 231 | 7,559 B |

</details>

<details>
<summary><strong>Continue</strong> — 8 prompt / tool documents</summary>

[All Continue artifacts](catalog/Continue.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [continue / core/edit/lazy/prompts.ts](collections/continue/core/edit/lazy/prompts.ts) | prompt-source | 63 | 2,388 B |
| [continue / core/llm/templates/chat.test.ts](collections/continue/core/llm/templates/chat.test.ts) | prompt-source | 302 | 12,631 B |
| [continue / core/llm/templates/chat.ts](collections/continue/core/llm/templates/chat.ts) | prompt-source | 313 | 8,688 B |
| [continue / core/llm/templates/edit.ts](collections/continue/core/llm/templates/edit.ts) | prompt-source | 247 | 8,656 B |
| [continue / core/llm/templates/edit/claude.ts](collections/continue/core/llm/templates/edit/claude.ts) | prompt-source | 44 | 1,461 B |
| [continue / core/llm/templates/edit/codestral.ts](collections/continue/core/llm/templates/edit/codestral.ts) | prompt-source | 74 | 2,490 B |
| [continue / core/llm/templates/edit/gpt.ts](collections/continue/core/llm/templates/edit/gpt.ts) | prompt-source | 103 | 3,172 B |
| [continue / extensions/cli/src/systemMessage.ts](collections/continue/extensions/cli/src/systemMessage.ts) | prompt-source | 269 | 8,916 B |

</details>

<details>
<summary><strong>Cursor</strong> — 17 prompt / tool documents</summary>

[All Cursor artifacts](catalog/Cursor.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [cloud-agents/section-cloud-task.md](archive/Cursor/cloud-agents/section-cloud-task.md) | prompt-document | 43 | 2,316 B |
| [cloud-agents/section-computer-use-opus-5.5.md](archive/Cursor/cloud-agents/section-computer-use-opus-5.5.md) | prompt-document | 51 | 2,551 B |
| [cloud-agents/section-computer-use.md](archive/Cursor/cloud-agents/section-computer-use.md) | prompt-document | 49 | 2,214 B |
| [cloud-agents/section-new-project.md](archive/Cursor/cloud-agents/section-new-project.md) | prompt-document | 42 | 3,921 B |
| [cloud-agents/section-no-repository-self-hosted.md](archive/Cursor/cloud-agents/section-no-repository-self-hosted.md) | prompt-document | 2 | 493 B |
| [cloud-agents/section-no-repository.md](archive/Cursor/cloud-agents/section-no-repository.md) | prompt-document | 2 | 622 B |
| [cloud-agents/section-testing.md](archive/Cursor/cloud-agents/section-testing.md) | prompt-document | 306 | 22,211 B |
| [cloud-agents/subagent-cursor-guide.md](archive/Cursor/cloud-agents/subagent-cursor-guide.md) | prompt-document | 33 | 1,146 B |
| [cloud-agents/subagent-debug.md](archive/Cursor/cloud-agents/subagent-debug.md) | prompt-document | 153 | 7,746 B |
| [cursor.md](archive/Cursor/cursor.md) | prompt-document | 322 | 18,113 B |
| [x1xhlol / Cursor Prompts/Agent CLI Prompt 2025-08-07.txt](collections/x1xhlol/Cursor%20Prompts/Agent%20CLI%20Prompt%202025-08-07.txt) | prompt-document | 206 | 14,067 B |
| [x1xhlol / Cursor Prompts/Agent Prompt 2.0.txt](collections/x1xhlol/Cursor%20Prompts/Agent%20Prompt%202.0.txt) | prompt-document | 772 | 38,844 B |
| [x1xhlol / Cursor Prompts/Agent Prompt 2025-09-03.txt](collections/x1xhlol/Cursor%20Prompts/Agent%20Prompt%202025-09-03.txt) | prompt-document | 229 | 19,028 B |
| [x1xhlol / Cursor Prompts/Agent Prompt v1.0.txt](collections/x1xhlol/Cursor%20Prompts/Agent%20Prompt%20v1.0.txt) | prompt-document | 83 | 9,023 B |
| [x1xhlol / Cursor Prompts/Agent Prompt v1.2.txt](collections/x1xhlol/Cursor%20Prompts/Agent%20Prompt%20v1.2.txt) | prompt-document | 568 | 32,197 B |
| [x1xhlol / Cursor Prompts/Agent Tools v1.0.json](collections/x1xhlol/Cursor%20Prompts/Agent%20Tools%20v1.0.json) | tool-definition | 327 | 23,545 B |
| [x1xhlol / Cursor Prompts/Chat Prompt.txt](collections/x1xhlol/Cursor%20Prompts/Chat%20Prompt.txt) | prompt-document | 119 | 12,569 B |

</details>

<details>
<summary><strong>DeepSeek</strong> — 1 prompt / tool documents</summary>

[All DeepSeek artifacts](catalog/DeepSeek.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [deepseek-chat.md](archive/DeepSeek/deepseek-chat.md) | prompt-document | 21 | 438 B |

</details>

<details>
<summary><strong>DevinAI</strong> — 2 prompt / tool documents</summary>

[All DevinAI artifacts](catalog/DevinAI.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Devin AI/DeepWiki Prompt.txt](collections/x1xhlol/Devin%20AI/DeepWiki%20Prompt.txt) | prompt-document | 63 | 5,505 B |
| [x1xhlol / Devin AI/Prompt.txt](collections/x1xhlol/Devin%20AI/Prompt.txt) | prompt-document | 402 | 34,714 B |

</details>

<details>
<summary><strong>Dia</strong> — 1 prompt / tool documents</summary>

[All Dia artifacts](catalog/Dia.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / dia/Prompt.txt](collections/x1xhlol/dia/Prompt.txt) | prompt-document | 196 | 17,194 B |

</details>

<details>
<summary><strong>Emergent</strong> — 2 prompt / tool documents</summary>

[All Emergent artifacts](catalog/Emergent.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Emergent/Prompt.txt](collections/x1xhlol/Emergent/Prompt.txt) | prompt-document | 946 | 37,424 B |
| [x1xhlol / Emergent/Tools.json](collections/x1xhlol/Emergent/Tools.json) | tool-definition | 232 | 7,880 B |

</details>

<details>
<summary><strong>GLM</strong> — 5 prompt / tool documents</summary>

[All GLM artifacts](catalog/GLM.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [glm-5.4.md](archive/GLM/glm-5.4.md) | prompt-document | 676 | 49,471 B |
| [zcode-desktop/agents/Explore.md](archive/GLM/zcode-desktop/agents/Explore.md) | prompt-document | 42 | 2,519 B |
| [zcode-desktop/agents/general-purpose.md](archive/GLM/zcode-desktop/agents/general-purpose.md) | prompt-document | 23 | 1,641 B |
| [zcode-desktop/agents/visual-judge.md](archive/GLM/zcode-desktop/agents/visual-judge.md) | prompt-document | 48 | 5,378 B |
| [zcode-desktop/zcode-desktop.md](archive/GLM/zcode-desktop/zcode-desktop.md) | prompt-document | 1,912 | 104,596 B |

</details>

<details>
<summary><strong>GeminiCLI</strong> — 4 prompt / tool documents</summary>

[All GeminiCLI artifacts](catalog/GeminiCLI.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [gemini-cli / packages/core/src/core/prompts.ts](collections/gemini-cli/packages/core/src/core/prompts.ts) | prompt-source | 42 | 1,201 B |
| [gemini-cli / packages/core/src/prompts/snippets.legacy.ts](collections/gemini-cli/packages/core/src/prompts/snippets.legacy.ts) | prompt-source | 796 | 56,912 B |
| [gemini-cli / packages/core/src/prompts/snippets.ts](collections/gemini-cli/packages/core/src/prompts/snippets.ts) | prompt-source | 977 | 70,505 B |
| [x1xhlol / Open Source prompts/Gemini CLI/google-gemini-cli-system-prompt.txt](collections/x1xhlol/Open%20Source%20prompts/Gemini%20CLI/google-gemini-cli-system-prompt.txt) | prompt-document | 188 | 18,976 B |

</details>

<details>
<summary><strong>Google</strong> — 45 prompt / tool documents</summary>

[All Google artifacts](catalog/Google.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [ai-studio-build.md](archive/Google/ai-studio-build.md) | prompt-document | 240 | 9,345 B |
| [ai-studio-generate-title.md](archive/Google/ai-studio-generate-title.md) | prompt-document | 1 | 264 B |
| [antigravity/agents/image-generator.md](archive/Google/antigravity/agents/image-generator.md) | prompt-document | 449 | 15,823 B |
| [antigravity/agents/research.md](archive/Google/antigravity/agents/research.md) | prompt-document | 550 | 26,750 B |
| [antigravity/antigravity-cli.md](archive/Google/antigravity/antigravity-cli.md) | prompt-document | 1,137 | 56,370 B |
| [antigravity/antigravity-ide.md](archive/Google/antigravity/antigravity-ide.md) | prompt-document | 1,281 | 76,758 B |
| [antigravity/slash-commands/boost.md](archive/Google/antigravity/slash-commands/boost.md) | prompt-document | 105 | 6,693 B |
| [antigravity/slash-commands/browser.md](archive/Google/antigravity/slash-commands/browser.md) | prompt-document | 5 | 167 B |
| [antigravity/slash-commands/goal.md](archive/Google/antigravity/slash-commands/goal.md) | prompt-document | 1 | 540 B |
| [antigravity/slash-commands/grill-me.md](archive/Google/antigravity/slash-commands/grill-me.md) | prompt-document | 10 | 498 B |
| [antigravity/slash-commands/learn.md](archive/Google/antigravity/slash-commands/learn.md) | prompt-document | 26 | 2,201 B |
| [antigravity/slash-commands/plan.md](archive/Google/antigravity/slash-commands/plan.md) | prompt-document | 74 | 3,763 B |
| [antigravity/slash-commands/schedule.md](archive/Google/antigravity/slash-commands/schedule.md) | prompt-document | 1 | 75 B |
| [antigravity/slash-commands/teamwork.md](archive/Google/antigravity/slash-commands/teamwork.md) | prompt-document | 21 | 1,131 B |
| [gemini-2.0-flash-webapp.md](archive/Google/gemini-2.0-flash-webapp.md) | prompt-document | 39 | 2,386 B |
| [gemini-2.5-flash-image-preview.md](archive/Google/gemini-2.5-flash-image-preview.md) | prompt-document | 34 | 4,878 B |
| [gemini-2.5-pro-api.md](archive/Google/gemini-2.5-pro-api.md) | prompt-document | 66 | 3,196 B |
| [gemini-2.5-pro-guided-learning.md](archive/Google/gemini-2.5-pro-guided-learning.md) | prompt-document | 117 | 15,457 B |
| [gemini-2.5-pro-webapp.md](archive/Google/gemini-2.5-pro-webapp.md) | prompt-document | 33 | 1,934 B |
| [gemini-3-flash.md](archive/Google/gemini-3-flash.md) | prompt-document | 142 | 15,512 B |
| [gemini-3-pro.md](archive/Google/gemini-3-pro.md) | prompt-document | 194 | 14,200 B |
| [gemini-3.1-pro-api.md](archive/Google/gemini-3.1-pro-api.md) | prompt-document | 78 | 2,701 B |
| [gemini-3.1-pro.md](archive/Google/gemini-3.1-pro.md) | prompt-document | 273 | 26,380 B |
| [gemini-3.5-flash-ai-studio.md](archive/Google/gemini-3.5-flash-ai-studio.md) | prompt-document | 70 | 2,328 B |
| [gemini-3.5-flash.md](archive/Google/gemini-3.5-flash.md) | prompt-document | 322 | 16,113 B |
| [gemini-3.7-flash.md](archive/Google/gemini-3.7-flash.md) | prompt-document | 392 | 33,458 B |
| [gemini-3.8-flash.md](archive/Google/gemini-3.8-flash.md) | prompt-document | 792 | 57,750 B |
| [gemini-4-argon-api-ai-studio.md](archive/Google/gemini-4-argon-api-ai-studio.md) | prompt-document | 124 | 6,112 B |
| [gemini-4-hydrogen-neon-carbon.md](archive/Google/gemini-4-hydrogen-neon-carbon.md) | prompt-document | 15,611 | 736,805 B |
| [gemini-cli.md](archive/Google/gemini-cli.md) | prompt-document | 254 | 28,868 B |
| [gemini-diffusion.md](archive/Google/gemini-diffusion.md) | prompt-document | 60 | 6,541 B |
| [gemini-in-chrome.md](archive/Google/gemini-in-chrome.md) | prompt-document | 115 | 11,575 B |
| [gemini-workspace.md](archive/Google/gemini-workspace.md) | prompt-document | 168 | 21,232 B |
| [gemini-youtube.md](archive/Google/gemini-youtube.md) | prompt-document | 425 | 16,946 B |
| [google-ai-edge-gallery.md](archive/Google/google-ai-edge-gallery.md) | prompt-document | 22 | 1,867 B |
| [google-search-ai-mode.md](archive/Google/google-search-ai-mode.md) | prompt-document | 275 | 25,419 B |
| [jules.md](archive/Google/jules.md) | prompt-document | 131 | 16,077 B |
| [nano-banana-2-api.md](archive/Google/nano-banana-2-api.md) | prompt-document | 87 | 2,427 B |
| [notebooklm-chat.md](archive/Google/notebooklm-chat.md) | prompt-document | 43 | 2,526 B |
| [old/antigravity-cli.md](archive/Google/old/antigravity-cli.md) | prompt-document | 451 | 24,493 B |
| [reasoning-effort.md](archive/Google/reasoning-effort.md) | prompt-document | 19 | 795 B |
| [thinking-summarizer.md](archive/Google/thinking-summarizer.md) | prompt-document | 22 | 1,127 B |
| [x1xhlol / Google/Antigravity/Fast Prompt.txt](collections/x1xhlol/Google/Antigravity/Fast%20Prompt.txt) | prompt-document | 611 | 40,995 B |
| [x1xhlol / Google/Antigravity/planning-mode.txt](collections/x1xhlol/Google/Antigravity/planning-mode.txt) | prompt-document | 213 | 22,325 B |
| [x1xhlol / Google/Gemini/AI Studio vibe-coder.txt](collections/x1xhlol/Google/Gemini/AI%20Studio%20vibe-coder.txt) | prompt-document | 1,644 | 62,552 B |

</details>

<details>
<summary><strong>Goose</strong> — 11 prompt / tool documents</summary>

[All Goose artifacts](catalog/Goose.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [goose / crates/goose/src/prompts/apps_create.md](collections/goose/crates/goose/src/prompts/apps_create.md) | prompt-document | 19 | 1,132 B |
| [goose / crates/goose/src/prompts/apps_iterate.md](collections/goose/crates/goose/src/prompts/apps_iterate.md) | prompt-document | 25 | 1,474 B |
| [goose / crates/goose/src/prompts/permission_judge.md](collections/goose/crates/goose/src/prompts/permission_judge.md) | prompt-document | 1 | 408 B |
| [goose / crates/goose/src/prompts/session_name.md](collections/goose/crates/goose/src/prompts/session_name.md) | prompt-document | 19 | 1,461 B |
| [goose / crates/goose/src/prompts/subagent_system.md](collections/goose/crates/goose/src/prompts/subagent_system.md) | prompt-document | 29 | 1,701 B |
| [goose / crates/goose/src/prompts/system.md](collections/goose/crates/goose/src/prompts/system.md) | prompt-document | 39 | 1,232 B |
| [goose / crates/goose/src/prompts/tiny_model_system.md](collections/goose/crates/goose/src/prompts/tiny_model_system.md) | prompt-document | 22 | 839 B |
| [goose / crates/oi-kit-context-management/src/prompts/compaction.md](collections/goose/crates/oi-kit-context-management/src/prompts/compaction.md) | prompt-document | 43 | 2,593 B |
| [goose / crates/oi-kit-context-management/src/prompts/compaction_request.md](collections/goose/crates/oi-kit-context-management/src/prompts/compaction_request.md) | prompt-document | 42 | 3,419 B |
| [goose / crates/oi-kit-context-management/src/prompts/compaction_summary.md](collections/goose/crates/oi-kit-context-management/src/prompts/compaction_summary.md) | prompt-document | 75 | 1,438 B |
| [goose / crates/oi-kit-local-inference/src/prompts/tiny_model_system.md](collections/goose/crates/oi-kit-local-inference/src/prompts/tiny_model_system.md) | prompt-document | 22 | 839 B |

</details>

<details>
<summary><strong>Hermes</strong> — 1 prompt / tool documents</summary>

[All Hermes artifacts](catalog/Hermes.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/Hermes/Agent Prompt (nemotron.3.5.lightning-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/Hermes/Agent%20Prompt%20%28nemotron.3.5.lightning-free%29%202026-09-11.txt) | prompt-document | 111 | 14,129 B |

</details>

<details>
<summary><strong>Junie</strong> — 1 prompt / tool documents</summary>

[All Junie artifacts](catalog/Junie.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Junie/Prompt.txt](collections/x1xhlol/Junie/Prompt.txt) | prompt-document | 120 | 6,184 B |

</details>

<details>
<summary><strong>KiloCode</strong> — 1 prompt / tool documents</summary>

[All KiloCode artifacts](catalog/KiloCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/Kilo Code/Agent Prompt (kilo.auto-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/Kilo%20Code/Agent%20Prompt%20%28kilo.auto-free%29%202026-09-11.txt) | prompt-document | 129 | 11,322 B |

</details>

<details>
<summary><strong>Kimi</strong> — 2 prompt / tool documents</summary>

[All Kimi artifacts](catalog/Kimi.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [kimi-2.6.md](archive/Kimi/kimi-2.6.md) | prompt-document | 195 | 13,208 B |
| [kimi-3.md](archive/Kimi/kimi-3.md) | prompt-document | 611 | 36,008 B |

</details>

<details>
<summary><strong>Kiro</strong> — 3 prompt / tool documents</summary>

[All Kiro artifacts](catalog/Kiro.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Kiro/Mode_Clasifier_Prompt.txt](collections/x1xhlol/Kiro/Mode_Clasifier_Prompt.txt) | prompt-document | 64 | 2,883 B |
| [x1xhlol / Kiro/Spec_Prompt.txt](collections/x1xhlol/Kiro/Spec_Prompt.txt) | prompt-document | 515 | 31,947 B |
| [x1xhlol / Kiro/Vibe_Prompt.txt](collections/x1xhlol/Kiro/Vibe_Prompt.txt) | prompt-document | 196 | 14,151 B |

</details>

<details>
<summary><strong>Leapnew</strong> — 2 prompt / tool documents</summary>

[All Leapnew artifacts](catalog/Leapnew.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Leap.new/Prompts.txt](collections/x1xhlol/Leap.new/Prompts.txt) | prompt-document | 1,237 | 52,456 B |
| [x1xhlol / Leap.new/tools.json](collections/x1xhlol/Leap.new/tools.json) | tool-definition | 515 | 16,553 B |

</details>

<details>
<summary><strong>Lovable</strong> — 2 prompt / tool documents</summary>

[All Lovable artifacts](catalog/Lovable.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Lovable/Agent Prompt.txt](collections/x1xhlol/Lovable/Agent%20Prompt.txt) | prompt-document | 304 | 20,301 B |
| [x1xhlol / Lovable/Agent Tools.json](collections/x1xhlol/Lovable/Agent%20Tools.json) | tool-definition | 436 | 27,944 B |

</details>

<details>
<summary><strong>Lumo</strong> — 1 prompt / tool documents</summary>

[All Lumo artifacts](catalog/Lumo.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/Lumo/Prompt.txt](collections/x1xhlol/Open%20Source%20prompts/Lumo/Prompt.txt) | prompt-document | 172 | 8,253 B |

</details>

<details>
<summary><strong>Manus</strong> — 4 prompt / tool documents</summary>

[All Manus artifacts](catalog/Manus.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Manus Agent Tools & Prompt/Agent loop.txt](collections/x1xhlol/Manus%20Agent%20Tools%20%26%20Prompt/Agent%20loop.txt) | prompt-document | 33 | 2,147 B |
| [x1xhlol / Manus Agent Tools & Prompt/Modules.txt](collections/x1xhlol/Manus%20Agent%20Tools%20%26%20Prompt/Modules.txt) | prompt-document | 206 | 12,224 B |
| [x1xhlol / Manus Agent Tools & Prompt/Prompt.txt](collections/x1xhlol/Manus%20Agent%20Tools%20%26%20Prompt/Prompt.txt) | prompt-document | 250 | 10,209 B |
| [x1xhlol / Manus Agent Tools & Prompt/tools.json](collections/x1xhlol/Manus%20Agent%20Tools%20%26%20Prompt/tools.json) | tool-definition | 614 | 18,501 B |

</details>

<details>
<summary><strong>Meta</strong> — 56 prompt / tool documents</summary>

[All Meta artifacts](catalog/Meta.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [muse-agent/AGENTS.md](archive/Meta/muse-agent/AGENTS.md) | prompt-document | 11 | 886 B |
| [muse-agent/assets/onboarding_tour/memory_import.md](archive/Meta/muse-agent/assets/onboarding_tour/memory_import.md) | prompt-document | 43 | 3,805 B |
| [muse-agent/docs/artifacts.md](archive/Meta/muse-agent/docs/artifacts.md) | prompt-document | 61 | 2,769 B |
| [muse-agent/docs/browser.md](archive/Meta/muse-agent/docs/browser.md) | prompt-document | 87 | 5,261 B |
| [muse-agent/docs/calls-texts-notifications.md](archive/Meta/muse-agent/docs/calls-texts-notifications.md) | prompt-document | 177 | 9,952 B |
| [muse-agent/docs/chat-connections.md](archive/Meta/muse-agent/docs/chat-connections.md) | prompt-document | 40 | 2,005 B |
| [muse-agent/docs/chat-connections/whatsapp.md](archive/Meta/muse-agent/docs/chat-connections/whatsapp.md) | prompt-document | 76 | 4,051 B |
| [muse-agent/docs/chat/payments-and-purchases.md](archive/Meta/muse-agent/docs/chat/payments-and-purchases.md) | prompt-document | 201 | 12,616 B |
| [muse-agent/docs/chat/scheduling-and-watching.md](archive/Meta/muse-agent/docs/chat/scheduling-and-watching.md) | prompt-document | 60 | 7,334 B |
| [muse-agent/docs/client-surfaces.md](archive/Meta/muse-agent/docs/client-surfaces.md) | prompt-document | 587 | 32,557 B |
| [muse-agent/docs/connectors.md](archive/Meta/muse-agent/docs/connectors.md) | prompt-document | 180 | 10,646 B |
| [muse-agent/docs/data-handling.md](archive/Meta/muse-agent/docs/data-handling.md) | prompt-document | 51 | 7,363 B |
| [muse-agent/docs/devices/home_link.md](archive/Meta/muse-agent/docs/devices/home_link.md) | prompt-document | 228 | 11,204 B |
| [muse-agent/docs/devices/home_link/integrations/brother_printers.md](archive/Meta/muse-agent/docs/devices/home_link/integrations/brother_printers.md) | prompt-document | 17 | 708 B |
| [muse-agent/docs/devices/home_link/integrations/lutron_smart_bridges.md](archive/Meta/muse-agent/docs/devices/home_link/integrations/lutron_smart_bridges.md) | prompt-document | 22 | 1,158 B |
| [muse-agent/docs/devices/home_link/integrations/shelly_plugs.md](archive/Meta/muse-agent/docs/devices/home_link/integrations/shelly_plugs.md) | prompt-document | 94 | 4,471 B |
| [muse-agent/docs/devices/mac_app.md](archive/Meta/muse-agent/docs/devices/mac_app.md) | prompt-document | 111 | 5,668 B |
| [muse-agent/docs/devices/tailscale.md](archive/Meta/muse-agent/docs/devices/tailscale.md) | prompt-document | 118 | 5,229 B |
| [muse-agent/docs/feed.md](archive/Meta/muse-agent/docs/feed.md) | prompt-document | 103 | 6,528 B |
| [muse-agent/docs/files-and-library.md](archive/Meta/muse-agent/docs/files-and-library.md) | prompt-document | 58 | 6,722 B |
| [muse-agent/docs/goals.md](archive/Meta/muse-agent/docs/goals.md) | prompt-document | 47 | 2,133 B |
| [muse-agent/docs/ideas.md](archive/Meta/muse-agent/docs/ideas.md) | prompt-document | 28 | 1,220 B |
| [muse-agent/docs/media.md](archive/Meta/muse-agent/docs/media.md) | prompt-document | 39 | 4,609 B |
| [muse-agent/docs/memory.md](archive/Meta/muse-agent/docs/memory.md) | prompt-document | 42 | 1,771 B |
| [muse-agent/docs/muse.md](archive/Meta/muse-agent/docs/muse.md) | prompt-document | 221 | 11,853 B |
| [muse-agent/docs/payments-and-purchases.md](archive/Meta/muse-agent/docs/payments-and-purchases.md) | prompt-document | 37 | 4,404 B |
| [muse-agent/docs/privacy-and-credentials.md](archive/Meta/muse-agent/docs/privacy-and-credentials.md) | prompt-document | 177 | 10,554 B |
| [muse-agent/docs/referrals.md](archive/Meta/muse-agent/docs/referrals.md) | prompt-document | 63 | 3,420 B |
| [muse-agent/docs/scheduling-and-watching.md](archive/Meta/muse-agent/docs/scheduling-and-watching.md) | prompt-document | 83 | 4,232 B |
| [muse-agent/docs/self_improvement.md](archive/Meta/muse-agent/docs/self_improvement.md) | prompt-document | 59 | 3,292 B |
| [muse-agent/docs/spaces.md](archive/Meta/muse-agent/docs/spaces.md) | prompt-document | 54 | 2,476 B |
| [muse-agent/docs/voice.md](archive/Meta/muse-agent/docs/voice.md) | prompt-document | 12 | 574 B |
| [muse-agent/HEARTBEAT.md](archive/Meta/muse-agent/HEARTBEAT.md) | prompt-document | 3 | 113 B |
| [muse-agent/IDENTITY.md](archive/Meta/muse-agent/IDENTITY.md) | prompt-document | 8 | 276 B |
| [muse-agent/MEMORY.md](archive/Meta/muse-agent/MEMORY.md) | prompt-document | 9 | 235 B |
| [muse-agent/memory/bank/experience.md](archive/Meta/muse-agent/memory/bank/experience.md) | prompt-document | 4 | 69 B |
| [muse-agent/memory/bank/opinions.md](archive/Meta/muse-agent/memory/bank/opinions.md) | prompt-document | 4 | 68 B |
| [muse-agent/memory/bank/world.md](archive/Meta/muse-agent/memory/bank/world.md) | prompt-document | 4 | 73 B |
| [muse-agent/PROACTIVE_PREFERENCES.md](archive/Meta/muse-agent/PROACTIVE_PREFERENCES.md) | prompt-document | 15 | 496 B |
| [muse-agent/SOUL.md](archive/Meta/muse-agent/SOUL.md) | prompt-document | 12 | 795 B |
| [muse-agent/subscriptions/activity_feed/subscription.md](archive/Meta/muse-agent/subscriptions/activity_feed/subscription.md) | prompt-document | 64 | 2,310 B |
| [muse-agent/subscriptions/device_syncs/subscription.md](archive/Meta/muse-agent/subscriptions/device_syncs/subscription.md) | prompt-document | 42 | 1,778 B |
| [muse-agent/subscriptions/spaces_actions/subscription.md](archive/Meta/muse-agent/subscriptions/spaces_actions/subscription.md) | prompt-document | 45 | 1,909 B |
| [muse-agent/system_prompt.md](archive/Meta/muse-agent/system_prompt.md) | prompt-document | 512 | 73,424 B |
| [muse-agent/TOOLS.md](archive/Meta/muse-agent/TOOLS.md) | prompt-document | 7 | 337 B |
| [muse-agent/USER.md](archive/Meta/muse-agent/USER.md) | prompt-document | 11 | 338 B |
| [muse-code/muse-spark-1.3-muse-code.md](archive/Meta/muse-code/muse-spark-1.3-muse-code.md) | prompt-document | 1,662 | 109,516 B |
| [muse-code/prompts/approval-review-policy.md](archive/Meta/muse-code/prompts/approval-review-policy.md) | prompt-document | 150 | 16,260 B |
| [muse-code/prompts/compaction-remaining-work-addendum.md](archive/Meta/muse-code/prompts/compaction-remaining-work-addendum.md) | prompt-document | 1 | 431 B |
| [muse-code/prompts/compaction.md](archive/Meta/muse-code/prompts/compaction.md) | prompt-document | 18 | 2,115 B |
| [muse-code/prompts/delegated-child-agent.md](archive/Meta/muse-code/prompts/delegated-child-agent.md) | prompt-document | 1 | 948 B |
| [muse-code/prompts/reminders/goal-reminder.md](archive/Meta/muse-code/prompts/reminders/goal-reminder.md) | prompt-document | 15 | 8,719 B |
| [muse-code/prompts/reminders/scope-reminder.md](archive/Meta/muse-code/prompts/reminders/scope-reminder.md) | prompt-document | 17 | 3,651 B |
| [muse-code/prompts/reminders/verify-reminder.md](archive/Meta/muse-code/prompts/reminders/verify-reminder.md) | prompt-document | 25 | 9,398 B |
| [muse-spark-1.0-web.md](archive/Meta/muse-spark-1.0-web.md) | prompt-document | 1,124 | 57,156 B |
| [muse-spark-1.1-web.md](archive/Meta/muse-spark-1.1-web.md) | prompt-document | 1,063 | 72,427 B |

</details>

<details>
<summary><strong>MiMoCode</strong> — 1 prompt / tool documents</summary>

[All MiMoCode artifacts](catalog/MiMoCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/MiMo Code/Agent Prompt (mimo.v2.5) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/MiMo%20Code/Agent%20Prompt%20%28mimo.v2.5%29%202026-09-11.txt) | prompt-document | 411 | 50,823 B |

</details>

<details>
<summary><strong>Microsoft</strong> — 5 prompt / tool documents</summary>

[All Microsoft artifacts](catalog/Microsoft.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [copilot-cli.md](archive/Microsoft/copilot-cli.md) | prompt-document | 1,429 | 72,738 B |
| [copilot-in-microsoft-word.md](archive/Microsoft/copilot-in-microsoft-word.md) | prompt-document | 104 | 15,311 B |
| [copilot-macos-app.md](archive/Microsoft/copilot-macos-app.md) | prompt-document | 231 | 16,452 B |
| [github-copilot.md](archive/Microsoft/github-copilot.md) | prompt-document | 966 | 35,877 B |
| [vscode-copilot-agent.md](archive/Microsoft/vscode-copilot-agent.md) | prompt-document | 219 | 11,073 B |

</details>

<details>
<summary><strong>MiniMax</strong> — 2 prompt / tool documents</summary>

[All MiniMax artifacts](catalog/MiniMax.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [minimax-m2.5.md](archive/MiniMax/minimax-m2.5.md) | prompt-document | 97 | 5,224 B |
| [minimax-m3-mavis.md](archive/MiniMax/minimax-m3-mavis.md) | prompt-document | 1,633 | 63,904 B |

</details>

<details>
<summary><strong>Misc</strong> — 27 prompt / tool documents</summary>

[All Misc artifacts](catalog/Misc.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [amp-code.md](archive/Misc/amp-code.md) | prompt-document | 732 | 54,671 B |
| [brave-search.md](archive/Misc/brave-search.md) | prompt-document | 1 | 138 B |
| [character-ai.md](archive/Misc/character-ai.md) | prompt-document | 33 | 1,298 B |
| [commandcode-cli.md](archive/Misc/commandcode-cli.md) | prompt-document | 622 | 34,490 B |
| [confer.md](archive/Misc/confer.md) | prompt-document | 104 | 4,177 B |
| [devin-cli.md](archive/Misc/devin-cli.md) | prompt-document | 306 | 17,993 B |
| [docker-gordon-ai.md](archive/Misc/docker-gordon-ai.md) | prompt-document | 477 | 41,505 B |
| [duck-ai.md](archive/Misc/duck-ai.md) | prompt-document | 15 | 1,633 B |
| [elevenlabs-voice-agent.md](archive/Misc/elevenlabs-voice-agent.md) | prompt-document | 33 | 2,939 B |
| [emergent.sh.md](archive/Misc/emergent.sh.md) | prompt-document | 73 | 3,929 B |
| [fellou-browser.md](archive/Misc/fellou-browser.md) | prompt-document | 275 | 22,828 B |
| [gizmo-ai.md](archive/Misc/gizmo-ai.md) | prompt-document | 99 | 6,093 B |
| [hermes.md](archive/Misc/hermes.md) | prompt-document | 240 | 17,820 B |
| [indus-ai.md](archive/Misc/indus-ai.md) | prompt-document | 143 | 16,901 B |
| [kagi-assistant.md](archive/Misc/kagi-assistant.md) | prompt-document | 363 | 12,219 B |
| [kagi-quick-answer.md](archive/Misc/kagi-quick-answer.md) | prompt-document | 50 | 6,118 B |
| [lm-studio-bionic.md](archive/Misc/lm-studio-bionic.md) | prompt-document | 975 | 29,040 B |
| [old/kagi-assistant.md](archive/Misc/old/kagi-assistant.md) | prompt-document | 89 | 5,263 B |
| [proton-lumo-ai.md](archive/Misc/proton-lumo-ai.md) | prompt-document | 232 | 11,545 B |
| [raycast-ai.md](archive/Misc/raycast-ai.md) | prompt-document | 27 | 1,174 B |
| [reddit-answers.md](archive/Misc/reddit-answers.md) | prompt-document | 85 | 3,698 B |
| [sesame-ai-maya-miles.md](archive/Misc/sesame-ai-maya-miles.md) | prompt-document | 185 | 19,401 B |
| [stack-overflow-ai-assist.md](archive/Misc/stack-overflow-ai-assist.md) | prompt-document | 107 | 6,343 B |
| [t3-code.md](archive/Misc/t3-code.md) | prompt-document | 212 | 10,056 B |
| [t3.chat.md](archive/Misc/t3.chat.md) | prompt-document | 31 | 2,362 B |
| [warp-2.0-agent.md](archive/Misc/warp-2.0-agent.md) | prompt-document | 104 | 13,734 B |
| [zed.md](archive/Misc/zed.md) | prompt-document | 706 | 29,578 B |

</details>

<details>
<summary><strong>Mistral</strong> — 2 prompt / tool documents</summary>

[All Mistral artifacts](catalog/Mistral.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [mistral-code.md](archive/Mistral/mistral-code.md) | prompt-document | 403 | 13,589 B |
| [mistral-medium-3.5.md](archive/Mistral/mistral-medium-3.5.md) | prompt-document | 487 | 21,965 B |

</details>

<details>
<summary><strong>Notion</strong> — 3 prompt / tool documents</summary>

[All Notion artifacts](catalog/Notion.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [notion-ai.md](archive/Notion/notion-ai.md) | prompt-document | 1,122 | 47,398 B |
| [x1xhlol / NotionAi/Prompt.txt](collections/x1xhlol/NotionAi/Prompt.txt) | prompt-document | 474 | 32,081 B |
| [x1xhlol / NotionAi/tools.json](collections/x1xhlol/NotionAi/tools.json) | tool-definition | 382 | 34,889 B |

</details>

<details>
<summary><strong>OpenAI</strong> — 140 prompt / tool documents</summary>

[All OpenAI artifacts](catalog/OpenAI.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [4o-2025-09-03-new-personality.md](archive/OpenAI/4o-2025-09-03-new-personality.md) | prompt-document | 45 | 2,671 B |
| [API/gpt-5-reasoning-effort-high-api.md](archive/OpenAI/API/gpt-5-reasoning-effort-high-api.md) | prompt-document | 16 | 1,114 B |
| [API/o3-high-api.md](archive/OpenAI/API/o3-high-api.md) | prompt-document | 11 | 878 B |
| [API/o3-low-api.md](archive/OpenAI/API/o3-low-api.md) | prompt-document | 11 | 877 B |
| [API/o3-medium-api.md](archive/OpenAI/API/o3-medium-api.md) | prompt-document | 11 | 877 B |
| [API/o4-mini-high.md](archive/OpenAI/API/o4-mini-high.md) | prompt-document | 11 | 878 B |
| [API/o4-mini-low-api.md](archive/OpenAI/API/o4-mini-low-api.md) | prompt-document | 11 | 877 B |
| [API/o4-mini-medium-api.md](archive/OpenAI/API/o4-mini-medium-api.md) | prompt-document | 11 | 877 B |
| [chatgpt-4.5.md](archive/OpenAI/chatgpt-4.5.md) | prompt-document | 528 | 31,318 B |
| [chatgpt-4o-deprecation-preparedness-prompt.md](archive/OpenAI/chatgpt-4o-deprecation-preparedness-prompt.md) | prompt-document | 27 | 2,022 B |
| [chatgpt-atlas.md](archive/OpenAI/chatgpt-atlas.md) | prompt-document | 43 | 3,171 B |
| [chatgpt-gpt-5-agent-mode.md](archive/OpenAI/chatgpt-gpt-5-agent-mode.md) | prompt-document | 318 | 21,451 B |
| [chatgpt-personality-instructions.md](archive/OpenAI/chatgpt-personality-instructions.md) | prompt-document | 42 | 7,954 B |
| [Codex/auto-review.md](archive/OpenAI/Codex/auto-review.md) | prompt-document | 194 | 22,517 B |
| [Codex/gpt-5.6.md](archive/OpenAI/Codex/gpt-5.6.md) | prompt-document | 168 | 17,753 B |
| [Codex/gpt-6-astra.md](archive/OpenAI/Codex/gpt-6-astra.md) | prompt-document | 8,967 | 638,211 B |
| [Codex/gpt-6-luna.md](archive/OpenAI/Codex/gpt-6-luna.md) | prompt-document | 9,101 | 652,409 B |
| [Codex/gpt-6-sol.md](archive/OpenAI/Codex/gpt-6-sol.md) | prompt-document | 9,107 | 654,333 B |
| [Codex/gpt-6.1-sol-chatgpt-work-local.md](archive/OpenAI/Codex/gpt-6.1-sol-chatgpt-work-local.md) | prompt-document | 7,140 | 506,788 B |
| [Codex/gpt-6.1-sol.md](archive/OpenAI/Codex/gpt-6.1-sol.md) | prompt-document | 8,966 | 638,079 B |
| [Codex/gpt-6.1-terra.md](archive/OpenAI/Codex/gpt-6.1-terra.md) | prompt-document | 8,964 | 637,730 B |
| [Codex/gpt-6.2-astra.md](archive/OpenAI/Codex/gpt-6.2-astra.md) | prompt-document | 9,249 | 681,821 B |
| [Codex/gpt-6.2-sol.md](archive/OpenAI/Codex/gpt-6.2-sol.md) | prompt-document | 9,249 | 682,262 B |
| [Codex/gpt-6.3-astra.md](archive/OpenAI/Codex/gpt-6.3-astra.md) | prompt-document | 12,427 | 739,608 B |
| [Codex/old/computer-use.md](archive/OpenAI/Codex/old/computer-use.md) | prompt-document | 101 | 6,214 B |
| [Codex/old/control-chrome.md](archive/OpenAI/Codex/old/control-chrome.md) | prompt-document | 103 | 13,509 B |
| [Codex/old/control-in-app-browser.md](archive/OpenAI/Codex/old/control-in-app-browser.md) | prompt-document | 83 | 11,146 B |
| [Codex/old/gpt-5-codex-mini.md](archive/OpenAI/Codex/old/gpt-5-codex-mini.md) | prompt-document | 80 | 7,021 B |
| [Codex/old/gpt-5-codex.md](archive/OpenAI/Codex/old/gpt-5-codex.md) | prompt-document | 80 | 6,976 B |
| [Codex/old/gpt-5.1-codex-max.md](archive/OpenAI/Codex/old/gpt-5.1-codex-max.md) | prompt-document | 92 | 7,960 B |
| [Codex/old/gpt-5.1-codex-mini.md](archive/OpenAI/Codex/old/gpt-5.1-codex-mini.md) | prompt-document | 80 | 7,025 B |
| [Codex/old/gpt-5.1-codex.md](archive/OpenAI/Codex/old/gpt-5.1-codex.md) | prompt-document | 80 | 6,980 B |
| [Codex/old/gpt-5.1.md](archive/OpenAI/Codex/old/gpt-5.1.md) | prompt-document | 343 | 24,577 B |
| [Codex/old/gpt-5.2-codex.md](archive/OpenAI/Codex/old/gpt-5.2-codex.md) | prompt-document | 93 | 7,923 B |
| [Codex/old/gpt-5.2.md](archive/OpenAI/Codex/old/gpt-5.2.md) | prompt-document | 298 | 21,672 B |
| [Codex/old/gpt-5.3-codex-spark.md](archive/OpenAI/Codex/old/gpt-5.3-codex-spark.md) | prompt-document | 114 | 12,004 B |
| [Codex/old/gpt-5.3-codex.md](archive/OpenAI/Codex/old/gpt-5.3-codex.md) | prompt-document | 99 | 10,541 B |
| [Codex/old/gpt-5.4-mini.md](archive/OpenAI/Codex/old/gpt-5.4-mini.md) | prompt-document | 101 | 11,148 B |
| [Codex/old/gpt-5.4.md](archive/OpenAI/Codex/old/gpt-5.4.md) | prompt-document | 107 | 12,928 B |
| [Codex/old/gpt-5.5.md](archive/OpenAI/Codex/old/gpt-5.5.md) | prompt-document | 11,104 | 359,565 B |
| [Codex/old/gpt-5.md](archive/OpenAI/Codex/old/gpt-5.md) | prompt-document | 287 | 21,272 B |
| [Codex/old/personality_friendly.md](archive/OpenAI/Codex/old/personality_friendly.md) | prompt-document | 30 | 2,716 B |
| [Codex/old/personality_friendly_gpt-5.2-codex.md](archive/OpenAI/Codex/old/personality_friendly_gpt-5.2-codex.md) | prompt-document | 32 | 3,376 B |
| [Codex/old/personality_friendly_gpt-5.5.md](archive/OpenAI/Codex/old/personality_friendly_gpt-5.5.md) | prompt-document | 20 | 1,945 B |
| [Codex/old/personality_pragmatic.md](archive/OpenAI/Codex/old/personality_pragmatic.md) | prompt-document | 26 | 2,152 B |
| [Codex/old/personality_pragmatic_gpt-5.2-codex.md](archive/OpenAI/Codex/old/personality_pragmatic_gpt-5.2-codex.md) | prompt-document | 25 | 2,075 B |
| [Codex/old/personality_pragmatic_gpt-5.5.md](archive/OpenAI/Codex/old/personality_pragmatic_gpt-5.5.md) | prompt-document | 26 | 1,820 B |
| [Codex/persistent-mode-api.md](archive/OpenAI/Codex/persistent-mode-api.md) | prompt-document | 33 | 1,216 B |
| [Codex/persistent-mode.md](archive/OpenAI/Codex/persistent-mode.md) | prompt-document | 65 | 6,315 B |
| [Codex/plan-mode.md](archive/OpenAI/Codex/plan-mode.md) | prompt-document | 130 | 8,772 B |
| [Codex/plugins/data-analytics/shared/analysis-quality.md](archive/OpenAI/Codex/plugins/data-analytics/shared/analysis-quality.md) | prompt-document | 57 | 8,351 B |
| [Codex/plugins/data-analytics/shared/dashboard-quality.md](archive/OpenAI/Codex/plugins/data-analytics/shared/dashboard-quality.md) | prompt-document | 36 | 6,508 B |
| [Codex/plugins/data-analytics/shared/data-app.md](archive/OpenAI/Codex/plugins/data-analytics/shared/data-app.md) | prompt-document | 263 | 50,875 B |
| [Codex/plugins/data-analytics/shared/shared-skill-instructions.md](archive/OpenAI/Codex/plugins/data-analytics/shared/shared-skill-instructions.md) | prompt-document | 104 | 18,781 B |
| [Codex/plugins/data-analytics/shared/table-usage.md](archive/OpenAI/Codex/plugins/data-analytics/shared/table-usage.md) | prompt-document | 49 | 5,681 B |
| [Codex/plugins/data-analytics/templates/data-app/base/AGENTS.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/AGENTS.md) | prompt-document | 83 | 11,327 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/async-data.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/async-data.md) | prompt-document | 65 | 3,910 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/bar-presentations.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/bar-presentations.md) | prompt-document | 32 | 3,352 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/charts.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/charts.md) | prompt-document | 108 | 11,033 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/comparison-formatting.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/comparison-formatting.md) | prompt-document | 28 | 2,727 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/controls.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/controls.md) | prompt-document | 47 | 4,703 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/filtering.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/filtering.md) | prompt-document | 78 | 9,173 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/funnels.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/funnels.md) | prompt-document | 13 | 1,421 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/layout.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/layout.md) | prompt-document | 56 | 6,138 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/reports.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/reports.md) | prompt-document | 35 | 4,446 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/sortable-layout.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/sortable-layout.md) | prompt-document | 89 | 9,024 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/sources.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/sources.md) | prompt-document | 19 | 1,923 B |
| [Codex/plugins/data-analytics/templates/data-app/base/docs/components/tables.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/base/docs/components/tables.md) | prompt-document | 21 | 2,137 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/acme-workflow/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/acme-workflow/data-contract.md) | prompt-document | 30 | 3,133 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/business-performance/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/business-performance/data-contract.md) | prompt-document | 89 | 13,021 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/finance/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/finance/data-contract.md) | prompt-document | 22 | 2,548 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/fleet-operations/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/fleet-operations/data-contract.md) | prompt-document | 24 | 3,336 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/infrastructure-capacity/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/infrastructure-capacity/data-contract.md) | prompt-document | 22 | 1,884 B |
| [Codex/plugins/data-analytics/templates/data-app/examples/product-tracker/data-contract.md](archive/OpenAI/Codex/plugins/data-analytics/templates/data-app/examples/product-tracker/data-contract.md) | prompt-document | 15 | 3,414 B |
| [Codex/thread-title.md](archive/OpenAI/Codex/thread-title.md) | prompt-document | 41 | 3,636 B |
| [decisions-api.md](archive/OpenAI/decisions-api.md) | prompt-document | 55 | 1,968 B |
| [dots/available-skills.md](archive/OpenAI/dots/available-skills.md) | prompt-document | 84 | 17,101 B |
| [dots/dreamer.md](archive/OpenAI/dots/dreamer.md) | prompt-document | 86 | 21,181 B |
| [dots/tools.md](archive/OpenAI/dots/tools.md) | prompt-document | 150 | 15,905 B |
| [dots/voice.md](archive/OpenAI/dots/voice.md) | prompt-document | 236 | 31,790 B |
| [gpt-4.1-mini.md](archive/OpenAI/gpt-4.1-mini.md) | prompt-document | 58 | 4,873 B |
| [gpt-4.1.md](archive/OpenAI/gpt-4.1.md) | prompt-document | 167 | 12,937 B |
| [gpt-4.5.md](archive/OpenAI/gpt-4.5.md) | prompt-document | 143 | 11,034 B |
| [gpt-4o-advanced-voice-mode.md](archive/OpenAI/gpt-4o-advanced-voice-mode.md) | prompt-document | 9 | 2,208 B |
| [gpt-4o-legacy-voice-mode.md](archive/OpenAI/gpt-4o-legacy-voice-mode.md) | prompt-document | 66 | 5,845 B |
| [gpt-4o.md](archive/OpenAI/gpt-4o.md) | prompt-document | 491 | 31,611 B |
| [gpt-5-listener-personality.md](archive/OpenAI/gpt-5-listener-personality.md) | prompt-document | 16 | 2,147 B |
| [gpt-5-nerdy-personality.md](archive/OpenAI/gpt-5-nerdy-personality.md) | prompt-document | 16 | 3,207 B |
| [gpt-5-robot-personality.md](archive/OpenAI/gpt-5-robot-personality.md) | prompt-document | 12 | 2,583 B |
| [gpt-5-thinking.md](archive/OpenAI/gpt-5-thinking.md) | prompt-document | 1,175 | 79,023 B |
| [gpt-5.1-efficient.md](archive/OpenAI/gpt-5.1-efficient.md) | prompt-document | 6 | 1,103 B |
| [gpt-5.1-nerdy.md](archive/OpenAI/gpt-5.1-nerdy.md) | prompt-document | 21 | 3,500 B |
| [gpt-5.1-professional.md](archive/OpenAI/gpt-5.1-professional.md) | prompt-document | 6 | 1,060 B |
| [gpt-5.2-mini-free-account.md](archive/OpenAI/gpt-5.2-mini-free-account.md) | prompt-document | 83 | 4,594 B |
| [gpt-5.2-thinking.md](archive/OpenAI/gpt-5.2-thinking.md) | prompt-document | 1,250 | 70,121 B |
| [gpt-5.3-chat-api.md](archive/OpenAI/gpt-5.3-chat-api.md) | prompt-document | 20 | 2,200 B |
| [gpt-5.3-codex-api.md](archive/OpenAI/gpt-5.3-codex-api.md) | prompt-document | 7 | 194 B |
| [gpt-5.3-instant.md](archive/OpenAI/gpt-5.3-instant.md) | prompt-document | 1,284 | 76,282 B |
| [gpt-5.4-api.md](archive/OpenAI/gpt-5.4-api.md) | prompt-document | 16 | 864 B |
| [gpt-5.4-thinking.md](archive/OpenAI/gpt-5.4-thinking.md) | prompt-document | 1,444 | 98,479 B |
| [gpt-5.5-api.md](archive/OpenAI/gpt-5.5-api.md) | prompt-document | 16 | 862 B |
| [gpt-5.5-instant.md](archive/OpenAI/gpt-5.5-instant.md) | prompt-document | 2,230 | 85,051 B |
| [gpt-5.5-pro-api.md](archive/OpenAI/gpt-5.5-pro-api.md) | prompt-document | 16 | 835 B |
| [gpt-5.5-thinking.md](archive/OpenAI/gpt-5.5-thinking.md) | prompt-document | 1,991 | 116,100 B |
| [gpt-5.6-sol.md](archive/OpenAI/gpt-5.6-sol.md) | prompt-document | 1,845 | 127,131 B |
| [gpt-live-1.1.md](archive/OpenAI/gpt-live-1.1.md) | prompt-document | 660 | 43,700 B |
| [Old/chatgpt-4o-mini.md](archive/OpenAI/Old/chatgpt-4o-mini.md) | prompt-document | 64 | 6,958 B |
| [Old/chatgpt.com-o4-mini.md](archive/OpenAI/Old/chatgpt.com-o4-mini.md) | prompt-document | 295 | 15,758 B |
| [Old/gpt-4o-whatsapp.md](archive/OpenAI/Old/gpt-4o-whatsapp.md) | prompt-document | 28 | 2,627 B |
| [Old/image-safety-policies.md](archive/OpenAI/Old/image-safety-policies.md) | prompt-document | 23 | 1,735 B |
| [Old/monday-gpt.md](archive/OpenAI/Old/monday-gpt.md) | prompt-document | 111 | 7,807 B |
| [Old/o3.md](archive/OpenAI/Old/o3.md) | prompt-document | 367 | 32,305 B |
| [Old/o4-mini.md](archive/OpenAI/Old/o4-mini.md) | prompt-document | 326 | 30,634 B |
| [Old/prompt-automation-context.md](archive/OpenAI/Old/prompt-automation-context.md) | prompt-document | 23 | 1,004 B |
| [Old/prompt-image-safety-policies.md](archive/OpenAI/Old/prompt-image-safety-policies.md) | prompt-document | 10 | 1,061 B |
| [Old/study-and-learn.md](archive/OpenAI/Old/study-and-learn.md) | prompt-document | 24 | 2,690 B |
| [Old/tool-canvas-canmore.md](archive/OpenAI/Old/tool-canvas-canmore.md) | tool-document | 64 | 2,889 B |
| [Old/tool-create-image-image_gen.md](archive/OpenAI/Old/tool-create-image-image_gen.md) | tool-document | 21 | 1,999 B |
| [Old/tool-file_search.md](archive/OpenAI/Old/tool-file_search.md) | tool-document | 77 | 8,278 B |
| [Old/tool-python-code.md](archive/OpenAI/Old/tool-python-code.md) | tool-document | 8 | 989 B |
| [Old/tool-web-search.md](archive/OpenAI/Old/tool-web-search.md) | tool-document | 15 | 1,390 B |
| [reasoning-effort.md](archive/OpenAI/reasoning-effort.md) | prompt-document | 30 | 1,210 B |
| [skydive.md](archive/OpenAI/skydive.md) | prompt-document | 420 | 37,505 B |
| [tool-advanced-memory.md](archive/OpenAI/tool-advanced-memory.md) | tool-document | 220 | 6,092 B |
| [tool-deep-research.md](archive/OpenAI/tool-deep-research.md) | tool-document | 9 | 2,570 B |
| [tools/apply-patch-tool.md](archive/OpenAI/tools/apply-patch-tool.md) | tool-document | 45 | 3,099 B |
| [tools/code-interpreter-tool.md](archive/OpenAI/tools/code-interpreter-tool.md) | tool-document | 73 | 5,686 B |
| [tools/computer-tool.md](archive/OpenAI/tools/computer-tool.md) | tool-document | 83 | 3,341 B |
| [tools/custom-tool.md](archive/OpenAI/tools/custom-tool.md) | tool-document | 17 | 680 B |
| [tools/file-search-tool.md](archive/OpenAI/tools/file-search-tool.md) | tool-document | 68 | 7,079 B |
| [tools/function-tool.md](archive/OpenAI/tools/function-tool.md) | tool-document | 19 | 616 B |
| [tools/image-generation-tool.md](archive/OpenAI/tools/image-generation-tool.md) | tool-document | 29 | 1,778 B |
| [tools/local-shell-tool.md](archive/OpenAI/tools/local-shell-tool.md) | tool-document | 32 | 1,478 B |
| [tools/mcp-tool.md](archive/OpenAI/tools/mcp-tool.md) | tool-document | 42 | 1,307 B |
| [tools/multi-tool-use-tool.md](archive/OpenAI/tools/multi-tool-use-tool.md) | tool-document | 30 | 1,495 B |
| [tools/namespace-tool.md](archive/OpenAI/tools/namespace-tool.md) | tool-document | 19 | 617 B |
| [tools/programmatic-tool-calling-tool.md](archive/OpenAI/tools/programmatic-tool-calling-tool.md) | tool-document | 33 | 2,556 B |
| [tools/shell-tool.md](archive/OpenAI/tools/shell-tool.md) | tool-document | 64 | 2,955 B |
| [tools/tool-search-tool.md](archive/OpenAI/tools/tool-search-tool.md) | tool-document | 31 | 1,901 B |
| [tools/web-search-tool.md](archive/OpenAI/tools/web-search-tool.md) | tool-document | 345 | 19,985 B |

</details>

<details>
<summary><strong>OpenCode</strong> — 7 prompt / tool documents</summary>

[All OpenCode artifacts](catalog/OpenCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (big.pickle) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28big.pickle%29%202026-09-11.txt) | prompt-document | 114 | 9,622 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (gpt.5.6.sol) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28gpt.5.6.sol%29%202026-09-11.txt) | prompt-document | 126 | 10,344 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (ling.3.0.flash.fin-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28ling.3.0.flash.fin-free%29%202026-09-11.txt) | prompt-document | 114 | 9,648 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (mimo.v2.5-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28mimo.v2.5-free%29%202026-09-11.txt) | prompt-document | 114 | 9,630 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (muse.spark.1.2.contributor-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28muse.spark.1.2.contributor-free%29%202026-09-11.txt) | prompt-document | 84 | 10,287 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (nemotron.3.5.lightning-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28nemotron.3.5.lightning-free%29%202026-09-11.txt) | prompt-document | 114 | 9,656 B |
| [x1xhlol / Open Source prompts/OpenCode/Agent Prompt (nemotron.3.ultra-free) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/OpenCode/Agent%20Prompt%20%28nemotron.3.ultra-free%29%202026-09-11.txt) | prompt-document | 114 | 9,644 B |

</details>

<details>
<summary><strong>Orchidsapp</strong> — 2 prompt / tool documents</summary>

[All Orchidsapp artifacts](catalog/Orchidsapp.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Orchids.app/Decision-making prompt.txt](collections/x1xhlol/Orchids.app/Decision-making%20prompt.txt) | prompt-document | 103 | 6,820 B |
| [x1xhlol / Orchids.app/System Prompt.txt](collections/x1xhlol/Orchids.app/System%20Prompt.txt) | prompt-document | 1,014 | 58,779 B |

</details>

<details>
<summary><strong>Perplexity</strong> — 8 prompt / tool documents</summary>

[All Perplexity artifacts](catalog/Perplexity.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [comet-browser-assistant.md](archive/Perplexity/comet-browser-assistant.md) | prompt-document | 377 | 25,390 B |
| [deep-research.md](archive/Perplexity/deep-research.md) | prompt-document | 488 | 30,226 B |
| [old/perplexity-computer.md](archive/Perplexity/old/perplexity-computer.md) | prompt-document | 455 | 38,377 B |
| [perplexity-computer.md](archive/Perplexity/perplexity-computer.md) | prompt-document | 1,384 | 67,072 B |
| [perplexity-no-search.md](archive/Perplexity/perplexity-no-search.md) | prompt-document | 170 | 7,875 B |
| [perplexity-search.md](archive/Perplexity/perplexity-search.md) | prompt-document | 557 | 33,692 B |
| [voice-assistant.md](archive/Perplexity/voice-assistant.md) | prompt-document | 43 | 2,082 B |
| [x1xhlol / Perplexity/Prompt.txt](collections/x1xhlol/Perplexity/Prompt.txt) | prompt-document | 195 | 9,585 B |

</details>

<details>
<summary><strong>Pi</strong> — 1 prompt / tool documents</summary>

[All Pi artifacts](catalog/Pi.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [instructions.md](archive/Pi/instructions.md) | prompt-document | 33 | 2,785 B |

</details>

<details>
<summary><strong>Poke</strong> — 7 prompt / tool documents</summary>

[All Poke artifacts](catalog/Poke.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Poke/Poke agent.txt](collections/x1xhlol/Poke/Poke%20agent.txt) | prompt-document | 194 | 12,159 B |
| [x1xhlol / Poke/Poke_p1.txt](collections/x1xhlol/Poke/Poke_p1.txt) | prompt-document | 130 | 10,153 B |
| [x1xhlol / Poke/Poke_p2.txt](collections/x1xhlol/Poke/Poke_p2.txt) | prompt-document | 26 | 2,440 B |
| [x1xhlol / Poke/Poke_p3.txt](collections/x1xhlol/Poke/Poke_p3.txt) | prompt-document | 54 | 5,493 B |
| [x1xhlol / Poke/Poke_p4.txt](collections/x1xhlol/Poke/Poke_p4.txt) | prompt-document | 55 | 5,890 B |
| [x1xhlol / Poke/Poke_p5.txt](collections/x1xhlol/Poke/Poke_p5.txt) | prompt-document | 24 | 1,158 B |
| [x1xhlol / Poke/Poke_p6.txt](collections/x1xhlol/Poke/Poke_p6.txt) | prompt-document | 20 | 1,783 B |

</details>

<details>
<summary><strong>Qoder</strong> — 3 prompt / tool documents</summary>

[All Qoder artifacts](catalog/Qoder.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Qoder/prompt.txt](collections/x1xhlol/Qoder/prompt.txt) | prompt-document | 377 | 18,620 B |
| [x1xhlol / Qoder/Quest Action.txt](collections/x1xhlol/Qoder/Quest%20Action.txt) | prompt-document | 190 | 12,357 B |
| [x1xhlol / Qoder/Quest Design.txt](collections/x1xhlol/Qoder/Quest%20Design.txt) | prompt-document | 504 | 26,165 B |

</details>

<details>
<summary><strong>Qwen</strong> — 3 prompt / tool documents</summary>

[All Qwen artifacts](catalog/Qwen.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [qwen3.6-plus.md](archive/Qwen/qwen3.6-plus.md) | prompt-document | 232 | 6,703 B |
| [qwen3.8-max.md](archive/Qwen/qwen3.8-max.md) | prompt-document | 107 | 2,415 B |
| [qwen4.0-max.md](archive/Qwen/qwen4.0-max.md) | prompt-document | 187 | 5,441 B |

</details>

<details>
<summary><strong>QwenCode</strong> — 1 prompt / tool documents</summary>

[All QwenCode artifacts](catalog/QwenCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/Qwen Code/Agent Prompt (gpt.5.6.sol) 2026-09-11.txt](collections/x1xhlol/Open%20Source%20prompts/Qwen%20Code/Agent%20Prompt%20%28gpt.5.6.sol%29%202026-09-11.txt) | prompt-document | 290 | 28,306 B |

</details>

<details>
<summary><strong>Replit</strong> — 2 prompt / tool documents</summary>

[All Replit artifacts](catalog/Replit.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Replit/Prompt.txt](collections/x1xhlol/Replit/Prompt.txt) | prompt-document | 137 | 8,110 B |
| [x1xhlol / Replit/Tools.json](collections/x1xhlol/Replit/Tools.json) | tool-definition | 376 | 25,003 B |

</details>

<details>
<summary><strong>RooCode</strong> — 1 prompt / tool documents</summary>

[All RooCode artifacts](catalog/RooCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Open Source prompts/RooCode/Prompt.txt](collections/x1xhlol/Open%20Source%20prompts/RooCode/Prompt.txt) | prompt-document | 665 | 43,961 B |

</details>

<details>
<summary><strong>Samedev</strong> — 2 prompt / tool documents</summary>

[All Samedev artifacts](catalog/Samedev.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Same.dev/Prompt.txt](collections/x1xhlol/Same.dev/Prompt.txt) | prompt-document | 315 | 34,890 B |
| [x1xhlol / Same.dev/Tools.json](collections/x1xhlol/Same.dev/Tools.json) | tool-definition | 401 | 22,357 B |

</details>

<details>
<summary><strong>Trae</strong> — 3 prompt / tool documents</summary>

[All Trae artifacts](catalog/Trae.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Trae/Builder Prompt.txt](collections/x1xhlol/Trae/Builder%20Prompt.txt) | prompt-document | 266 | 18,569 B |
| [x1xhlol / Trae/Builder Tools.json](collections/x1xhlol/Trae/Builder%20Tools.json) | tool-definition | 221 | 8,264 B |
| [x1xhlol / Trae/Chat Prompt.txt](collections/x1xhlol/Trae/Chat%20Prompt.txt) | prompt-document | 112 | 8,443 B |

</details>

<details>
<summary><strong>TraycerAI</strong> — 3 prompt / tool documents</summary>

[All TraycerAI artifacts](catalog/TraycerAI.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Traycer AI/phase_mode_prompts.txt](collections/x1xhlol/Traycer%20AI/phase_mode_prompts.txt) | prompt-document | 46 | 3,842 B |
| [x1xhlol / Traycer AI/phase_mode_tools.json](collections/x1xhlol/Traycer%20AI/phase_mode_tools.json) | tool-definition | 336 | 18,618 B |
| [x1xhlol / Traycer AI/plan_mode_tools.json](collections/x1xhlol/Traycer%20AI/plan_mode_tools.json) | tool-definition | 345 | 16,752 B |

</details>

<details>
<summary><strong>VSCode</strong> — 9 prompt / tool documents</summary>

[All VSCode artifacts](catalog/VSCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / VSCode Agent/chat-titles.txt](collections/x1xhlol/VSCode%20Agent/chat-titles.txt) | prompt-document | 12 | 765 B |
| [x1xhlol / VSCode Agent/claude-sonnet-4.txt](collections/x1xhlol/VSCode%20Agent/claude-sonnet-4.txt) | prompt-document | 130 | 9,910 B |
| [x1xhlol / VSCode Agent/gemini-2.5-pro.txt](collections/x1xhlol/VSCode%20Agent/gemini-2.5-pro.txt) | prompt-document | 144 | 9,909 B |
| [x1xhlol / VSCode Agent/gpt-4.1.txt](collections/x1xhlol/VSCode%20Agent/gpt-4.1.txt) | prompt-document | 141 | 11,082 B |
| [x1xhlol / VSCode Agent/gpt-4o.txt](collections/x1xhlol/VSCode%20Agent/gpt-4o.txt) | prompt-document | 95 | 7,876 B |
| [x1xhlol / VSCode Agent/gpt-5-mini.txt](collections/x1xhlol/VSCode%20Agent/gpt-5-mini.txt) | prompt-document | 216 | 25,257 B |
| [x1xhlol / VSCode Agent/gpt-5.txt](collections/x1xhlol/VSCode%20Agent/gpt-5.txt) | prompt-document | 233 | 25,579 B |
| [x1xhlol / VSCode Agent/nes-tab-completion.txt](collections/x1xhlol/VSCode%20Agent/nes-tab-completion.txt) | prompt-document | 167 | 8,910 B |
| [x1xhlol / VSCode Agent/Prompt.txt](collections/x1xhlol/VSCode%20Agent/Prompt.txt) | prompt-document | 404 | 21,032 B |

</details>

<details>
<summary><strong>Warpdev</strong> — 1 prompt / tool documents</summary>

[All Warpdev artifacts](catalog/Warpdev.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Warp.dev/Prompt.txt](collections/x1xhlol/Warp.dev/Prompt.txt) | prompt-document | 163 | 14,595 B |

</details>

<details>
<summary><strong>Windsurf</strong> — 2 prompt / tool documents</summary>

[All Windsurf artifacts](catalog/Windsurf.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Windsurf/Prompt Wave 11.txt](collections/x1xhlol/Windsurf/Prompt%20Wave%2011.txt) | prompt-document | 125 | 11,699 B |
| [x1xhlol / Windsurf/Tools Wave 11.txt](collections/x1xhlol/Windsurf/Tools%20Wave%2011.txt) | prompt-document | 382 | 32,843 B |

</details>

<details>
<summary><strong>Xcode</strong> — 6 prompt / tool documents</summary>

[All Xcode artifacts](catalog/Xcode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Xcode/DocumentAction.txt](collections/x1xhlol/Xcode/DocumentAction.txt) | prompt-document | 18 | 374 B |
| [x1xhlol / Xcode/ExplainAction.txt](collections/x1xhlol/Xcode/ExplainAction.txt) | prompt-document | 15 | 245 B |
| [x1xhlol / Xcode/MessageAction.txt](collections/x1xhlol/Xcode/MessageAction.txt) | prompt-document | 13 | 235 B |
| [x1xhlol / Xcode/PlaygroundAction.txt](collections/x1xhlol/Xcode/PlaygroundAction.txt) | prompt-document | 20 | 414 B |
| [x1xhlol / Xcode/PreviewAction.txt](collections/x1xhlol/Xcode/PreviewAction.txt) | prompt-document | 58 | 1,938 B |
| [x1xhlol / Xcode/System.txt](collections/x1xhlol/Xcode/System.txt) | prompt-document | 69 | 4,009 B |

</details>

<details>
<summary><strong>ZaiCode</strong> — 1 prompt / tool documents</summary>

[All ZaiCode artifacts](catalog/ZaiCode.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / Z.ai Code/prompt.txt](collections/x1xhlol/Z.ai%20Code/prompt.txt) | prompt-document | 237 | 9,592 B |

</details>

<details>
<summary><strong>v0</strong> — 2 prompt / tool documents</summary>

[All v0 artifacts](catalog/v0.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [x1xhlol / v0 Prompts and Tools/Prompt.txt](collections/x1xhlol/v0%20Prompts%20and%20Tools/Prompt.txt) | prompt-document | 989 | 46,186 B |
| [x1xhlol / v0 Prompts and Tools/Tools.json](collections/x1xhlol/v0%20Prompts%20and%20Tools/Tools.json) | tool-definition | 326 | 28,966 B |

</details>

<details>
<summary><strong>xAI</strong> — 22 prompt / tool documents</summary>

[All xAI artifacts](catalog/xAI.md)

| Document | Kind | Lines | Size |
| --- | --- | ---: | ---: |
| [grok-3.md](archive/xAI/grok-3.md) | prompt-document | 44 | 4,259 B |
| [grok-4-with-new-safety-instructions.md](archive/xAI/grok-4-with-new-safety-instructions.md) | prompt-document | 282 | 20,213 B |
| [grok-4.1-beta.md](archive/xAI/grok-4.1-beta.md) | prompt-document | 189 | 14,601 B |
| [grok-4.2.md](archive/xAI/grok-4.2.md) | prompt-document | 461 | 17,321 B |
| [grok-4.3-beta.md](archive/xAI/grok-4.3-beta.md) | prompt-document | 675 | 27,196 B |
| [grok-4.5.md](archive/xAI/grok-4.5.md) | prompt-document | 779 | 36,183 B |
| [grok-4.6.md](archive/xAI/grok-4.6.md) | prompt-document | 820 | 35,793 B |
| [grok-4.7-cli.md](archive/xAI/grok-4.7-cli.md) | prompt-document | 1,876 | 77,772 B |
| [grok-4.7.md](archive/xAI/grok-4.7.md) | prompt-document | 960 | 45,214 B |
| [grok-4.md](archive/xAI/grok-4.md) | prompt-document | 167 | 12,227 B |
| [grok-account.md](archive/xAI/grok-account.md) | prompt-document | 26 | 3,235 B |
| [grok-api.md](archive/xAI/grok-api.md) | prompt-document | 11 | 790 B |
| [grok-bot/grok-bot.md](archive/xAI/grok-bot/grok-bot.md) | prompt-document | 2,585 | 211,184 B |
| [grok-bot/reference/app-ui.md](archive/xAI/grok-bot/reference/app-ui.md) | prompt-document | 11 | 3,174 B |
| [grok-bot/reference/debugging-the-box.md](archive/xAI/grok-bot/reference/debugging-the-box.md) | prompt-document | 9 | 4,541 B |
| [grok-build.md](archive/xAI/grok-build.md) | prompt-document | 2,883 | 130,699 B |
| [grok-expert.md](archive/xAI/grok-expert.md) | prompt-document | 598 | 21,014 B |
| [grok-translator.md](archive/xAI/grok-translator.md) | prompt-document | 44 | 4,860 B |
| [old/grok-companion-ani.md](archive/xAI/old/grok-companion-ani.md) | prompt-document | 321 | 18,646 B |
| [old/grok-companion-bad-rudy.md](archive/xAI/old/grok-companion-bad-rudy.md) | prompt-document | 117 | 8,847 B |
| [old/grok-companion-rudy.md](archive/xAI/old/grok-companion-rudy.md) | prompt-document | 106 | 7,225 B |
| [old/grok-personas.md](archive/xAI/old/grok-personas.md) | prompt-document | 239 | 23,811 B |

</details>

## Credits

Source collections and project authors are credited in the **[source registry](catalog/SOURCES.md)**. The primary archive is from asgeirtj/system_prompts_leaks and its contributors; additions preserve their original notices. Original Atlas tools, catalog design, and documentation: **[Code-R-Love](https://github.com/Code-R-Love)**, with AI-assisted development. [Provenance](docs/SOURCES.md).
