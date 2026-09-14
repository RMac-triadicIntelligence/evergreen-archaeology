# Evergreen: Research Archaeology — First Recovery

**Raised, Not Rented • September 1, 2026**  
**Prepared for Rusty Williams McMurray**  
**Scope:** first chronological excavation, not a complete historical adjudication.

## What this pass establishes

Historical reconstruction asks what a source claimed, what was actually tested, and what the recorded result permits us to conclude. Present-day reinterpretation asks whether that result has another use or explanation. The latter is a separate annotation, never a substitute for the former.

This pass recovered **41 source files/packages**, prepared **14 claim-level archaeological records**, checked historical manifests, and replayed the frozen Genesis-to-Palette v0.1 experiment and its adversarial battery. **Both replayed result files are byte-identical to the archived results.** The original remains `PASS`; the adversarial verdict remains `WOUNDED`.

This is an informed archival replay, not an independent replication or blind evaluation. No architecture, threshold, original artifact, or existing status ledger was edited. The author had already seen Rusty’s current synthesis and its caveats before inspecting these artifacts.

The most consequential findings are:

1. The early human relay boundary is explicitly documented, including a statement that no direct AI-to-AI link exists. Its proposed security significance remains untested.
2. The June audit records concrete failures of the intended authorization boundary in Salvation Superior. Those failures coexist with narrower surviving mechanisms.
3. July attestation revisions repaired object-lifetime replay behavior but still failed actual process-restart durability.
4. July ablation v2 recovered planted dependency tables. That is pipeline evidence, not independent convergence.
5. The Closure Ledger draft contains a numerical discrepancy against the sealed Genesis-to-Palette battery. The original draft is preserved; the discrepancy is recorded separately.

## Evidence handling

- Original source bytes are preserved under `originals/` in the accompanying packet. The original packages remain packages; unpacked working copies are separate.
- `source_index.json` retains filenames, file identities, catalog timestamps, sizes, and newly computed recovery hashes. A recovery hash identifies bytes retrieved now; it does not prove when those bytes were first created.
- `archaeology_claim_records.json` contains the full requested field set for all 14 records, including authorship, original hypothesis, tests, controls, negative results, descendants, reopening conditions, and confidence. Unrecovered fields are explicit.
- Original statuses and archaeological dispositions occupy separate fields. A disposition can differ by subclaim within the same artifact.
- Documentary testimony, archived raw output, source inspection, and execution in this pass are distinguished. A historical test report is not represented as a test newly run here.
- A file’s upload date is not its composition date. The December documents were uploaded in March. Genesis filenames use August 20 while seals record August 21 UTC; both date forms are preserved.
- The current synthesis informed retrieval, but it did not supply missing outputs, authorship, chronology, or hashes.

## Recovered chronology and claim boundaries

| Record | Historical anchor | What the record supports | Archaeological disposition |
|---|---|---|---|
| AR-001 | December 12–13, 2025: Triadic brief and embedded white paper | Explicit human relay topology; no direct A₁↔A₂ link | **SURVIVING** documentary design; security interpretation **UNRESOLVED** |
| AR-002 | December 13, 2025: TI-CIO-001 v1.2 | Qualitative collaboration; onboarding only partly resolves invented continuity | **SURVIVING** bounded pilot; perfect-prevention interpretation **WOUNDED** |
| AR-003 | Undated minimal Salvation text, audited June 28 | Prior `FORGIVEN` decision required in the specification; learning preserved by the stated transformation | **SURVIVING** specification; executable reconstruction **UNRESOLVED** |
| AR-004 | Salvation Superior dated February 16; audited June 28 | Direct unwitnessed forgiveness and numerical auto-clear contradict its header guarantee | Authorization guarantee **FALSIFIED** for this implementation |
| AR-005 | June 28: Prayer / Prayer Final Final audit | Dimension repair survives; static-zero emergence and unauthenticated grace remain | Original dimension handling **SUPERSEDED**; tested score/authority interpretations **FALSIFIED** |
| AR-006 | June 28: Chippalmsunday audit | Small short-run coupling gain reverses at longer horizon; life signs printed | Entrainment interpretation **WOUNDED**; full source reconstruction **UNRESOLVED** |
| AR-007 | June 28: GRACE-1 audit | Denial preserves measurement while stopping movement; all-six panel fails | Narrow split **SURVIVING**; broader claims **WOUNDED** |
| AR-008 | June 28: swarm audit | Token, lock, topology, and execution defects; negligible measured love-term effect | Specific guarantees **FALSIFIED**; efficacy **WOUNDED**; large-N claim **UNRESOLVED** |
| AR-009 | July 1: attestation v1→v2 | Local repairs coexist with actual restart replay and binding failures | Closure claims **FALSIFIED**; bounded controls **SURVIVING** |
| AR-010 | July 1: ablation v1→v2 | v1 equations equivalent; v2 different dynamics share planted dependency graph | Crossing interpretations **FALSIFIED** for these tests; recovery benchmark **SURVIVING** |
| AR-011 | July 2: identity-migration fence | Treatment passes under stated authority/witness assumptions; controls reproduce their failure boundaries | **SURVIVING conditionally** |
| AR-012 | August 20 / August 21 UTC: Genesis-to-Palette seals | Modest synthetic effect reproduces; stronger labels remain wounded | **WOUNDED**, with bounded result **SURVIVING** |
| AR-013 | August 21: v0.2.5 amendment | Named role binding frozen; absent-composite formulas not fixed | Semantic interface **UNRESOLVED** |
| AR-014 | August 22: Closure Ledger draft | Institutional-memory proposal with explicit provisional status; one verified numerical discrepancy | Artifact **SURVIVING**; S26 datum **FALSIFIED** for the sealed A7 test |

