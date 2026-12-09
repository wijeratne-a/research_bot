"""Paired render, CRC, OpenSkill/Bradley-Terry hook, DPP greedy Cholesky MAP."""

from __future__ import annotations

import math
from typing import Sequence

import numpy as np

from research_bot.schema import FrontierVentureCandidate

DPP_THETA = 0.7
DPP_K = 12


def paired_render(candidate: FrontierVentureCandidate) -> tuple[str, str]:
    return candidate.terse_pitch_80_words, candidate.elaborated_blueprint


def crc_lambda_hat(
    lambdas: Sequence[float],
    empirical_risks: Sequence[float],
    n: int,
    alpha: float,
    bound: float = 1.0,
) -> float:
    """lambda_hat = inf { lambda : n/(n+1) * R_n(lambda) + B/(n+1) <= alpha }."""
    if n < 0:
        raise ValueError("n must be non-negative")
    eligible = [
        float(lam)
        for lam, risk in zip(lambdas, empirical_risks)
        if (n / (n + 1)) * float(risk) + bound / (n + 1) <= alpha
    ]
    return min(eligible) if eligible else math.inf


def bradley_terry_update(
    theta_i: float,
    theta_j: float,
    i_won: bool,
    lr: float = 0.1,
) -> tuple[float, float]:
    """Small Bradley-Terry update; used when OpenSkill is not a clean dependency."""
    p_i = 1.0 / (1.0 + math.exp(theta_j - theta_i))
    y = 1.0 if i_won else 0.0
    grad = y - p_i
    return theta_i + lr * grad, theta_j - lr * grad


def openskill_or_bradley_terry(
    theta_i: float,
    theta_j: float,
    i_won: bool,
    lr: float = 0.1,
) -> tuple[float, float]:
    try:
        import openskill  # noqa: F401
    except ImportError:
        return bradley_terry_update(theta_i, theta_j, i_won, lr=lr)
    return bradley_terry_update(theta_i, theta_j, i_won, lr=lr)


def dpp_kernel(similarity: np.ndarray, relevance: np.ndarray, theta: float = DPP_THETA) -> np.ndarray:
    """L = Diag(exp(theta r)) S Diag(exp(theta r))."""
    s = np.asarray(similarity, dtype=float)
    r = np.asarray(relevance, dtype=float)
    if s.ndim != 2 or s.shape[0] != s.shape[1]:
        raise ValueError("similarity must be square")
    if r.shape != (s.shape[0],):
        raise ValueError("relevance length must match kernel")
    scale = np.exp(theta * r)
    return (scale[:, None] * s) * scale[None, :]


def greedy_cholesky_map(kernel: np.ndarray, k: int = DPP_K) -> list[int]:
    """Greedy Cholesky MAP inference; extract k diverse indices."""
    l = np.asarray(kernel, dtype=float)
    n = l.shape[0]
    if k > n:
        raise ValueError("k cannot exceed kernel size")
    d2 = np.clip(np.diag(l).astype(float), 1e-18, None)
    chosen: list[int] = []
    c = np.zeros((n, k), dtype=float)
    selected = np.zeros(n, dtype=bool)
    for t in range(k):
        remaining = np.where(~selected)[0]
        j = int(remaining[np.argmax(d2[remaining])])
        chosen.append(j)
        selected[j] = True
        dj = math.sqrt(max(d2[j], 1e-18))
        for i in remaining:
            if i == j:
                continue
            dot = float(np.dot(c[i, :t], c[j, :t])) if t else 0.0
            e = (l[i, j] - dot) / dj
            c[i, t] = e
            d2[i] = max(d2[i] - e * e, 1e-18)
        d2[j] = 0.0
    return chosen


def select_twelve(
    similarity: np.ndarray,
    relevance: np.ndarray,
    theta: float = DPP_THETA,
) -> list[int]:
    return greedy_cholesky_map(dpp_kernel(similarity, relevance, theta=theta), k=DPP_K)
