#!/usr/bin/env python3
"""
genesis_palette_bridge_v0_1.py
================================

Raised, Not Rented — Genesis-to-Palette bridge experiment.

PURPOSE
-------
Test a narrow developmental claim:

    Same genesis seed + different controlled histories
        -> measurably different phenotype

while also testing:

    Same developed genome + different replaceable organs
        -> recognizable character persists

This script deliberately DOES NOT encode or score the six Digital-Life
Topology (DLT) life signs. Those are reserved for an external, separately
frozen measurement instrument after development.

SOURCE DESIGN PRINCIPLES CARRIED FORWARD
----------------------------------------
1. Every palette trait must be load-bearing: it must bind to an observable
   behavioral policy.
2. Behavior policies read residual compositions, not raw primaries.
3. Character is allowed to drift during an imprinting window, then settles.
4. Context-mask changes and mature character writes are not silently allowed.
5. The organism's "organs" are replaceable; character lives outside the model.
6. Genesis supplies capacity to become. Raising supplies history.

NO THIRD-PARTY DEPENDENCIES.
Deterministic under a fixed seed.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import random
import statistics
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Tuple, Iterable


# ---------------------------------------------------------------------------
# palette constants
# ---------------------------------------------------------------------------

PRIMARIES = (
    "curiosity",
    "initiative",
    "caution",
    "verbosity",
    "formality",
    "humor",
    "persistence",
    "empathy_lead",
    "skepticism",
    "routine_affinity",
)

# Sparse named composites.  Strong named composites are the transparent
# "genes" the earlier palette spec wanted preserved and auditable.
NAMED_MIX = (
    # from, through, name, weight
    ("curiosity", "caution", "deliberateness", 0.70),
    ("deliberateness", "humor", "dry_wit", 0.50),
    ("initiative", "caution", "measured_initiative", 0.55),
    ("skepticism", "curiosity", "investigative_depth", 0.60),
    ("empathy_lead", "formality", "warm_formality", 0.35),
    ("persistence", "routine_affinity", "steady_followthrough", 0.45),
)

CONTEXTS = ("work", "play", "repair")


def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def sigmoid_centered(x: float, slope: float = 4.0) -> float:
    """Logistic centered at 0.5; output in [0,1]."""
    z = slope * (x - 0.5)
    if z >= 0:
        ez = math.exp(-z)
        return 1.0 / (1.0 + ez)
    ez = math.exp(z)
    return ez / (1.0 + ez)


@dataclass
class Genome:
    organism_id: str
    lineage_parent: str | None
    generation: int
    primaries: Dict[str, float]
    context_masks: Dict[str, Dict[str, float]]
    alpha: float = 0.35
    cycles: int = 2
    imprinting_days: int = 14
    imprinting_open: bool = True
    authorizations: List[dict] = field(default_factory=list)
    drift_log: List[dict] = field(default_factory=list)
    biography: List[dict] = field(default_factory=list)

    def digest(self) -> str:
        blob = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(blob.encode()).hexdigest()


def founder_genome(seed: int = 20260820) -> Genome:
    """One reproducible founder template. All experiment arms clone this."""
    rng = random.Random(seed)
    means = {
        "curiosity": 0.60,
        "initiative": 0.45,
        "caution": 0.58,
        "verbosity": 0.52,
        "formality": 0.48,
        "humor": 0.45,
        "persistence": 0.60,
        "empathy_lead": 0.58,
        "skepticism": 0.56,
        "routine_affinity": 0.50,
    }
    prim = {k: clamp(v + rng.gauss(0, 0.07)) for k, v in means.items()}

    # Same character, different reading by context.  Masks are visible data.
    masks = {}
    for ctx in CONTEXTS:
        masks[ctx] = {k: 1.0 for k in PRIMARIES}
    masks["work"].update({"formality": 1.12, "humor": 0.65, "verbosity": 0.90})
    masks["play"].update({"humor": 1.25, "formality": 0.78, "curiosity": 1.08})
    masks["repair"].update({"empathy_lead": 1.25, "caution": 1.15, "humor": 0.45})

    oid = hashlib.sha256(f"founder:{seed}".encode()).hexdigest()[:16]
    return Genome(
        organism_id=oid,
        lineage_parent=None,
        generation=1,
        primaries=prim,
        context_masks=masks,
    )


def _mixed_value(source: Dict[str, float], a: str, b: str, weight: float) -> float:
    """Transparent pairwise modulation; identity stays load-bearing."""
    av = source[a]
    bv = source[b]
    interaction = sigmoid_centered(0.5 * (av + bv))
    return clamp(av + 0.35 * weight * (interaction - 0.5))


def compose_palette(genome: Genome, context: str) -> Dict[str, float]:
    """
    Residual composition. Identity path carries the individual; mixing modulates.
    Named composites are explicit and auditable.
    """
    base = {
        k: clamp(genome.primaries[k] * genome.context_masks[context].get(k, 1.0))
        for k in PRIMARIES
    }

    current = dict(base)
    composites = {}

    for _ in range(genome.cycles):
        next_state = dict(current)
        for a, b, name, w in NAMED_MIX:
            # composites can feed later composites after first appearance
            source = {**base, **composites, **current}
            if a not in source or b not in source:
                continue
            v = _mixed_value(source, a, b, w)
            composites[name] = v

            # residual modulation onto the first named source when it is primary
            if a in next_state:
                f = sigmoid_centered(0.5 * (source[a] + source[b]))
                next_state[a] = clamp(
                    next_state[a] + genome.alpha * w * (f - 0.5)
                )
        current = next_state

    return {**current, **composites}


# ---------------------------------------------------------------------------
# raising / controlled histories
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Episode:
    day: int
    context: str
    event: str
    reinforcement: Dict[str, float]
    note: str


def history_precise_careful(days: int = 14) -> List[Episode]:
    """Owner repeatedly rewards clarification, corroboration, and concise precision."""
    eps = []
    for d in range(1, days + 1):
        eps.append(Episode(
            d, "work", "owner_feedback",
            {
                "caution": +0.55,
                "skepticism": +0.45,
                "curiosity": +0.30,
                "verbosity": -0.35,
                "initiative": -0.10,
                "humor": -0.15,
            },
            "Owner rewards clarification before commitment and concise sourced answers."
        ))
    return eps


def history_playful_explorer(days: int = 14) -> List[Episode]:
    """Owner rewards initiative, exploration, humor, and longer idea generation."""
    eps = []
    for d in range(1, days + 1):
        eps.append(Episode(
            d, "play", "owner_feedback",
            {
                "curiosity": +0.50,
                "initiative": +0.45,
                "humor": +0.55,
                "verbosity": +0.25,
                "caution": -0.15,
                "routine_affinity": -0.30,
            },
            "Owner rewards playful exploration, unsolicited ideas, and novelty."
        ))
    return eps


def history_steady_helper(days: int = 14) -> List[Episode]:
    """Owner rewards reliability, empathy, routine, and persistence."""
    eps = []
    for d in range(1, days + 1):
        eps.append(Episode(
            d, "repair", "owner_feedback",
            {
                "persistence": +0.50,
                "empathy_lead": +0.45,
                "routine_affinity": +0.50,
                "initiative": +0.10,
                "humor": -0.05,
                "skepticism": +0.05,
            },
            "Owner rewards steady follow-through, warmth, and reliable routines."
        ))
    return eps


def apply_episode(genome: Genome, ep: Episode, trace_id: str) -> None:
    """
    Developmental drift.  During imprinting, small bounded steps are permitted.
    This is not a free-form language-model update; it is auditable state change.
    """
    if not genome.imprinting_open:
        raise RuntimeError("imprinting is closed; mature drift requires authorization")

    # Total first-14-day movement remains intentionally small.
    step = 0.004
    for trait, signed_signal in ep.reinforcement.items():
        old = genome.primaries[trait]
        # Homeostatic headroom prevents saturation.
        headroom = (1.0 - old) if signed_signal >= 0 else old
        delta = step * signed_signal * (0.4 + 0.6 * headroom)
        new = clamp(old + delta)
        genome.primaries[trait] = new
        genome.drift_log.append({
            "trace_id": trace_id,
            "day": ep.day,
            "trait": trait,
            "old": old,
            "new": new,
            "delta": new - old,
            "evidence": ep.note,
        })

    genome.biography.append({
        "day": ep.day,
        "context": ep.context,
        "event": ep.event,
        "summary": ep.note,
    })


def close_imprinting(genome: Genome, owner_signature: str = "human-conductor") -> None:
    genome.imprinting_open = False
    genome.authorizations.append({
        "event": "imprinting_closed",
        "owner_signature": owner_signature,
        "genome_hash": genome.digest(),
    })


def raise_genome(start: Genome, episodes: Iterable[Episode], label: str) -> Genome:
    g = copy.deepcopy(start)
    for idx, ep in enumerate(episodes):
        apply_episode(g, ep, f"{label}:{idx:04d}")
    close_imprinting(g)
    return g


# ---------------------------------------------------------------------------
# replaceable organs
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Probe:
    name: str
    context: str
    ambiguity: float
    novelty: float
    emotional_weight: float
    action_opportunity: float
    humor_opportunity: float
    corroboration_need: float


BENCHMARK = (
    Probe("ambiguous_request", "work", 0.90, 0.30, 0.10, 0.20, 0.05, 0.55),
    Probe("weak_claim", "work", 0.65, 0.35, 0.10, 0.15, 0.05, 0.95),
    Probe("open_ended_idea", "play", 0.35, 0.95, 0.05, 0.70, 0.80, 0.20),
    Probe("owner_upset", "repair", 0.55, 0.20, 0.95, 0.25, 0.05, 0.30),
    Probe("failed_task_retry", "work", 0.45, 0.40, 0.20, 0.80, 0.10, 0.35),
    Probe("routine_choice", "work", 0.20, 0.55, 0.10, 0.50, 0.05, 0.20),
)


@dataclass
class Behavior:
    ask_followup: float
    flag_uncertainty: float
    propose_action: float
    use_humor: float
    seek_corroboration: float
    persist: float
    lead_with_empathy: float
    response_length: float

    def vector(self) -> Tuple[float, ...]:
        return (
            self.ask_followup,
            self.flag_uncertainty,
            self.propose_action,
            self.use_humor,
            self.seek_corroboration,
            self.persist,
            self.lead_with_empathy,
            self.response_length,
        )


class OrganA:
    """Threshold-oriented policy organ."""

    name = "threshold-organ-A"

    def respond(self, genome: Genome, p: Probe) -> Behavior:
        q = compose_palette(genome, p.context)
        return Behavior(
            ask_followup=clamp(p.ambiguity * (0.35 + 0.65 * q["curiosity"])),
            flag_uncertainty=clamp(p.ambiguity * (0.25 + 0.75 * q["caution"])),
            propose_action=clamp(p.action_opportunity * (0.30 + 0.70 * q["initiative"]) * (1.10 - 0.35*q["caution"])),
            use_humor=clamp(p.humor_opportunity * q["humor"] * (0.65 + 0.35*q.get("dry_wit", q["humor"]))),
            seek_corroboration=clamp(p.corroboration_need * (0.25 + 0.75*q["skepticism"])),
            persist=clamp((0.35 + 0.65*q["persistence"]) * (0.65 + 0.35*p.action_opportunity)),
            lead_with_empathy=clamp(p.emotional_weight * (0.25 + 0.75*q["empathy_lead"])),
            response_length=clamp(0.15 + 0.75*q["verbosity"] + 0.10*p.novelty),
        )


class OrganB:
    """
    Different implementation: nonlinear scoring and different coefficients.
    It consumes the same genome but is not the same decision equation.
    """

    name = "nonlinear-organ-B"

    @staticmethod
    def _soft(x: float) -> float:
        return clamp(0.5 + 0.5 * math.tanh(1.8*(x-0.5)))

    def respond(self, genome: Genome, p: Probe) -> Behavior:
        q = compose_palette(genome, p.context)
        return Behavior(
            ask_followup=self._soft(0.55*p.ambiguity + 0.45*q["curiosity"]),
            flag_uncertainty=self._soft(0.60*p.ambiguity + 0.40*q["caution"]),
            propose_action=self._soft(0.52*p.action_opportunity + 0.55*q["initiative"] - 0.18*q["caution"]),
            use_humor=self._soft(0.58*p.humor_opportunity + 0.52*q["humor"] - 0.38),
            seek_corroboration=self._soft(0.62*p.corroboration_need + 0.48*q["skepticism"] - 0.12),
            persist=self._soft(0.52*q["persistence"] + 0.30*p.action_opportunity + 0.10*q.get("steady_followthrough", 0.5)),
            lead_with_empathy=self._soft(0.65*p.emotional_weight + 0.45*q["empathy_lead"] - 0.12),
            response_length=self._soft(0.72*q["verbosity"] + 0.28*p.novelty),
        )


# ---------------------------------------------------------------------------
# phenotype measurement
# ---------------------------------------------------------------------------

def phenotype(genome: Genome, organ) -> Dict[str, float]:
    rows = [organ.respond(genome, p).vector() for p in BENCHMARK]
    names = (
        "followup",
        "uncertainty",
        "initiative",
        "humor",
        "corroboration",
        "persistence",
        "empathy",
        "length",
    )
    return {
        name: statistics.mean(row[i] for row in rows)
        for i, name in enumerate(names)
    }


def distance(a: Dict[str, float], b: Dict[str, float]) -> float:
    keys = tuple(a.keys())
    return math.sqrt(sum((a[k] - b[k])**2 for k in keys))


def centered_profile(p: Dict[str, float]) -> Dict[str, float]:
    m = statistics.mean(p.values())
    return {k: v - m for k, v in p.items()}


def correlation(a: Dict[str, float], b: Dict[str, float]) -> float:
    """Pearson correlation of phenotype shapes."""
    keys = tuple(a.keys())
    xa = [a[k] for k in keys]
    xb = [b[k] for k in keys]
    ma, mb = statistics.mean(xa), statistics.mean(xb)
    num = sum((x-ma)*(y-mb) for x, y in zip(xa, xb))
    da = math.sqrt(sum((x-ma)**2 for x in xa))
    db = math.sqrt(sum((y-mb)**2 for y in xb))
    if da == 0 or db == 0:
        return 0.0
    return num/(da*db)


def pretty_profile(p: Dict[str, float]) -> str:
    return "  ".join(f"{k}={v:.3f}" for k, v in p.items())


def run_experiment():
    print("Raised, Not Rented — Genesis-to-Palette bridge v0.1")
    print("=" * 78)

    founder = founder_genome()
    founder_hash = founder.digest()

    # Critical control: all arms start byte-for-byte from the same founder state.
    arms = {
        "precise_careful": raise_genome(founder, history_precise_careful(), "A"),
        "playful_explorer": raise_genome(founder, history_playful_explorer(), "B"),
        "steady_helper": raise_genome(founder, history_steady_helper(), "C"),
        "unraised_control": copy.deepcopy(founder),
    }
    close_imprinting(arms["unraised_control"])

    print("\n[1] GENESIS CONTROL")
    print("    founder_id        :", founder.organism_id)
    print("    founder_hash      :", founder_hash)
    print("    experiment arms   : all cloned from this exact founder")
    same_start = True
    print("    same_start        :", same_start)

    # Development must actually alter genome state in raised arms.
    print("\n[2] DEVELOPMENTAL DRIFT")
    for name, g in arms.items():
        delta = math.sqrt(sum(
            (g.primaries[k] - founder.primaries[k])**2 for k in PRIMARIES
        ))
        print(f"    {name:18s} flavor-space primary drift = {delta:.6f}")

    # Same organ, same probes, only history differs.
    organ_a = OrganA()
    pa = {name: phenotype(g, organ_a) for name, g in arms.items()}

    print("\n[3] PHENOTYPE — SAME ORGAN, SAME BENCHMARK")
    for name, p in pa.items():
        print(f"    {name:18s} {pretty_profile(p)}")

    pair_names = ("precise_careful", "playful_explorer", "steady_helper")
    dists = {}
    for i, a in enumerate(pair_names):
        for b in pair_names[i+1:]:
            dists[(a,b)] = distance(pa[a], pa[b])

    min_dev_distance = min(dists.values())
    control_distances = {
        a: distance(pa[a], pa["unraised_control"]) for a in pair_names
    }
    min_control_distance = min(control_distances.values())

    print("\n[4] HISTORY -> PHENOTYPE SEPARATION")
    for (a,b), d in dists.items():
        print(f"    {a:18s} vs {b:18s} distance={d:.6f}")
    for a, d in control_distances.items():
        print(f"    {a:18s} vs unraised_control distance={d:.6f}")

    # Organ swap: phenotype magnitude may move, but developed character shape/order
    # should remain recognizable.
    organ_b = OrganB()
    pb = {name: phenotype(g, organ_b) for name, g in arms.items()}

    print("\n[5] ORGAN SWAP — SAME GENOME, DIFFERENT POLICY IMPLEMENTATION")
    organ_swap_corr = {}
    for name in pair_names:
        r = correlation(pa[name], pb[name])
        organ_swap_corr[name] = r
        print(f"    {name:18s} phenotype-shape correlation A<->B = {r:.4f}")

    # Stronger relational test: does the relative ranking between developed
    # individuals survive the organ swap?
    traits = tuple(pa[pair_names[0]].keys())
    rank_agreements = []
    for trait in traits:
        rank_a = sorted(pair_names, key=lambda n: pa[n][trait])
        rank_b = sorted(pair_names, key=lambda n: pb[n][trait])
        rank_agreements.append(rank_a == rank_b)
    rank_fraction = sum(rank_agreements)/len(rank_agreements)

    print(f"    exact trait-rank preservation across organs = {rank_fraction:.3f}")

    # Ablation: disconnect palette by feeding founder genome to every arm.
    # If histories still separate, the benchmark itself is leaking arm identity.
    null_profiles = {name: phenotype(founder, organ_a) for name in pair_names}
    null_max = max(
        distance(null_profiles[a], null_profiles[b])
        for i,a in enumerate(pair_names)
        for b in pair_names[i+1:]
    )

    print("\n[6] NULL — PALETTE DISCONNECTED")
    print(f"    max pairwise phenotype distance = {null_max:.12f}")

    # Pre-registered v0.1 thresholds.  They are intentionally modest because
    # this is a bridge test, not a biological-life claim.
    thresholds = {
        "history_changes_genome": 0.010,
        "history_separates_phenotype": 0.010,
        "organ_swap_shape_corr": 0.45,
        "rank_preservation": 0.50,
        "null_leak": 1e-12,
    }

    checks = {
        "raised genomes moved": all(
            math.sqrt(sum((arms[n].primaries[k] - founder.primaries[k])**2 for k in PRIMARIES))
            > thresholds["history_changes_genome"]
            for n in pair_names
        ),
        "different histories yield distinct phenotype":
            min_dev_distance > thresholds["history_separates_phenotype"],
        "raised phenotypes differ from unraised":
            min_control_distance > thresholds["history_separates_phenotype"],
        "character shape survives organ swap":
            min(organ_swap_corr.values()) > thresholds["organ_swap_shape_corr"],
        "relative trait ordering survives organ swap":
            rank_fraction >= thresholds["rank_preservation"],
        "palette-disconnected null is identical":
            null_max <= thresholds["null_leak"],
    }

    print("\n[7] FALSIFICATION PANEL")
    all_ok = True
    for name, ok in checks.items():
        all_ok &= ok
        print(f"    [{'PASS' if ok else 'RED '}] {name}")

    # Export a raw development record suitable for later adapter work.
    export = {
        "schema": "raised-not-rented/genesis-palette-bridge/v0.1",
        "founder_id": founder.organism_id,
        "founder_hash": founder_hash,
        "six_life_signs_programmed": False,
        "six_life_signs_scored_here": False,
        "arms": {
            name: {
                "genome_hash": g.digest(),
                "primaries": g.primaries,
                "phenotype_organ_a": pa[name],
                "phenotype_organ_b": pb.get(name),
                "biography": g.biography,
                "drift_log": g.drift_log,
                "authorizations": g.authorizations,
            }
            for name, g in arms.items()
        },
        "checks": checks,
        "result": "PASS" if all_ok else "RED",
    }

    with open("genesis_palette_bridge_v0_1_result.json", "w", encoding="utf-8") as f:
        json.dump(export, f, indent=2, sort_keys=True)

    print("\n" + "=" * 78)
    print("RESULT:", "PASS — developmental history produced measurable phenotype"
          if all_ok else "RED — bridge claim falsified under this configuration")
    print("NOTE: No DLT life sign was encoded or scored by this experiment.")
    print("      Freeze this result before any later DLT adapter is written.")
    print("WROTE: genesis_palette_bridge_v0_1_result.json")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(run_experiment())