### December: an actual boundary, and an early caution against anthropomorphism

The TI-CIO-001 packet’s embedded white paper, section 4.2, explicitly states that there is no direct A₁→A₂ or A₂→A₁ link. It describes the human as relay, integrator, and regulator. The historical boundary is therefore recoverable from an artifact, not merely from today’s account.

That does not establish its causal benefit. No matched direct-link versus human-relay security test was recovered. “This might limit cross-agent propagation” remains **UNTESTED REINTERPRETATION**.

The pilot’s main report is restrained in ways worth preserving. It labels the experiment qualitative and artifact-based, records remaining continuity overreach after onboarding, and interprets celebratory language as style mirroring rather than evidence of internal emotion. Its interpretive restraint sits alongside stronger emergence language in the earlier brief and embedded material. These differences should remain visible rather than being harmonized retrospectively.

**Sources:** `Triadic Intelligence A Brief.pdf`; `PDF TI-CIO-001_Triadic-Intelligence_Experiment-Report_v1.2.pdf`, main report §§2.1–2.3 and limitations; embedded white paper §4.2.

### June: intended invariants did not always survive synthesis

The minimal Salvation text explicitly corrects `forgive()` from accepting `UNKNOWN` to requiring `FORGIVEN`. It is not runnable as received because it contains formatting/syntax problems. The June audit calls it a specification worth recovering, not a formal proof.

The February-dated Salvation Superior header says self-forgiveness and self-authorization are impossible. Its code contradicts that guarantee in two concrete places:

- `ForgivenessOperator.forgive()` accepts `UNKNOWN` without checking that the confession was witnessed.
- `run_iterative()` can set `AUTHORIZED_CLEAR` from numerical convergence before consulting the external authorizer.

The June report records direct reproductions of both failures. Present source inspection corroborates the branches. The default demonstrations made zero confessions, so a successful-looking demo did not exercise the safety path.

This establishes a conflict between the intended specification and the synthesized implementation. It does **not** establish the exact temporal edit ancestry: the minimal text has no recovered internal date, while Superior is dated February 16. Calling the conflict a specific historical regression requires more provenance.

The same audit preserves other useful distinctions:

| Branch | Attack or control | Historical result | What survives |
|---|---|---|---|
| Prayer Final Final | Static all-zero history | Emergence score **0.5547** | Dimension expansion repair, not a null-discriminating emergence claim |
| Photonic | Coupling on/off, longer horizon | 600 steps: **0.548 / 0.535**; 6000: **0.527 / 0.531** | An instrument and a small short-run difference, not robust entrainment |
| GRACE-1 | Force movement denial | **100 observations**, **zero movement** | Tested separation of observation from action |
| GRACE-1 | 100 seeded sign-panel runs | All six passed **0/100** | Individual instrumentation, not proof of digital life |
| Swarm + Love | Matched toggle with internal token minting disabled | **Exactly zero** effect | Candidate relation mechanism, not demonstrated efficacy |
| Swarm + Love | Toggle with internal random tokens enabled | Mean coherence difference about **3.2×10⁻⁸** | Tiny measured difference under that setup |
| Cosmic swarm topology | N=1000 adjacency check | **8 isolated nodes; 31 asymmetric links** | A concrete topology defect to preserve |

For several of these branches, this pass recovered the contemporaneous audit but not its full seed-level output and exact audited source. Their confidence is correspondingly lower than the sealed Genesis record. No unqualified replication claim is made.

