#!/usr/bin/env python3
"""Shortest Path Blitz — Dijkstra once per distinct source, exact integers.

Reads the single case file from /input/<id>.in and writes answers to
/output/<id>.out. Python 3.13, standard library only, no network.
"""
import os
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name.rsplit(".", 1)[0]

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source, then by target, keeping original order.
    # src_map: source -> {target: [query indices]}
    src_map = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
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
        remaining = len(by_target)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            idxs = by_target.get(u)
            if idxs is not None:
                for qi in idxs:
                    ans[qi] = d
                remaining -= 1
                if not remaining:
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
