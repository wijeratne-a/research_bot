"""Pydantic v2 FrontierVentureCandidate schema."""

from __future__ import annotations

from enum import Enum
from typing import Annotated

from pydantic import BaseModel, Field, field_validator, model_validator

BANNED_PHRASES = (
    "ai-powered chatbot",
    "rag over your documents",
    "ai sdr",
    "copilot for",
    "wrapper around",
    "prompt marketplace",
    "chat with your pdf",
)

BEHAVIOR_DIM = 5
OBJECTIVE_DIM = 4
CELL_COUNT = 60
FEASIBLE_F4 = 0.45
FEASIBLE_F2 = 0.40
CROSSOVER_INFEASIBLE_PAIR_RATE = 0.20
MARGIN_MIN = 55.0
MARGIN_MAX = 95.0


class EconomicStratum(str, Enum):
    stratum_1_agentic_trust_settlement = "stratum_1_agentic_trust_settlement"
    stratum_2_verifiable_compute_reinsurance = "stratum_2_verifiable_compute_reinsurance"
    stratum_3_energy_physical_atoms = "stratum_3_energy_physical_atoms"
    stratum_4_frontier_2030_2035 = "stratum_4_frontier_2030_2035"


class AnchorType(str, Enum):
    protocol_gap = "protocol_gap"
    physical_bottleneck = "physical_bottleneck"
    regulatory_mandate = "regulatory_mandate"
    actuarial_failure = "actuarial_failure"


class BillingUnit(str, Enum):
    bps_clearing_or_risk_toll = "bps_clearing_or_risk_toll"
    verified_outcome_escrow = "verified_outcome_escrow"
    reinsurance_ceding_spread = "reinsurance_ceding_spread"
    compute_arbitrage_gainshare = "compute_arbitrage_gainshare"
    per_attested_verification = "per_attested_verification"
    abs_origination_plus_data_royalty = "abs_origination_plus_data_royalty"
    microvm_plus_escalation_take_rate = "microvm_plus_escalation_take_rate"


class TenXSmarterBaseModelEffect(str, Enum):
    strengthens_moat = "strengthens_moat"
    neutral = "neutral"
    destroys_moat = "destroys_moat"


class ProtocolSeamAnchor(BaseModel):
    anchor_type: AnchorType
    anchor_2026: str = Field(min_length=12)
    description: str = Field(min_length=1)


class PostSeatUnitEconomics(BaseModel):
    billing_unit: BillingUnit
    gross_margin_pct: float = Field(ge=MARGIN_MIN, le=MARGIN_MAX)


class VerifiersLawDefense(BaseModel):
    ten_x_smarter_base_model_effect: TenXSmarterBaseModelEffect
    defense_note: str = Field(min_length=1)

    @field_validator("ten_x_smarter_base_model_effect")
    @classmethod
    def reject_destroys_moat(cls, value: TenXSmarterBaseModelEffect) -> TenXSmarterBaseModelEffect:
        if value is TenXSmarterBaseModelEffect.destroys_moat:
            raise ValueError("ten_x_smarter_base_model_effect == destroys_moat is rejected")
        return value


class BehaviorCoords(BaseModel):
    agency_m2m: float = Field(ge=0.0, le=1.0)
    temporal_horizon: float = Field(ge=0.0, le=1.0)
    protocol_physical_depth: float = Field(ge=0.0, le=1.0)
    verifier_asymmetry: float = Field(ge=0.0, le=1.0)
    counter_positioning: float = Field(ge=0.0, le=1.0)

    def as_tuple(self) -> tuple[float, float, float, float, float]:
        return (
            self.agency_m2m,
            self.temporal_horizon,
            self.protocol_physical_depth,
            self.verifier_asymmetry,
            self.counter_positioning,
        )


class Objectives(BaseModel):
    anti_tarpit_novelty: float = Field(ge=0.0, le=1.0)
    execution_gap_resistance: float = Field(ge=0.0, le=1.0)
    post_seat_economics: float = Field(ge=0.0, le=1.0)
    conformal_feasibility: float = Field(ge=0.0, le=1.0)

    def as_tuple(self) -> tuple[float, float, float, float]:
        return (
            self.anti_tarpit_novelty,
            self.execution_gap_resistance,
            self.post_seat_economics,
            self.conformal_feasibility,
        )

    def with_soft_penalty(self, penalty: float) -> Objectives:
        return Objectives(
            anti_tarpit_novelty=max(0.0, self.anti_tarpit_novelty - penalty),
            execution_gap_resistance=self.execution_gap_resistance,
            post_seat_economics=max(0.0, self.post_seat_economics - penalty),
            conformal_feasibility=self.conformal_feasibility,
        )


class FrontierVentureCandidate(BaseModel):
    name: str = Field(min_length=1)
    stratum: EconomicStratum
    terse_pitch_80_words: str = Field(min_length=1)
    elaborated_blueprint: str = Field(min_length=1)
    protocol_seam: ProtocolSeamAnchor
    unit_economics: PostSeatUnitEconomics
    verifiers_law: VerifiersLawDefense
    oracle_free_production_check: bool
    missing_primitive: str = Field(min_length=25)
    grounding_id: str = Field(min_length=1)
    kill_criterion: str = Field(min_length=1)
    behavior: BehaviorCoords
    objectives: Objectives
    embedding: Annotated[list[float] | None, Field(default=None)] = None

    @field_validator("oracle_free_production_check")
    @classmethod
    def require_oracle_free(cls, value: bool) -> bool:
        if value is False:
            raise ValueError("oracle_free_production_check is False")
        return value

    @model_validator(mode="after")
    def reject_banned_phrases(self) -> FrontierVentureCandidate:
        blob = " ".join(
            [
                self.name,
                self.terse_pitch_80_words,
                self.elaborated_blueprint,
                self.missing_primitive,
                self.protocol_seam.description,
                self.verifiers_law.defense_note,
                self.kill_criterion,
            ]
        ).lower()
        for phrase in BANNED_PHRASES:
            if phrase in blob:
                raise ValueError(f"banned phrase: {phrase}")
        return self

    def is_feasible(self) -> bool:
        f = self.objectives
        return f.conformal_feasibility >= FEASIBLE_F4 and f.execution_gap_resistance >= FEASIBLE_F2
