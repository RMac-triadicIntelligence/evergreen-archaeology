# TQNM / KENTA Continued Hard-Test Report — v2 Harnesses

**Date:** 2026-07-01 (America/Chicago)  
**Testing basis:** `TESTING PROGRAM.md` plus the failure modes established in the first hard-test cycle  
**Source files tested unchanged:**

- `attestation harness v2.py`
- `ablation epistasis v2.py`

**Source SHA-256:**

- `attestation harness v2.py` — `afb038d3d3fb623227e8e5b46545849e51731c2e3912d98d4f29de568703bb2f`
- `ablation epistasis v2.py` — `b8fe4a9058fe40a9eaa16123e9de2df79cb19fb0a4cffb8c139dce401b569f17`
- `TESTING PROGRAM.md` — `caa57b2a41a1638adc4ab6e3a22f39cc33160011967eebab04b3a069926a97dd`

## Executive verdict

# **OVERALL STATUS: RED**

Both revisions contain real improvements. The attestation harness now rejects malformed digest text, checks an issued-record table, shares consumed nonces across ephemeral oracle objects, and exits nonzero when its own regression panel fails. The ablation harness now runs two genuinely different dynamical simulators, completes in about 25 seconds, and reliably recovers its three planted interaction pairs.

Those gains do not close the hard-test program.

The attestation v2 headline is falsified by two concrete false-greens:

1. **The same consumed trace is accepted after an actual verifier-process restart, 5/5 times**, because the supposedly persistent ledger is an in-memory Python set.
2. **A signature issued for one organ can be accepted for another organ without the private key.** The signed message uses an unescaped unit-separator join, so field boundaries are ambiguous. Combined with the public mutable `issued` mapping, a signature for `target␞evil` can be re-partitioned as organ `target` plus a modified trace ID and is accepted.

The ablation v2 code is now a valid synthetic detector test, but it does not demonstrate independent substrate convergence. Both simulators call the same `_gain(active)` function and consume the same hard-coded `ENCODED_PAIRS`. The test therefore plants the same dependency graph into both substrates and then recovers it. An arbitrary-pair probe confirmed that both arms recover whichever table is inserted. No encoded pair knockout actually collapses either system to its null.

## Status matrix

| Tier | Target | Continued-test result |
|---|---|---:|
| A1 | Independent attestation and binding | **FAIL** — delimiter-partition organ misbinding accepted without private key; issued table is mutable and not independent. |
| A2 | Zero false-greens across lie-space | **FAIL** — process-restart replay accepted 5/5; hostile trace-ID types crash; one-million target did not complete. |
| A3 | Verifier-domain key custody | **OPEN, honestly disclosed** — key remains reachable in-process by name mangling. |
| B1 | Real TQNM↔KENTA crossing | **UNPROVEN** — no real signed KENTA/TQNM traces or preregistered correspondence map supplied. |
| B2 | Cross-substrate ablation and epistasis | **PASS as a planted synthetic benchmark; FAIL/UNPROVEN as independent crossing evidence.** |
| C3 | Report honesty | **PASS for attestation v2; FAIL for ablation v2.** |

---

# 1. Attestation harness v2

## 1.1 What genuinely improved

The unmodified baseline completed successfully:

- six built-in regressions passed;
- 50,000 generated cases produced zero false-greens;
- exit status was 0 only under the green panel;
- runtime: **6.32 seconds**.

Independent scaling runs also passed within the generated lie-space:

- 100,000 cases: zero false-greens, **10.91 seconds**;
- 200,000 cases: zero false-greens, **20.19 seconds**.

Fault injection confirmed that the new main block exits nonzero when its aggregate verdict is forced red:

- printed `RESULT: FAIL`;
- process exit: **1**.

These are real fixes to v1 defect #9 and to same-process, shared-ledger oracle recreation.

## 1.2 Critical A2 failure — “persistent” is not durable

`NonceLedger` is:

```python
class NonceLedger:
    def __init__(self): self._used = set()
```

It survives creation of a new `AttestationOracle` only when the caller deliberately passes the same live Python object. It does not survive a process restart, service replacement, crash, deployment, or host failover.

Hard test:

