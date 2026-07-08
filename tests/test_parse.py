from pathlib import Path
from bgc_triage.parse import load_regions

FIX = Path(__file__).parent / "fixtures"


def test_parses_single_region():
    regions = load_regions(FIX / "bin_01" / "regions.json")
    assert len(regions) == 1
    r = regions[0]
    assert r.mag == "bin_01"
    assert r.record_id == "bin_01_contig_5"
    assert r.region_id == 1
    assert r.products == ["NRPS"]
    assert r.contig_edge is False
    assert r.length == 38333
    assert r.best_known_id == "BGC0000123"
    assert r.best_known_similarity == 22


def test_no_known_hit_gives_zero_similarity():
    regions = load_regions(FIX / "bin_03" / "regions.json")
    r = regions[0]
    assert r.best_known_similarity == 0
    assert r.best_known_id is None
    assert "lanthipeptide" in r.products


def test_picks_highest_similarity_hit():
    # bin_06 region 1 is a perfect (100%) match to a known cluster
    regions = load_regions(FIX / "bin_06" / "regions.json")
    r1 = next(r for r in regions if r.region_id == 1)
    assert r1.best_known_similarity == 100
