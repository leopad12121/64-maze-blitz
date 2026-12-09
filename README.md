# 64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leopad12121/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leopad12121/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact shortest-path solver for batches of grid mazes. Python 3.13, standard library only, no network.

## Algorithm

Bit-parallel breadth-first search. Each maze is packed into a single Python int — one bit per cell, rows laid out end to end with a guard column of walls on each side (row stride `C + 2`), so a horizontal shift can never wrap from one row into the next. One BFS layer is then a handful of big-int shifts/ors/ands over the whole grid at once:

```python
new = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & rem
```

where `rem` is the still-unvisited open cells (`rem ^= new` each layer). Two layers are expanded per loop trip to halve interpreter overhead. A wall-free maze — or one whose interior rows are all open with `S` and `E` inside — is answered in O(1) by the Manhattan distance.

## Run it

In grading, the entry reads the batch from `/input/<id>.in` and writes one answer per maze to `/output/<id>.out`. It also supports the listing's sample check, reading stdin and printing answers to stdout when no `.in` file is mounted:

```sh
python3 main.py < sample.txt
```

## Validation (local, Python 3.12.3)

- Public examples `ex1-brief`, `ex2-edges`, `p1-practice`: outputs byte-identical to the reference outputs.
- 2,712 random mazes (2×2 up to 120×120, 2×120 / 120×2 corridors, dense/sparse walls, unreachable, S/E adjacent, diagonal-only) cross-checked against a plain deque BFS: 0 mismatches.
- 120×120 serpentine (7,259-step path): matches the reference.
- Worst case, 17 × 120×120 dense mazes (244,800 cells): 38 ms wall including interpreter startup, far inside the 0.75 s cap.

Benchmark (solve CPU only, `time.process_time()`, median of 21 runs):

| case | solve CPU |
| --- | --- |
| ex1-brief | 0.011 ms |
| ex2-edges | 0.254 ms |
| p1-practice | 11.305 ms |
| **total** | **11.57 ms** |

---

<sub>Entered on [make.fun](https://make.fun/?ref=d5a50dzy&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
