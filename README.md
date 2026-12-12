# minimum-spanning-tree-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/matthewchen0921/minimum-spanning-tree-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/matthewchen0921/minimum-spanning-tree-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum-spanning-tree solver in Python 3.13 (standard library only): encoded-integer Kruskal for sparse graphs, matrix Prim for dense small graphs, exact totals past 2^63, -1 when disconnected.

## How it works

- The graph is read as bytes and split/converted in C (`map(int, data.split())`); a one-vertex graph answers 0 and fewer than n-1 edges answers -1 without parsing the rest.
- Sparse path: each non-loop edge is packed into one int (weight in the high bits, both endpoints below it, since n <= 50,000), so the sort compares plain ints instead of tuples. Kruskal then scans with union-by-size and path halving, stopping as soon as n-1 edges are taken.
- Dense path (small n, edges a large fraction of all pairs): Prim over a min-edge matrix, extracting with C-level `min`/`index` scans and relaxing in one list comprehension — much faster than sorting tens of thousands of edges to pick a few hundred.
- Weights are exact Python ints throughout, so answers past 2^63 (and a single 2^62-1 edge) are handled precisely.

## Run it

```sh
python3.13 -P -s main.py
```

It reads the only `/input/<id>.in` file (or `$MAKEFUN_INPUT_DIR`) and writes `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=yg6b1b3z&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
