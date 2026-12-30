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

New sources need an explicit source URL, a pinned revision or dated capture, applicable notices, and a reviewable explanation. Do not add credentials, private conversations, personal account exports, or instructions for extracting material from live services. The initial project imports only this public, pinned source collection.

The scheduled upstream watcher is read-only. A newer upstream commit does not automatically replace the published archive. A maintainer reviews the source and imports a full SHA, checks coverage and identities, regenerates metadata, and reviews a diff before publication. Existing local snapshots are backed up before replacement. See [MAINTAINING.md](MAINTAINING.md).
