# Exhaustive span-limited edge-connectivity experiment

Companion code: `research/independent_generation_interval_experiments.py` (Python 3 standard library only). Run from the repository root with `python3 research/independent_generation_interval_experiments.py`; it prints one CSV header and one row for each `(N,L,q)`.

## Scope and method

The host is the path power `P_N^L`: vertices are fixed in order `0,...,N-1`, and an allowed edge `(u,v)` satisfies `0 < v-u <= L`. Every simple subgraph is enumerated, not only connected graphs or a selected query count. For each subgraph with `q` edges, the program checks each nontrivial cut (fixing vertex 0 outside the subset to avoid counting complementary cuts twice), records the minimum cut, and reports the maximum distance over all subgraphs with that `q`, the number attaining it, and the number connected.

Tested every `N=3,...,8`, both `L=2` and `L=3` when `L<N`, and every `q` from zero through the full host edge count. This is 11 host graphs and 310,504 simple subgraphs total; the CSV has 119 result rows plus its header. The run is an exhaustive finite computation, not a proof outside the tested range or a prior-art search.

## Exact finite results

In every tested host, no graph with `q<N-1` is connected. For every `q>=N-1`, the optimum equals `min(L, floor(2q/N))`, the minimum-degree/average-degree upper bound capped by the endpoint degree. The resulting first edge counts attaining distances 2 and 3 are:

| `N` | `L` | host edges | first `q` with distance 2 | first `q` with distance 3 |
|---:|---:|---:|---:|---:|
| 3 | 2 | 3 | 3 | not possible (`L=2`) |
| 4 | 2 | 5 | 4 | not possible (`L=2`) |
| 4 | 3 | 6 | 4 | 6 |
| 5 | 2 | 7 | 5 | not possible (`L=2`) |
| 5 | 3 | 9 | 5 | 8 |
| 6 | 2 | 9 | 6 | not possible (`L=2`) |
| 6 | 3 | 12 | 6 | 9 |
| 7 | 2 | 11 | 7 | not possible (`L=2`) |
| 7 | 3 | 15 | 7 | 11 |
| 8 | 2 | 13 | 8 | not possible (`L=2`) |
| 8 | 3 | 18 | 8 | 12 |

At those thresholds the number of optimal graphs is 1 for every span-2 case; for span 3 it is 1, 3, 2, 14, 3 for `N=4,5,6,7,8`, respectively. In all tested `N>=3`, the distance-2 threshold is `q=N`; the distance-3 thresholds for `N=4,...,8` are `6,8,9,11,12 = ceil(3N/2)`. This is evidence for a possible structural theorem, not a statement that one has been proved.

One distance-3 witness for `N=8,L=3,q=12` is `{01,02,03,12,14,25,35,36,46,47,57,67}` in zero-based vertex notation. Every edge has span at most 3; exhaustive cut checking gives edge-connectivity 3. In interval notation for seven input bits these are `[1,1],[1,2],[1,3],[2,2],[2,4],[3,5],[4,5],[4,6],[5,6],[5,7],[6,7],[7,7]`.

For comparison, standard `H_{3,8}` is an 8-cycle plus opposite chords. Exhaustive permutation of all `8!` vertex orders finds its bandwidth is 4, so that Harary graph is not a subgraph of `P_8^3`. No relabelling of this specific `H_{3,8}` fits `P_8^3`; this does not rule out other Harary parameters or other bounded-span graphs.

## Interpretation and limits

For fixed `N,L`, let `f_k(N,L)` be the minimum number of host edges in a `k`-edge-connected spanning subgraph. The exact-query-budget problem is the inverse threshold: maximum distance is at least `k` iff `f_k(N,L)<=q` (for `q` no larger than the host edge count), since any witness can be extended by unused edges without lowering connectivity. The universal lower bound `ceil(kN/2)` follows from minimum degree. The observed thresholds meet this lower bound for `k=2` and, on the tested span-3 hosts, `k=3`. The exact all-`q` formula above has only been checked for `N<=8,L<=3`.

Harary graphs minimize edge count for connectivity when edges have no fixed linear span; the path-power host is an additional constraint. Bounded-bandwidth Hamiltonicity results are nearby, but no result found in this scan establishes the exact `f_k(N,L)` values. No novelty claim follows from the table, the prefix transform, or the enumeration itself.

## Cross-checks and reproducibility

The enumeration compares edge masks against all nontrivial cuts directly. A separate validation constructed the response vector for every binary input on every host subgraph through `N=5` and checked that the minimum response weight over nonzero input differences agrees with the minimum cut, including disconnected graphs (zero when the map is noninjective). The main-note example with `n=2` has distance 2, so it detects one flipped response but cannot correct one. The minimum cut theorem also follows directly: a sum of incidence rows over a vertex subset is its cut indicator, and every nonzero row-space word arises from a nonempty proper subset in a connected graph.

No random seed, external dataset, paid compute, or UI is involved. The per-budget CSV is reproducible from the companion script; `python3 research/independent_generation_interval_experiments.py --checks` reproduces the witness cut check, and the exhaustive `H_{3,8}` edge-connectivity and bandwidth results. This experiment only narrows the question to finding or refuting a general bounded-span construction, especially `f_3(N,3)=ceil(3N/2)` for `N>=4`.
