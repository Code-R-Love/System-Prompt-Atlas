# Find the right material

Choose a task or product first, then check the source type and source file. The catalog distinguishes **community-capture** from **project-published**. Project-published means the file is from that project's public repository; it does not prove a hosted product's exact runtime configuration.

| Goal | Start here | What you will find |
| --- | --- | --- |
| Read published coding-agent instruction templates | [Codex](../catalog/Codex.md) | Markdown templates, model instruction documents, review and permission fragments |
| Understand an editor agent's prompt construction | [Cline](../catalog/Cline.md) · [Aider](../catalog/Aider.md) · [Continue](../catalog/Continue.md) | Source modules containing prompt strings and builders; not pre-rendered system messages |
| Study a general-purpose open agent | [Goose](../catalog/Goose.md) | System, subagent, compaction, permission, and app-related templates |
| Inspect Gemini CLI's published instructions | [GeminiCLI](../catalog/GeminiCLI.md) | Project source modules plus separately labeled public captures |
| Explore web-app builder captures | [Lovable](../catalog/Lovable.md) · [Replit](../catalog/Replit.md) · [v0](../catalog/v0.md) · [Bolt](../catalog/Bolt.md) | Community-reported prompt/tool files from the additional collection |
| Compare coding-product captures | [Windsurf](../catalog/Windsurf.md) · [Cursor](../catalog/Cursor.md) · [DevinAI](../catalog/DevinAI.md) · [Kiro](../catalog/Kiro.md) | Explicitly sourced captures, with versions/dates as labeled by source |

## Filter by evidence, not just a product name

```sh
python atlas.py list --provenance project-published --kind prompt-document
python atlas.py list --collection aider --kind prompt-source
python atlas.py search "tool" --content --collection goose
python atlas.py list --provider GeminiCLI --json
```

Every artifact carries sourceId, sourceRepository, sourceType, sourceLicense, and sourcePath. `show ID --source` also gives an immutable source URL. A group may include both project-published templates and community captures; use --provenance to separate them.

## Use a fragment correctly

A `.py` or `.ts` prompt-source file can contain several messages, imports, conditional instructions, and runtime placeholders. Read its assembly logic in the pinned source project rather than treating the whole module as a copy-ready system message. Atlas never executes those modules. Markdown templates may also contain variables that the original application fills at runtime.

## Check the additional coverage

The [coverage report](../catalog/COVERAGE.md) counts distinct bytes absent from the primary archive. The [new-source directory](../catalog/NEW_SOURCES.md) lists every selected file, including notices. Semantic duplicates can remain even when bytes differ. No model-output benchmark, popularity prediction, or performance ranking is implied by a larger collection.
