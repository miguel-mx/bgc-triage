import csv
from pathlib import Path
from bgc_triage.inventory import build_inventory, write_csv, CSV_COLUMNS

FIX = Path(__file__).parent / "fixtures"


def test_inventory_covers_all_regions():
    regions = build_inventory(FIX)
    # 1 + 2 + 1 + 2 across the four fixture MAGs
    assert len(regions) == 6
    assert {r.mag for r in regions} == {"bin_01", "bin_02", "bin_03", "bin_06"}


def test_write_csv_has_header_and_rows(tmp_path):
    regions = build_inventory(FIX)
    out = tmp_path / "inventory.csv"
    write_csv(regions, out)
    rows = list(csv.reader(out.open()))
    assert rows[0] == CSV_COLUMNS
    assert len(rows) == 1 + 6            # header + 6 regions
