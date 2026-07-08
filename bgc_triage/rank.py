"""Rank regions by how promising they are as *novel* discoveries.

TODO(participant): implement novelty_score() and rank_candidates().
Idea: novelty = 100 - similarity to the closest known cluster.
Penalise regions on a contig edge (they may be truncated / incomplete).
rank_candidates() returns regions sorted most- to least-promising.
"""
from .models import Region

EDGE_PENALTY = 0.5


def novelty_score(region: Region) -> float:
    raise NotImplementedError("Implement novelty_score() so test_rank.py passes.")


def rank_candidates(regions: list[Region]) -> list[Region]:
    raise NotImplementedError("Implement rank_candidates() so test_rank.py passes.")
