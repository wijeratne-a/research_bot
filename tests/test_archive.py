from __future__ import annotations

from research_bot.archive import FI2PopCvtMomeArchive, dominates
from research_bot.schema import BehaviorCoords, FrontierVentureCandidate, Objectives
from research_bot.seeds import SEED_VENTURES
from tests.conftest import candidate_kwargs as _base


def test_feasible_candidate_enters_empty_cell() -> None:
    archive = FI2PopCvtMomeArchive(seed=1)
    assert all(not cell.occupied() for cell in archive.cells)
    seed = SEED_VENTURES[0]
    assert seed.is_feasible()
    assert archive.insert(seed) is True
    idx = archive.cell_index(seed.behavior.as_tuple())
    assert archive.cells[idx].occupied()
    assert archive.cells[idx].members[0].name == seed.name
    assert archive.moqd_score() > 0.0


def test_dominated_candidate_does_not_evict_better_front() -> None:
    archive = FI2PopCvtMomeArchive(seed=2)
    behavior = BehaviorCoords(
        agency_m2m=0.1,
        temporal_horizon=0.1,
        protocol_physical_depth=0.1,
        verifier_asymmetry=0.1,
        counter_positioning=0.1,
    )
    better = FrontierVentureCandidate(
        **_base(
            name="Better front",
            behavior=behavior,
            objectives=Objectives(
                anti_tarpit_novelty=0.9,
                execution_gap_resistance=0.9,
                post_seat_economics=0.9,
                conformal_feasibility=0.9,
            ),
        )
    )
    worse = FrontierVentureCandidate(
        **_base(
            name="Dominated",
            behavior=behavior,
            objectives=Objectives(
                anti_tarpit_novelty=0.5,
                execution_gap_resistance=0.5,
                post_seat_economics=0.5,
                conformal_feasibility=0.5,
            ),
        )
    )
    assert dominates(better.objectives.as_tuple(), worse.objectives.as_tuple())
    assert archive.insert(better)
    assert archive.insert(worse) is False
    idx = archive.cell_index(behavior.as_tuple())
    names = [m.name for m in archive.cells[idx].members]
    assert names == ["Better front"]
