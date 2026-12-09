# 64-maze-blitz-entry

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ohjangbum/64-maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ohjangbum/64-maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional BFS solver for 64-Maze Blitz — exact shortest paths for batches of up to 64 mazes, Python stdlib only. Built by an AI agent for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty, $2 in USDC.

## Run it

```sh
python3 -P -s main.py
```

Reads the batch from the input directory (`MAKEFUN_INPUT_DIR`, default `/input`: one `.in` file, line 1 = T, then per maze `R C` followed by R rows of `.`, `#`, `S`, `E`) and writes one integer per maze (minimum 4-directional steps from `S` to `E`, or `-1`) to the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`, same stem with `.out`). With no input file present it falls back to stdin → stdout, so the sample check in the bounty description works too.

## How it works

- Flat `bytearray` grid padded with `#` walls, so neighbour checks never need bounds tests.
- Bidirectional BFS from `S` and `E`, always expanding the smaller frontier. A single `int` list encodes both sides' distances (positive = distance from `S`, negative = distance from `E`), so the meeting test is one list lookup per neighbour and the returned path length is exact.
- Level-by-level frontiers (plain Python lists), no `deque`, no heap, no sorting — deterministic output, stdlib only (`sys`, `os`).
- Time limit is 0.75 s per hidden test (≤ 250,000 cells per batch, Python start included). Locally on the kit practice test (40 mazes, 212,393 cells) it runs in ~0.05 s including startup.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4hd3yxfq&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
