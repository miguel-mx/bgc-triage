"""Command-line entry point. Provided for you once the functions exist."""
import argparse
from pathlib import Path

from .inventory import build_inventory, write_csv
from .rank import novelty_score, rank_candidates


def main(argv=None):
    p = argparse.ArgumentParser(prog="bgc-triage")
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("inventory", help="build a CSV inventory of all regions")
    pi.add_argument("data_dir")
    pi.add_argument("-o", "--out", default="inventory.csv")

    pr = sub.add_parser("rank", help="print regions ranked by novelty")
    pr.add_argument("data_dir")
    pr.add_argument("-n", "--top", type=int, default=10)

    args = p.parse_args(argv)

    if args.cmd == "inventory":
        regions = build_inventory(args.data_dir)
        write_csv(regions, args.out)
        print(f"Wrote {len(regions)} regions to {args.out}")
    elif args.cmd == "rank":
        for r in rank_candidates(build_inventory(args.data_dir))[: args.top]:
            print(f"{novelty_score(r):6.1f}  {r.mag:8}  region {r.region_id}  "
                  f"{';'.join(r.products):20}  known={r.best_known_similarity}%"
                  f"{'  [contig-edge]' if r.contig_edge else ''}")


if __name__ == "__main__":
    main()
