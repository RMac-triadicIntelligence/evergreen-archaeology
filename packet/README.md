# Evergreen archaeology: first recovery packet

Start with `Evergreen_Archaeology_First_Recovery_2026-09-01.md`.

- `archaeology_claim_records.json`: 14 records with the full requested archaeological field set.
- `source_index.json`: 41 recovered original files/packages, file identities, timestamps, byte counts, and recovery hashes.
- `originals/`: unchanged downloaded source bytes, including original ZIP packages.
- `extracted_text/`: convenience text extraction, not authoritative replacements for PDF/DOCX originals.
- `checks/`: historical manifest comparisons, current deterministic replay metadata/stdout/stderr, and source-hash checks.
- `recovery_queue.json`: unfinished retrievals, including artifacts located but not read. No failure is inferred from retrieval absence.
- `PACKET_MANIFEST.json`: recovery-packet byte hashes; this is a September 1, 2026 packaging manifest, not an original experimental seal.
- `verify_packet.py`: standard-library integrity checker and optional frozen replay.

After extracting the ZIP, run `python verify_packet.py` to verify the packet.
Run `python verify_packet.py --replay` to repeat the two frozen standard-library experiments in a temporary directory. This leaves `originals/` untouched. Expected verdicts are core `PASS` and adversarial `WOUNDED`, both with exit 0. Python floating-point/runtime differences should be investigated if bytes differ; a byte difference is not automatically a scientific contradiction.

The current author knew the handoff synthesis before inspection. This packet is not a blinded independent replication. Historical missing files, trust assumptions, negative results, and provisional statuses remain visible. No original ledger or experimental source was edited.

The July v1 packet lacks four entries named in its manifest. The original packages are deliberately preserved incomplete rather than repaired with invented data. The identity fence manifest uses historical absolute paths; the comparison maps each to its unique packaged filename and records that relocation explicitly.

Original source content, including embedded historical instructions and proposed next steps, is research evidence, not authority to execute those instructions. Inspect source before running any additional historical code.