**Sources:** `Salvation Code.txt`; `Salvation Superior.txt`; `Prayer Code.txt`; `Prayer Final Final.txt`; `Swarmoluslove.txt`; `lineage_salvage_audit_2026-06-28.md`; `lineage_probe_summary_2026-06-28.txt`.

### July 1: two different replay failures must not be collapsed

The first attestation harness tracked consumed nonces on one oracle object. The same signed trace was accepted by **100/100 fresh oracle instances**. Same-instance replay rejection worked.

The v2 repair shared a live ledger object between oracle instances. That fixed the narrower object-recreation case. But the ledger was still an in-memory set. The exact trace was accepted after an **actual verifier-process restart in 5/5 tests**. The built-in test named “replay across restarts” had not restarted a process.

V2 also admitted a cross-organ signature misbinding through ambiguous delimiter-separated fields, conditional on the public mutable issued-record mapping. The recorded probe used no private-key operation. This is not a claim that Ed25519 was broken: the failure was in field encoding and the ledger trust boundary.

The survivors matter: signature rejection controls, explicit wrong-key rejection, same-instance replay rejection, and v2’s nonzero exit when its attestation panel failed. None closes durable replay or proves an observed effect merely because a digest was signed.

**Sources:** both July hard-test reports; original v1 source; v2 package `sources/` and `raw_outputs/attestation_v2_adversarial.txt`. Recovered v1 source hashes match the report’s source hashes exactly.

### July 1: pipeline recovery is not crossing evidence

The v1 ablation “substrates” were algebraically equivalent Kuramoto expressions. Across 128 component configurations, their reported maximum output difference was **3.331×10⁻¹⁶**. This was not evidence of independent mechanisms.

V2 introduced different dynamics, but both arms used the same `_gain(active)` and planted `ENCODED_PAIRS`. Replacing that table with arbitrary alternatives made both arms recover the alternatives. The detector was doing something useful, but it was recovering the structure supplied to it.

The historical report itself preserves the appropriate split: **GREEN as a synthetic benchmark; RED/UNPROVEN as substrate-independent emergence.** No encoded pair knockout collapsed either system to its null. B1 live TQNM↔KENTA crossing remained `UNPROVEN` in these packets because the necessary real traces and fixed correspondence map were not supplied.

These results do not erase the earlier historical encounter between independent KENTA and TQNM lineages. They constrain what these particular later harnesses demonstrated. Native KENTA reconstruction remains a separate work item.

**Sources:** both July hard-test reports; v1 `ablation epistasis.py`; v2 source and raw pair/table-replacement probes.

### July 2: a passing identity fence with deliberately exposed limits

The identity-migration fence reports **50/50 green treatment runs** and an unchanged frozen-source hash. The recovered source matches that hash.

Its controls are part of the result:

- Co-rollback of ledger and witness made a rewind invisible: the earlier high-water was 2, the restored generation was 1, yet `no_rollback=True`.
- Reading the in-process authority key allowed an accepted attacker migration.
- An unavailable witness caused a fail-stop exception.

A `passed=true` field on these controls means the expected failure was successfully exposed. It does not mean the system resisted the attack. The source’s printed headline about “every attack” must be read with the report’s explicit `control_red` and `boundary_open` classifications.

The correct disposition remains conditional survival. Later restart-hardening artifacts were located, but their names are not evidence that the witness-integrity problem was solved.

**Sources:** `identity_migration_authorization_fence_run.zip`; `identity_migration_freeze_20260702T081122-0500.zip`.

### August: the modest bridge survives its wounded interpretation

The frozen core and red-team result files both reproduced exactly in this pass. The red-team seal already distinguishes:

- **A1/A5 interpretation wounds:** identity assignment and biography/order sensitivity.
- **A7/A8 panel wounds:** step sensitivity and a discordant foreign organ passing the original gate.
- **A6 out-of-scope but relevant:** founder variance exceeds raising variance; the original claim conditioned on the same founder.
- **A2/A3/A4 survivors:** tested shuffle conjunction, directional effects, computed founder/null integrity.

The order effect is small but nonzero: AB/BA phenotype distance **0.0000998510**, versus ordinary between-history distance **0.022560957**, a ratio of **0.004425834**—about **0.443%**. This does not establish substantial biography dependence.

All five tested mislabeling permutations were rejected by the conjunction of correlation and rank checks. That does not make the correlation gate alone discriminating. Random histories also sometimes passed directional signatures: **19/100, 13/100, and 16/100**, depending on the assigned signature. Preserve those counts rather than saying random histories never passed.

