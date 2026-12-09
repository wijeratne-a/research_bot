from __future__ import annotations

import numpy as np

from research_bot.selection import greedy_cholesky_map, select_twelve
from research_bot.seeds import SEED_VENTURES
from research_bot.selection import paired_render


def test_dpp_returns_twelve_diverse_indices() -> None:
    n = 20
    rng = np.random.default_rng(0)
    items = rng.normal(size=(n, 8))
    items /= np.linalg.norm(items, axis=1, keepdims=True)
    similarity = items @ items.T
    relevance = rng.random(n)
    idx = select_twelve(similarity, relevance)
    assert len(idx) == 12
    assert len(set(idx)) == 12
    assert all(0 <= i < n for i in idx)
    identity = greedy_cholesky_map(np.eye(12), k=12)
    assert sorted(identity) == list(range(12))


def test_paired_render_uses_both_fields() -> None:
    seed = SEED_VENTURES[0]
    terse, blueprint = paired_render(seed)
    assert terse == seed.terse_pitch_80_words
    assert blueprint == seed.elaborated_blueprint
