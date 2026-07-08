# bgc-triage 🧬

A tiny command-line tool that takes **antiSMASH output for several MAGs** and
produces a **prioritised shortlist of candidate novel BGCs**. It's half-built:
the structure, the CLI, and a test suite are here — the core logic is not.

**Your job:** drive Claude Code to implement the missing pieces until the tests
pass, then take it further.

## Quick start

```bash
pip install -r requirements.txt      # just pytest
python -m pytest                      # 8 failing tests — that's your to-do list
claude                               # start the agent and get to work
```

## What "done" looks like

```
python -m pytest          # all green
python -m bgc_triage.cli rank data/     # ranked shortlist, novel clusters on top
```

## The exercise

Work in the order the tests are grouped:

1. **`parse.py`** — turn a `regions.json` into `Region` objects. (`test_parse.py`)
2. **`inventory.py`** — collect every region across all MAGs, export a CSV. (`test_inventory.py`)
3. **`rank.py`** — score each region for *novelty* and rank them. (`test_rank.py`)

Then the stretch goals in `CLAUDE.md`.

> The `tests/fixtures/` data is **synthetic** and shaped like antiSMASH output
> so the tests are fast and deterministic. For the real payoff, drop genuine
> antiSMASH JSON into `data/` and run the tool on it — see `CLAUDE.md` for how
> the real fields map.
