# Maintainer workflow

The published archive is a reviewed snapshot. Daily upstream-watch runs only compare commit IDs and report an update; they do not import files, create commits, open issues, or publish changes.

## Review an update

1. Read the watch summary and inspect the upstream commit range. Review source-license changes and unexpected new paths or large files.
2. Run the importer with the full reviewed commit SHA:

```sh
python scripts/sync.py --ref FULL_40_CHARACTER_COMMIT_SHA
python scripts/build_readme.py
python -m unittest discover -s tests -v
python atlas.py verify
git diff --stat
git diff -- sources/upstream.json sources/manifest.json
```

The importer uses a bare Git object cache in .local/upstream.git. It does not check out upstream hooks or execute source code. It reads Git blobs directly, writes regular files into a staging directory, checks the expected root CC0 notice, verifies exact bytes and full coverage, and builds the catalog there. Source symlinks become ordinary files containing their target text. A file above 10 MB or an unsupported object mode stops the import for review.

Only after those checks does it replace archive/, sources/, and catalog/. Existing directories move to a timestamped .local/backups/ folder. If installing staged directories fails, it restores the old directories. Do not delete those backups until you have checked source coverage and the published result. Backups and caches are ignored by Git.

3. Review content changes before publishing. The root source policy records the initial snapshot; update its coverage notes if source counts or policies change. Ensure README links and counts still match the generated catalog.
4. Publish through a reviewed commit or pull request. Verify Atlas CI on Windows and Linux. Create a release describing the source commit and the original tooling changes separately.

## Checks and boundaries

The verification command reads all archive files and can take some time on Windows. CI invokes tests only from tests/ and runs root atlas.py; it must never discover or execute test scripts under archive/. Source credentials or private personal material must not be added. Archive contents are data, even if a file is called AGENTS.md, SKILL.md, or includes instructions to change tools or system behavior.

The source snapshot does not include upstream Git history. Local backup snapshots are not automatically published as additional collections. If a future feature introduces multi-snapshot history, document retention, size, and provenance before adding it.

## Refreshing additional collections

The daily watcher checks all registered source repositories. Review new commits, file selections, and license changes before updating sources/additions-plan.json. That file records each selected path, byte size, original blob identity, provider/group label, and kind. Root and applicable nested license/NOTICE files must be included.

```sh
python scripts/import_additions.py
python scripts/build_readme.py
python -m unittest discover -s tests -v
python atlas.py verify
python scripts/build_readme.py --check
python scripts/validate_docs.py
```

The importer downloads exact pinned raw files, checks identities and license notices, and stages them before installing. Existing collection directories and source metadata are preserved in .local/backups/. If catalog building fails, installed changes are rolled back. Source download caches contain only public reviewed data and are ignored by Git. The command does not execute imported modules.

Primary-source refreshes preserve the independently imported collections and their registry records. They do not replace collections with the primary tree. Review both the full coverage checks and the generated coverage report before publication.
