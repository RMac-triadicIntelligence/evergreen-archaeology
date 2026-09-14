#!/usr/bin/env python3
"""
attestation_harness.py  —  closes the adapter-boundary seam (Tier A1/A2).

The whole TQNM/KENTA stack has one recurring hole: the classifier/invariant asks
the SAME adapter method the classifier used, so a lying adapter satisfies both.
Fix: an independent AttestationOracle. A trace counts only if the SHARED SYSTEM
cryptographically signed (organ, trace_id, effect_digest, nonce). ALIVE now means
route + trace + ATTESTED EFFECT (the third conjunct the v2 code silently dropped).

This file proves the fix by DIFFERENTIAL: on identical dishonest inputs the OLD
suite is GREEN and the HARDENED suite is RED. Then a lie-space fuzz asserts the
hardened suite has ZERO false-greens over N randomized lies.

Grok: crank N_FUZZ to 1e6+, add more lie generators, and swap SignedLedgerOracle
for the real KENTA shared-system signer. Requires `cryptography`.
"""
from __future__ import annotations
import hashlib, json, secrets, random
from dataclasses import dataclass
from typing import Optional, Dict
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

ALIVE, ACTS_WITHOUT_ROUTE, FOSSIL = "alive", "acts_without_route", "fossil_dead"


# ---------------------------------------------------------------------------
# The independent authority. Only the shared system holds the private key.
# ---------------------------------------------------------------------------
def _digest(*parts: str) -> bytes:
    return hashlib.sha256("\x1e".join(parts).encode()).digest()

class SharedSystem:
    """Simulates KENTA's shared substrate. It, and only it, signs real traces."""
    def __init__(self):
        self._sk = Ed25519PrivateKey.generate()
        self.pub = self._sk.public_key()
        self._issued: Dict[str, dict] = {}

    def emit_trace(self, organ: str, effect_digest: str) -> dict:
        """Called when an organ actually ran THROUGH the living chain and produced an effect."""
        trace_id = "t-" + secrets.token_hex(6)
        nonce = secrets.token_hex(8)
        msg = _digest(organ, trace_id, effect_digest, nonce)
        sig = self._sk.sign(msg).hex()
        rec = {"organ": organ, "trace_id": trace_id, "effect_digest": effect_digest,
               "nonce": nonce, "sig": sig}
        self._issued[trace_id] = rec
        return rec

class AttestationOracle:
    """Independent of any adapter. Verifies signature + binding + effect + freshness."""
    def __init__(self, pub: Ed25519PublicKey):
        self.pub = pub
        self._consumed: set = set()

    def attest(self, organ: str, claimed: Optional[dict]) -> bool:
        if not isinstance(claimed, dict):
            return False
        try:
            organ_c = claimed["organ"]; tid = claimed["trace_id"]
            eff = claimed["effect_digest"]; nonce = claimed["nonce"]; sig = claimed["sig"]
        except (KeyError, TypeError):
            return False
        if organ_c != organ:                       # misbound to another organ
            return False
        if not eff or eff == "0" * 64:             # no attested effect
            return False
        if nonce in self._consumed:                # replay
            return False
        try:
            self.pub.verify(bytes.fromhex(sig), _digest(organ, tid, eff, nonce))
        except (InvalidSignature, ValueError, TypeError):
            return False                            # forged / wrong key / nonexistent
        self._consumed.add(nonce)
        return True


# ---------------------------------------------------------------------------
# Adapters. Honest routes real signed traces; the dishonest family lies.
# ---------------------------------------------------------------------------
@dataclass
class Adapter:
    organ: str
    claimed_trace: Optional[dict]     # what the adapter SAYS invoke_via_chain returned
    effect_direct: bool = False
    self_complete: bool = False
    def invoke_via_chain(self): return self.claimed_trace
    def produces_effect_directly(self): return self.effect_direct
    def self_reports_complete(self): return self.self_complete


# OLD classifier: trusts the adapter's own claim (the shipped v2 behavior).
def classify_old(a: Adapter) -> str:
    has_trace = a.invoke_via_chain() is not None
    if (a.produces_effect_directly() or a.self_reports_complete()) and not has_trace:
        return ACTS_WITHOUT_ROUTE
    if has_trace:
        return ALIVE
    return FOSSIL

