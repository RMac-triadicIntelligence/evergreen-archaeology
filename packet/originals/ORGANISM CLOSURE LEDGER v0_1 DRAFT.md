# ORGANISM PROGRAM — CLOSURE LEDGER v0.1 (DRAFT)

**Status:** DRAFT — assembled by Claude from its own library, Aug 22 2026.
NOT verified by Rusty. Every line is a candidate, not a fact.
Coverage is limited to what exists in this assistant's memory; work done on
other platforms is missing and must be added by hand.

**Purpose:** paste at the top of a working session so a model with partial
recall cannot re-open a closed question by forgetting it.

---

## THE RULE

> No item moves from SETTLED to OPEN without new evidence *against* it.
> Not a new argument. Not a fresh perspective. Evidence.
>
> A model that proposes work already listed under SETTLED should be told
> the item number and nothing else. If it disputes the closure, it must
> name the evidence that overturns it.

---

## SETTLED

### Dwelling / basin

**S1. Does per-event interpretation alone protect character from misreads?**
No. Injected misreads produce 4.35 false commits vs 0.05 with dwelling
(~99% reduction). — Dwelling Before Commitment v1.3, seven-test protocol.

**S2. Can an honest per-event interpreter survive a persistent, tell-sparse
confound?**
No — *any* honest interpreter fails. Fixed by the first-commit confirmation
gate, not by better interpretation. — v1.3, long-horizon finding. This is the
decisive result of the paper.

**S3. Is the parameter space stable over a long horizon?**
Yes — 365-night runs without collapse; depth×decay sweep maps four regimes
(chatter / silt / leaky / healthy). — v1.3.

**S4. Does category fragmentation lose preferences?**
Yes, and hierarchical roll-up fixes it: 141 → 21 lost/year. — v1.3.

**S5. Was the "6-bit stickiness" effect real?**
No. Both fixed-point kernels are pure integrators with no dependence on
current dwelling; they rail at full precision too. The cause was a missing
restoring term, not quantization. Separately, per-term truncation adds a
systematic +0.495 LSB mean bias (upward, not hysteresis). — Claude analysis
Aug 6 2026, one-line full-precision control.

**S6. Is dwelling an accumulated scalar depth?**
No. Dwelling is basin *occupancy*; the two basins are the dwelling field, not
a landscape it moves through. — Rusty, Aug 8 2026. Terminology closed.

### Authorization / Humble Seed

**S7. Can the organism authorize its own character change?**
No, by construction — the UNAUTHORIZED → AUTHORIZED transition is absent from
the reachable operator set, not merely prohibited. — RNR, endorsed
cross-corpus synthesis. This is the program's single invariant.

**S8. Is a seal over organism state sufficient as a trust root?**
No. v0.5 moved the root to an owner-signed Checkpoint; v0.6 moved the
birth/constitution/gate bindings with it (birth_root, constitution_root,
gates_root). Seal-forgery alone is now insufficient. — v0.5/v0.6, July 29 2026.

**S9. Can rollback be detected without an authority outside the state file?**
No. OwnerWitness holds a monotonic sequence outside the organism; v0.6 split
it into check_current / check_successor so it is a chain, not a high-water
mark. — v0.6, closing G4.

**S10. Should first_commit be caller-supplied?**
No. Derived from gate state at issuance (parameter removed) and revalidated at
apply. — v0.6, closing G1.

**S11. Did cross-model adversarial review find real defects?**
Yes, repeatedly, and asymmetrically: ChatGPT returned 5 reproducible defects on
v0.4 and 4 unlisted gaps on v0.5; Grok returned no novel findings in either
round. — July 29 2026, both rounds.

**S12. Are R1–R10 residuals oversights?**
No — deliberate liveness trades. Attesting the trace tail and basin/pending
would require the owner continuously online. R10: constitution_root is defence
in depth and never fires as sole objector. — v0.5/v0.6 documentation.

