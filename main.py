#!/usr/bin/env python3
"""Road Networks: fastest Python shortest paths from the nearest hub.

Input (stdin, or a file path given as the first argument):
    T                      number of graphs (<= 32)
    For each graph:
        N M S              nodes (<= 5000), directed edges (<= 25000), hubs (<= 10)
        h1 h2 ... hS       hub node ids
        u v w              M lines: directed edge u -> v with weight w >= 0

Output, one line per graph:
    <reachable node count> <sum of distances to the nearest hub>

Speed notes (pure standard library):
  * The whole input is parsed in one pass. Well-formed whitespace-separated
    integers go through the C JSON scanner (whitespace translated to commas);
    anything irregular falls back to map(int, data.split()).
  * One multi-source Dijkstra per graph, all hubs seeded at distance 0,
    using bucket queues keyed by distance (a dict of node lists plus a heap
    of live bucket distances). That keeps heap operations proportional to
    the number of distinct distances instead of the number of relaxations,
    and works for any non-negative integer weights.
"""

import json
import sys
from heapq import heappop, heappush

INF = 1 << 62
_WS_TO_COMMA = bytes.maketrans(b" \t\n\r", b",,,,")


def parse_ints(data: bytes):
    """Parse all whitespace-separated integers in data into a list."""
    stripped = data.strip()
    if not stripped:
        return []
    # Floats/exponents would parse silently as JSON numbers; keep those
    # (and any other irregular formatting) on the exact fallback path.
    # "+" is likewise invalid JSON; reject it up front instead of paying
    # for a failed parse. Reuse `stripped` rather than stripping twice.
    if b"." not in data and b"e" not in data and b"E" not in data and b"+" not in data:
        try:
            return json.loads(b"[" + stripped.translate(_WS_TO_COMMA) + b"]")
        except ValueError:
            pass
    return list(map(int, data.split()))


def solve(data: bytes) -> str:
    nums = parse_ints(data)
    if not nums:
        return ""
    pos = 1
    out_lines = []
    push = heappush
    pop = heappop

    for _ in range(max(0, nums[0])):
        if pos + 2 >= len(nums):
            break  # truncated graph header: emit results gathered so far
        n = max(0, nums[pos])
        m = max(0, nums[pos + 1])
        s = max(0, nums[pos + 2])
        pos += 3
        hub_start = pos
        s = min(s, max(0, len(nums) - hub_start))
        pos += s
        edge_start = pos
        # Clamp to complete edge triples actually present, so a truncated
        # final graph degrades gracefully instead of raising IndexError.
        m = min(m, max(0, (len(nums) - edge_start) // 3))
        pos = edge_start + 3 * m

        adj = [[] for _ in range(n)]
        for i in range(edge_start, edge_start + 3 * m, 3):
            adj[nums[i]].append((nums[i + 1], nums[i + 2]))

        dist = [INF] * n
        settled = bytearray(n)
        buckets = {}
        heap = []
        for i in range(hub_start, hub_start + s):
            h = nums[i]
            if 0 <= h < n and dist[h]:
                dist[h] = 0
                bucket = buckets.get(0)
                if bucket is None:
                    buckets[0] = [h]
                    push(heap, 0)
                else:
                    bucket.append(h)

        reachable = 0
        total = 0
        # Bind hot structures locally: attribute/dict lookups inside the
        # relaxation loop are the main per-edge cost after the heap.
        buckets_get = buckets.get
        buckets_pop = buckets.pop
        while heap:
            d = pop(heap)
            bucket = buckets_pop(d, None)
            if bucket is None:
                continue
            for u in bucket:
                if settled[u] or dist[u] != d:
                    continue
                settled[u] = 1
                reachable += 1
                total += d
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        b = buckets_get(nd)
                        if b is None:
                            buckets[nd] = [v]
                            push(heap, nd)
                        else:
                            b.append(v)
        out_lines.append(f"{reachable} {total}")

    return "\n".join(out_lines)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    path = None
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--input", "-i") and i + 1 < len(argv):
            path = argv[i + 1]
            i += 2
        elif arg == "-":
            path = None
            i += 1
        else:
            path = arg
            i += 1

    if path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(path, "rb") as fh:
            data = fh.read()

    result = solve(data)
    if result:
        sys.stdout.write(result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
