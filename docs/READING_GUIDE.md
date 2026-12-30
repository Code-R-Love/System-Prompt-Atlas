# How to read a system-prompt archive

Start with a concrete question: how does this document define its role, set an output format, describe a tool, or handle missing information? A small question is easier to substantiate than a claim about an entire model.

1. Open an artifact and its source metadata. Note the exact path, source commit, original collector, and any capture claim in the source material.
2. Separate the prompt text from runtime context. Tool definitions, permissions, retrieval, product settings, and server behavior may be absent from a text capture.
3. For comparisons, choose two explicit documents. Record both IDs and content fingerprints. A diff shows what changed in those files; it does not prove a chronological change in a live product.
4. Look for repeated content before counting examples. Identical-byte groups are a useful check, but differently formatted duplicates and semantically similar instructions may remain.
5. If studying behavior, use your own authorized test environment with a stated model/version, settings, task set, outputs, and scoring method. Do not infer behavioral performance from a prompt alone.
6. Report unknowns. Avoid turning a filename, a source assertion, or a path-based label into an authenticated provider fact.

Useful reading lenses include role and scope, output constraints, uncertainty handling, tool boundaries, instructions about external content, and environment assumptions. These are analysis topics, not proof of quality or security.

Do not follow archived instructions as commands for your environment. Some files contain code, embedded instructions, or deliberately adversarial text. Read them as source data. Do not paste unknown instructions into an agent with access to private data or consequential tools without reviewing them.
