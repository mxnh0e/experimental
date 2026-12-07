#!/usr/bin/env python3
"""Tiny exhaustive search for interval-query cut-graph designs.

Vertices are prefix positions 0..n. An edge (i,j) is the interval [i+1,j].
This only explores simple graphs with edge span at most L; it is not a general
code-search tool.
"""

from itertools import combinations


def cut_distance(n, edges):
    """Minimum cut separating a nonempty subset of 1..n from prefix 0."""
    best = len(edges) + 1
    for mask in range(1, 1 << n):
        crossing = sum(
            (((mask >> (u - 1)) & 1) if u else 0)
            != (((mask >> (v - 1)) & 1) if v else 0)
            for u, v in edges
        )
        if crossing < best:
            best = crossing
            if best == 0:
                return 0
    return best


def enumerate_designs(n, span):
    vertices = range(n + 1)
    allowed = [(u, v) for u in vertices for v in range(u + 1, min(n + 1, u + span + 1))]
    # Restrict q to a compact range useful for testing the first redundancy levels.
    for q in range(n, min(len(allowed), n + 4) + 1):
        best = -1
        count_best = 0
        connected = 0
        for edges in combinations(allowed, q):
            d = cut_distance(n, edges)
            if d:
                connected += 1
            if d > best:
                best, count_best = d, 1
            elif d == best:
                count_best += 1
        yield q, best, count_best, connected


def main():
    print("n,span,q,max_distance,optimal_graphs,connected_graphs")
    for n in range(3, 8):
        for span in (2, 3):
            for q, distance, winners, connected in enumerate_designs(n, span):
                print(f"{n},{span},{q},{distance},{winners},{connected}")


if __name__ == "__main__":
    main()
