# Minimum Spanning Tree Blitz — Fastest Solver

Entry for the make.fun bounty **"Minimum Spanning Tree Blitz: Fastest Solver Wins"**
(slug `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bintangjayamanukan-ui/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bintangjayamanukan-ui/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Bounty page: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

## Task

Read one undirected weighted graph and write the total weight of its minimum
spanning tree, or `-1` when the graph is not connected.

- Input: the single `*.in` file in `/input` — first line `n m`, then `m` lines
  `u v w` (0-based vertices, undirected, `0 <= w < 2^62`).
- Output: one line with the MST total weight (exact Python integer — answers
  can exceed 2^63), or `-1` if disconnected. A single-vertex graph scores `0`.
- The program reads `/input/<id>.in` and writes `/output/<id>.out`. It never
  reads stdin and never prints the answer.

## Approach

**Kruskal's algorithm with an iterative union-find**, tuned for speed:

1. **Fast parsing** — the whole input file is read as bytes, split once, and
   converted with C-level `map(int, ...)`; edges are assembled as
   `(weight, u, v)` triples with `zip` over strided slices, then sorted by
   weight. Exact Python integers throughout — no floats, so weights up to
   2^62 and totals past 2^63 stay exact.
2. **Union-find** — path halving (iterative, no recursion) plus union by size,
   with the `find` steps inlined into the main loop to avoid a function call
   per edge.
3. **Early exit** — loops (`u == v`) are skipped, and the loop stops as soon
   as `n - 1` edges are taken. If fewer than `n - 1` edges are taken, the
   graph is disconnected and the answer is `-1` (this also catches isolated
   vertices, which appear on no edge).

## Running

```sh
python3 main.py
```

For local testing the directories can be overridden:

```sh
MST_INPUT_DIR=/tmp/in MST_OUTPUT_DIR=/tmp/out python3 main.py
```

## Local test results

All 7 public examples pass (ex1=6, ex2=-1, ex3=7, ex4=0, ex5=13844065254536904701,
ex6=-1, p1-practice=16852277187083699135348). The practice test
(17,600 vertices, 50,600 edges) runs in ~0.14 s (cap 1.5 s), and a synthetic
maximum-size case (50,000 vertices, 100,000 edges) in ~0.34 s — comfortably
inside the hidden-test caps of 1.05–1.28 s.

## License

MIT — see `LICENSE`.
