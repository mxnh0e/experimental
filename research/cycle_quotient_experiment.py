#!/usr/bin/env python3
"""Exact small checks for cycle-relevant uncertainty; not a novelty proof."""
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import product
import json
import random


def row_basis(rows):
    basis = []
    for source in rows:
        row = list(map(F, source))
        for pivot, b in basis:
            factor = row[pivot]
            row = [x - factor * y for x, y in zip(row, b)]
        pivot = next((i for i, x in enumerate(row) if x), None)
        if pivot is not None:
            factor = row[pivot]
            row = [x / factor for x in row]
            basis.append((pivot, row))
            basis.sort(key=lambda item: item[0])
    return [row for _, row in basis]


def residuals(n, edges, d):
    adjacent = [[] for _ in range(n)]
    for u, v, _, a in edges:
        adjacent[u].append((v, a))
        adjacent[v].append((u, [-x for x in a]))
    potentials = [None] * n
    for root in range(n):
        if potentials[root] is not None:
            continue
        potentials[root] = [0] * d
        stack = [root]
        while stack:
            u = stack.pop()
            for v, a in adjacent[u]:
                if potentials[v] is None:
                    potentials[v] = [x + y for x, y in zip(potentials[u], a)]
                    stack.append(v)
    return [[a[j] - potentials[v][j] + potentials[u][j] for j in range(d)]
            for u, v, _, a in edges]


def representative_signs(basis, d):
    q = len(basis)
    if q == 0:
        return [tuple([0] * d)]
    if q == 1:
        s = tuple(1 if x >= 0 else -1 for x in basis[0])
        return [s, tuple(-x for x in s)]
    if q != 2:
        raise ValueError('This experiment only implements quotient rank <=2')
    oriented = []
    signs = [0] * d
    for j in range(d):
        x, y = basis[0][j], basis[1][j]
        if x == 0 and y == 0:
            continue
        orientation = 1 if y > 0 or (y == 0 and x > 0) else -1
        oriented.append((x * orientation, y * orientation, j, orientation))
        signs[j] = -orientation

    def compare(a, b):
        cross = a[0] * b[1] - a[1] * b[0]
        return -1 if cross > 0 else 1 if cross < 0 else 0

    oriented.sort(key=cmp_to_key(compare))
    result = [tuple(signs)]
    for direction in (1, -1):
        for _, _, j, orientation in oriented:
            signs[j] = direction * orientation
            result.append(tuple(signs))
    return list(dict.fromkeys(result))


def feasible(n, edges, theta):
    weights = [(u, v, c + sum(x * t for x, t in zip(a, theta)))
               for u, v, c, a in edges]
    distance = [0] * n
    for _ in range(n):
        changed = False
        for u, v, w in weights:
            if distance[v] > distance[u] + w:
                distance[v] = distance[u] + w
                changed = True
        if not changed:
            assert all(distance[v] - distance[u] <= w for u, v, w in weights)
            return True
    return False


def cycle_oracle(n, edges):
    adjacency = [[] for _ in range(n)]
    for index, (u, _, _, _) in enumerate(edges):
        adjacency[u].append(index)
    margins = []
    for root in range(n):
        def visit(u, seen, ids):
            for index in adjacency[u]:
                _, v, _, _ = edges[index]
                if v == root:
                    cycle = ids + [index]
                    d = len(edges[index][3])
                    constant = sum(edges[i][2] for i in cycle)
                    sensitivity = [sum(edges[i][3][j] for i in cycle) for j in range(d)]
                    margins.append(constant - sum(abs(x) for x in sensitivity))
                elif v > root and v not in seen:
                    visit(v, seen | {v}, ids + [index])
        visit(root, {root}, [])
    return all(x >= 0 for x in margins)


def instance(rng, n, d, q):
    potentials = [[rng.randint(-4, 4) for _ in range(d)] for _ in range(n)]
    generators = [[rng.randint(-2, 2) for _ in range(d)] for _ in range(q)]
    pairs = {(i, (i + 1) % n) for i in range(n)}
    pairs |= {(u, v) for u in range(n) for v in range(n) if u != v and rng.random() < .2}
    edges = []
    for u, v in sorted(pairs):
        h = [rng.randint(-2, 2) for _ in range(q)]
        a = [potentials[v][j] - potentials[u][j]
             + sum(h[k] * generators[k][j] for k in range(q)) for j in range(d)]
        edges.append((u, v, rng.randint(0, 16), a))
    return edges


def main():
    rng = random.Random(20261207)
    records = []
    for q in range(3):
        feasible_count = 0
        calls = 0
        exhaustive_calls = 0
        raw_rank_sum = 0
        residual_rank_sum = 0
        for _ in range(120):
            n, d = rng.randint(2, 6), rng.randint(2, 7)
            edges = instance(rng, n, d, q)
            basis = row_basis(residuals(n, edges, d))
            assert len(basis) <= q
            signs = representative_signs(basis, d)
            outcomes = [feasible(n, edges, theta) for theta in signs]
            baseline = [feasible(n, edges, theta) for theta in product((-1, 1), repeat=d)]
            oracle = cycle_oracle(n, edges)
            assert all(outcomes) == all(baseline) == oracle
            feasible_count += all(outcomes)
            calls += len(signs)
            exhaustive_calls += 2 ** d
            raw_rank_sum += len(row_basis([e[3] for e in edges]))
            residual_rank_sum += len(basis)
        records.append(dict(generated_residual_rank_bound=q, cases=120,
                            robust_feasible=feasible_count, representative_calls=calls,
                            exhaustive_corner_calls=exhaustive_calls,
                            sum_raw_ranks=raw_rank_sum, sum_residual_ranks=residual_rank_sum))
    triangle = [(0, 1, 1, [10]), (1, 2, 1, [-5]), (2, 0, 1, [-5])]
    assert cycle_oracle(3, triangle)
    independent_lower = [(u, v, c - sum(abs(x) for x in a), [0]) for u, v, c, a in triangle]
    assert not feasible(3, independent_lower, [0])
    hex_basis = [[F(1), F(0), F(1)], [F(0), F(1), F(1)]]
    hex_points = sorted(set(tuple(sum(row[j] * s[j] for j in range(3)) for row in hex_basis)
                            for s in representative_signs(hex_basis, 3)))
    assert len(hex_points) == 6
    result = dict(seed=20261207, cases=records,
                  interval_false_alarm_example=dict(cycle_constant=3, actual_uncertainty=0,
                                                   independent_edge_lower_cycle_sum=-17),
                  projected_cube_vertices=[[int(x) for x in row] for row in hex_points],
                  conclusion='All three exact checks agree on these small generated cases. '
                             'No speed benchmark, novelty result, or practical prevalence claim.')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