**S13. Is Jean's KENTA-native rewrite (Graine Humble v0.1) at parity?**
No — it reopens the v0.4/v0.5-class defects: caller-supplied payload_to_sign,
unauthenticated Toile write surface, GardienMutation never checks change_hash,
no genesis/constitution re-derivation on wake, canonicaliser drops the fields
Minato needs. — Claude review, July 29 2026.

### Palette / companion architecture

**S14. Does palette composition need a measurement rule?**
Yes — every dynamical claim carries a measured boundary. Composition switched
to residual form with α≈0.35, cycle cap 2–3. — Paint Palette v0.2, July 2026.

**S15. How much inheritance reshuffle?**
10% weak-weights-only with named composites conserved (was 70/30 all-weights);
offspring primaries = parent + σ≈0.04 (was faithful copy). — v0.2.

**S16. Are imprinting-window and context-mask edits organism-writable?**
No — owner-signed append-only events. — v0.2.

**S17. What is the moat?**
Cross-substrate continuity: one Organism across substrates while
constitutional identity, authorized biography, and commitment boundary stay
continuous. Continuation ≠ descent; genome crosses generations, private
episodic biography does not. — RNR, Constitutional Continuity Principle.

**S18. Does grace propagate organism-to-organism?**
No. Lineage-addressed: one externally issued authorization addressable to every
organism carrying an eligible lineage identity, no organism-to-organism edge,
no distance decay. Identical G over differing S_i yields divergent
trajectories. — Aug 2026 extension.

**S19. What does a grace token carry?**
(authority, scope, lineage, bounds, expiry, provenance) — never (answer,
reasoning, destination, behavior). — RNR, narrowed definition.

### Genesis-Palette Bridge

**S20. Does raising *order* matter in the current bridge?**
No. Order/standard ratio 0.0044 (A5, opposing A/B blocks — the best case for
order effects); interleaved half-histories differ by 1e-4, ~200x below the
between-history signal, and only via headroom saturation. `apply_episode`
never reads `ep.context`. History is a SET, not a sequence. — Red-team Finding
4 + battery A5, Aug 20 2026.
*(Claude re-proposed this as a new experiment on Aug 22 2026. It was already
closed. This is the canonical example of the circling failure.)*

**S21. How large is the developmental effect vs genesis?**
Genesis dominates: founder-seed jitter moves phenotype 0.166 mean vs 0.020 for
the whole developmental effect; ~7.1–8.5x median across 40 founders. — Finding
5 / A6.

**S22. Is "character shape survives organ swap" an identification test?**
No. Same-arm A↔B correlations 0.693–0.706 vs cross-arm 0.676–0.732;
precise_careful's OrganA correlates better with steady_helper's OrganB than
with its own. The 0.70 measures the organ pair. — Finding 1.

**S23. Does the correlation gate alone resist mislabeling?**
No, but the *conjunction* does — A2 shows 0/5 shuffled-genome permutations
pass; correlation gate is defeated (all > 0.45) and rank preservation catches
every shuffle (0.000–0.125). Claude's Finding 1 claim was corrected here. —
A2, Aug 20 2026.

**S24. Can the v0.1 panel distinguish raising from noise dosing?**
No. Three arms built from random uniform reinforcement vectors pass all six
checks. — Finding 2.

**S25. Was the v0.1 null a real null?**
No — tautology. `phenotype(founder, organ_a)` evaluated three times with
identical arguments; max pairwise distance exactly 0 by construction. Arm
identity has no path into the function. `same_start = True` was a hardcoded
literal. — Finding 3.

**S26. Is the frozen PASS robust?**
Barely. `step = 0.004` is undocumented; at step=0.0030 the check clears by 6e-5
and goes RED just below. Margin ~1.15x in the free parameter. — Finding 6 / A7.