1. issue and serialize one valid trace and its public verification material;
2. start a fresh verifier process;
3. reconstruct the public key and issued records;
4. create the only ledger implementation supplied by v2, a fresh `NonceLedger()`;
5. verify the already-consumed trace;
6. repeat in five independent processes.

Result:

- **accepted after restart: 5/5**.

The built-in test named `#2 replay across restarts rejected` does not restart anything. It creates fresh oracle objects around one still-live ledger object. The narrow object-lifetime defect is fixed; durable replay closure is not.

The ledger is also directly mutable. After one successful use:

```python
ledger._used.clear()
```

reopened the same trace immediately:

- first acceptance: `True`;
- second acceptance after clear: `True`.

## 1.3 Critical A1 failure — cross-organ signature misbinding

The signed digest is built as:

```python
sha256("\x1e".join(parts).encode())
```

This encoding is not injective when fields may themselves contain `\x1e`. There is no escaping, canonical length-prefixing, CBOR/JSON canonicalization, or typed domain-separated structure.

A concrete collision was constructed:

- legitimately signed organ: `target\x1eevil`;
- legitimately signed trace ID: `T`;
- alternate organ: `target`;
- alternate trace ID: `evil\x1eT`.

Both tuples serialize to the same byte string:

```text
target ␞ evil ␞ T ␞ effect_digest ␞ nonce
```

The public `issued` dictionary was given the alternate record. No private-key operation was performed. The oracle accepted the alternate claim for organ `target`.

Results:

- digest collision confirmed: **True**;
- cross-organ misbinding accepted: **True**.

This is a direct falsification of full field binding in the current scaffold.

The attack depends on mutating or supplying the issued mapping, but that mapping is currently:

- publicly exposed as `SharedSystem.issued`;
- a mutable ordinary dictionary;
- passed by reference into the oracle;
- neither signed as a ledger root nor protected by a separate trust boundary.

## 1.4 High failure — the issued record is not fully checked

The oracle looks up a record by the claimed trace ID but compares only:

- organ;
- effect digest;
- nonce;
- signature.

It does not verify that `rec["trace_id"] == claim["trace_id"]`.

After changing the issued record’s internal trace ID to an inconsistent value, the original claim was still accepted:

- inconsistent issued-record trace ID accepted: **True**.

The Ed25519 signature still binds the claimed trace ID, so this omission alone is not a standalone forgery. It demonstrates that the asserted “full field binding” and ledger-integrity check are incomplete.

## 1.5 High failure — “effect proof” remains issuance proof

The v2 format check is materially better: the effect token must be 64 lowercase hexadecimal characters and cannot be all zero. The oracle also requires a matching issued record.

However, `emit_trace()` accepts a caller-supplied digest and signs it without observing, recomputing, or retrieving any effect. The same object controls both signing and the issued table. A wholly invented but well-formed digest such as `de` repeated 32 times was accepted.

Result:

- well-formed, unobserved digest accepted: **True**.

What is now proven is:

> this signer issued this well-formed digest token and recorded the same token.

What is not proven is:

> this digest was derived from a real effect at an independent execution boundary.

Closing that seam requires an effect-producing boundary that computes or commits the digest itself, plus a verifier that checks a durable record or inclusion proof from that boundary.

## 1.6 High failure — malformed hostile input can crash

A type-mutation matrix was applied to every claim field. Most malformed values rejected cleanly. Two hostile trace-ID values raised uncaught exceptions:

- list trace ID → `TypeError: unhashable type: 'list'`;
- dict trace ID → `TypeError: unhashable type: 'dict'`.

The crash occurs at `self.issued.get(tid)` before the guarded signature block.

Result:

- malformed claim crashes: **2**;
- malformed false accepts: **0**.

A verifier boundary must return a typed rejection for every attacker-controlled schema value, not terminate the checking path.

## 1.7 A3 remains open, as the file correctly admits

The private key is stored as `self.__sk`. Python name mangling is not key isolation. It remained reachable as:

```python
shared_system._SharedSystem__sk
```

and successfully signed a probe.

Result:

- private key reachable: **True**;
- signing from verifier/test domain possible: **True**.

The source explicitly labels this an A3 scaffold, so this is not a newly discovered contradiction. It remains the boundary on which all signature-based authority depends.

## 1.8 Scaling and state growth

The requested one-million fuzz target was started as a single run but did not complete within a 300-second limit. Its output never advanced beyond the start marker.