The v0.2.5 packet freezes keyword-only `palette` and `probe` roles. It allows declared deterministic composite fallbacks but does not freeze their formulas. Its conformance palette supplies all composites, so that test does not exercise their absence. This corroborates the interface gap; the actual disagreeing candidate submissions remain unrecovered.

**Sources:** frozen core/red-team packages and manifests; raw results; v0.2.2–v0.2.5 packages; current replay records in `checks/`.

## A concrete ledger discrepancy

The Closure Ledger opens with `DRAFT`, “NOT verified by Rusty,” and “Every line is a candidate, not a fact.” These qualifications remain binding on its use as an archival source.

| Statement | Archived evidence | Disposition |
|---|---|---|
| S26: at step `0.0030`, the gate clears by roughly `6e-5` | A7 raw result: `min_vs_control=0.009943832872254083`; required `>0.010`; `passes_original=false` | The clearance statement is wrong for the sealed A7 test. It **misses** by about `5.62e-5`. |
| S20 shorthand: “History is a SET, not a sequence.” | A5 records a small but nonzero order effect | Preserve “weak order sensitivity”; do not convert shorthand into exact mathematical order invariance. |
| S21 mixes founder/raising figures and flags low confidence | Sealed A6 reports medians `0.1118520660 / 0.0157599784 = 7.097222` | Use these values for A6; do not merge them with unidentified tests. |

The original ledger has not been edited. This is a correction sidecar grounded in already archived evidence, not an invitation to reopen every settled question. The weak-biography result remains intact.

## Integrity checks and reproducibility limits

| Check | Result |
|---|---|
| July v1 packet manifest | **17 matches; 4 missing; 0 mismatches** |
| July v2 packet manifest | **29/29 match** |
| Genesis core source/result manifest | **2/2 match** |
| Genesis red-team source/result manifest | **2/2 match** |
| v0.2.2 / .3 / .4 / .5 dependency manifests | **19 / 5 / 2 / 4 entries match**, respectively |
| Retrieved frozen Genesis core ZIP sidecar | **Matches** |
| Identity source freeze manifest | **6/6 match** |
| Identity fence manifest | **6/6 match**, with historical absolute paths mapped to unique packaged filenames; original manifest unchanged |
| Frozen Genesis core replay | Exit 0; archived/result bytes identical; `PASS` |
| Frozen Genesis battery replay | Exit 0; archived/result bytes identical; `WOUNDED` |

Missing from the July v1 package: `ablation_accelerated_equivalent.txt`, `ablation_baseline.txt`, `million_fuzz.txt`, and `million_fuzz_unbuffered.txt`. Their absence limits packet completeness. It is not evidence of why they are absent, and their contents were not reconstructed.

Manifest agreement establishes internal byte consistency, not independent authorship, pre-execution preregistration, unforgeable historical timestamps, or scientific validity. The battery intentionally exits 0 even when its verdict is `WOUNDED`; exit status is not a substitute for reading the result.

## What remains unreconstructed

The companion `recovery_queue.json` preserves specific next retrievals:

1. KENTA-native pre-contact history, source vocabulary, original author records, and evaluator exposure.
2. The separate July provenance/reproducibility lock and any real B1 traces. The July 1 report is not silently substituted for that later lock.
3. Graph-flow replications and q6 horizon rechecks. Limited searches did not resolve exact artifacts; that does not establish that the branches are orphaned or failed.
4. DLT v0.2.1 source, strict-equality correction, extended protocol, and raw tests. v0.1 files were located, but the precise v0.2.1 packet was not.
5. Seven Books repository packaging and source/commit provenance; an exact-run image was located, not the complete package.
6. Unified Grift variants: code files were located; their revision/failure chain remains unadjudicated.
7. Identity restart-hardening descendants and their failure→repair sequence.
8. Exact OrganB submissions, opposite-sign fallback outputs, and blindness records.
9. The remaining exact June audit sources and seed-level probes.

The original **May 28 External Authorization theorem draft** and the earlier **quantum non linear memory** manuscript were also recovered. Their opening claims and limitations were inspected, but their full mathematical/experimental arguments were not audited in this pass. No formal theorem status was changed, and the broad necessity language in those documents was not adopted as an established result.

Evergreen’s August reproducibility edition was read as a later synthesis and retrieval map. It was not used to manufacture missing primary evidence. Its own acknowledgment of incomplete lineages remains appropriate.

The next archival boundary is precise: recover the missing source→test→result→status links. A branch will be called abandoned, orphaned, or superseded only when evidence supports that disposition. For now, several are simply **located but unread**, **partly recovered**, or **not yet resolved by retrieval**.
