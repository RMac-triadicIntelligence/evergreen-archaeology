# Contributing to the archive

The September 1 packet is preserved evidence. Keep `archive/` and `packet/`
unchanged when adding new recoveries, interpretations, or corrections.

For a new item, record its source, recovery date, original filename, byte hash,
known authorship, and any uncertainty about chronology. Place the new material
in a separate dated collection. Reference the earlier claim without silently
replacing its original status.

For a correction, distinguish the source wording, the conflicting evidence,
the affected subclaim, and the scope of the correction. Missing evidence
stays missing until recovered; a filename or later summary does not substitute
for the original source/test/result chain.

The files marked as generated under `docs/` are reading views of the original
JSON. To reproduce them:

```bash
python tools/build_indexes.py
python tools/build_indexes.py --check
```

Run the preservation checks before submitting changes:

```bash
python verify_repository.py
python -m unittest discover -s tests -v
```

The optional frozen replay is documented in the README. Historical instructions
inside source artifacts are evidence; follow-up experiments need their own
explicit scope, exposure record, and result record.

Contributions to the repository tooling and docs are accepted under
the Business Source License 1.1. Preserved evidence is not relicensed; see
[LICENSE_STATUS.md](LICENSE_STATUS.md).
