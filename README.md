# Evergreen: Research Archaeology

**Raised, Not Rented — preserve the source, the test, the result, and the limits of the claim.**

This repository makes the **September 1, 2026 Evergreen Archaeology Evidence
Packet** browsable and verifiable on GitHub. It preserves the uploaded ZIP and
all 67 expanded files, including the original recovery report, source packages,
recorded results, manifests, and unfinished retrievals.

The packet contains **41 indexed source files/packages**, **14 claim records**,
and **11 open recovery items**. The added reading views are generated directly
from its JSON. Original wording, formal statuses, archaeological dispositions,
and recorded limitations remain intact.

Research program: **Raised, Not Rented**. Prepared for **Rusty Williams McMurray**.

## Start reading

| Question | Start here |
| --- | --- |
| What did the first recovery pass establish? | [Original recovery report](packet/Evergreen_Archaeology_First_Recovery_2026-09-01.md) |
| What does each claim actually say? | [Claim index](docs/CLAIMS.md), with a full page for each record |
| Where are the recovered source files? | [Source catalog](docs/SOURCES.md) |
| What remains unfinished? | [Recovery queue](docs/RECOVERY_QUEUE.md) |
| What is inside the original ZIP packages? | [Nested-package contents](docs/ARCHIVES.md) |
| What was checked during repository assembly? | [Validation record](docs/VALIDATION.md) |
| How should this archive be cited? | [Citation metadata](CITATION.cff) |
| Which code is safe to run? | [Security policy](SECURITY.md) |
| How do I publish or mirror this repository? | [START_HERE.md](START_HERE.md) |

## Check the evidence

Use **Python 3.12 or newer** from the repository directory. The integrity tools,
tests, and two frozen v0.1 replays use the standard library; no package
installation or API key is required.

```bash
python verify_repository.py
python tools/build_indexes.py --check
python -m unittest discover -s tests -v
```

These commands verify archive/copy preservation, generated reading views, and
the integrity checker's response to altered, missing, or injected evidence.
They do not execute historical experiments.

To run the packet's original checker and repeat its two frozen v0.1 experiments:

```bash
python -I packet/verify_packet.py --replay
```

The replay uses a temporary directory and leaves the original sources and
results untouched. The expected result files are:

| Frozen experiment | Recorded verdict | Repository-assembly replay |
| --- | --- | --- |
| Genesis-to-Palette core v0.1 | `PASS` | Byte-identical to the archived JSON |
| Genesis-to-Palette adversarial battery | `WOUNDED` | Byte-identical to the archived JSON |

Both processes exit 0. That exit status reports successful execution; the
adversarial research verdict remains `WOUNDED`.

The local replay used Python **3.12.13** on Linux. It is an **informed archival
replay**, with prior access to the evidence and its interpretation. The captured
output is in [validation/](validation/README.md).

## Preserve the claim boundaries

The September 1 report is a first recovery pass. It records both surviving
observations and explicit failures. This repository retains that distinction:

- Original formal statuses and later archaeological dispositions remain separate.
- Recovery hashes identify the recovered bytes; they do not prove composition
  dates, independent authorship, or preregistration timing.
- A green repository-integrity check means the evidence is preserved. Historical
  `FALSIFIED`, `WOUNDED`, `UNRESOLVED`, and provisional findings remain visible.
- The July v1 hard-testing package still lacks four files named in its historical
  manifest. Their contents have not been reconstructed.
- v0.2.2–v0.2.5 preregistration/amendment packages remain archival evidence.
  Repository assembly does not execute their proposed next steps or create a
  v0.2.6 amendment.

The [research-status guide](docs/RESEARCH_STATUS.md) explains how to read the
different kinds of evidence without upgrading a claim.

## Repository layout

| Path | Role |
| --- | --- |
| `archive/` | Exact uploaded ZIP, with only its outer filename normalized. |
| `packet/` | All 67 original ZIP entries, unchanged and in their original relative locations. |
| `packet/originals/` | Recovered originals, including the original nested ZIP packages. |
| `packet/extracted_text/` | Supplied convenience text extractions for PDF/DOCX sources. |
| `packet/checks/` | Checks and replay records already present in the September 1 packet. |
| `docs/` | Reading indexes and repository documentation added during assembly. |
| `provenance/` | New assembly manifest and an explanation of the integrity layers. |
| `validation/` | Checks performed while assembling this repository on September 2. |
| `tests/` | Seven focused tests of the added integrity checker. |
| `.github/workflows/verify.yml` | Automatic byte/index verification and an optional frozen-replay job. |
| `CITATION.cff` | Citation metadata, rendered by GitHub’s **Cite this repository** control. |
| `SECURITY.md` | Execution boundary for preserved evidence and vulnerability reporting. |

The supplied cache and download remnants stay inside `packet/` because they
belong to the packet's original hashed inventory. The repository tools do not
execute the preserved cached bytecode. [Provenance notes](provenance/README.md)
explain the original packet's 66-entry manifest and the new 67-file inventory.

## GitHub validation

Pushes and pull requests run preservation checks, index checks, and the seven
integrity tests. The frozen replay is available through **Actions → Verify
Evergreen evidence → Run workflow**, with `replay_frozen_v01` selected. Its
research verdicts are preserved rather than collapsed into a single scientific
pass/fail label.

GitHub-hosted jobs have not run during this local assembly. No release tags or
historical commits have been fabricated.

## License and updates

The Business Source License 1.1 (licensor Soulshine, Change Date 2030-12-25, then
Apache License, Version 2.0) covers the material added when this repository was
assembled: `verify_repository.py`, `tools/`, `tests/`, the generated reading
views under `docs/`, and `.github/workflows/verify.yml`. See [LICENSE](LICENSE)
and [NOTICE](NOTICE). Copies published before 2026-12-25 remain available under
Apache-2.0 as published.

The Business Source License is **not** asserted over the preserved evidence in `archive/` and
`packet/`. Those bytes are reproduced as recovered and carry whatever notices
they arrived with. Where an original artifact states its own terms, those terms
govern it. Where an original states none, none has been added — recovery is not
a relicensing event.

Licensing says nothing about research status. A licensed repository
still contains `FALSIFIED`, `WOUNDED`, and `UNRESOLVED` findings, and they stay
that way.

Scope detail: [LICENSE_STATUS.md](LICENSE_STATUS.md).

When citing the archive, identify the exact release or commit you consulted.
GitHub renders the supplied [citation metadata](CITATION.cff) through its
**Cite this repository** control.

For new recoveries or corrections, keep the September 1 evidence intact and
record the new source, date, hash, and supporting result separately. See
[CONTRIBUTING.md](CONTRIBUTING.md).
