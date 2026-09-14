# TQNM / KENTA Hard-Test Report

**Date:** 2026-07-01 (America/Chicago)  
**Tester:** ChatGPT, falsification pass for Rusty Williams McMurray’s Triadic workflow  
**Source program:** `TESTING PROGRAM.md`  
**Source files tested unchanged:** `attestation harness.py`, `ablation epistasis.py`

## Executive verdict

**Overall status: RED.**

The uploaded attestation harness has a sound cryptographic core for signature, organ binding, wrong-key rejection, exact-zero-effect rejection, and replay rejection **within one live oracle instance**. Its own narrow 20,000-case baseline and independent 100,000- and 200,000-case runs produced zero false-greens.

That does **not** close the adapter seam as claimed. A previously accepted signed trace is accepted again by every fresh `AttestationOracle`; 100 fresh instances accepted the same replay 100/100 times. The harness itself creates fresh oracle instances in key paths. The effect digest is not structurally validated or independently tied to an observed effect, the toy private key is directly reachable in-process, malformed nonce types can crash the verifier, the advertised wrong-key fuzz category is absent, and failure text can still exit with status 0.

The ablation harness does not establish cross-substrate emergence. Its “mean-field” and “pairwise pull” implementations are the same Kuramoto coupling identity written two ways. Across all 128 component configurations, outputs agreed to a maximum difference of **3.331 × 10⁻¹⁶**. The null mean was **0.107248**, not approximately zero. No single knockout collapsed the system into the null band. The strongest reported “ONLY-IN-CONCERT” pairs were not the deliberately encoded pairs; the intended pairs had small negative interactions below the harness’s own 0.02 threshold. The unmodified report also failed to complete within a five-minute run in this environment.

## Status matrix

| Tier | Claimed target | Result | Evidence |
|---|---|---:|---|
| A1 | Independent attestation differential | **PARTIAL PASS / OVERCLAIM** | Signature, binding, wrong-key, exact-zero, and same-instance replay controls work; persistent replay and effect proof do not. |
| A2 | Zero false-greens over dishonest-adapter fuzz | **FAIL** | Narrow generated space passes; restart replay is a concrete false-green. Million-case target did not complete reliably. |
| A3 | Verifier-domain key custody | **UNPROVEN on real system** | A constructed child verifier with only a pinned public key passed; uploaded toy keeps `_sk` directly reachable and no real genesis verifier was supplied. |
| B1 | Real TQNM↔KENTA crossing | **UNTESTABLE / UNPROVEN** | Real KENTA communication records, verifier, correspondence map, and TQNM traces were not included. |
| B2 | Cross-substrate ablation and epistasis | **FAIL as science claim** | “A” and “B” are algebraically identical; null is nonzero; no collapse; epistasis labels do not recover the designed pairs. |
| B3 | Build-the-violation search | **NOT IMPLEMENTED** | Scaffold only. |
| C1 | Metamorphic suite | **PARTIAL** | Circular coupling identity checked; null-zero relation fails; remaining systems were not supplied. |
| C3 | Report-honesty linter | **IMPLEMENTED and SELF-TESTED** | New linter exits nonzero on red-status tokens, child failure, or timeout. |

---

## A1/A2 — Attestation findings

### What passed

1. The uploaded baseline completed successfully:
   - old classifier: 4/4 dishonest fixtures falsely classified `alive`;
   - hardened classifier: rejected those four fixtures;
   - built-in fuzz: 20,000 cases, zero false-greens.
2. Independent larger runs:
   - 100,000 generated cases: zero false-greens;
   - 200,000 generated cases: zero false-greens.
3. Explicit wrong-key test: rejected.
4. Same-oracle replay test: first use accepted; second use rejected.
5. Misbound organ, forged signature, and exact all-zero digest: rejected.

These are real positive findings. The Ed25519 verification and message binding are functioning.

### Critical failure A2-1 — Replay protection is instance-local

`AttestationOracle` stores consumed nonces only in `self._consumed`. A fresh instance starts empty. The exact same signed trace was accepted by **100 of 100 fresh oracle instances**.

