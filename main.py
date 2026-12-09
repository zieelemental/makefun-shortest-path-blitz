#!/usr/bin/env python3
"""Shortest Path Blitz — Dijkstra once per distinct source, exact integers.

Strategy: group the queries by source, run Dijkstra once per distinct
source, and stop each run as soon as every target of that source is
settled (early stop). Duplicate (source, target) queries share one run
and one answer. Edge weights are integers 0..10**12 and path totals can
exceed 2**53, so all arithmetic is exact Python int — no floats anywhere.

Limits (from RULES.txt): hidden tests are at most 25,000 nodes, 60,000
edges, 50,000 queries, reach at most 160,000; caps are 1.65 s (most
tests), 1.2 s (edge graphs), 0.6 s (no edges), 1600 ms practice cap.
INF = 2**62 is larger than any possible path: (N-1) * 10**12 < 2.5e16.

Reads the single case file from /input/<id>.in and writes answers to
/output/<id>.out. Python 3.13, standard library only, no network.
"""
import os
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16


def main():
    in_dir = "/input"
    out_dir = "/output"
    # Deterministic pick: prefer a *.in file, sorted, so stray files in /input
    # can never make us read the wrong case (os.listdir order is arbitrary).
    names = sorted(os.listdir(in_dir))
    in_candidates = [nm for nm in names if nm.endswith(".in")] or names
    in_name = in_candidates[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name.rsplit(".", 1)[0]

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    # Index-based parsing over one int list: avoids a next() call per
    # integer (up to ~280k ints on hidden tests) and keeps the hot loops
    # on plain list indexing.
    nums = list(map(int, data.split()))
    pos = 0
    n = nums[pos]
    m = nums[pos + 1]
    q = nums[pos + 2]
    pos += 3

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    # Group queries by source, then by target, keeping original order.
    # src_map: source -> {target: [query indices]}
    src_map = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        by_target = src_map.get(s)
        if by_target is None:
            src_map[s] = {t: [qi]}
        else:
            lst = by_target.get(t)
            if lst is None:
                by_target[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q

    for s, by_target in src_map.items():
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        push = heappush
        pop = heappop
        # pop() removes a settled target in one dict op and shrinks the map,
        # so the loop stops as soon as every target of this source is done.
        while heap and by_target:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            idxs = by_target.pop(u, None)
            if idxs is not None:
                for qi in idxs:
                    ans[qi] = d
                if not by_target:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    out = "\n".join(map(str, ans))
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)
        f.write("\n")


if __name__ == "__main__":
    main()