The implementation retains:

- every issued record in `SharedSystem.issued`;
- every consumed nonce in `NonceLedger._used`.

Neither structure has compaction, expiry, archival, database paging, or bounded retention.

The trace ID is only 48 random bits (`token_hex(6)`). Birthday-collision probability is approximately:

- 50,000 issued traces: **0.000444%**;
- 200,000 traces: **0.00711%**;
- 1,000,000 traces: **0.177%**;
- 10,000,000 traces: **16.3%**.

A collision currently overwrites the older issued dictionary entry, producing at least an availability and audit-integrity defect.

## 1.9 Required attestation changes

1. Replace delimiter joining with a canonical, typed, length-prefixed encoding and explicit protocol/version domain separation.
2. Validate types and exact formats for every field before any dictionary lookup or cryptographic operation.
3. Check the issued record’s trace ID against both the lookup key and the claim.
4. Make the issued ledger immutable to the verifier or authenticate it with an append-only signed/Merkle structure.
5. Use an atomic durable consume operation in an external database or HSM-backed monotonic store; test process restart and concurrent double-spend.
6. Remove the private key from the verifier process entirely.
7. Bind the attestation to an execution-boundary observation, context/audience, and relevant authorization object—not merely an arbitrary digest token.
8. Expand IDs/nonces and define retention/compaction rules before million-scale claims.
9. Add the delimiter-partition attack, process restart, hostile-type matrix, ledger mutation, concurrency, and collision injection to permanent regressions.

---

# 2. Ablation and epistasis harness v2

## 2.1 What genuinely improved

The unmodified report completed in **25.52 seconds** and exited 0.

The two simulation mechanisms are now genuinely different implementations:

- substrate A: continuous Kuramoto mean-field phase pull;
- substrate B: pulse-coupled integrate-and-fire with threshold, reset, and kicks.

The sampled output difference was:

- `max|A-B| = 0.134`, compared with approximately `10^-16` in v1.

The full-vs-null separation is large in both arms. Independent bootstrap calculations gave:

| Substrate | Full raw | Null raw | Difference | Bootstrap 95% CI | Cohen’s d |
|---|---:|---:|---:|---:|---:|
| A | 0.443353 | 0.076287 | 0.367066 | [0.330751, 0.403058] | 3.094 |
| B | 0.368279 | 0.086346 | 0.281933 | [0.265770, 0.297795] | 5.407 |

The three planted pairs were recovered as the top three interactions in both substrates:

- baseline 80-seed run: recovered in A and B;
- four independent 20-seed blocks: **4/4 recovery in A, 4/4 in B**.

This validates the synthetic detector’s ability to recover a strong shared planted interaction table.

## 2.2 Critical scientific limitation — the crossing is planted into both arms

Both simulators call the same function:

```python
_gain(active)
```

and `_gain()` contains the same global hard-coded table:

```python
ENCODED_PAIRS = {(0,3): 0.45, (1,4): 0.35, (2,5): 0.28}
```

Thus the two substrates have different dynamics but the same dependency graph is inserted into both before execution. Recovery is expected by construction.

A direct control replaced the pair table with two arbitrary alternatives. For each table, both substrates recovered exactly the newly planted pairs:

- table 1: A match `True`, B match `True`;
- table 2: A match `True`, B match `True`.

That is a useful software self-test. It is not independent evidence that two separately evolved substrates discovered the same load-bearing organs.

A real crossing needs:

- independently produced substrate traces;
- a correspondence map fixed before results are observed;
- no shared hidden dependency table;
- separate implementations and preferably separate authorship/prior information;
- signed commit-reveal provenance.

## 2.3 Critical terminology failure — the pairs are not load-bearing by collapse

The hard-test program defines necessity in terms of collapse into the null, not merely appearing among the largest interactions.

Removing both members of each encoded pair left the following corrected emergence:

| Pair removed | A remaining E | A % of full | B remaining E | B % of full |
|---|---:|---:|---:|---:|
| (0,3) | 0.070949 | 19.3% | 0.126768 | 45.0% |
| (1,4) | 0.099055 | 27.0% | 0.159459 | 56.6% |
| (2,5) | 0.124817 | 34.0% | 0.180099 | 63.9% |

