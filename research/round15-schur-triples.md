# Round 15: minimum monochromatic Schur triples in 3- and 4-colourings

**Status: grade E (strongly supported distinction) for the core finding; the project is recommended.** This is the first candidate in fifteen rounds whose central claim was verified exactly and checked against the primary texts of every paper found on the question.

## 1. The problem

Colour the integers 1..n with r colours. A *Schur triple* is x + y = z with x ≤ y. Graham asked: how few monochromatic Schur triples can an r-colouring of [1,n] have? For r = 2 the answer is n²/22 + O(n) (Robertson–Zeilberger 1998; Schoen 1999; Datskovsky 2003), attained by the block pattern 4 : 6 : 1.

For r ≥ 3 nothing exact is known. Thanatipanonda (EJC 16 (2009) #R14, Section 4) built r-colourings by a *greedy* interval-by-interval algorithm and obtained upper bounds n²/132.7234 (exactly 47n²/6238) for r = 3, n²/963.3176 for r = 4 and n²/7610.0730 for r = 5. His Section 5 states: "We believe these upper bounds are actually optimal … We leave them as conjectures. Conjecture 2) The (asymptotic) number of minimum Schur triples of r-colorings of [1, n], r ≥ 3, are the same as the upper bounds obtained from the Greedy Algorithm." The 2016 arXiv v2 (0801.0798v2) repeats the same conjecture.

Mao, Robertson, Wang, Yang & Yang, *Gallai–Schur triples and related problems*, J. Combinatorics (2024), Corollary 4.4, states for 3-colourings: n²/276 (1+o(1)) < T(n) < 2.08 n²/276 (1+o(1)), with the upper bound taken from [32] = Thanatipanonda 2009. So as of a refereed 2024 paper the greedy bound was still the best known upper bound.

## 2. The finding (verified exactly)

Write a block colouring as a list of (length, colour). The asymptotic density of monochromatic triples is the area of {(x,y): x ≤ y, x + y ≤ 1, c(x) = c(y) = c(x+y)}, computed exactly in rationals by `schur_block_density.py`. The function reproduces the published constants 1/4 (r = 1), 1/22 (r = 2) and 47/6238 (the 2009 greedy 3-colouring) exactly, which validates the model.

A short local search over block colourings (`schur_block_search.py`) then found:

| r | colouring (block lengths : colour) | exact density | 2009 greedy | on the 2024 scale n²/276 |
|---|---|---|---|---|
| 3 | 20:A, 28:B, 4:A, 56:C, 2:A, 22:B, 2:A (sum 134) | **1/134** | 47/6238 = 1/132.72 | **2.0597** vs published 2.08 |
| 4 | 56:C, 76:D, 10:C, 150:A, 4:C, 60:D, 4:C, 364:B, 58:D, 144:A, 58:D (sum 984) | **1/984** | ≈ 1/963.32 | — |

Both are strictly below the greedy constants, so **Conjecture 2 of Thanatipanonda (2009) is false for r = 3 and r = 4**, and the upper bound in Corollary 4.4 of Mao et al. (2024) improves from 2.08 to 2.06. `schur_verify.py` also counts triples by brute force on actual integer colourings: for n = 2144 the 1/134 colouring has 34,224 triples (n²/triples = 134.3, converging to 134), while the greedy colouring at n = 3119 has n²/triples = 132.96. `schur_improved_colourings.py` prints the exact densities.

Why the greedy fails: it fixes each interval's length optimally *given the previous ones*, but the jointly optimal lengths differ. The new 3-colouring has the same colour pattern A B A C A B A as the greedy one; only the proportions change (greedy 440:660:110:1320:55:487:47 versus 20:28:4:56:2:22:2 ≈ 1 : 1.4 : 0.2 : 2.8 : 0.1 : 1.1 : 0.1).

The clean values 1/22, 1/134, 1/984 suggest structure worth investigating; no closed form is claimed.

## 3. Prior-art audit (what was actually read)

- Thanatipanonda 2009, EJC PDF, **full text**, and arXiv v2 (2016), full text: greedy upper bounds, no lower bound for r ≥ 3, explicit conjecture.
- Mao, Robertson, Wang, Yang, Yang 2024, J. Comb., **full text of Sections 4–5**: Theorem 4.3 and Corollary 4.4 as quoted above; their upper bound is Thanatipanonda's.
- Butler, Costello, Graham 2010, Exp. Math., full text: two colours only; "by using roots of unity it is not hard to adapt Theorem 1 to the case when we have r > 2 colors … We hope to see some of the problems addressed above in future works."
- Koutschan & Wong 2020, full text searched: two colours only.
- Dong, Mani, Pham, Tidor 2024 (arXiv 2410.13758), introduction read: two colours only.
- Searches for "monochromatic Schur triples" with 3-colouring / r-colouring / 6238 / 132.72 returned nothing newer on r ≥ 3. Not checked: dissertations other than Thanatipanonda's, Mathematics StackExchange/MathOverflow, and non-English literature. This is strongly supported distinction, not proof of priority.

## 4. Project specification for the student

**Research question.** What is the minimum asymptotic density of monochromatic Schur triples in r-colourings of [1,n] for r = 3, 4, 5, and what structure do optimal colourings have?

**Deliverables that would each be new facts.**
1. Independent derivation of the block-density formula and exact (rational) evaluation; reproduction of 1/22, 47/6238, 1/134, 1/984.
2. Better colourings: longer searches, more blocks, r = 5 (greedy gives 1/7610.07; untested here), and a structural hypothesis for the optimal pattern.
3. Exact minima for small n via SAT or integer programming (minimise monochromatic triples over all 3-colourings of [1,n], n up to ~60–100 with symmetry breaking), compared with n²/134 and with the 2009 block shape. This is the natural falsification test: an exact small-n minimum far below the block prediction would indicate non-block optima.
4. Optional, harder: improve the 1/276 lower bound of Mao et al. (2024), e.g. by generalising Datskovsky's two-colour argument or by a linear-programming relaxation.

**Baselines.** The 2009 greedy constants; random colourings (density 1/(4r)); the student's own exact small-n optima.

**Metrics.** Exact rational density; brute-force triple counts on integer colourings; agreement between exact small-n minima and block predictions; search time.

**Kill criteria.** Reject the novelty claim if any source is found giving a 3-colouring with density ≤ 1/134 before this work; reject any colouring whose exact rational density does not match the float search; reject "optimal" claims without a proof or exhaustive small-n evidence.

**What the student must learn.** Schur triples and colourings; counting lattice points under lines; exact rational arithmetic; local search; a SAT/ILP solver (e.g. OR-Tools or PySAT); writing a mathematical argument. All free, laptop-scale (every script here runs in seconds to minutes in pure Python).

**Ownership and disclosure.** The 1/134 and 1/984 colourings were found during this investigation, not by the student. For SciFest the student should (a) state that in the assistance log, (b) re-derive the formula and re-run the search independently, and (c) make the *extensions* in items 2–4 the student's own contribution. The teacher should consider contacting the authors of the 2009 and 2024 papers before any public claim.

## 5. Scores

| Criterion | Score | Reason |
|---|---:|---|
| Originality | 5 | Verified counterexample to a published conjecture; improves an upper bound stated in a refereed 2024 paper; primary texts read |
| Depth | 4 | Exact geometric density calculus, optimisation, exact small-n search, possible lower-bound work |
| Significance | 4 | Niche but answers a named open conjecture in Ramsey theory on the integers; 3 would also be defensible |
| Testability | 5 | Exact rationals, brute-force counts, exhaustive small n |
| Feasibility | 5 | Pure Python, seconds to minutes |
| Evaluation quality | 5 | Independent checks already agree |
| Explainability | 5 | x + y = z and colouring blocks; a 15-year-old can present the whole argument |

Weighted (25/20/15/15/10/10/5): **93/100** (90 if significance is scored 3).

## 6. Reproduction

From the repository root:

```sh
python3 research/schur_improved_colourings.py      # exact densities 1/134 and 1/984
python3 research/schur_verify.py                   # brute-force counts on integer colourings
python3 research/schur_block_search.py 1 15000 3   # local search, r = 3 (finds 1/134)
python3 research/schur_block_search.py 5 20000 4   # local search, r = 4 (finds 1/984)
```
