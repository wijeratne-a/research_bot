from __future__ import annotations

from research_bot.schema import (
    AnchorType,
    BehaviorCoords,
    BillingUnit,
    EconomicStratum,
    Objectives,
    PostSeatUnitEconomics,
    ProtocolSeamAnchor,
    TenXSmarterBaseModelEffect,
    VerifiersLawDefense,
)


def candidate_kwargs(**overrides: object) -> dict[str, object]:
    data: dict[str, object] = {
        "name": "Test venture",
        "stratum": EconomicStratum.stratum_1_agentic_trust_settlement,
        "terse_pitch_80_words": "A clearing desk for attested agent mandates with reversible holds.",
        "elaborated_blueprint": "Longer blueprint describing protocol rails and kill criteria.",
        "protocol_seam": ProtocolSeamAnchor(
            anchor_type=AnchorType.protocol_gap,
            anchor_2026="ISO 20022 agent mandate gap",
            description="Missing reversible-effect settlement on mandates.",
        ),
        "unit_economics": PostSeatUnitEconomics(
            billing_unit=BillingUnit.bps_clearing_or_risk_toll,
            gross_margin_pct=70.0,
        ),
        "verifiers_law": VerifiersLawDefense(
            ten_x_smarter_base_model_effect=TenXSmarterBaseModelEffect.neutral,
            defense_note="Protocol binding survives a smarter base model.",
        ),
        "oracle_free_production_check": True,
        "missing_primitive": "No atomic reversible-effect settlement primitive exists here.",
        "grounding_id": "test:grounding-1",
        "kill_criterion": "Kill if rails include the primitive at zero spread.",
        "behavior": BehaviorCoords(
            agency_m2m=0.5,
            temporal_horizon=0.5,
            protocol_physical_depth=0.5,
            verifier_asymmetry=0.5,
            counter_positioning=0.5,
        ),
        "objectives": Objectives(
            anti_tarpit_novelty=0.8,
            execution_gap_resistance=0.6,
            post_seat_economics=0.7,
            conformal_feasibility=0.6,
        ),
    }
    data.update(overrides)
    return data
