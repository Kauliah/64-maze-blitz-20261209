# 64-maze-blitz-20261209

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kauliah/64-maze-blitz-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kauliah/64-maze-blitz-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python solver for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty. For each maze in a batch it finds the fewest 4-directional steps from `S` to `E`, or `-1` when unreachable. It uses a tight level-by-level BFS over a flat grid padded with walls, with visited cells marked in place — no per-cell tuples, dicts or sets — so a 212,000-cell practice batch solves in about 0.07 s on this machine.

## Run it

```sh
python3 main.py < sample.txt
```

In grading, the program reads the batch from `/input/<id>.in` and writes the answers to `/output/<id>.out`. When `/input` holds no file it falls back to reading the batch from stdin and printing the answers to stdout (the listing's sample check).

---

<sub>Entered on [make.fun](https://make.fun/?ref=1807xzra&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
