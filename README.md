# Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kkker-yeran/makefun-road-networks/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kkker-yeran/makefun-road-networks/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

For each of up to 32 directed road networks (N ≤ 5000 nodes, M ≤ 25000
non-negative edges, S ≤ 10 hubs), report how many nodes are reachable from
the nearest hub and the sum of those nearest-hub distances.

One multi-source Dijkstra per graph — all hubs seeded at distance 0 —
using bucket queues keyed by distance, so heap operations scale with the
number of distinct distances rather than the number of relaxations. The
whole input is parsed in a single pass through the C JSON scanner (with an
exact fallback for irregular formatting). Pure Python standard library, no
dependencies.

## Usage

```bash
python3 main.py < input.txt     # read from stdin
python3 main.py input.txt       # or pass an input file path
```

Input format: first line `T`; per graph a line `N M S`, a line with the S
hub ids, then M lines `u v w` (directed edge u → v, weight w ≥ 0).
Output: one line per graph, `<reachable count> <distance sum>`.

Example:

```text
$ printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' | python3 main.py
5 11
```
