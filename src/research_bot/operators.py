"""Eight operator stubs plus D-UCB. Prompts only — no model API calls."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol

import numpy as np

from research_bot.schema import CROSSOVER_INFEASIBLE_PAIR_RATE, FrontierVentureCandidate

TRACK_B_FORBIDDEN_SAMPLING_KEYS = ("temperature", "top_p", "top_k")
DUCB_GAMMA_MIN = 0.92
DUCB_GAMMA_MAX = 0.98
DUCB_XI = 0.6


class OperatorId(str, Enum):
    cost_collapse_complement = "cost_collapse_complement"
    protocol_seam_mining = "protocol_seam_mining"
    autotriz_contradiction = "autotriz_contradiction"
    sit_closed_world = "sit_closed_world"
    fi2pop_wedge_crossover = "fi2pop_wedge_crossover"
    verbalized_sampling = "verbalized_sampling"
    recoding_decoding = "recoding_decoding"
    adversarial_verifiers_law = "adversarial_verifiers_law"


TRACK_B_OPERATORS = {
    OperatorId.verbalized_sampling,
    OperatorId.recoding_decoding,
    OperatorId.autotriz_contradiction,
    OperatorId.sit_closed_world,
}


class LocalSteeringBackend(Protocol):
    """Track A: logit CFG, residual steering, DRY → EES → XTC. GPU not required."""

    def logit_cfg(self, prompt: str, guidance_scale: float) -> str: ...

    def residual_steer(self, hidden: list[float], direction: list[float]) -> list[float]: ...

    def dry_ees_xtc(self, logits: list[float]) -> list[float]: ...


@dataclass(frozen=True)
class MutationPrompt:
    operator: OperatorId
    prompt: str
    track: str
    sampling: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.track == "B":
            for key in TRACK_B_FORBIDDEN_SAMPLING_KEYS:
                if key in self.sampling:
                    raise ValueError(f"Track B must not send {key}")


def _base(candidate: FrontierVentureCandidate, instruction: str) -> str:
    return (
        f"Mutate venture {candidate.name!r} ({candidate.stratum.value}).\n"
        f"Pitch: {candidate.terse_pitch_80_words}\n"
        f"Blueprint: {candidate.elaborated_blueprint}\n"
        f"{instruction}\n"
        "Return a FrontierVentureCandidate JSON that still clears the tarpit cone."
    )


def cost_collapse_complement(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.cost_collapse_complement,
        track="A",
        prompt=_base(
            candidate,
            "Invert the cost-collapse complement: what becomes scarce after inference "
            "and actuation get cheap? Push billing onto that scarce complement.",
        ),
    )


def protocol_seam_mining(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.protocol_seam_mining,
        track="A",
        prompt=_base(
            candidate,
            "Mine protocol seams and trust boundaries. Name the 2026 anchor, the "
            "missing primitive, and who cannot cross the seam without the product.",
        ),
    )


def autotriz_contradiction(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.autotriz_contradiction,
        track="B",
        prompt=_base(
            candidate,
            "Apply AutoTRIZ: state the improving vs worsening parameters, pick a "
            "contradiction-matrix inventive principle, and retune the venture.",
        ),
    )


def sit_closed_world(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.sit_closed_world,
        track="B",
        prompt=_base(
            candidate,
            "Apply SIT closed-world inversion: subtraction, division, task unification, "
            "attribute dependency, and multiplying without adding new objects.",
        ),
    )


def fi2pop_wedge_crossover(
    feasible: FrontierVentureCandidate,
    other: FrontierVentureCandidate,
) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.fi2pop_wedge_crossover,
        track="A",
        prompt=(
            f"FI-2Pop 2035 wedge crossover.\n"
            f"Parent A (feasible): {feasible.name}\n{feasible.terse_pitch_80_words}\n"
            f"Parent B: {other.name}\n{other.terse_pitch_80_words}\n"
            "Blend behavior coords, keep post-seat billing, and emit a 2035 wedge "
            f"that uses infeasible pairing about {CROSSOVER_INFEASIBLE_PAIR_RATE:.0%} of the time."
        ),
    )


def verbalized_sampling(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.verbalized_sampling,
        track="B",
        prompt=_base(
            candidate,
            "Track B Verbalized Sampling: list five tail hypotheses with verbalized "
            "probabilities. Do not request temperature, top_p, or top_k. Excavate the "
            "lowest-probability viable wedge.",
        ),
    )


def recoding_decoding(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.recoding_decoding,
        track="B",
        prompt=_base(
            candidate,
            "Track B Recoding-Decoding: recode the venture into a distant domain "
            "(grid ops, reinsurance, wet-lab GxP), then decode back with the foreign "
            "invariants preserved. No sampling parameters.",
        ),
    )


def adversarial_verifiers_law(candidate: FrontierVentureCandidate) -> MutationPrompt:
    return MutationPrompt(
        operator=OperatorId.adversarial_verifiers_law,
        track="A",
        prompt=_base(
            candidate,
            "Adversarial verifier's-law mutation: assume a 10x smarter base model. "
            "If the moat dies, rewrite until ten_x_smarter_base_model_effect is "
            "strengthens_moat or neutral and oracle_free_production_check stays true.",
        ),
    )


OPERATORS = {
    OperatorId.cost_collapse_complement: cost_collapse_complement,
    OperatorId.protocol_seam_mining: protocol_seam_mining,
    OperatorId.autotriz_contradiction: autotriz_contradiction,
    OperatorId.sit_closed_world: sit_closed_world,
    OperatorId.verbalized_sampling: verbalized_sampling,
    OperatorId.recoding_decoding: recoding_decoding,
    OperatorId.adversarial_verifiers_law: adversarial_verifiers_law,
}


@dataclass
class DiscountedUCB:
    """D-UCB over operators. gamma in [0.92, 0.98], xi=0.6, reward in [0,1]."""

    gamma: float = 0.95
    xi: float = DUCB_XI
    names: tuple[OperatorId, ...] = tuple(OperatorId)
    n: dict[OperatorId, float] = field(default_factory=dict)
    s: dict[OperatorId, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not (DUCB_GAMMA_MIN <= self.gamma <= DUCB_GAMMA_MAX):
            raise ValueError(f"gamma must be in [{DUCB_GAMMA_MIN}, {DUCB_GAMMA_MAX}]")
        if self.xi != DUCB_XI:
            raise ValueError("xi must be 0.6")
        for name in self.names:
            self.n.setdefault(name, 0.0)
            self.s.setdefault(name, 0.0)

    def update(self, chosen: OperatorId, reward: float) -> None:
        if not 0.0 <= reward <= 1.0:
            raise ValueError("reward must be in [0, 1]")
        for name in self.names:
            self.n[name] *= self.gamma
            self.s[name] *= self.gamma
        self.n[chosen] += 1.0
        self.s[chosen] += reward

    def select(self) -> OperatorId:
        total = sum(self.n.values()) + 1e-9
        best: OperatorId | None = None
        best_score = -1e18
        for name in self.names:
            if self.n[name] <= 1e-12:
                return name
            mean = self.s[name] / self.n[name]
            bonus = np.sqrt(self.xi * np.log(total) / self.n[name])
            score = mean + bonus
            if score > best_score:
                best_score = score
                best = name
        assert best is not None
        return best


def apply_operator(operator: OperatorId, candidate: FrontierVentureCandidate) -> MutationPrompt:
    if operator is OperatorId.fi2pop_wedge_crossover:
        return fi2pop_wedge_crossover(candidate, candidate)
    return OPERATORS[operator](candidate)
