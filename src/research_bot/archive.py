"""FI-2Pop CVT-MOME archive with 60 cells and 4D feasible fronts."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from research_bot.schema import (
    CELL_COUNT,
    CROSSOVER_INFEASIBLE_PAIR_RATE,
    FEASIBLE_F2,
    FEASIBLE_F4,
    FrontierVentureCandidate,
)
from research_bot.tarpit import gate_candidate

BEHAVIOR_DIM = 5
OBJECTIVE_DIM = 4
REFERENCE_POINT = np.zeros(OBJECTIVE_DIM)


def k_means_centroids(
    n_centroids: int,
    solution_dim: int,
    samples: np.ndarray | None = None,
    seed: int = 0,
    iters: int = 20,
) -> np.ndarray:
    """Match pyribs `k_means_centroids` when present; otherwise local k-means."""
    try:
        from ribs.archives import k_means_centroids as ribs_kmeans
    except ImportError:
        ribs_kmeans = None

    rng = np.random.default_rng(seed)
    if samples is None:
        samples = rng.random((max(4096, n_centroids * 32), solution_dim))
    if ribs_kmeans is not None:
        try:
            return np.asarray(ribs_kmeans(n_centroids, samples), dtype=float)
        except TypeError:
            return np.asarray(
                ribs_kmeans(centroids=n_centroids, samples=samples),
                dtype=float,
            )

    centroids = samples[:n_centroids].copy()
    for _ in range(iters):
        dist = ((samples[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=2)
        assign = dist.argmin(axis=1)
        for idx in range(n_centroids):
            members = samples[assign == idx]
            if len(members):
                centroids[idx] = members.mean(axis=0)
    return centroids


def _maybe_cvt_archive(centroids: np.ndarray):
    try:
        from ribs.archives import CVTArchive
    except ImportError:
        return None
    try:
        return CVTArchive(
            solution_dim=BEHAVIOR_DIM,
            ranges=[(0.0, 1.0)] * BEHAVIOR_DIM,
            centroids=centroids,
        )
    except TypeError:
        return None


def dominates(a: tuple[float, ...], b: tuple[float, ...]) -> bool:
    return all(x >= y for x, y in zip(a, b)) and any(x > y for x, y in zip(a, b))


def hypervolume(points: list[tuple[float, ...]], ref: np.ndarray = REFERENCE_POINT) -> float:
    """4D hypervolume of maximization boxes vs a reference (default origin)."""
    if not points:
        return 0.0
    shifted = []
    for p in points:
        q = tuple(max(0.0, float(v) - float(r)) for v, r in zip(p, ref))
        if all(v > 0.0 for v in q):
            shifted.append(q)
    if not shifted:
        return 0.0
    volume = 0.0
    n = len(shifted)
    for r in range(1, n + 1):
        sign = 1.0 if r % 2 == 1 else -1.0
        # Combinations without importing itertools at module use-site loop
        stack = [([], 0)]
        while stack:
            chosen, start = stack.pop()
            if len(chosen) == r:
                meet = list(shifted[chosen[0]])
                for idx in chosen[1:]:
                    meet = [min(a, b) for a, b in zip(meet, shifted[idx])]
                prod = 1.0
                for v in meet:
                    prod *= v
                volume += sign * prod
                continue
            for i in range(n - 1, start - 1, -1):
                stack.append((chosen + [i], i + 1))
    return float(volume)


def violation_distance(candidate: FrontierVentureCandidate) -> float:
    f2 = candidate.objectives.execution_gap_resistance
    f4 = candidate.objectives.conformal_feasibility
    dist = 0.0
    if f4 < FEASIBLE_F4:
        dist += FEASIBLE_F4 - f4
    if f2 < FEASIBLE_F2:
        dist += FEASIBLE_F2 - f2
    return dist


@dataclass
class CellFront:
    members: list[FrontierVentureCandidate] = field(default_factory=list)

    def try_insert(self, candidate: FrontierVentureCandidate) -> bool:
        objs = candidate.objectives.as_tuple()
        if any(dominates(m.objectives.as_tuple(), objs) for m in self.members):
            return False
        self.members = [m for m in self.members if not dominates(objs, m.objectives.as_tuple())]
        self.members.append(candidate)
        return True

    def occupied(self) -> bool:
        return bool(self.members)


@dataclass
class FI2PopCvtMomeArchive:
    n_cells: int = CELL_COUNT
    seed: int = 0
    centroids: np.ndarray = field(init=False)
    cells: list[CellFront] = field(init=False)
    infeasible: list[FrontierVentureCandidate] = field(default_factory=list)
    _ribs: object | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        self.centroids = k_means_centroids(self.n_cells, BEHAVIOR_DIM, seed=self.seed)
        self.cells = [CellFront() for _ in range(self.n_cells)]
        self._ribs = _maybe_cvt_archive(self.centroids)

    def cell_index(self, behavior: tuple[float, ...]) -> int:
        b = np.asarray(behavior, dtype=float)
        dist = ((self.centroids - b) ** 2).sum(axis=1)
        return int(dist.argmin())

    def insert(self, candidate: FrontierVentureCandidate) -> bool:
        candidate, _ = gate_candidate(candidate)
        if not candidate.is_feasible():
            self.infeasible.append(candidate)
            self.infeasible.sort(key=violation_distance)
            return True
        idx = self.cell_index(candidate.behavior.as_tuple())
        return self.cells[idx].try_insert(candidate)

    def moqd_score(self) -> float:
        total = 0.0
        for cell in self.cells:
            if cell.occupied():
                total += hypervolume([m.objectives.as_tuple() for m in cell.members])
        return total

    def sample_crossover_pair(
        self, rng: np.random.Generator | None = None
    ) -> tuple[FrontierVentureCandidate, FrontierVentureCandidate] | None:
        """20% of pairings mix one infeasible parent with one feasible parent."""
        rng = rng or np.random.default_rng()
        feasible = [m for cell in self.cells for m in cell.members]
        if len(feasible) < 1:
            return None
        mix = rng.random() < CROSSOVER_INFEASIBLE_PAIR_RATE
        if mix and self.infeasible:
            return feasible[int(rng.integers(len(feasible)))], self.infeasible[0]
        if len(feasible) < 2:
            return None
        i, j = rng.choice(len(feasible), size=2, replace=False)
        return feasible[int(i)], feasible[int(j)]