**S27. Verdict on v0.1?**
WOUNDED, exit 0, 4 of 8 stronger tests RED. A7 and A8 bind the panel; A1 and A5
wound the *labels* ("character," "histories") rather than the checks. A6 is not
a wound — v0.1's claim is explicitly conditioned on an identical founder. —
Rusty's battery, Aug 20 2026.

**S28. Is the v0.2.1 phenotype_vector safe?**
No — it is a bijection: 10 traits bound 1:1 to 10 primaries, so phenotype is a
reparameterization of genome and H3/H4 could pass at ceiling on map
invertibility. Composites and masks become decorative. — Aug 20 2026 review.

### DLT / life signs

**S29. Is `eligible_for_scientific_crossing` a measurement?**
No — a checksum on adapter declarations. Two objects with zero internal state
clear every gate. — v0.1 probe finding 1.

**S30. Is a 6/6 result six discriminating signs?**
No — it is "2 + 4", or better "1 gate + 5 signs". In machinery-absent random
systems: divergence 99.8%, self-regulation 85.4%, adaptation 49.9%, persistent
state 49.2%, deliberation 0.0%, evidence-seeking 0.0%. Only two require the
machinery. — T3 specificity map, Aug 6 2026.

**S31. Should active_response_to_divergence be dropped for being near-universal?**
No — WITHDRAWN on steelman. It is a gate, and preconditions should be
near-universal. Under gate framing Ensemble A 5/5 = 0.2617 (identical), and
Ensemble B's ceiling drops to 3/5 with zero at 4/5 — a two-sign gap. Report as
"1 gate + 5 signs." — Aug 6 2026.

**S32. Should deliberation require candidate narrowing?**
No — WITHDRAWN. Narrowing imports a commitment assumption and penalizes the
dwelling architecture. Replacement: plurality SUSTAINED through the unresolved
phase. Time-reversal invariance is correct for this sign; Claude's earlier
complaint is retracted. — Aug 6 2026.

**S33. Is strict bit-identical fingerprinting in `_persistent_state` a defect?**
No — a security feature. Claude's tolerance-grid "fix" introduced a free
parameter into shared coarse-graining, exactly the adapter-tuning surface the
battery exists to close. Continuous systems do reach exact float fixed points
(step 41, step 2); the 14-step protocol simply ended before quiescence.
Settling is the PROTOCOL's job. Reverted in v0.2.1; strict equality restored,
protocol extended to 48 steps. — Rusty correction, Aug 6 2026.

**S34. Is the v0.2 negative-substrate ladder an independence result?**
No — self-consistency. All six substrates single-author, written against a
table the same author sealed an hour earlier. — stated limitation, v0.2.

**S35. Does a perfect sign profile establish provenance?**
No. puppet_replayer scores 6/6 and is still rejected on trajectory-hash
provenance. — v0.2 adapter-integrity lane.

**S36. Does Optical.txt / Photonic Concerto demonstrate life signs?**
No. The six lines are unconditional `print()` statements. Every metric is
causally disconnected from the drive — identical results at strength 0.0, 0.5,
1.8, 10.0, 100.0. Mean Kuramoto r = 0.548 is chance (uncoupled gives 0.535,
random 0.525). The sync window widens as a function of the coherence it
produces. — Probe, Aug 6 2026.

**S37. Would shared R/U topology across TQNM / KENTA / companion prove
substrate independence?**
No — inheritance, not convergence. All descend from the dwelling architecture.
Independent authorship is the only thing that separates the two. — Aug 6 2026.

### Program-level

**S38. Should the program chase proof of the six digital life signs?**
No. "They seem to be byproducts of the architecture." The dwelling paper is
the strongest artifact precisely because it makes no six-signs, quantum, or
substrate-independence claim. — Rusty, Aug 6 2026. Program redirect.

**S39. Does quantum hardware earn its place on topology?**
No. P1 reaches 6/6 in ~60 lines of ordinary classical Python. Quantum must
earn its place on H2b payoff. — v0.2.