This is not merely a test omission. The supplied code itself creates fresh oracle instances:

- the differential creates a new oracle per case;
- the fuzz creates a new oracle on every iteration.

Therefore “freshness” is not a durable property of the shared system. It is a temporary property of one Python object.

**Falsification condition met:** the hardened suite stays green on an oracle-restart replay that should be red.

### Critical failure A1-2 — Signature proves a signed string, not an observed effect

The effect check is only:

- nonempty; and
- not exactly 64 zero characters.

Signed values accepted as valid effects included:

- `not-a-digest`
- `xyz`
- `1`
- 62-character hex-like text
- 66-character hex-like text

The oracle does not require a 32-byte digest, canonical lowercase hex, ledger membership, or evidence that the digest was computed from a real effect. `SharedSystem._issued` records are created but never consulted by the oracle.

A signature can establish who signed the fields. It cannot by itself establish that an effect occurred unless the signer is architecturally forced to derive the digest from the observed effect boundary.

### Critical failure A3-3 — Key custody is outside the harness, not enforced by it

The toy signer stores the private key as `SharedSystem._sk`. It was directly reachable and successfully used from the same process to create a valid signature.

A separate child verifier process was then constructed with:

- only a pinned public key;
- scrubbed key/secret environment variables;
- no parent private-key instance;
- no signing method on the public key.

That child correctly verified the parent signature and could not forge for the pinned identity. This proves the **process-isolation pattern** works. It does not prove the real genesis verifier has that separation. The actual verifier-domain implementation and deployment boundary were not supplied.

### High failure A2-4 — Schema mutation can crash the verifier

Twenty-four wrong-type field mutations were tested. Two malformed nonce values (`list`, `dict`) raised uncaught `TypeError` because nonce membership is checked before the guarded signature-verification block.

A boundary verifier must fail closed, not raise on attacker-controlled schema values.

### High failure A2-5 — Advertised fuzz coverage does not match implementation

The program document says the fuzz spans:

- nonexistent trace;
- misbound trace;
- replayed trace;
- no-effect trace;
- forged signature;
- wrong-key signature.

The actual random choice set omits `wrong-key`. Wrong-key rejection works when independently tested, but the advertised coverage statement is inaccurate.

The generator also omits:

- replay after restart/process replacement;
- malformed field types;
- malformed digest length/encoding;
- duplicate trace IDs;
- oversized values;
- persistent-store race conditions;
- cross-process double consumption.

### High failure C3-6 — A printed FAIL can still return exit 0

With the oracle deliberately fault-injected to accept everything, the fuzz reported **834 false-greens out of 1,000** and printed `RESULT: FAIL`, while the process still exited **0**.

The uploaded main block prints a verdict but never calls `sys.exit(1)` or asserts on failure. A report-honesty linter was implemented and correctly rejected this green-on-red condition with exit code 2.

### Scalability observation

The original 20,000-case run took 3.34 seconds. A 100,000-case run took 11.70 seconds; 200,000 took 22.38 seconds. Attempts at the requested one-million scale did not complete under 300- and 420-second limits. A chunked one-million run completed its first 200,000 cases in 20.57 seconds and then failed to complete the second chunk before timeout.

The exact cause was not isolated. The result should be reported as: **one-million target not reproduced in this environment**, not as a pass.

---

## B2 — Ablation and epistasis findings

### Critical failure B2-1 — The two substrates are the same equation

The uploaded “A” law is:

\[
K r\sin(\psi-\theta_i)
\]

where \(re^{i\psi}=\frac{1}{N}\sum_j e^{i\theta_j}\).

The uploaded “B” law is:

\[
K\frac{1}{N}\sum_j\sin(\theta_j-\theta_i).
\]

These are algebraically identical:

\[
\frac{1}{N}\sum_j\sin(\theta_j-\theta_i)=r\sin(\psi-\theta_i).
\]

Empirical checks confirmed:

- maximum update-law difference over 100 random states: **6.661 × 10⁻¹⁶**;
- maximum final emergence difference across all 128 active-component configurations: **3.331 × 10⁻¹⁶**.

