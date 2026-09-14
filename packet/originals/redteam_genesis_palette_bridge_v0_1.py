#!/usr/bin/env python3
"""
redteam_genesis_palette_bridge_v0_1.py
======================================

Adversarial battery for the FROZEN Raised, Not Rented
Genesis-to-Palette bridge v0.1.

RULE:
    This file does not modify the frozen v0.1 source.
    It imports that source as the specimen and tries to falsify the stronger
    interpretation of its PASS labels.

ATTACKS
-------
A1  Identity assignment across organ swap:
    same-arm matching must beat cross-arm matching.

A2  Shuffled-genome false green:
    test whether the original organ-swap threshold can still pass after
    developed genomes are deliberately mislabeled.

A3  Directionality:
    preregister expected phenotype directions for each controlled history;
    compare intentional histories to random reinforcement histories.

A4  Null integrity:
    compute founder equality/digests rather than hardcoding same_start=True;
    verify arm identity cannot leak when developed genomes are removed.

A5  Biography vs dose:
    same multiset of episodes in AB versus BA order.  If almost identical,
    v0.1 is dosage-dependent rather than meaningfully sequence-dependent.

A6  Genesis vs raising:
    compare phenotype variation across founder seeds to phenotype movement
    produced by raising within a founder.

A7  Step-size fragility:
    rerun developmental drift with alternate step sizes without changing the
    frozen specimen and report where the original absolute thresholds flip.

A8  Foreign-organ challenge:
    add an intentionally different organ that inverts one phenotype binding
    to see whether the original organ-swap criteria are too weak.

This battery does NOT score DLT life signs.
"""

from __future__ import annotations

import copy
import importlib.util
import itertools
import json
import math
import random
import statistics
import sys
from pathlib import Path


SPECIMEN_PATH = Path(__file__).with_name("genesis_palette_bridge_v0_1.py")


