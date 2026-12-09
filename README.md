# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest path solver for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

## Approach

`main.py` (Python 3.13, standard library only) reads the case from `/input/<id>.in` and writes answers to `/output/<id>.out`.

- **One Dijkstra run per distinct source** — queries are grouped by source, so 50,000 queries from a few sources cost only a few searches, never one per query.
- **Early exit** — each source's search stops the moment all of its asked targets are settled; nothing is searched past the last needed target.
- **Packed CSR adjacency** — offsets / targets / weights in flat lists, built once, for tight inner-loop access.
- **No per-source O(N) reset** — distances use a `-1` (unvisited) sentinel and only the nodes a source actually touched are reset; wanted targets are tracked with a `bytearray` flag instead of a set.
- **Fast I/O** — the whole input is read at once and parsed with `map(int, data.split())`; answers are written in a single joined write.
- **Exact integers throughout** — no floats, so answers past 2^53 stay exact; `s == t` answers 0 and unreachable targets answer -1.

## Verification

- All 4 public examples pass byte-identical to the kit references (practice test: ~131 ms including interpreter start).
- 300/300 random differential cases (self-loops, parallel edges, 0-weight edges, `s == t`, unreachable targets, repeated query pairs, weights up to 10^12) match a naive per-query Dijkstra.
- Large synthetic case (15,000 nodes / 30,000 edges / 15,000 queries from 2 sources): ~109 ms; repeated runs produce identical output.