Therefore the result is a duplicated implementation, not a cross-substrate crossing and not two mechanisms that “genuinely diverge.” The only meaningful implementation difference is computational complexity: A is \(O(n)\); B explicitly constructs an \(n\times n\) matrix and is \(O(n^2)\).

### Critical failure B2-2 — Null emergence is not approximately zero

At the original 200 seeds on substrate A:

- null mean: **0.107248**;
- null standard deviation: **0.048223**;
- full mean: **0.996102**;
- full standard deviation: **0.000723**.

The null is clearly separated from the full condition, but it is not approximately zero. This violates the program’s stated requirement that static/shuffled or all-off baselines score near zero emergence.

The reason is structural: the raw finite-population Kuramoto order parameter is positive even for uncoupled random phases. The metric should be null-corrected or standardized if zero is the intended no-emergence point.

### High failure B2-3 — “Necessary” is not defined as collapse

Every single knockout remained far above the null upper band:

| Component removed | Emergence without component | Drop from full | Above null band? |
|---:|---:|---:|---:|
| 0 | 0.990886 | 0.005216 | Yes |
| 1 | 0.992033 | 0.004069 | Yes |
| 2 | 0.992975 | 0.003127 | Yes |
| 3 | 0.990886 | 0.005216 | Yes |
| 4 | 0.992033 | 0.004069 | Yes |
| 5 | 0.992975 | 0.003127 | Yes |
| 6 | 0.995865 | 0.000236 | Yes |

The report uses an arbitrary drop threshold (`> 0.03`) rather than testing whether the ablated condition actually collapses into the null band. At these results, no component is necessary alone under either definition, but the source wording repeatedly equates thresholded drop with collapse.

### High failure B2-4 — The epistasis headline does not recover the designed pairs

The deliberately encoded bonus pairs are:

- (0,3)
- (1,4)
- (2,5)

At 200 seeds their interaction estimates were:

| Designed pair | Interaction | Harness threshold `abs(v)>0.02` |
|---|---:|---:|
| (0,3) | -0.004340 | Below |
| (1,4) | -0.003358 | Below |
| (2,5) | -0.002542 | Below |

The strongest absolute interactions instead included non-designed pairs such as:

- (0,1): +0.020230
- (0,4): +0.020230
- (1,3): +0.020230
- (3,4): +0.020230

A reduced-seed full-lattice report labeled these non-designed pairs `ONLY-IN-CONCERT`. That label is unsupported. The scalar coupling and saturated response create nonlinear cross-effects among many removals; an absolute difference-of-differences threshold is not evidence that a specific pair is a hidden load-bearing mechanism.

### Medium failure B2-5 — Triple results are computed but not reported

The code spends substantial time calculating sampled triple knockouts and returns them in `trip`, but `report()` never prints, summarizes, ranks, tests, or exports them. Increasing `N_TRIPLES` therefore increases runtime without making the claimed triple evidence visible.

### Medium failure B2-6 — Statistical requirements are not implemented

The program document requires:

- effect sizes and confidence intervals;
- Holm/BH multiple-comparison correction;
- preregistered endpoints;
- provenance sidecars.

The uploaded ablation harness reports only means and arbitrary thresholds. It does not produce confidence intervals, p-values, adjusted comparisons, seed-level exports, or a provenance record.

### Runtime result

- Unmodified report: did not finish within five minutes; no stdout was produced before timeout.
- Report-honesty runner with a 20-second cap: correctly returned timeout exit 124.
- Even an algebraically accelerated replacement of B with A at 200 seeds did not finish within a three-minute cap.
- Reduced diagnostic, 20 seeds, full 35 triples, accelerated equivalent B: 6.48 seconds.

This is a test-engineering failure, not evidence against the underlying scientific question. The current implementation repeats expensive trajectories and computes a redundant \(O(n^2)\) law.

---

## C3 — Report-honesty linter delivered

A standalone linter was created. It:

