"""Data model for a single BGC region. Provided for you — do not change the fields."""
from dataclasses import dataclass, field


@dataclass
class Region:
    mag: str                        # which MAG/bin this region came from
    record_id: str                  # antiSMASH record (contig) id
    region_id: int                  # region number within the record
    products: list[str]             # predicted product type(s), e.g. ["NRPS"]
    start: int
    end: int
    contig_edge: bool               # True => region may be truncated (untrustworthy)
    best_known_id: str | None = None            # top MIBiG hit id, or None
    best_known_description: str | None = None    # top MIBiG hit description, or None
    best_known_similarity: int = 0               # 0-100; 0 means no known hit

    @property
    def length(self) -> int:
        return self.end - self.start
