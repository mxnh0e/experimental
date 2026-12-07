# Tiny exhaustive interval-query experiment

Companion code: `research/independent_generation_interval_experiments.py` (Python 3 standard library only).

## Reproducible setup

Run from the repository root with `python3 research/independent_generation_interval_experiments.py`.

The program treats each binary word as prefix potentials at vertices 0..n, enumerates every simple graph with exactly q in [n,n+4] edges and maximum edge span L in {2,3}, and computes the minimum nonempty cut separating prefix 0 from vertices assigned 1. This is exhaustive over the stated simple-graph model, not over repeated tests or arbitrary query policies. It reports the maximum distance, number of maximizing graphs, and number connected. It does not measure runtime as a research outcome and does not claim novel optimality results.

## Results observed on this run

Selected rows from stdout (n,L,q,max distance,number optimal,number connected):

| n | L | q | max distance | optimal graphs | connected graphs |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 3 | 1 | 8 | 8 |
| 3 | 2 | 4 | 2 | 1 | 5 |
| 3 | 3 | 6 | 3 | 1 | 1 |
| 4 | 3 | 8 | 3 | 3 | 9 |
| 5 | 3 | 9 | 3 | 2 | 218 |
| 6 | 3 | 10 | 2 | 1,216 | 2,845 |
| 7 | 3 | 11 | 2 | 6,574 | 28,030 |

For n=6,q=10, the average-degree bound gives lambda <= floor(20/7)=2, matching the exhaustive optimum. For n=7,q=11 it gives lambda <= floor(22/8)=2, again matching. These are consistency checks, not evidence of a new theorem. The apparent transition to distance 3 at smaller n occurs only when the average-degree bound permits it.

## Validation and caveats

The program directly enumerates all nonempty subsets of prefix vertices other than 0 and counts crossing query edges, so it computes the stated min-cut by definition. The smallest counterexample in the main note can be checked manually: the three interval tests for n=2 form a triangle; the minimum cut is 2, hence one-error correction is impossible. A separate brute-force check should compare the cut result against pairwise response-vector distances on tiny instances and inspect every graph for endpoint/span conventions. The current n<=7,L<=3 counts took tens of seconds; larger searches need a better min-cut routine, branch-and-bound, and/or symmetry breaking.

No external dataset, randomness, or paid resource was used. The table is an original run result from this workspace, but the method is a transparent finite search and the values do not establish literature novelty.
