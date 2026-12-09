"""Forbidden cone, hashed stand-in embeddings, hard reject and soft penalty."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass

import numpy as np

from research_bot.schema import FrontierVentureCandidate, Objectives

TARPIT_COSINE_HARD = 0.72
TARPIT_COSINE_SOFT = 0.50
SOFT_PENALTY_SCALE = 0.50
EMBEDDING_DIM = 32

TARPIT_BANK = (
    "horizontal copilots",
    "thin enterprise RAG",
    "generic AI SDR bots",
    "AI-washed manual services",
    "standalone consumer AI wearables",
    "pure-play hourly teleoperation",
    "single-API wrappers",
)


class TarpitConeError(ValueError):
    """Raised when a candidate sits inside the hard tarpit cone."""


def hashed_unit_vector(text: str, dim: int = EMBEDDING_DIM) -> np.ndarray:
    """Deterministic unit vector so tests never need an embedding API."""
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    seed = int.from_bytes(digest[:8], "little")
    rng = np.random.default_rng(seed)
    vec = rng.standard_normal(dim)
    norm = np.linalg.norm(vec)
    if norm == 0.0:
        vec[0] = 1.0
        return vec
    return vec / norm


def tarpit_bank_vectors(dim: int = EMBEDDING_DIM) -> np.ndarray:
    return np.stack([hashed_unit_vector(label, dim=dim) for label in TARPIT_BANK], axis=0)


def candidate_embedding(candidate: FrontierVentureCandidate, dim: int = EMBEDDING_DIM) -> np.ndarray:
    if candidate.embedding is not None:
        vec = np.asarray(candidate.embedding, dtype=float)
        if vec.shape != (dim,):
            raise ValueError(f"embedding must have shape ({dim},)")
        norm = np.linalg.norm(vec)
        if norm == 0.0:
            raise ValueError("embedding must be non-zero")
        return vec / norm
    return hashed_unit_vector(f"{candidate.name}\n{candidate.terse_pitch_80_words}", dim=dim)


def max_tarpit_cosine(vec: np.ndarray, dim: int = EMBEDDING_DIM) -> float:
    bank = tarpit_bank_vectors(dim=dim)
    unit = vec / np.linalg.norm(vec)
    return float(np.max(bank @ unit))


def soft_penalty(similarity: float) -> float:
    if similarity <= TARPIT_COSINE_SOFT or similarity > TARPIT_COSINE_HARD:
        return 0.0
    span = TARPIT_COSINE_HARD - TARPIT_COSINE_SOFT
    return SOFT_PENALTY_SCALE * ((similarity - TARPIT_COSINE_SOFT) / span) ** 2


@dataclass(frozen=True)
class TarpitVerdict:
    max_cosine: float
    penalty: float
    hard_reject: bool

    def apply(self, objectives: Objectives) -> Objectives:
        if self.penalty <= 0.0:
            return objectives
        return objectives.with_soft_penalty(self.penalty)


def evaluate_cone(vec: np.ndarray, dim: int = EMBEDDING_DIM) -> TarpitVerdict:
    s = max_tarpit_cosine(vec, dim=dim)
    return TarpitVerdict(
        max_cosine=s,
        penalty=soft_penalty(s),
        hard_reject=s > TARPIT_COSINE_HARD,
    )


def gate_candidate(candidate: FrontierVentureCandidate) -> tuple[FrontierVentureCandidate, TarpitVerdict]:
    verdict = evaluate_cone(candidate_embedding(candidate))
    if verdict.hard_reject:
        raise TarpitConeError(
            f"max cosine to tarpit bank {verdict.max_cosine:.4f} > {TARPIT_COSINE_HARD}"
        )
    if verdict.penalty > 0.0:
        candidate = candidate.model_copy(
            update={"objectives": verdict.apply(candidate.objectives)}
        )
    return candidate, verdict