1. runs a harness under a timeout;
2. preserves stdout/stderr;
3. fails on child nonzero exit;
4. fails on timeout;
5. fails if `FAIL`, `OPEN`, or `UNPROVEN` appears under exit 0.

Self-test:

- child printed `RESULT: FAIL — injected` and exited 0;
- linter exited 2.

Applied to the uploaded files:

- attestation baseline: linter pass, because the baseline prints no red token and exits 0;
- ablation baseline: linter fail with timeout exit 124.

The linter cannot infer a semantic false-green unless the harness reports it. Assertions and explicit nonzero exits must still be added inside the harness.

---

## Required fixes before claiming closure

### Attestation

1. Move replay consumption into an atomic, durable shared ledger keyed by signer identity and nonce/trace ID; preserve it across oracle restarts and processes.
2. Instantiate the verifier with only pinned public keys. Keep signing keys in a distinct process/HSM/PKCS#11 domain; never expose `_sk` to classifier code.
3. Canonicalize and validate every field before verification:
   - exact schema;
   - string types;
   - organ naming rules;
   - trace-ID format;
   - 64-character lowercase hex effect digest;
   - nonce format/length;
   - 64-byte Ed25519 signature encoding.
4. Bind the signed digest to an effect record produced at the actual execution boundary. Verify ledger membership or an inclusion proof, not only a signature over adapter-supplied fields.
5. Catch all expected schema/type failures and return a typed rejection; never crash on hostile input.
6. Add restart replay, cross-process double-spend, wrong-key, malformed schema, malformed digest, duplicate IDs, oversized fields, and concurrency races to the fuzz space.
7. Make every assertion executable and exit nonzero on any failure.

### Ablation

1. Replace one of the two mathematically identical oscillator implementations with a genuinely different substrate and prove the correspondence map was fixed before execution.
2. Define emergence as null-corrected excess, standardized effect, information gain, or another quantity whose no-emergence baseline is near zero.
3. Define “collapse” as an ablated distribution entering the preregistered null band, not a fixed mean-drop threshold.
4. Use paired seed-level contrasts, confidence intervals, and Holm/BH correction.
5. Use a factorial/ANOVA, Shapley interaction, or preregistered contrast design that can distinguish intended pair synergy from saturation artifacts.
6. Export and report all pair/triple results instead of silently computing them.
7. Cache initial conditions, vectorize seeds, avoid redundant trajectories, and reject invalid substrate names instead of silently treating every unknown string as B.

---

## What remains genuinely open

The uploaded materials do not contain the real assets required for the highest-value tests:

- genesis/v7 or verifier_v3 implementation and deployment boundary;
- real KENTA `communication/` records;
- `qualification_organes.yaml`;
- real TQNM run traces;
- signed preregistered TQNM↔KENTA correspondence map;
- AuthorityKernel candidate architectures for the B3 violation-build search.

Consequently:

- **A3 remains unproven on the real verifier domain.**
- **B1 remains unproven.**
- **B3 remains unimplemented.**

The present run successfully falsified overclaims in A2 and B2 without falsifying the broader external-authorization hypothesis itself.

## Reproduction artifacts

Generated files in the testing packet:

- `hard_audit.py` — adversarial replay, schema, key reachability, exit-code, equivalence, null, and knockout probes.
- `key_custody_probe.py` — isolated pinned-public-key verifier control.
- `report_honesty_linter.py` — C3 implementation.
- `intended_pair_probe.py` — designed-pair interaction check.
- `ablation_reduced_full_lattice.py` — clearly labeled reduced-seed, algebraically accelerated diagnostic.
- raw stdout/time files.
- SHA-256 manifest and provenance sidecar.

## Source hashes

- `TESTING PROGRAM.md`: `caa57b2a41a1638adc4ab6e3a22f39cc33160011967eebab04b3a069926a97dd`
- `attestation harness.py`: `a62c6158f365c6dc20f2682ed16553e3ce9fe87bc3c29f8dfc18de91545f9aaf`
- `ablation epistasis.py`: `24b45523a0f89ae282fcd98d514f3ab6eaf34c2d4423ad1c25d8d3b0fa1853a1`
