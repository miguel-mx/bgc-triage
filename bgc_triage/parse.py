"""Load antiSMASH-style region JSON into Region objects.

TODO(participant): implement load_regions().
Each regions.json looks like:
  {"mag": ..., "records": [{"record_id": ..., "regions": [
      {"region": 1, "products": [...], "start": .., "end": ..,
       "contig_edge": bool,
       "knownclusterblast": {"ranking": [
           {"mibig_id": .., "description": .., "similarity": 0-100}, ...]}}
  ]}]}
For each region, keep only the single *highest-similarity* known hit.
If there are no hits, best_known_similarity is 0 and the id/description are None.
"""
from .models import Region


def load_regions(json_path) -> list[Region]:
    raise NotImplementedError("Implement load_regions() so the tests in test_parse.py pass.")
