# Project context for Claude Code

## What this is
`bgc-triage` prioritises biosynthetic gene clusters (BGCs) found by antiSMASH
across many metagenome-assembled genomes (MAGs), surfacing the ones most likely
to be **novel** (unlike anything in the MIBiG database) and therefore worth
lab follow-up.

## How to work here
- Run the tests often: `python -m pytest`. The tests are the specification.
- Implement the stubbed functions; don't change `bgc_triage/models.py` or the
  tests. Keep to the Python standard library (json, csv, pathlib, dataclasses).
- Make small changes and re-run the tests. Explain your reasoning as you go.

## The contract (what to build)
1. `parse.load_regions(json_path) -> list[Region]`
   Keep only the single highest-similarity known hit per region; no hits => 0.
2. `inventory.build_inventory(data_dir)` loads every `<bin>/regions.json`;
   `inventory.write_csv(regions, out)` writes `CSV_COLUMNS` then one row/region.
3. `rank.novelty_score(region)` — higher = more novel. Base = `100 - similarity`;
   halve it if the region is on a contig edge (possibly truncated).
   `rank.rank_candidates(regions)` returns them best-first.

## Fixture vs. real antiSMASH data
The fixtures are a simplified, stable version of antiSMASH's JSON. In the real
output, region records live under `records[].modules` / `records[].features`,
the contig-edge flag is on each region/area, and the MIBiG comparison is under a
`knownclusterblast` module. If you later run this on real data in `data/`, the
parser is the part you'd adapt — the ranking logic stays the same.

## Stretch goals (after the tests are green)
- Add a `report` CLI command that writes a one-page markdown shortlist of the
  top N candidates, honest about uncertainty (completeness, contig edge).
- Join in MAG taxonomy from a `data/taxonomy.tsv` if present.
- Emit an HTML view of the ranked table.
- Package it (`pyproject.toml`) so `bgc-triage` is a real command.
