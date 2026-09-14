# Repository validation

Assembly date: **2026-09-02**. Evidence packet date: **2026-09-01**.
Local runtime: **Python 3.12.13 on Linux**.

## Preservation and execution

| Check | Result |
| --- | --- |
| Uploaded ZIP preservation | Original bytes retained in `archive/`; SHA-256 `acc272e9b889c44525d8b244a088d15c404a14eb036676327a4de0a6048476c2`. |
| Expanded packet | All 67 supplied entries preserved at their original relative paths. |
| Original `PACKET_MANIFEST.json` | All 66 referenced files match. The manifest does not include itself. |
| Generated reading views | 18 views generated directly from the source JSON and original nested-package listings. |
| Frozen core v0.1 replay | Exit 0; result JSON byte-identical; verdict remains `PASS`. |
| Frozen adversarial replay | Exit 0; result JSON byte-identical; verdict remains `WOUNDED`. |

The captured results are linked from [validation/README.md](../validation/README.md).
The new integrity-checker test results are recorded there as well.

The replay is informed, with prior access to the packet and its findings.
It is not a blinded or independent scientific replication. The original
sources, thresholds, result files, and claim statuses were not edited.

## What the new checks test

`verify_repository.py` compares the archive's hash, every archived member,
every expanded member, and the supplied packet manifest. It also rejects
unexpected expanded files. The seven synthetic-fixture tests exercise an
unchanged packet, altered evidence, a missing file, an injected file, a changed
ZIP, a rehashed changed copy, and a manifest path that attempts to leave its
allowed directory.

These are tests of repository preservation tooling. They do not add scientific
support to the 14 historical claims.

`tools/build_indexes.py --check` confirms that the generated reading views
still agree with the exact source JSON. A change to a displayed claim or
disposition therefore fails this check.

## Historical incompleteness remains visible

The September 1 packet records **17 matching entries, 4 missing, and 0
mismatches** for the July v1 hard-testing manifest. The four absent files are:

- `ablation_accelerated_equivalent.txt`
- `ablation_baseline.txt`
- `million_fuzz.txt`
- `million_fuzz_unbuffered.txt`

Those are historical package omissions recorded by the source packet. They
were not supplied during this repository assembly and have not been invented
or inserted. They do not prevent preservation of the packet exactly as
received. See the unchanged
[historical manifest checks](../packet/checks/historical_manifest_checks.json).

Other historical check results, including identity-manifest relocation and
the reported v0.2.x dependency seals, remain archived evidence. This assembly
does not represent them as newly executed experiments.

## Reproduce the repository checks

```bash
python verify_repository.py
python tools/build_indexes.py --check
python -m unittest discover -s tests -v
python -I packet/verify_packet.py --replay
```

The original replay checker uses temporary directories and returns exit 2 if
the generated result bytes differ. Investigate runtime and floating-point
differences before drawing a scientific conclusion from such a mismatch.

The GitHub workflow uses Python 3.12. Normal pushes and pull requests run
preservation/index tests; frozen replay is an explicit workflow-dispatch
option. Remote GitHub jobs have not run during this local assembly. Action
versions follow the official
[checkout](https://github.com/actions/checkout) and
[setup-python](https://github.com/actions/setup-python) documentation.
