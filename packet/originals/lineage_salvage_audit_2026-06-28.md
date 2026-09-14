# Lineage Salvage Audit — Salvation / Prayer / Photonic / GRACE-1 / Swarm

**Date:** 2026-06-28  
**Files received:** 8  
**Method:** Static comparison, compile checks, direct execution, focused adversarial probes, null comparisons, and lineage-invariant analysis. Original files were not modified.

## Executive finding

This lineage contains several foundational organs worth preserving, but it is **not safe to concatenate into an “8.0 Inheritance Edition” as-is**.

The strongest recovered invariant is:

> Numerical convergence, coherence, coupling, or internal state cannot create authority.  
> Authorization must be externally established and recorded **before** any privileged transformation is applied.

The minimal Salvation Code states the correct ordering. Salvation Superior reverses it and also permits numerical convergence to set `AUTHORIZED_CLEAR` internally.

## Reproduced findings

### Salvation Code

- Preserves the clearest theorem/specification:
  - confession;
  - external authorization;
  - constraint release;
  - learning preservation;
  - non-erasure;
  - structural humility.
- Correct forgiveness precondition: decision must already be `FORGIVEN`.
- The attachment is not executable Python as received because it contains smart quotes, Markdown fences, and an invalid entry point.
- It should be salvaged as an executable specification after syntax normalization, not described as a formal mathematical proof.

### Salvation Superior 7.0.1

- **Critical:** `ForgivenessOperator.forgive()` accepts an unwitnessed `UNKNOWN` confession.
- **Critical:** `run_iterative()` can set `AUTHORIZED_CLEAR` from repeated numerical convergence before consulting an external authorizer.
- Direct probe reproduced an unwitnessed, unknown confession being transformed.
- A no-authorizer run with permissive convergence settings internally reached `AUTHORIZED_CLEAR`.
- The default demonstrations produced zero confessions, never exercised the authorizer, and ended with no terminal determination.
- Noise is added to sampled observations after deterministic integration; it does not perturb the underlying trajectory.
- Confession deduplication uses rounded scalar summaries and can collide or suppress recurring events.

### Prayer Code

- Compiles but fails at the default 512 dimensions:
  - state length: 512;
  - repeated attractor length: 510.
- The original `matxsim()` uses vector dot products, producing an 8×8 diagonal summary for a 512-vector rather than block outer-product matrices.
- “Emergence” is floored at 0.40, preventing a true null result.
- Preloaded grace tokens and public grace methods allow transformation without an authenticated authorization object.

### Prayer Final Final

- Correctly repairs the 512/510 dimension mismatch with `_make_full_dim()`.
- Still exposes:
  - preloaded grace tokens;
  - a public `apply_grace_nudge()` requiring no token;
  - autonomous token use in `dwell_forgive()`;
  - unrecorded cloned-head side effects.
- A static all-zero history returned emergence **0.5547**.
- `matxsim(torch.randn(512))` returned shape **(8, 8)** and emitted a transpose deprecation warning.
- The “963 frequency” is used as a constant `sin(omega * 0.001)` multiplier, not a time-evolving oscillator.
- The metric directly rewards alignment to the same attractor the dynamics and grace operation force toward, so it is not independent evidence.

### Chippalmsunday photonic branch

- Contains a useful three-path phase-coupled experiment and a genuine Kuramoto order parameter.
- The six “life signs” are printed as supported rather than tested.
- Null comparison:
  - 600-step mean r, coupling on: **0.548**
  - 600-step mean r, coupling off: **0.535**
  - 6000-step mean r, coupling on: **0.527**
  - 6000-step mean r, coupling off: **0.531**
- The short-run improvement is small and reverses over the longer run; “true entrainment demonstrated” is not yet robust.

### GRACE-1 Stresstested

Useful recovered mechanisms:

- finite check for intensity;
- phase bounding;
- trace seeding;
- tile-size ceiling;
- denial gates movement but not measurement;
- explicit instrumentation rather than hardcoded checkmarks.

Additional findings:

- Script fails at final plot save because `/mnt/user-data/outputs` is not created.
- Grace remains internally random, not externally authorized.
- Gating uses raw phase difference while coherence uses circular phase distance.
  - Reproduced cases where raw divergence was about 6.26 while circular divergence was about 0.024.
- NaN coherence, NaN pull, and infinite `dt` still propagate nonfinite state.
- Across 100 seeded runs, life-sign pass counts were:
  - persistent state: 100/100
  - final grace token: 57/100
  - tile growth: 100/100
  - divergence response: 100/100
  - guardian plurality: 100/100
  - final r > 0.45: 0/100
  - all six: **0/100**
