# Source and provenance policy

The initial archive is the complete Git blob snapshot of `asgeirtj/system_prompts_leaks` at commit `b805324127e6ba43fda2d1d39b4c8633d6ffe3dd`, committed 2026-12-27. The source and its contributors collected the inherited material. Atlas adds original tools, metadata, navigation, and documentation; it does not claim those captures as original research.

The exact pinned source, commit date, import time, and source URL are in [sources/upstream.json](../sources/upstream.json). The file list, original Git object IDs, and original modes are in [sources/manifest.json](../sources/manifest.json). Each indexed artifact has a SHA-256 content fingerprint and a commit-pinned source URL. Verification also compares each local file to its original Git blob identity.

## Snapshot coverage

All 3,303 Git blobs from the pinned tree are included. That includes 616 path-classified prompt documents, 428 SKILL.md files, 29 tool documents, references, supporting code, declarative data, license files, repository metadata, and a binary font asset. Counts are not a claim of 3,303 unique system prompts. The original directory layout is preserved under archive/.

Five source symbolic links are stored as ordinary files containing the original link-target bytes. The manifest retains mode 120000, and the catalog labels them link-target. They are not followed or executed. Executable source modes are recorded, but archived support code is never used as part of Atlas verification.

The full upstream Git history is not copied. Source-history links lead to the original repository. This snapshot may include historical variants as distinct files; the compare command compares only the two explicitly selected documents.

## Evidence labels

- **Source identity verified:** local bytes match the pinned upstream blob and generated metadata. This is checked by `python atlas.py verify`.
- **Upstream-reported content:** prompt origin, model name, capture label, and upstream descriptive claims. Atlas has not independently authenticated these against a provider's live service.
- **Path-inferred metadata:** provider folder, artifact kind, readable title, and date found in a filename. These are navigation aids, not provenance proof.
- **Original Atlas material:** root tools, tests, generated catalog presentation, banner, and original docs, developed with AI assistance for Code-R-Love.

A source commit date is not a capture date. `filenameDate` means only that a valid YYYY-MM-DD or YYYY_MM_DD date appears in the filename. Identical-byte groups do not imply semantic equivalence or independent corroboration.

## Licenses and attribution

The upstream root license is CC0-1.0 and is preserved unmodified in [archive/LICENSE](../archive/LICENSE). Nested licenses and notices are retained in their original paths. Original Atlas tools and documentation use [MIT](../LICENSE). No provider endorsement or third-party rights clearance is asserted. The original README, including its own citations and claims, is preserved as source material in [archive/README.md](../archive/README.md).

## Adding or updating sources

New sources need an explicit source URL, a pinned revision or dated capture, applicable notices, and a reviewable explanation. Do not add credentials, private conversations, personal account exports, or instructions for extracting material from live services. Version 1.1 adds curated selections from seven further public repositories; the primary snapshot remains complete and unchanged.

The scheduled upstream watcher is read-only and checks every registered source. A newer source commit does not automatically replace published data. A maintainer reviews the selection and full SHA, checks identities, regenerates metadata, and reviews a diff before publication. Existing local snapshots are backed up before replacement. See [MAINTAINING.md](MAINTAINING.md).

## Additional collections in 1.1

The registry is [sources/collections.json](../sources/collections.json). The reviewed selection is [sources/additions-plan.json](../sources/additions-plan.json). Files live under collections/SOURCE_ID/ with original relative paths; catalog identifiers use a virtual Sources/SOURCE_ID/ prefix so existing IDs remain stable.

| Source | Provenance | Selected material | Preserved terms |
| --- | --- | --- | --- |
| x1xhlol/system-prompts-and-models-of-ai-tools | community-capture | Text prompts and JSON tool definitions | GPL-3.0 |
| openai/codex | project-published | Markdown instructions/templates and notices | Apache-2.0 |
| cline/cline | project-published | Prompt string/builder source modules, root and package notices | Apache-2.0 |
| Aider-AI/aider | project-published | Coder, chat, and watch prompt modules | Apache-2.0 |
| aaif-goose/goose | project-published | System, subagent, compaction, and related templates | Apache-2.0 |
| continuedev/continue | project-published | Chat/edit templates and system-message source | Apache-2.0 |
| google-gemini/gemini-cli | project-published | Core prompt/snippet source modules | Apache-2.0 |

These are selected files, not complete source-tree mirrors. Project-published does not mean a static file is the complete rendered runtime prompt. No selected module is executed by Atlas. Every file records its source ID, repository, source type, license label, original path, original blob identity, and commit-pinned URL. License notices are separate indexed files and do not count as added prompt/template/tool files.

Collections retain their own notices; Atlas does not replace GPL-3.0 or Apache-2.0 terms with MIT. Complete unmodified selected files and pinned original repositories are supplied. Original Atlas tooling is separate. Review preserved terms before redistributing exports. No provider endorsement or third-party rights-clearance claim is made.

See [notices](../catalog/SOURCES.md), the [additions directory](../catalog/NEW_SOURCES.md), and [coverage report](../catalog/COVERAGE.md). New-content counts compare exact bytes against the primary snapshot and across additions; they do not establish semantic novelty or better model output.
