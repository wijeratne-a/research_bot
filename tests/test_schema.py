from __future__ import annotations

import pytest
from pydantic import ValidationError

from research_bot.schema import (
    BillingUnit,
    FrontierVentureCandidate,
    PostSeatUnitEconomics,
    TenXSmarterBaseModelEffect,
    VerifiersLawDefense,
)
from research_bot.seeds import SEED_VENTURES
from tests.conftest import candidate_kwargs as _base


def test_banned_phrase_rejected() -> None:
    with pytest.raises(ValidationError, match="banned phrase"):
        FrontierVentureCandidate(
            **_base(terse_pitch_80_words="We sell an ai-powered chatbot for back offices.")
        )


def test_margin_below_55_rejected() -> None:
    with pytest.raises(ValidationError):
        FrontierVentureCandidate(
            **_base(
                unit_economics=PostSeatUnitEconomics(
                    billing_unit=BillingUnit.bps_clearing_or_risk_toll,
                    gross_margin_pct=54.9,
                )
            )
        )


def test_destroys_moat_rejected() -> None:
    with pytest.raises(ValidationError, match="destroys_moat"):
        FrontierVentureCandidate(
            **_base(
                verifiers_law=VerifiersLawDefense(
                    ten_x_smarter_base_model_effect=TenXSmarterBaseModelEffect.destroys_moat,
                    defense_note="Would collapse into a base-model feature.",
                )
            )
        )


def test_all_twelve_seeds_validate() -> None:
    assert len(SEED_VENTURES) == 12
    names = {s.name for s in SEED_VENTURES}
    assert len(names) == 12
    for seed in SEED_VENTURES:
        again = FrontierVentureCandidate.model_validate(seed.model_dump())
        assert again.is_feasible()
        assert len(again.protocol_seam.anchor_2026) >= 12
        assert len(again.missing_primitive) >= 25
        assert again.grounding_id
        assert 55 <= again.unit_economics.gross_margin_pct <= 95
