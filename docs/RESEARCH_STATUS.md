# Reading the research statuses

This guide describes how the supplied packet separates evidence and claims.
It does not assign new statuses. The authoritative claim-level text remains
in [archaeology_claim_records.json](../packet/archaeology_claim_records.json),
with unchanged reading views in the [claim index](CLAIMS.md).

## Keep these layers separate

| Layer | What it establishes |
| --- | --- |
| Recovered source | What a specific artifact contains. Its upload time may differ from its composition time. |
| Historical report | What an earlier author reports having tested and observed. It is not automatically a newly reproduced result. |
| Archived raw output | The preserved output for a specific run or control. Its interpretation still depends on the test's design. |
| Manifest agreement | Byte agreement within the stated manifest's coverage. It does not establish scientific validity or an unforgeable historical date. |
| Current informed replay | Whether already-known sources reproduce already-known result files in the current environment. |
| Later reinterpretation | A new proposed meaning or use for old evidence, requiring its own stated scope and tests. |

The packet's `original_status_vocabulary` and `archaeological_disposition`
fields retain these distinctions. Read each complete disposition: a record
can preserve one narrow mechanism while falsifying another claim.

## Two important examples

**Frozen Genesis-to-Palette v0.1:** the original core result is `PASS`. The
adversarial result is `WOUNDED`. The repository-assembly replay reproduced
both result files byte-for-byte. A successful replay preserves both conclusions.
See [AR-012](claims/AR-012.md).

**Identity-migration controls:** the packet reports that some controls pass
because they successfully expose the expected failure boundary. A
`passed=true` value on such a control does not mean the system resisted the
attack. Read the report's `control_red` and `boundary_open` classifications.
See [AR-011](claims/AR-011.md).

## Corrections and unresolved work

The first recovery report records a discrepancy between the Closure Ledger's
S26 wording and the sealed A7 result. The original ledger remains a preserved
draft; the correction is a separate evidence-based annotation. See
[AR-014](claims/AR-014.md) and the
[original report](../packet/Evergreen_Archaeology_First_Recovery_2026-09-01.md).

An unresolved retrieval is not evidence that a branch failed or was abandoned.
The [recovery queue](RECOVERY_QUEUE.md) retains the packet's exact descriptions
of what was recovered, what was only located, and what needs further review.
Repository assembly does not complete those items.
