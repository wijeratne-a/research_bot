from __future__ import annotations

import numpy as np
import pytest

from research_bot.tarpit import (
    TARPIT_COSINE_HARD,
    TarpitConeError,
    evaluate_cone,
    gate_candidate,
    hashed_unit_vector,
    tarpit_bank_vectors,
)
from tests.conftest import candidate_kwargs as _base
from research_bot.schema import FrontierVentureCandidate


def test_cosine_above_0_72_rejected() -> None:
    bank = tarpit_bank_vectors()
    vec = bank[0]
    verdict = evaluate_cone(vec)
    assert verdict.max_cosine > TARPIT_COSINE_HARD
    assert verdict.hard_reject
    candidate = FrontierVentureCandidate(**_base(embedding=vec.tolist()))
    with pytest.raises(TarpitConeError, match="0.72"):
        gate_candidate(candidate)


def test_hashed_vectors_are_unit() -> None:
    v = hashed_unit_vector("horizontal copilots")
    assert v.shape == (32,)
    np.testing.assert_allclose(np.linalg.norm(v), 1.0, atol=1e-6)