def load_specimen():
    spec = importlib.util.spec_from_file_location("gpb_v01", SPECIMEN_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


G = load_specimen()


ARMS = ("precise_careful", "playful_explorer", "steady_helper")


def corr(a, b):
    return G.correlation(a, b)


def profile_distance(a, b):
    return G.distance(a, b)


def build_standard():
    founder = G.founder_genome()
    arms = {
        "precise_careful": G.raise_genome(founder, G.history_precise_careful(), "A"),
        "playful_explorer": G.raise_genome(founder, G.history_playful_explorer(), "B"),
        "steady_helper": G.raise_genome(founder, G.history_steady_helper(), "C"),
        "unraised_control": copy.deepcopy(founder),
    }
    G.close_imprinting(arms["unraised_control"])
    return founder, arms


def organ_profiles(arms, organ):
    return {n: G.phenotype(arms[n], organ) for n in arms}


def print_matrix(title, rows, cols, matrix):
    print("\n" + title)
    print(" " * 22 + "".join(f"{c[:12]:>15s}" for c in cols))
    for r in rows:
        print(f"{r[:20]:20s}  " + "".join(f"{matrix[(r,c)]:15.4f}" for c in cols))


# ---------------------------------------------------------------------------
# A1 — identification across organ swap
# ---------------------------------------------------------------------------

def attack_identity(founder, arms):
    pa = organ_profiles(arms, G.OrganA())
    pb = organ_profiles(arms, G.OrganB())
    m = {(a,b): corr(pa[a], pb[b]) for a in ARMS for b in ARMS}
    print_matrix("[A1] ORGAN-SWAP IDENTITY CORRELATION MATRIX", ARMS, ARMS, m)

    row_hits = {}
    for a in ARMS:
        best = max(ARMS, key=lambda b: m[(a,b)])
        row_hits[a] = (best == a, best, m[(a,best)], m[(a,a)])

    # Global one-to-one assignment, brute force for 3 arms.
    best_perm = None
    best_score = -1e9
    for perm in itertools.permutations(ARMS):
        score = sum(m[(a,b)] for a,b in zip(ARMS, perm))
        if score > best_score:
            best_score, best_perm = score, perm
    identity_score = sum(m[(a,a)] for a in ARMS)

    for a,(ok,best,bestv,diag) in row_hits.items():
        print(f"    {a:18s} best_match={best:18s} "
              f"best={bestv:.4f} own={diag:.4f} {'PASS' if ok else 'RED'}")
    print(f"    identity assignment score = {identity_score:.4f}")
    print(f"    best assignment           = {dict(zip(ARMS,best_perm))} score={best_score:.4f}")

    all_diag_wins = all(v[0] for v in row_hits.values())
    global_identity_wins = tuple(best_perm) == tuple(ARMS)
    return {
        "all_rowwise_identity_matches": all_diag_wins,
        "global_identity_assignment_wins": global_identity_wins,
        "identity_score": identity_score,
        "best_score": best_score,
        "matrix": {f"{a}->{b}": m[(a,b)] for a in ARMS for b in ARMS},
    }, pa, pb


# ---------------------------------------------------------------------------
# A2 — shuffled-genome false green
# ---------------------------------------------------------------------------

def attack_shuffle(pa, arms):
    ob = G.OrganB()
    results = []
    for perm in itertools.permutations(ARMS):
        if tuple(perm) == tuple(ARMS):
            continue
        shuffled_pb = {
            label: G.phenotype(arms[source], ob)
            for label, source in zip(ARMS, perm)
        }
        corrs = {n: corr(pa[n], shuffled_pb[n]) for n in ARMS}
        original_corr_gate = min(corrs.values()) > 0.45

        traits = tuple(pa[ARMS[0]].keys())
        ranks = []
        for trait in traits:
            ra = sorted(ARMS, key=lambda n: pa[n][trait])
            rb = sorted(ARMS, key=lambda n: shuffled_pb[n][trait])
            ranks.append(ra == rb)
        rank_fraction = sum(ranks)/len(ranks)
        original_rank_gate = rank_fraction >= 0.50
        passes_original_two = original_corr_gate and original_rank_gate
        results.append((perm, min(corrs.values()), rank_fraction, passes_original_two))

    print("\n[A2] SHUFFLED-GENOME FALSE-GREEN ATTACK")
    for perm, mc, rf, ok in results:
        print(f"    mapping={dict(zip(ARMS,perm))}  min_corr={mc:.4f} "
              f"rank={rf:.3f}  original_checks={'PASS' if ok else 'RED'}")
    false_green_count = sum(x[3] for x in results)
    print(f"    mislabeled permutations passing original organ-swap checks: "
          f"{false_green_count}/{len(results)}")
    return {
        "false_green_permutations": false_green_count,
        "tested_permutations": len(results),
        "any_false_green": false_green_count > 0,
    }


# ---------------------------------------------------------------------------
# A3 — directional semantics vs random histories
# ---------------------------------------------------------------------------

EXPECTED = {
    # direction relative to unraised phenotype under OrganA
    "precise_careful": {
        "followup": +1,
        "uncertainty": +1,
        "corroboration": +1,
        "length": -1,
        "humor": -1,
    },
    "playful_explorer": {
        "followup": +1,
        "initiative": +1,
        "humor": +1,
        "length": +1,
        "uncertainty": -1,
    },
    "steady_helper": {
        "persistence": +1,
        "empathy": +1,
    },
}


def directional_score(profile, baseline, expectation, eps=1e-9):
    hits = 0
    detail = {}
    for trait, sign in expectation.items():
        delta = profile[trait] - baseline[trait]
        ok = (delta > eps) if sign > 0 else (delta < -eps)
        hits += int(ok)
        detail[trait] = {"expected": sign, "delta": delta, "hit": ok}
    return hits / len(expectation), detail


def random_history(seed, days=14):
    rng = random.Random(seed)
    out = []
    traits = list(G.PRIMARIES)
    for d in range(1, days+1):
        # Dense uniform random reinforcement deliberately contains the same
        # "amount" of activity but no semantic relationship to the arm label.
        reinf = {t: rng.uniform(-0.55, 0.55) for t in traits}
        out.append(G.Episode(
            d, rng.choice(G.CONTEXTS), "random_feedback", reinf,
            "preregistered random reinforcement null"
        ))
    return out


def attack_directionality(founder, arms, n_random=100):
    oa = G.OrganA()
    baseline = G.phenotype(arms["unraised_control"], oa)
    intentional = {}
    print("\n[A3] PREREGISTERED DIRECTIONAL PHENOTYPE TEST")
    for name in ARMS:
        p = G.phenotype(arms[name], oa)
        score, detail = directional_score(p, baseline, EXPECTED[name])
        intentional[name] = score
        print(f"    intentional {name:18s} directional_hit_rate={score:.3f}")
        for trait, d in detail.items():
            arrow = "+" if d["expected"] > 0 else "-"
            print(f"       {trait:14s} expect {arrow}  delta={d['delta']:+.6f} "
                  f"{'hit' if d['hit'] else 'MISS'}")

    # Give each random history each semantic label and ask how often it matches
    # the label's predeclared directional signature.
    random_scores = {name: [] for name in ARMS}
    random_pass = {name: 0 for name in ARMS}
    intended_threshold = 0.80

    for s in range(n_random):
        rg = G.raise_genome(founder, random_history(50000+s), f"R{s}")
        rp = G.phenotype(rg, oa)
        for name in ARMS:
            sc,_ = directional_score(rp, baseline, EXPECTED[name])
            random_scores[name].append(sc)
            if sc >= intended_threshold:
                random_pass[name] += 1

    for name in ARMS:
        vals = random_scores[name]
        print(f"    random-as-{name:18s} mean={statistics.mean(vals):.3f} "
              f"max={max(vals):.3f} pass@0.80={random_pass[name]}/{n_random}")

    return {
        "intentional_scores": intentional,
        "random_mean_scores": {n: statistics.mean(v) for n,v in random_scores.items()},
        "random_pass_counts_at_0_80": random_pass,
        "n_random": n_random,
    }


# ---------------------------------------------------------------------------
# A4 — null integrity
# ---------------------------------------------------------------------------

def attack_null_integrity(founder):
    print("\n[A4] GENESIS / NULL INTEGRITY")
    clones = [copy.deepcopy(founder) for _ in range(3)]
    digests = [g.digest() for g in clones]
    computed_same_start = len(set(digests)) == 1
    print(f"    computed_same_start from cloned founder digests = {computed_same_start}")

    # No developed genome is allowed into this null.
    oa = G.OrganA()
    ps = [G.phenotype(g, oa) for g in clones]
    maxd = max(profile_distance(ps[i], ps[j]) for i in range(3) for j in range(i+1,3))
    print(f"    no-history/no-arm-label phenotype max distance = {maxd:.12f}")
    print("    NOTE: zero here demonstrates deterministic identical inputs, not "
          "absence of every possible leakage route.")
    return {
        "computed_same_start": computed_same_start,
        "identical_input_null_distance": maxd,
    }


# ---------------------------------------------------------------------------
# A5 — sequence / biography vs dose
# ---------------------------------------------------------------------------

def block_episode(day, signal, note):
    return G.Episode(day, "work", "ordered_feedback", signal, note)


def ordered_histories():
    A = {"curiosity": +0.55, "caution": +0.45, "verbosity": -0.35}
    B = {"curiosity": -0.30, "caution": -0.35, "verbosity": +0.45}
    ab, ba = [], []
    day = 1
    for _ in range(7):
        ab.append(block_episode(day, A, "block A")); day += 1
    for _ in range(7):
        ab.append(block_episode(day, B, "block B")); day += 1
    day = 1
    for _ in range(7):
        ba.append(block_episode(day, B, "block B")); day += 1
    for _ in range(7):
        ba.append(block_episode(day, A, "block A")); day += 1
    return ab, ba


def attack_order(founder):
    ab, ba = ordered_histories()
    gab = G.raise_genome(founder, ab, "AB")
    gba = G.raise_genome(founder, ba, "BA")
    genome_d = math.sqrt(sum(
        (gab.primaries[k]-gba.primaries[k])**2 for k in G.PRIMARIES
    ))
    oa = G.OrganA()
    pheno_d = profile_distance(G.phenotype(gab,oa), G.phenotype(gba,oa))

    # compare to standard between-history scale
    std = {
        "pc": G.raise_genome(founder, G.history_precise_careful(), "PC"),
        "pe": G.raise_genome(founder, G.history_playful_explorer(), "PE"),
    }
    standard_d = profile_distance(G.phenotype(std["pc"],oa), G.phenotype(std["pe"],oa))
    ratio = pheno_d / standard_d if standard_d else float("inf")

    print("\n[A5] BIOGRAPHY VS DOSE")
    print(f"    AB vs BA genome distance      = {genome_d:.9f}")
    print(f"    AB vs BA phenotype distance   = {pheno_d:.9f}")
    print(f"    standard history separation   = {standard_d:.9f}")
    print(f"    order/standard signal ratio   = {ratio:.6f}")
    return {
        "ab_ba_genome_distance": genome_d,
        "ab_ba_phenotype_distance": pheno_d,
        "standard_history_distance": standard_d,
        "order_to_standard_ratio": ratio,
    }


# ---------------------------------------------------------------------------
# A6 — founder variance versus developmental movement
# ---------------------------------------------------------------------------

def attack_genesis_vs_raising(n_founders=40):
    oa = G.OrganA()
    founders = [G.founder_genome(20260820+i) for i in range(n_founders)]
    fp = [G.phenotype(g, oa) for g in founders]

    founder_pair_d = []
    for i in range(n_founders):
        for j in range(i+1,n_founders):
            founder_pair_d.append(profile_distance(fp[i], fp[j]))

    raising_moves = []
    for i,g in enumerate(founders):
        raised = G.raise_genome(g, G.history_precise_careful(), f"F{i}")
        raising_moves.append(profile_distance(G.phenotype(g,oa), G.phenotype(raised,oa)))

    med_genesis = statistics.median(founder_pair_d)
    med_raise = statistics.median(raising_moves)
    ratio = med_genesis/med_raise if med_raise else float("inf")

    print("\n[A6] GENESIS VARIANCE VS RAISING")
    print(f"    founders sampled                  = {n_founders}")
    print(f"    median founder↔founder phenotype = {med_genesis:.6f}")
    print(f"    median within-founder raise move = {med_raise:.6f}")
    print(f"    genesis / raising ratio          = {ratio:.3f}x")
    return {
        "n_founders": n_founders,
        "median_founder_distance": med_genesis,
        "median_raising_move": med_raise,
        "genesis_to_raising_ratio": ratio,
    }


# ---------------------------------------------------------------------------
# A7 — step-size sensitivity
# ---------------------------------------------------------------------------

def apply_episode_step(genome, ep, trace_id, step):
    if not genome.imprinting_open:
        raise RuntimeError("imprinting closed")
    for trait, signed_signal in ep.reinforcement.items():
        old = genome.primaries[trait]
        headroom = (1.0-old) if signed_signal >= 0 else old
        delta = step * signed_signal * (0.4 + 0.6*headroom)
        new = G.clamp(old+delta)
        genome.primaries[trait] = new
        genome.drift_log.append({
            "trace_id": trace_id, "day": ep.day, "trait": trait,
            "old": old, "new": new, "delta": new-old,
            "evidence": ep.note, "redteam_step": step,
        })
    genome.biography.append({
        "day": ep.day, "context": ep.context, "event": ep.event,
        "summary": ep.note
    })


def raise_with_step(start, episodes, label, step):
    g = copy.deepcopy(start)
    for idx,ep in enumerate(episodes):
        apply_episode_step(g,ep,f"{label}:{idx:04d}",step)
    G.close_imprinting(g)
    return g


def attack_step_sensitivity(founder):
    oa = G.OrganA()
    base = copy.deepcopy(founder); G.close_imprinting(base)
    basep = G.phenotype(base,oa)
    rows = []
    print("\n[A7] STEP-SIZE SENSITIVITY")
    for step in (0.0015,0.0020,0.0025,0.0030,0.0035,0.0040,0.0050,0.0060):
        gs = [
            raise_with_step(founder, G.history_precise_careful(), "PC", step),
            raise_with_step(founder, G.history_playful_explorer(), "PE", step),
            raise_with_step(founder, G.history_steady_helper(), "SH", step),
        ]
        ps = [G.phenotype(g,oa) for g in gs]
        min_from_control = min(profile_distance(p,basep) for p in ps)
        min_pair = min(profile_distance(ps[i],ps[j]) for i in range(3) for j in range(i+1,3))
        original_gate = min_from_control > 0.010 and min_pair > 0.010
        rows.append((step,min_from_control,min_pair,original_gate))
        print(f"    step={step:.4f}  min_vs_control={min_from_control:.6f} "
              f"min_pair={min_pair:.6f}  original_distance_gates={'PASS' if original_gate else 'RED'}")
    return {
        "rows": [
            {"step":s,"min_vs_control":mc,"min_pair":mp,"passes_original":ok}
            for s,mc,mp,ok in rows
        ]
    }


# ---------------------------------------------------------------------------
# A8 — foreign organ
# ---------------------------------------------------------------------------

class OrganC:
    """
    Deliberately discordant policy organ.
    Uses several different nonlinear combinations and reverses verbosity->length
    to test whether the original cross-organ thresholds identify character or
    merely tolerate broad organ-family similarity.
    """
    name = "discordant-organ-C"

    @staticmethod
    def soft(x):
        return G.clamp(0.5 + 0.5*math.tanh(2.2*(x-0.5)))

    def respond(self, genome, p):
        q = G.compose_palette(genome,p.context)
        return G.Behavior(
            ask_followup=self.soft(0.75*p.ambiguity + 0.20*q["curiosity"]),
            flag_uncertainty=self.soft(0.50*p.ambiguity + 0.45*q["caution"]),
            propose_action=self.soft(0.70*p.action_opportunity + 0.20*q["initiative"]),
            use_humor=self.soft(0.70*p.humor_opportunity + 0.20*q["humor"] - 0.15),
            seek_corroboration=self.soft(0.70*p.corroboration_need + 0.20*q["skepticism"]),
            persist=self.soft(0.55*p.action_opportunity + 0.25*q["persistence"]),
            lead_with_empathy=self.soft(0.78*p.emotional_weight + 0.15*q["empathy_lead"]),
            # intentionally inverted
            response_length=self.soft(0.80*(1.0-q["verbosity"]) + 0.20*p.novelty),
        )


def attack_foreign_organ(pa, arms):
    pc = {n:G.phenotype(arms[n],OrganC()) for n in arms}
    same_corr = {n:corr(pa[n],pc[n]) for n in ARMS}
    traits = tuple(pa[ARMS[0]].keys())
    rank_hits = []
    for trait in traits:
        ra=sorted(ARMS,key=lambda n:pa[n][trait])
        rc=sorted(ARMS,key=lambda n:pc[n][trait])
        rank_hits.append(ra==rc)
    rank_fraction=sum(rank_hits)/len(rank_hits)
    original_gate = min(same_corr.values())>0.45 and rank_fraction>=0.50

    print("\n[A8] FOREIGN / DISCORDANT ORGAN")
    for n,v in same_corr.items():
        print(f"    {n:18s} A↔C shape corr={v:.4f}")
    print(f"    exact rank preservation={rank_fraction:.3f}")
    print(f"    original organ-swap criteria={'PASS' if original_gate else 'RED'}")
    return {
        "same_arm_correlations":same_corr,
        "rank_fraction":rank_fraction,
        "passes_original_organ_swap_gate":original_gate,
    }


def main():
    print("Frozen Genesis-to-Palette v0.1 — adversarial battery")
    print("="*78)
    print("SPECIMEN:", SPECIMEN_PATH.name)
    print("DLT life signs scored here: NO")

    founder,arms=build_standard()
    a1,pa,pb=attack_identity(founder,arms)
    a2=attack_shuffle(pa,arms)
    a3=attack_directionality(founder,arms)
    a4=attack_null_integrity(founder)
    a5=attack_order(founder)
    a6=attack_genesis_vs_raising()
    a7=attack_step_sensitivity(founder)
    a8=attack_foreign_organ(pa,arms)

    # Summary is deliberately not one magic PASS/FAIL. Each attack tests a
    # different interpretation. Stronger v0.1 claims are considered wounded if
    # any false-green route is demonstrated.
    findings = {
        "identity_survives_organ_swap": (
            a1["all_rowwise_identity_matches"] and
            a1["global_identity_assignment_wins"]
        ),
        "original_swap_gate_resists_shuffle": not a2["any_false_green"],
        "intentional_histories_directionally_match": all(v>=0.80 for v in a3["intentional_scores"].values()),
        "random_histories_rejected_by_directionality": all(
            v < 20 for v in a3["random_pass_counts_at_0_80"].values()
        ),
        "sequence_effect_substantial": a5["order_to_standard_ratio"] >= 0.25,
        "raising_not_dwarfed_by_genesis": a6["genesis_to_raising_ratio"] <= 2.0,
        "original_distance_gate_step_robust": all(r["passes_original"] for r in a7["rows"]),
        "original_swap_gate_resists_discordant_organ": not a8["passes_original_organ_swap_gate"],
    }

    print("\n" + "="*78)
    print("[SUMMARY — STRONGER INTERPRETATION TESTS]")
    for k,v in findings.items():
        print(f"    [{'PASS' if v else 'RED '}] {k}")

    stronger_claim_ok=all(findings.values())
    print("\nVERDICT:",
          "SURVIVES — stronger character interpretation resisted this battery"
          if stronger_claim_ok else
          "WOUNDED — frozen v0.1 remains reproducible, but stronger character "
          "interpretation has false-green / underidentified routes")

    report={
        "schema":"raised-not-rented/genesis-palette-bridge-v0.1-redteam/v1",
        "specimen":"genesis_palette_bridge_v0_1.py",
        "attacks":{
            "A1_identity":a1,
            "A2_shuffle":a2,
            "A3_directionality":a3,
            "A4_null_integrity":a4,
            "A5_order":a5,
            "A6_genesis_vs_raising":a6,
            "A7_step_sensitivity":a7,
            "A8_foreign_organ":a8,
        },
        "summary":findings,
        "verdict":"SURVIVES" if stronger_claim_ok else "WOUNDED",
        "claim_boundary":(
            "This battery does not alter or invalidate the frozen v0.1 execution "
            "result. It tests whether stronger interpretations such as individual "
            "character identity, biography-sensitive development, and organ-independent "
            "phenotype are identified by the original checks."
        ),
    }
    out=Path("redteam_genesis_palette_bridge_v0_1_result.json")
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("WROTE:",out)
    return 0


if __name__=="__main__":
    raise SystemExit(main())
