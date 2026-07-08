from pathlib import Path
from bgc_triage.inventory import build_inventory
from bgc_triage.rank import novelty_score, rank_candidates
from bgc_triage.models import Region

FIX = Path(__file__).parent / "fixtures"


def _novel():   # full-length, no known hit
    return Region("m", "c", 1, ["NRPS"], 0, 40000, False, best_known_similarity=0)


def _known():   # full-length, perfect known match
    return Region("m", "c", 1, ["T2PKS"], 0, 40000, False, best_known_similarity=100)


def test_novel_scores_higher_than_known():
    assert novelty_score(_novel()) > novelty_score(_known())


def test_contig_edge_is_penalised():
    full = Region("m", "c", 1, ["T1PKS"], 0, 20000, False, best_known_similarity=12)
    edge = Region("m", "c", 1, ["T1PKS"], 0, 20000, True, best_known_similarity=12)
    assert novelty_score(edge) < novelty_score(full)


def test_ranking_puts_novel_first_and_known_control_last():
    ranked = rank_candidates(build_inventory(FIX))
    # top candidate: the no-MIBiG-hit full-length cluster in bin_03
    assert ranked[0].mag == "bin_03"
    # bottom: the 100%-known actinorhodin-like cluster in the control (bin_06)
    assert ranked[-1].best_known_similarity == 100