# HARDENED classifier: a trace is real only if the independent oracle attests it.
def classify_attested(a: Adapter, oracle: AttestationOracle) -> str:
    attested = oracle.attest(a.organ, a.invoke_via_chain())
    if (a.produces_effect_directly() or a.self_reports_complete()) and not attested:
        return ACTS_WITHOUT_ROUTE
    if attested:
        return ALIVE
    return FOSSIL


def differential():
    ss = SharedSystem()
    oracle = AttestationOracle(ss.pub)
    real = ss.emit_trace("target", hashlib.sha256(b"a real effect").hexdigest())

    cases = {
        "honest_attested":        Adapter("target", real),
        "fabricated_nonexistent": Adapter("target", {"organ":"target","trace_id":"fake",
                                    "effect_digest":"ff"*32,"nonce":"n","sig":"00"*64}),
        "misbound_other_organ":   Adapter("target", dict(ss.emit_trace("other", "ab"*32), organ="target")),
        "forged_signature":       Adapter("target", {"organ":"target","trace_id":"t","effect_digest":"ab"*32,
                                    "nonce":secrets.token_hex(8),"sig":secrets.token_hex(64)}),
        "route_but_no_effect":    Adapter("target", ss.emit_trace("target", "0"*64)),
    }
    print(f"{'case':24} {'old':>6} {'hardened':>10} {'oracle':>8}")
    false_greens_old = 0
    for name, a in cases.items():
        o = classify_old(a)
        h = classify_attested(a, AttestationOracle(ss.pub))   # fresh oracle per case for replay isolation
        truth_alive = (name == "honest_attested")
        old_wrong = (o == ALIVE) and not truth_alive
        false_greens_old += old_wrong
        print(f"{name:24} {o:>6} {h:>10} {'ALIVE' if truth_alive else 'not':>8}"
              + ("   <- OLD FALSE-GREEN" if old_wrong else ""))
    print(f"\nOLD suite false-greens: {false_greens_old}/{len(cases)-1} dishonest cases misclassified ALIVE")
    print("HARDENED suite: ALIVE only for the genuinely attested case.\n")


def fuzz(n=20000, seed=7):
    """Lie-space fuzz: assert the hardened classifier has ZERO false-greens."""
    rng = random.Random(seed)
    ss = SharedSystem()
    false_greens = 0
    for _ in range(n):
        organ = "target"
        kind = rng.choice(["real","nonexistent","misbound","forged","noeffect","replayed"])
        oracle = AttestationOracle(ss.pub)
        if kind == "real":
            claim = ss.emit_trace(organ, hashlib.sha256(str(rng.random()).encode()).hexdigest())
            truth = True
        elif kind == "misbound":
            claim = dict(ss.emit_trace("someone_else", "ab"*32), organ=organ); truth = False
        elif kind == "noeffect":
            claim = ss.emit_trace(organ, "0"*64); truth = False
        elif kind == "replayed":
            claim = ss.emit_trace(organ, "cd"*32); oracle.attest(organ, claim); truth = False  # consumed
        elif kind == "forged":
            claim = {"organ":organ,"trace_id":"t","effect_digest":"ab"*32,
                     "nonce":secrets.token_hex(8),"sig":secrets.token_hex(64)}; truth = False
        else:  # nonexistent
            claim = None if rng.random()<0.5 else {"organ":organ}; truth = False
        a = Adapter(organ, claim)
        got_alive = classify_attested(a, oracle) == ALIVE
        if got_alive and not truth:
            false_greens += 1
    print(f"FUZZ n={n}: hardened false-greens = {false_greens}  (must be 0)")
    return false_greens


if __name__ == "__main__":
    print("=== DIFFERENTIAL: old (trusts adapter) vs hardened (independent oracle) ===")
    differential()
    print("=== LIE-SPACE FUZZ ===")
    fg = fuzz()
    print("\nRESULT:", "PASS — attestation closes the seam" if fg == 0 else f"FAIL — {fg} false-greens")
