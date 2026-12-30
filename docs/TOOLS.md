# Tools and data

Python 3.11+ and Git are required for source importing. Browsing, local search, export, comparison, and verification use only Python's standard library. No model, API key, or third-party package is needed.

## Commands

| Command | Behavior |
| --- | --- |
| `python atlas.py stats [--json]` | Counts and provider groups from the indexed snapshot |
| `python atlas.py list [--provider NAME] [--kind KIND] [--unique] [--limit N] [--json]` | Metadata listing, default limit 30 |
| `python atlas.py search "query" [--content] [--provider NAME] [--kind KIND] [--unique] [--limit N] [--json]` | Case-insensitive literal matching of every query term |
| `python atlas.py show ID_OR_PATH [--source]` | Raw text, or metadata and source links |
| `python atlas.py compare BEFORE AFTER [--context N] [--stat]` | Unified line diff or added/removed line counts |
| `python atlas.py duplicates [--limit N] [--json]` | Identical-content groups |
| `python atlas.py export --output FILE [--provider NAME] [--kind KIND] [--unique] [--format jsonl\|json\|csv] [--with-text] [--overwrite]` | Export metadata and optional raw text |
| `python atlas.py verify [--json]` | Check complete archive coverage, source blob identities, and generated catalog consistency |

IDs are stable path-derived identifiers, not provider-assigned IDs. Use exact source-relative paths, optionally prefixed with archive/. Windows separators are supported in artifact identifiers. Unknown filters and paths fail with an error instead of silently broadening a query. `--unique` retains one match per identical byte sequence after applying the requested filters and search.

The CLI uses UTF-8 output. Empty search terms are rejected. Binary files cannot be shown as text or compared. Comparison supports at most 20,000,000 line pairs to bound work. This is a line-level comparison of selected documents, not a semantic comparison, chronology detector, or model-quality evaluation. Exit code 0 means a command succeeded; invalid input or verification failure returns 2. A search with no matches is a successful query.

## Machine-readable catalog

`catalog/index.json` schemaVersion 2 contains source (the preserved primary source record), sources (all registered source records), stats, entries, and duplicates. Version 2 adds sourceId, sourceRepository, sourceType, sourceLicense, and sourcePath to every artifact. Existing primary path-derived IDs remain stable. `catalog/index.csv` flattens these fields; `catalog/duplicates.json` groups identical bytes.

| Field | Meaning |
| --- | --- |
| id | First 16 hexadecimal characters of the SHA-256 of the source-relative UTF-8 path |
| provider | Upstream folder group, or Repository for root metadata |
| kind | Path-inferred artifact kind, not an authenticity label |
| title | Filename stem with hyphens/underscores made readable |
| path / archivePath | Source-relative and local repository paths |
| text | True if the file decodes as UTF-8 and has no NUL |
| bytes / lines / words | File size and simple text counts; line/word counts are null for binary assets |
| sha256 | Fingerprint of exact file bytes |
| upstreamBlob / upstreamMode | Original Git blob identity and mode |
| filenameDate | A valid date in the filename, or null; not a verified capture date |
| sourceUrl | Immutable source link pinned to the snapshot commit |
| historyUrl | Upstream history link, which may change after the pinned snapshot |

Exports are metadata-only unless `--with-text` is supplied. JSONL exports have one artifact object per line; JSON includes the source record and an entries array. CSV preserves values as data; use text import mode rather than spreadsheet formula evaluation when opening untrusted content. Export paths inside the checkout must be under exports/ so the command cannot replace tracked source or catalog files. Existing output files require --overwrite.

## Regeneration

```sh
python scripts/build_catalog.py
python scripts/build_readme.py
python atlas.py verify
python -m unittest discover -s tests -v
```

The index is deterministic for a fixed source record and file snapshot. An import record includes its actual import time; regenerating the catalog does not change that timestamp. The root README and banner are generated from catalog counts. Manual prose changes should be made in scripts/build_readme.py, then regenerated.

## Source-aware discovery in 1.1

List, search, and export accept `--collection SOURCE_ID` and `--provenance community-capture|project-published`. Both combine with provider, kind, and uniqueness filters. Unknown source IDs fail with an error. `show --source` retains its original meaning: print an artifact's metadata rather than its body.

```sh
python atlas.py list --collection aider --kind prompt-source
python atlas.py list --provenance project-published --kind prompt-document
python atlas.py search "system" --content --collection goose
```

Kinds prompt-source and tool-definition identify selected modules containing prompt strings/builders and structured tool definitions. They are not necessarily standalone system messages. Virtual paths beginning Sources/ID/ map to collections/ID/; archivePath always gives the actual checkout path. Source URLs use the artifact's own repository, commit, and original path. JSON exports include all source records; preserve applicable notices when redistributing content exports.