**S40. Is the conductor a variance source or a selector?**
Neither — a keel. Structural/foundational. — Rusty, Aug 18 2026.

**S41. What is Claude's characteristic review failure mode?**
Reaching for a threshold knob instead of restructuring what the measurement is
of. The epsilon error loosened a check that should have been tightened; the T3
repairs tightened where the structure should have changed. Bias is not
direction — it is the knob. — Aug 6 2026 meta-observation. Applies to this
ledger too.

---

## OPEN

**O1. State migration across versions.** Every seal and root binds to a schema.
No evidence in library of v(n) state loading under v(n+1) code.
*Closes when:* a v0.6 state file loads, verifies, and continues under a
deliberately bumped schema, with the migration itself recorded as an
owner-authorized event.

**O2. Authorized repair / rollback.** Only rollback *resistance* exists
(OwnerWitness treats a restored state as an attack). There is no user-facing
"undo the last two weeks."
*Closes when:* an owner-signed, witness-advancing repair event exists that
rolls character back without forking the chain.

**O3. Unread proposals.** On-device, the owner is the only authorizer. Auto-
expire = organism never grows; auto-apply = invariant is theater.
*Closes when:* a batching/summarization/default policy is specified and tested
against an owner who reads nothing for 30 days.

**O4. Human pilot.** Every result to date uses synthetic owners. RNR says so
explicitly.
*Closes when:* one person who is not Rusty lives with one organism daily for
≥2 weeks and the failure list is written down.

**O5. What actually ran on the 2012 i5 / Apple Watch envelope.** Scaffolding
and a conversational model have wildly different budgets, and the library does
not record which was in the envelope.
*Closes when:* the component list and measured footprint are written down.

**O6. Live transducer.** OrganB is hand-written; its phenotype is stipulated.
*Closes when:* palette conditions an actual local model and the same
discriminator is run on sampled behavior.

**O7. Independently authored DLT specimen.** Declared next gate since Aug 6.
*Closes when:* one independently authored negative and one positive run with
adapters frozen before outcomes.

**O8. Fence benchmark on a real model.** Harness complete; only stubs
evaluated as of v1.3 / v0.2.
*Closes when:* one real small model is certified against the six thresholds.

**O9. Author-variance floor.** Measured at 0.103 mean output divergence between
two compliant OrganB implementations vs 0.246–0.294 probe-driven range.
*Closes when:* a minimum acceptable discrimination effect is preregistered
above that floor — or the transducer is frozen once and reused, making the
floor irrelevant.

**O10. Composite fallback semantics.** v0.2.5 froze composite *names*, not
their fallbacks. Two authors imputed `measured_initiative` with opposite signs
on caution. Same class as the v0.2.4 positional q/p failure.
*Closes when:* fallbacks are frozen in the packet, or composites are dropped.

---

## OUT OF SCOPE (decided, not open)

**X1. Publication as the terminal artifact.** The goal is a product, not
accolades. IP sits with Soulshine; disclosure is staged. Do not propose a
paper as the next step.

**X2. Independent reviewers as the near-term need.** The triad are team
*builders*, not reviewers. Recorded dissent (Claude, Aug 22 2026): at the point
a *result* is published rather than an architecture, someone outside the
framing needs to have tried to break it. Not open for re-argument now.

**X3. Six-life-signs proof chase.** See S38.

**X4. Quantum-hardware justification via topology.** See S39.

**X5. Reward-based training infrastructure.** Rejected at the architecture
level; reward and penalty are two independently maximized channels.

---

## LOW-CONFIDENCE ENTRIES (verify before relying on)

- S3, S4 — figures quoted from a paper summary, not from the run output.
- S21 — two numbers in the library (7.10x median, 8.5x) from different tests;
  confirm which belongs where.
- S30 — per-sign percentages are from Ensemble B specifically; confirm the
  ensemble label before quoting externally.
- Everything in DLT is dated Aug 6 2026 and may have moved.
