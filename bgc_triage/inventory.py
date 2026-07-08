"""Build a flat inventory of every region across all MAGs, and export CSV.

TODO(participant): implement build_inventory() and write_csv().
build_inventory(data_dir) should load every  <bin>/regions.json  under data_dir.
write_csv() should write CSV_COLUMNS as a header row, then one row per region.
"""
from .models import Region
from .parse import load_regions  # noqa: F401  (you'll need this)

CSV_COLUMNS = [
    "mag", "record_id", "region_id", "products", "length_kb",
    "contig_edge", "best_known_id", "best_known_similarity",
]


def build_inventory(data_dir) -> list[Region]:
    raise NotImplementedError("Implement build_inventory() so test_inventory.py passes.")


def write_csv(regions: list[Region], out_path) -> None:
    raise NotImplementedError("Implement write_csv() so test_inventory.py passes.")
