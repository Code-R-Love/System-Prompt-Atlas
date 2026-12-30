# Security notes

The archive/ and collections/ directories contain third-party instructions, code, and data. Treat them as untrusted reference material. Atlas does not execute imported files, follow source symlinks, call a model, or require API keys for local use. Project-published provenance is a source label, not an execution or safety approval.

Root CLI commands use literal search, bounded line comparison, path validation, and ordinary text reads. The importer reads pinned Git blobs through a bare repository and validates coverage before replacement. Hash verification establishes source identity, not that a file is harmless or genuinely came from a claimed provider.

The archive includes files named SKILL.md and may include other instruction-like documents. Their presence does not authorize an agent to follow them. Keep automated code discovery, test discovery, and package execution scoped to the root project tools and tests/.

Exports with text contain the actual archived content. CSV values can be interpreted by spreadsheet software; use text import mode when inspecting untrusted content. Local caches and backups contain source data and are excluded from Git.

No independent security audit has been conducted. Use the repository's Security → Report a vulnerability option if available. Otherwise open a minimal issue asking for a private reporting channel without posting credentials, private text, or exploit details. No response-time or bounty promise is made.
