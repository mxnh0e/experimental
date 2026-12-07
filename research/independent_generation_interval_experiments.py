#!/usr/bin/env python3
"""Exhaustive small search for edge-connectivity in powers of a path."""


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


def main():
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