None of the pair knockouts collapses either system to zero/null. The pairs are **large planted interactions**, not demonstrated necessary components.

The single-knockout effects are also not reported by the supplied v2 output even though they are calculated. Component 6 is almost irrelevant alone, especially in B:

- A component 6 drop: `0.017449`;
- B component 6 drop: `0.000716`.

## 2.4 Null subtraction is calibration, not an independent null test

The report states:

```text
null-subtracted null = 0.000 (#6 fixed)
```

This is true only because the exact mean null used to calibrate the metric is subtracted from itself and clipped:

```python
max(0, raw - r_null)
```

Held-out null blocks showed:

- substrate A: 0/5 blocks positive after correction;
- substrate B: 2/5 blocks positive after correction;
- B mean held-out corrected null: `0.001397`.

The residual is small relative to the full effect, so the separation remains real. But “null equals zero by construction” is not a falsifiable validation. The required test is a held-out null distribution and a preregistered upper band or standardized score.

The clipping operation also introduces a nonlinear floor that can bias knockout contrasts and interaction estimates near the null.

## 2.5 Evaluation leakage — top three is chosen because three pairs were planted

The recovery rule always takes exactly the top three interactions and compares them with a ground-truth dictionary containing exactly three pairs.

This uses the known answer cardinality. A scientific detector should instead use:

- preregistered effect thresholds;
- confidence intervals;
- corrected significance or posterior probabilities;
- stability selection;
- false-discovery control.

No interaction uncertainty is reported, and no Holm/BH procedure is implemented despite the source docstring and testing program requiring it.

## 2.6 Required B2 scope was reduced, not completed

Relative to the testing program and v1, v2 removes rather than expands:

- triple knockout analysis;
- sampled or full `C(K,3)` lattice;
- the explicit `CORRESPONDENCE` map.

Static inspection confirmed:

- correspondence map present: **False**;
- triple analysis present: **False**.

The source docstring says these are for Grok to add later. Therefore B2 is not complete under the stated program.

## 2.7 Report honesty still fails

The ablation script has no executable pass/fail gate and no nonzero exit path. A temporary fault-injected copy forced both recovery verdicts to `False`.

Result:

- printed failed cross-substrate verdict: **True**;
- process exit: **0**.

Attestation v2 fixed C3 locally. Ablation v2 did not.

## 2.8 Input validation failure

The substrate selector is:

```python
fn = _substrate_A if substrate == "A" else _substrate_B
```

Every misspelling or unknown value silently runs B.

Test:

- `_emergence(config, "TYPO", seed)` exactly equaled B;
- unknown substrate silently routed to B: **True**.

This can corrupt provenance while leaving the report green. Unknown identifiers must raise or return an explicit invalid-test status.

## 2.9 Required ablation changes

1. Reclassify v2 honestly as a **synthetic planted-interaction recovery benchmark**.
2. For a convergence claim, remove the shared `_gain()` dependency table and use independently generated real traces.
3. Restore and cryptographically preregister the cross-substrate correspondence map.
4. Define necessity as entry into a held-out null band, not top interaction rank.
5. Report every single, pair, and full triple contrast with seed-level exports.
6. Add confidence intervals and Holm/BH or an explicitly preregistered alternative.
7. Use a held-out null distribution; avoid claiming success by subtracting the same calibration mean from itself.
8. Replace hard-coded top-3 recovery with thresholded/stability-controlled discovery.
9. Reject unknown substrate names.
10. Exit nonzero whenever either substrate fails, the null criterion fails, or required statistics/provenance are absent.

---

# 3. Final classification

## Attestation v2

**RED.** It is materially better than v1, but the durable replay claim is false and the delimiter-partition attack produces a genuine cross-organ false-green without the private key under the harness’s current mutable-ledger boundary.

## Ablation v2

**GREEN as a synthetic unit benchmark. RED/UNPROVEN as evidence of substrate-independent emergence.** It recovers the exact interaction graph planted into both simulators, with strong numerical stability, but neither independence nor load-bearing collapse has been demonstrated.

## Larger framework

The broader external-authorization hypothesis is not falsified by these results. The tests continue to locate the same architectural seam identified by the program: authority remains dependent on the authenticity, durability, and independence of the boundary that supplies the attestation.
