#!/usr/bin/env python3
"""Exhaustive small search for edge-connectivity in powers of a path."""

from itertools import permutations


def host_edges(vertices, span):
    return [
        (u, v)
        for u in range(vertices)
        for v in range(u + 1, min(vertices, u + span + 1))
    ]


def cut_masks(vertices, edges):
    """Edge masks for all cuts with vertex 0 fixed outside the subset."""
    result = []
    for side in range(1, 1 << (vertices - 1)):
        crossing = 0
        for i, (u, v) in enumerate(edges):
            u_inside = bool(side >> (u - 1) & 1) if u else False
            v_inside = bool(side >> (v - 1) & 1) if v else False
            if u_inside != v_inside:
                crossing |= 1 << i
        result.append(crossing)
    return result


def enumerate_host(vertices, span):
    edges = host_edges(vertices, span)
    cuts = cut_masks(vertices, edges)
    best = [-1] * (len(edges) + 1)
    optima = [0] * (len(edges) + 1)
    connected = [0] * (len(edges) + 1)
    witness = [None] * (len(edges) + 1)

    for graph in range(1 << len(edges)):
        q = graph.bit_count()
        distance = min((graph & cut).bit_count() for cut in cuts)
        if distance:
            connected[q] += 1
        if distance > best[q]:
            best[q] = distance
            optima[q] = 1
            witness[q] = graph
        elif distance == best[q]:
            optima[q] += 1

    return edges, best, optima, connected, witness


def verify_examples():
    witness = [
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 4), (2, 5),
        (3, 5), (3, 6), (4, 6), (4, 7), (5, 7), (6, 7),
    ]
    assert min(
        sum(((side >> u) & 1) != ((side >> v) & 1) for u, v in witness)
        for side in range(1, 1 << 7)
    ) == 3
    harary = {tuple(sorted((i, (i + 1) % 8))) for i in range(8)}
    harary.update((i, i + 4) for i in range(4))
    harary_cut = min(
        sum(((side >> u) & 1) != ((side >> v) & 1) for u, v in harary)
        for side in range(1, 1 << 7)
    )
    bandwidth = min(
        max(abs(order[u] - order[v]) for u, v in harary)
        for order in permutations(range(8))
    )
    assert harary_cut == 3 and bandwidth == 4
    print("P_8^3 witness: 12 edges, edge-connectivity 3")
    print(f"standard H_3,8: edge-connectivity {harary_cut}, bandwidth {bandwidth}")


def main():
    import sys

    if sys.argv[1:] == ["--checks"]:
        verify_examples()
        return
    print("vertices,span,q,max_distance,optimal_graphs,connected_graphs")
    for vertices in range(3, 9):
        for span in (2, 3):
            if span >= vertices:
                continue
            edges, best, optima, connected, _ = enumerate_host(vertices, span)
            for q in range(len(edges) + 1):
                print(
                    f"{vertices},{span},{q},{best[q]},"
                    f"{optima[q]},{connected[q]}"
                )


if __name__ == "__main__":
    main()
