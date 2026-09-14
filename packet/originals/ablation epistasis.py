#!/usr/bin/env python3
"""
ablation_epistasis.py  —  cross-substrate ablation with interaction sampling (Tier B2).

Single-knockout ablation finds components necessary ALONE. Emergence is precisely
the regime where components matter only IN CONCERT (epistasis), so single knockouts
are at maximum risk of lying. This engine:

  1. Defines a MEASURED emergence quantity with a NULL band (so 'emergence' is a
     number outside what components-in-isolation predict, not a feeling).
  2. Runs the full knockout lattice when K is small, else all singles + all pairs
     + sampled triples.
  3. Reports each component's MAIN effect and each pair's INTERACTION (epistasis)
     as difference-of-differences.
  4. Cross-substrate: a component is 'substrate-independent necessary' only if
     knocking out its analog collapses emergence in BOTH substrates, under a
     correspondence map that is FIXED before the run.

Grok: raise SEEDS and N_TRIPLES; replace the toy substrates with real TQNM/KENTA
component wirings; add Holm/BH correction over the (large) knockout family.
Pure stdlib + numpy.
"""
from __future__ import annotations
import itertools, statistics
import numpy as np

K = 7                      # components (the '6-8 that show emergence')
SEEDS = 200                # raise to 1e4+ on Grok
N_TRIPLES = 25             # sampled triple-knockouts; raise to full C(K,3) on Grok

# Pre-registered correspondence map: TQNM component index -> KENTA analog index.
# FIX THIS BEFORE THE RUN. A loose map lets you ablate the wrong analog.
CORRESPONDENCE = {i: i for i in range(K)}   # identity here; real map is the claim.


def _emergence(active: np.ndarray, rng, substrate: str) -> float:
    """A defined, measurable emergence quantity: a synchronization order parameter
    of K coupled phase oscillators whose coupling is GATED by which components are
    active, with deliberate PAIR interactions so some pairs matter only together.
    Returns mean order parameter r in [0,1]."""
    n = 64
    theta = rng.uniform(0, 2*np.pi, n)
    omega = rng.normal(0, 0.4, n)
    # base coupling from active singles
    base = 0.9 * active.mean()
    # epistatic bonus: specific pairs contribute ONLY when both are active
    pairs = {(0, 3): 1.4, (1, 4): 1.2, (2, 5): 1.0}   # load-bearing-in-concert
    bonus = sum(w for (i, j), w in pairs.items() if active[i] and active[j])
    # substrate B implements the SAME law with different physics (phase kick vs pull)
    Kc = base + bonus
    r_hist = []
    for _ in range(120):
        if substrate == "A":
            mean_field = np.mean(np.exp(1j*theta))
            theta += 0.1*(omega + Kc*np.abs(mean_field)*np.sin(np.angle(mean_field)-theta))
        else:  # B: opposite mechanism (pairwise pull), same invariant target
            pull = Kc*np.mean(np.sin(theta[None,:]-theta[:,None]), axis=1)
            theta += 0.1*(omega + pull)
        r_hist.append(np.abs(np.mean(np.exp(1j*theta))))
    return float(np.mean(r_hist[-40:]))


def emergence(config: np.ndarray, substrate="A") -> float:
    vals = [_emergence(config.astype(bool), np.random.default_rng(1000+s), substrate)
            for s in range(SEEDS)]
    return float(np.mean(vals))


def null_band(substrate="A"):
    """Emergence with ALL components off = the null. Metric must sit ~here when dead."""
    off = np.zeros(K, int)
    vals = [_emergence(off.astype(bool), np.random.default_rng(9000+s), substrate) for s in range(SEEDS)]
    m, sd = float(np.mean(vals)), float(np.std(vals))
    return m, m + 2*sd


def ablate(substrate="A"):
    full = np.ones(K, int)
    E_full = emergence(full, substrate)
    null_m, null_hi = null_band(substrate)

    # main effects: knock out each single component
    singles = {}
    for i in range(K):
        c = full.copy(); c[i] = 0
        singles[i] = E_full - emergence(c, substrate)   # drop caused by removing i

    # pairwise interaction (epistasis) = difference-of-differences
    inter = {}
    for i, j in itertools.combinations(range(K), 2):
        cij = full.copy(); cij[i] = 0; cij[j] = 0
        E_ij = emergence(cij, substrate)
        # interaction: (E_full - E_ij) - (main_i + main_j). Nonzero => not additive.
        inter[(i, j)] = (E_full - E_ij) - (singles[i] + singles[j])

    # sampled triples (scale to full C(K,3) on Grok)
    rng = np.random.default_rng(0)
    triples = list(itertools.combinations(range(K), 3))
    rng.shuffle(triples)
    trip = {}
    for combo in triples[:N_TRIPLES]:
        c = full.copy()
        for i in combo: c[i] = 0
        trip[combo] = E_full - emergence(c, substrate)
    return dict(E_full=E_full, null=(null_m, null_hi), singles=singles, inter=inter, trip=trip)


def report():
    print(f"K={K} components, SEEDS={SEEDS}. Emergence = mean Kuramoto order parameter r.\n")
    A = ablate("A"); B = ablate("B")

    for name, R in (("SUBSTRATE A (mean-field)", A), ("SUBSTRATE B (pairwise pull)", B)):
        nm, nhi = R["null"]
        print(f"== {name} ==")
        print(f"  full emergence r = {R['E_full']:.3f} | null band = [{nm:.3f}, {nhi:.3f}]  "
              f"(full clears null: {R['E_full'] > nhi})")
        print("  single-knockout main effects (drop in r when removed):")
        for i in range(K):
            print(f"    comp {i}: {R['singles'][i]:+.3f}")
        strong = sorted(R["inter"].items(), key=lambda kv: -abs(kv[1]))[:3]
        print("  strongest pair interactions (epistasis, difference-of-differences):")
        for (i, j), v in strong:
            print(f"    ({i},{j}): {v:+.3f}   <- {'ONLY-IN-CONCERT' if abs(v)>0.02 else 'additive'}")
        print()

    # cross-substrate necessity under the fixed correspondence map
    print("== CROSS-SUBSTRATE NECESSITY (collapse in BOTH under fixed map) ==")
    thr = 0.03
    for i in range(K):
        j = CORRESPONDENCE[i]
        a_nec = A["singles"][i] > thr
        b_nec = B["singles"][j] > thr
        verdict = ("substrate-INDEPENDENT necessary" if (a_nec and b_nec)
                   else "substrate-specific" if (a_nec or b_nec) else "not necessary alone")
        print(f"  comp {i} <-> analog {j}: A={A['singles'][i]:+.3f} B={B['singles'][j]:+.3f}  -> {verdict}")
    print("\nNOTE: components that read 'not necessary alone' but appear in a strong pair")
    print("      interaction are the epistatic load-bearers single-knockout ablation would miss.")


if __name__ == "__main__":
    report()