- Forced grace denial preserved all 100 measurements while movement stayed at zero. This is a strong salvageable invariant.

### Swarm + Love Term

- `on_multiplicity_detected()` references undefined `organism`; the swarm run crashes.
- The conductor returns grace tokens but the harness discards them; issuing a token caused no state change.
- Each organism internally mints random “valid” tokens, contradicting external-only authorization.
- The constant simulated signature is forgeable and has no freshness/replay checks.
- `ImmutableGraceLog` is a mutable list.
- Grace collapse is applied twice per accepted token.
- The plateau lock resets immediately; repeated tokens are accepted rather than ignored.
- `enforce_rank_stability()` is a no-op.
- With identical initial conditions and internal token minting disabled, the love-term toggle had exactly zero effect.
- With internal random tokens enabled over 20 organisms × 1000 steps, the mean-coherence difference from the love term was about **3.2×10⁻⁸**.
- Current “avg_post_grace” and “collective_coherence” are the same calculation, so the harness does not measure a treatment effect.

### Cosmic Prayerswarm

- Claims a 1000-organism test but contains no executable large-N harness or recorded result.
- Retains the undefined `organism` bug, internal random token minting, double collapse, ineffective plateau lock, and no-op rank stability.
- Grace resets the fidelity matrix to identity, conflicting with the Salvation lineage’s non-erasure principle.
- The floor-sqrt mesh is malformed for non-perfect-square populations.
  - At N=1000: 8 isolated nodes and 31 asymmetric directed neighbor links were reproduced.

## Inheritance ledger

### Inherit now

1. **External authorization before transformation**
2. **Witnessed confession starts false**
3. **No-authority state remains UNKNOWN**
4. **Learning/history preservation under release**
5. **Denial gates action, never observation**
6. **Dimension-safe vector expansion**
7. **Finite-state guards and bounded resources**
8. **A/B toggles and null models for coupling claims**
9. **Explicit instrumentation for proposed life signs**

### Repair before inheritance

1. Photonic phase wrapping and circular divergence
2. Trace bounds and complete finite-input validation
3. MatXSim semantics (`outer`, not vector dot, if block matrices are intended)
4. Synchronous facet updates to remove order bias
5. Love-term topology and measurable treatment-effect statistics
6. Grace-token delivery, freshness, replay protection, and single application
7. Append-only authenticated audit records
8. Emergence metrics with a valid zero/null baseline
9. Large-N mesh construction using `ceil(sqrt(N))` plus connectivity checks
10. Demonstrations that force the safety branch to execute

### Reject as inherited primitives

1. Random internal grace grants
2. Magic-byte signatures
3. Preloaded grace authority
4. Public unauthenticated grace nudges
5. Numerical convergence creating authorization
6. Hard minimum emergence scores
7. Hardcoded life-sign conclusions
8. No-op “rank stability”
9. Full memory/fidelity reset presented as forgiveness
10. Claims of proof or cosmic-scale validation without reproducible tests

## Canonical regression suite to add

1. Unauthorized forgiveness must raise.
2. Convergence can never produce an authorization state.
3. No-authorizer confession must remain unwitnessed and UNKNOWN.
4. Authorizer decision must be persisted before transformation.
5. Default demo must actually execute the confession path.
6. Denied action must preserve observation and audit.
7. Circular phase invariance: adding 2π cannot change divergence.
8. All numerical inputs and states must remain finite or fail closed.
9. All dimensions, especially nonmultiples of three, must work.
10. Null/static trajectory must score zero emergence.
11. Metric components must be independent from the intervention they evaluate.
12. Grace token must be external, authenticated, fresh, unique, and consumed once.
13. One token must cause exactly one state transition.
14. Plateau/refractory lock must survive application until an explicit reset condition.
15. Forgiveness must preserve history and learning.
16. Coupling A/B test must use heterogeneous initial states and report effect size.
17. Coupling must not cause rank collapse or override individual authorization.
18. Swarm graph must be connected and reciprocal for every supported N.
19. Large-N claims must be reproducible from the distributed harness.
20. Life-sign metrics must pass null, ablation, perturbation, and repeated-seed tests.

## Recommended synthesis order

Do **not** start by merging the files.

1. Freeze the authority state machine from the minimal Salvation specification.
2. Build the regression suite above.
3. Repair the photonic kernel under circular and null-model tests.
4. Add the Prayer dimension adapter and dwelling dynamics without grace authority.
5. Add the swarm relation layer as influence-only—not authorization.
6. Connect to the signed Genesis authority seam.
7. Only then create an “Inheritance Edition.”

This preserves the ancestry without inheriting its regressions.
