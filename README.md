# makefun-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zieelemental/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zieelemental/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest pure-Python single-source shortest path solver: Dijkstra with a binary heap, run once per distinct query source and stopped as soon as that source's targets are settled. Reads one case from `/input/<id>.in` (N, M, Q, then M directed edges `u v w` with weights 0 to 10^12, then Q queries `s t`) and writes one exact integer per query to `/output/<id>.out` — the minimum total weight from s to t, or -1 when unreachable. Pure stdlib, no dependencies, no network, deterministic. Verified against all 4 public examples (byte-identical to the reference outputs, 2 runs each); the practice case (13,003 nodes, 27,207 edges, 10,000 queries) runs in ~0.13 s against a 1.6 s cap.

## Run it

```sh
python3 main.py
```

(The grader mounts the case at `/input/<id>.in` and reads answers from `/output/<id>.out`.)

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=yxvetxp5&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
