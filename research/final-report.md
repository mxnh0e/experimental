# Computational SciFest research opportunities: final screening report

**Prepared 7 December 2026.** Scope: one Transition Year student in Ireland, ordinary laptop, approximately €100–150 available. This is a research-opportunity investigation, not a finished student project or proof of worldwide novelty.

## 1. Decision

**Update, 8 December 2026 (rounds 11–15, software-only constraint): one candidate now passes every gate — minimum monochromatic Schur triples in 3- and 4-colourings of {1,…,n}.** Thanatipanonda (EJC 2009) conjectured that his greedy block colourings are asymptotically optimal for r ≥ 3 colours (constants 47/6238 ≈ 1/132.72 for r = 3, ≈ 1/963.32 for r = 4), and a refereed 2024 paper (Mao, Robertson, Wang, Yang & Yang, *J. Combinatorics*, Corollary 4.4) still cites that greedy value as the best known upper bound. During round 15 a short block-colouring search found 3- and 4-colourings with exact densities **1/134** and **1/984**, strictly below both greedy constants, verified in exact rational arithmetic and by brute-force counting on integer intervals. That refutes the 2009 conjecture for r = 3, 4 and improves the 2024 upper bound from 2.08·n²/276 to 2.06·n²/276. Full specification, prior-art audit, student deliverables, disclosure requirements and scores (93/100; 90 if significance is scored 3 rather than 4) are in `round15-schur-triples.md`. Rounds 11–14 (`round11`–`round14` files) screened computational discovery, algorithms/tooling, simulation science and open-problem lists; their best leads (reduced Brandubh solving, 2-anagram-free words, 6-species "impossible ecologies") stayed at C–D and are kept only as records.

Two caveats govern the recommendation. First, the improved colourings were found by this investigation, so the student's own contribution must be the extensions (longer searches, r = 5, exact small-n minima by SAT/ILP, structural or lower-bound work), with the origin disclosed in the assistance log. Second, "strongly supported distinction" means the primary texts of every paper found were read and none contains a better colouring; it is not a proof of worldwide priority, and the teacher should consider contacting the 2009/2024 authors before any public claim.

The original ten-round assessment follows unchanged for the record.

**Rounds 1–10: no candidate passed all the requested gates, and no supposedly original finalist was recommended.** The search produced precise, feasible research questions, but their central mechanisms mostly reduced to established algorithms. Two leads deserved a bounded further investigation; neither should be entered under a claim of a new algorithm.

The first is **exact consistency checking when correlated timing uncertainty has low dimension after graph-potential removal**. It has a mathematical specification and a working small-instance mechanism check. Its weakness is originality and usefulness: its ingredients are known, recent temporal-network work already exploits structure and returns explanations, and no fair runtime comparison or real-input structural evidence has been obtained.

The second is **error-resistant interval-parity measurements under a maximum measurement span**. It has a particularly clear connection between coding and graph connectivity, and a small exhaustive optimizer. That connection is itself known. Any genuine contribution would have to be a new restricted extremal result or construction—not the coordinate transformation or an optimization table.

The terrain-uncertainty idea is not a third finalist: its proposed new certificate has not been defined, proved or implemented. Adding a hoped-for future theorem to an established benchmark does not make the current candidate original.

**Recommended decision now:** do not commit the project title to a novelty claim. If choosing an exploratory direction, give the low-dimensional timing-uncertainty lead a short go/no-go pilot, capped at roughly two weeks. Use the interval-parity direction if explaining and proving a small discrete-mathematics result is a better fit for the student's present skills. This is a priority order for research effort, not a shortlist of validated discoveries.

## 2. Gates and originality scale

A candidate must have (i) a defensible original contribution, (ii) substantial algorithmic/mathematical content, (iii) feasible independent student execution, (iv) measurable, reproducible and falsifiable evaluation, and (v) an explanation the student can genuinely understand and defend. A weighted score cannot compensate for failing originality or having no specified method.

- **A — established:** directly described by existing work.
- **B — equivalent:** a reformulation or recombination that changes presentation, not the underlying contribution.
- **C — incremental or insufficiently distinct:** potentially useful work, but no demonstrated substantial new method/result.
- **D — plausible distinction requiring verification:** a concrete differentiated claim remains after the audit, but is unconfirmed.
- **E — strongly supported distinction:** substantial positive evidence of differentiation, still not proof of worldwide priority.

No present candidate is assigned E. An undefined future improvement does not earn D. The leading two are C today. This does not mean they are bad educational projects, or that SciFest requires a publishable discovery; it means they do not yet satisfy this request's unusually strict originality requirement.

## 3. Ten substantive research rounds

These were thematic passes, some conducted in parallel, not ten separate days or ten complete independent literature reviews.

| Round | Question investigated | Result that changed the assessment |
|---|---|---|
| 1. Landscape | Where could discrete mathematics yield an original small computational method? | Test Cover, uncertain sparsification, Boolean-network control, shortest refutations and uncertain-edge query selection already have direct literature. |
| 2. Number theory/algebra | Can modular structure or repeated inputs yield a new subset-sum method? | Fast modular subset-sum work already exploits support and multiplicities; gcd alone does not characterize 0–1 subset sums. |
| 3. Probability/logic | Can exact probability or proof logs provide a new trustworthy solver? | Exact model checking and DP proof logging are established. Tiny exact implementations are useful checks, not new algorithms. |
| 4. Distributed systems | Can read-sensitive repair after an outage improve freshness? | Natural rules overlap classical scheduling, FIT/AFIT, anti-entropy bandits and existing replication designs. |
| 5. Geometry/topology | Can topology distinguish reliable terrain features from error/cropping? | Mandatory critical points, uncertain contour trees, non-uniform persistence robustness and relative persistence are close prior art. |
| 6. Privacy/quantum | Can bounded outputs or tiny function spaces expose a new method? | Bounded-noise recalibration, constrained DP optimization, and small exact quantum-query enumeration are already studied. |
| 7. Scientific computing | Can physical constraints improve reconstruction or network reliability? | Conservative interpolation, correlated network reliability and chemical-pathway realizability already have concrete methods. |
| 8. Relax assumptions | Can shared uncertainty be removed before exact consistency checking? | Graph potentials plus a low-dimensional zonotope give a precise mechanism; projection vertices and robust counterparts are known ingredients. |
| 9. Independent generation | Can a different construction survive without relying on round 8? | Interval parity becomes a graph cut code. Grid-update counting and commutation-pruned verification reduce to established methods. |
| 10. Hostile reconciliation | Do the strongest proposals survive primary-paper and mathematical review? | TIME 2024 already provides structure-sensitive, explanatory weak-controllability checking. Current differentiation remains unproved; no forced finalist. |
| 11. Computational discovery | Is there an untabulated or explicitly open small-case quantity? | 3-colour Schur-triple minima flagged as conditional D; Sudoku clue bounds, subtraction-game periods and Rado numbers rejected. |
| 12. Algorithms/tooling | Is there a new measurable guarantee or capability? | Only reduced Brandubh (tafl) solving survived, at D−; routine tooling rejected. |
| 13. Simulation/science | New provable property or open-question comparison? | "Impossible ecologies" 6-species census C; Moran-process census C−; nothing above C. |
| 14. Open-problem lists | Is a next open case within laptop reach? | Tangram t(5) apparently scooped; a(2) anagram-free D at best; Ramsey/sorting-network cases cluster-scale. |
| 15. Primary-source verification | Does the Schur-triple lead survive full-text reading and exact computation? | **Yes.** 2009 greedy conjecture refuted for r = 3, 4 by exact 1/134 and 1/984 colourings; 2024 refereed upper bound improved. Grade E. |

Detailed evidence, source-reading depth and discarded hypotheses are in the companion ledgers: `parent-ledger.md`, `algebra-logic.md`, `systems-privacy.md`, `geometry-science.md`, and `independent-generation.md`.

## 4. Ranked research leads (round 15 is the accepted finalist)

Scores are subjective screening judgments on a 1–5 scale, not measured probabilities of success. Weights: originality 25%, depth 20%, significance 15%, testability 15%, feasibility 10%, evaluation quality 10%, explainability 5%. Total = sum(weight × score / 5). Ranking below prioritizes prospects for an original result, not score alone. Feasibility assumes willingness to learn; present student proficiency has not been assessed.

| Follow-up priority | Lead | Originality | Depth | Significance | Testability | Feasibility | Evaluation | Explainability | Weighted /100 | Present decision |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | **Minimum monochromatic Schur triples, r = 3, 4, 5 (round 15)** | 5 | 4 | 4 | 5 | 5 | 5 | 5 | **93** | **E; recommended** — verified counterexample to a published conjecture; see `round15-schur-triples.md` |
| 1 | Low-dimensional correlated timing consistency | 2 | 5 | 3 | 5 | 3 | 4 | 3 | 71 | C; precise mechanism, originality/usefulness unproved |
| 2 | Span-limited interval-parity design | 2 | 4 | 2 | 5 | 4 | 5 | 4 | 69 | C; known reduction, narrow extremal question remains |
| 3 | Exact Markov run-risk threshold boundaries | 1 | 3 | 3 | 5 | 5 | 4 | 4 | 63 | C; no new boundary theorem obtained |
| 4 | Terrain topology under correlated error | 1 | 4 | 3 | 3 | 3 | 3 | 2 | 53 | Hold; proposed certificate not yet specified |
| 5 | Bounded-count privacy mechanism audit | 1 | 3 | 3 | 5 | 5 | 5 | 4 | 65 | C; strong replication, not new mechanism |
| 6 | Workload-weighted post-outage repair | 1 | 3 | 4 | 4 | 4 | 4 | 4 | 61 | C; scheduling/replication overlap |

Conservative reconstruction, generic correlated reliability, modular support optimization, DP proof logging, grid transfer-matrix sensitivity, and partial-order reduction are excluded as original-method recommendations. Their formal models and baselines remain in the specialist reports rather than being padded into a longer shortlist.

## 5. Lead 1: removing irrelevant uncertainty from timing constraints

### Problem and quantifiers

Input: a directed graph with n vertices and m edges, rational constants c_e, and rational vectors a_e of length d. A shared uncertain vector theta lies in [-1,1]^d. Edge e=(u,v) means

    x_v - x_u <= c_e + a_e · theta.

Question:

    for every theta in [-1,1]^d, does there exist a real assignment x satisfying every edge?

All uncertainty is revealed before choosing x. This is adjustable feasibility, analogous to weak temporal controllability. It is **not** one schedule that works for all outcomes, and **not** a causal execution strategy. Terminology differs across interval-optimization fields; the quantifiers, not the word “weak,” define the task.

Proposed output: a decision, plus either a violating theta and a negative directed cycle, or a checkable family of feasible potentials at representative uncertainty points and evidence that those points cover the projected uncertainty polytope. **The current prototype returns decisions only; this certificate format is proposed, not built.**

### Mechanism and correctness argument

1. Choose a spanning forest of the underlying undirected graph and assign a vector p_v to each vertex so that uncertainty on each forest edge is its endpoint-potential difference.
2. Set b_e = a_e - p_v + p_u. Substitution x_v = y_v + p_v·theta leaves the equivalent system y_v-y_u <= c_e+b_e·theta.
3. Factor B=HR exactly, with R a row basis of B and q=rank(B). The residual weights depend only on z=R theta, whose possible values form the zonotope Z=R[-1,1]^d.
4. Test feasibility at every vertex of Z. With q=0, test once; q=1 needs two endpoints; q=2 needs at most 2d polygon vertices. The prototype includes some extra boundary representatives when generators are parallel; this is harmless but is not a minimal vertex enumerator.

Why the reduction is sound: the potential terms telescope on every directed cycle. For any fixed z, difference constraints are feasible iff no directed cycle has negative total weight. Equivalently, the set of feasible z is an intersection of affine half-spaces, one per directed cycle, and is convex. If all vertices of Z are feasible, the whole of Z is feasible. This is an application of established graph and convexity facts, not a new theorem claim.

A global forest quotient is sufficient but not always minimal: edges outside strongly connected components lie on no directed cycle and can inflate q. A production method should discard those edges for the decision problem and process cyclic components separately. The present prototype does not implement that preprocessing. For an acyclic constraint graph, feasibility holds for every finite set of weights; no uncertainty enumeration is necessary.

### Complexity and alternatives

Forest potentials cost O((n+m)d) arithmetic operations. Straightforward exact elimination costs O(md min(m,d)) arithmetic operations. Bit growth in rational arithmetic must be reported separately. After rank reduction, a planar generator sort costs O(d log d); explicitly materializing and evaluating O(d) length-d parameter representatives can add O(md²) work in this simple implementation. Bellman–Ford contributes O(dnm) for q=2. Do not report the entire Python prototype as merely O(dnm).

General fixed q admits O(d^(q-1)) zonotope vertices; that is a known fixed-dimensional enumeration fact, and the prototype does not implement q>2. Because the exponent depends on q, do not mislabel this as an FPT bound of the form f(q)·poly(input size).

Three approaches were considered: exact quotient/zonotope enumeration; interval-cell branch-and-bound with feasible-potential certificates; and explicit cycle enumeration with robust margin

    sum(c_e over cycle C) - ||sum(a_e over C)||_1.

The last is an independent tiny-graph oracle. The second is an established approximation/refinement framework and has not been implemented here.

### Closest prior art and exact difference

- **Cimatti, Micheli & Roveri (2015)** already solve weak controllability using SMT and synthesize strategies. Section 6.1.1 uses vertices and convexity, including discussion of general polyhedral uncertainty. Vertex testing and weak feasibility are not new.
- **Sumic & Vidal (TIME 2024)** already exploit network structure, check elementary cycles, prune paths and return failing cycles. “Faster on structured networks with explanations” is not a sufficient novelty claim. Their topological rank is not the matrix rank used here; their STNU model is also not identical to arbitrary correlated affine edge coefficients.
- **Ferrez, Fukuda & Liebling** already use fixed-rank zonotope vertex enumeration to replace exponential binary search. The geometric speed-up is not new.
- **Murray et al. (2023)** study correlated probabilistic strong controllability. This is relevant correlation-aware prior art, but its quantifiers and probabilistic objective differ, so it neither proves nor disproves equivalence of this particular method.

The only candidate distinction is the **exact combination of graph-potential removal, residual-rank parameterization and certificate-producing checking for correlated affine bounds**, together with a useful regime not already handled as well by existing methods. The audit has not established that as a substantial original contribution. Grade C.

### Reproducible evidence obtained

`cycle_quotient_experiment.py` uses seed 20261207, graphs with 2–6 vertices and 2–7 uncertainty parameters, and generated residual-rank bounds 0, 1 and 2. For each bound it generates 120 cases. Reduced representative checking, all 2^d parameter corners, and direct cycle-margin enumeration agree on every generated case. Exact integers/Fractions avoid floating-point rank decisions.

| Generated rank bound | Cases | Robust-feasible cases | Representative checks | Exhaustive-corner checks |
|---|---:|---:|---:|---:|
| 0 | 120 | 120 | 120 | 4,640 |
| 1 | 120 | 83 | 229 | 5,140 |
| 2 | 120 | 65 | 719 | 5,596 |

These are workload counts with no early stopping, **not measured speed-ups**. The cases were constructed to have low residual rank and nonnegative nominal edge constants. They establish neither prevalence in actual inputs nor performance against modern solvers.

Two adverse examples were also checked. A triangle with edge uncertainties 10theta, -5theta and -5theta has total uncertainty zero; independent edge lower bounds incorrectly give cycle weight -17 instead of the true constant 3. Separately, projecting a three-dimensional cube through rows (1,0,1) and (0,1,1) produces a hexagon, not a rectangle. Rank two does not license checking four corners of an arbitrary box.

### Falsifiable pilot

Hypotheses: (H1) after identical SCC preprocessing, removing potentials reduces the required uncertainty dimension beyond ordinary raw-rank factorization; (H2) reduced enumeration beats exhaustive corners and a correctly encoded generic SMT baseline on a prespecified low-q family, including preprocessing time; (H3) at least one independently motivated input family has this structure without being manufactured solely to favor the algorithm.

Baselines: exhaustive parameter corners; raw-rank zonotope enumeration without potential removal; exact cycle enumeration on tiny graphs; generic quantified linear-arithmetic solving with the same quantifiers. Compare the TIME 2024 approach on the common STNU subclass only, not silently on unsupported correlated instances. Treat independent-edge pessimisation as a conservative approximation, never an exact competitor.

Metrics: correctness disagreement, total wall time, peak memory, raw/residual ranks, representative count, certificate size/check time, timeout rate, and false alarms of the approximation. Fix seeds and instance families before benchmarking; separate feasible from infeasible cases and matched early-stop from full-enumeration runs. Start at the checked tiny sizes, then increase one dimension at a time with fixed resource limits. No larger-scale result is claimed yet.

**Kill criteria:** reject originality if the same reduction is already established; reject practical value if low q occurs only in contrived examples or existing preprocessing erases the advantage; reject the implementation after any disagreement with an exact oracle until fixed; reject the scheduling application if uncertainty is not known before decisions.

Learning: graph paths/cycles, Bellman–Ford, elementary linear algebra, convex combinations, exact arithmetic and honest benchmarking. A student should be able to explain the triangle and hexagon without relying on software. No paid data or hardware is needed. Expected work is exploratory and may end in a well-understood negative result.

## 6. Lead 2: robust interval-parity measurements

### Formal specification

Input: binary word length n, maximum interval length L, and a budget q of **distinct** interval tests. A test returns XOR of bits a through b, with b-a+1<=L. Up to t returned bits can be adversarially flipped. Choose tests maximizing the number of flips that can always be uniquely corrected.

Let p_0=0 and p_j=x_1 XOR ... XOR x_j. An interval [a,b] becomes the edge (a-1,b), returning p_(a-1) XOR p_b. The test graph has n+1 ordered vertices and edges of span at most L. It must be connected for the input word to be identifiable.

For a connected graph, the response code's minimum distance is its edge connectivity lambda: every nonzero difference in prefix assignments produces exactly the cut separating the changed prefixes. Therefore t=floor((lambda-1)/2). This is the classic graph cut-code equivalence, not an original discovery. Disconnected graphs are undecodable; do not report a negative correction capacity by blindly applying the formula to lambda=0.

The design problem is to maximize lambda over q edges of the Lth power of a path. Equivalently, for each target connectivity k, ask whether that host graph contains a k-edge-connected spanning subgraph within the edge budget. This connects the candidate directly to established survivable-network design; a restricted host graph does not automatically create novelty.

### Mechanisms, baseline and evidence

Three routes: derive structural upper bounds/constructions; greedily augment a current minimum cut using allowable edges; or solve tiny cases exactly by subset enumeration/cut-constraint integer programming. Only the tiny exhaustive enumerator has been built. Compare any proposed construction with random allowed-edge sets, a path plus shortcuts, degree-balanced greedy, minimum-cut augmentation and exact optima.

Simple bounds include lambda<=min(L,floor(2q/(n+1))) because endpoint degree is at most L and minimum degree cannot exceed average degree. These are known elementary restrictions. The triangle of three interval tests on two input bits has distance two: it detects one flipped answer but cannot correct one.

The final companion enumerator searches N=n+1=3,...,8, L in {2,3} with L<N, and every edge budget from zero to the full host edge count. It examines all 310,504 subgraphs of these 11 hosts and emits 119 per-budget result rows. For M allowed edges, it precomputes cut masks and examines O(2^M·2^(N-1)) graph/cut pairs; the bit operations also depend on M. This is deliberately small-scale exhaustive search, not a scalable optimizer. On these finite hosts, every q>=N-1 attains min(L,floor(2q/N)); smaller budgets are disconnected. These observed upper-bound matches do not establish a new extremal theorem. Results and the separate tiny code-distance cross-check are documented in the companion notes.

The easy distance-two case is already explained: for N>=3 and L>=2, the square of the path contains a Hamilton cycle, so N tests achieve distance two, matching the degree lower bound. The sharper remaining question is whether the minimum budget for distance three at span three is ceil(3N/2) for every N>=4. The finite search supports that conjecture through N=8, but supplies neither a general proof nor novelty clearance. Standard circular Harary constructions cannot automatically be used in the fixed path order: the reviewer checked that H_{3,8} has bandwidth four, while a different 12-edge, span-three witness exists. This separates that particular construction, not the entire established graph-design literature.

Metrics for a new method: guaranteed correction radius, q, maximum span, total span if cost is studied, exact optimality gap, runtime and memory. If random-noise decoding is added, specify the channel separately; an adversarial guarantee is not an empirical probability estimate.

### Originality boundary and kill criteria

Closest mathematical sources: graph incidence/cut codes (Dankelmann, Key & Rodrigues, 2013), interval-vector/incidence relations (Dahl, 2011), and the broader noisy-query/coding and k-connected-subgraph literature. Noisy twenty-questions papers are contextual rather than automatically equivalent: membership queries and XOR queries are not the same observation model.

A contribution would require a nontrivial new optimal construction, tight bound, or demonstrably better algorithm for the exact bounded-span simple-graph model. A table of exhaustive results alone is C. Reject if the optima follow immediately from known connectivity constructions or the heuristic merely reimplements ordinary cut augmentation. Repeated tests create a multigraph and require a separate model.

This lead is inexpensive and relatively explainable: learn XOR, linear codes, cuts, graph connectivity and exhaustive proof search. No physical sensor claim is justified without showing why a real device measures parity over contiguous intervals. The project can remain mathematical rather than inventing an application.

## 7. Other directions: why they were not promoted

**Exact Markov run-risk boundaries.** A precise model is a binary first-order Markov chain of length n, a run threshold k and rational decision threshold lambda. Exact rational DP or a transfer matrix computes the event probability. A new parameter-region theorem might be interesting, but none was derived, and finite-state reliability calculations are established. The actual micro-experiment here checks iid Bernoulli p=2/5 only, not a dependent Markov implementation. Do not conflate the proposed model with completed evidence.

**Terrain feature certificates.** The work identifies relevant uncertainties and evaluation families, but “a feature survives every admissible surface” needs a precise matching predicate and a sound certificate. No such new algorithm is present. Exhaustive binary endpoint assignments are not automatically an oracle for every continuous surface in an interval box; a separate extremal theorem would be needed. Monte Carlo estimates cannot supply a worst-case guarantee.

**Bounded-count differential privacy.** All output probabilities were enumerated for a tiny fixed public count domain. Conditioning geometric noise to stay in range without recalibration violates the intended guarantee; clamping preserves it by post-processing. The reported numerical ratios use floating-point evaluation of analytic formulas, not exact symbolic arithmetic. This reproduces known bounded-noise issues; LP mechanism design is also established. It would be an honest replication, not the requested new method.

**Post-outage repair scheduling.** The finite-batch, constant-read-rate objective reduces to weighted completion-time scheduling. More elaborate workloads may make useful experiments, but the basic policy is not new, and deterministic catch-up bounds need bounded outages, arrivals and service. A simulation cannot establish a hard guarantee in an unconstrained asynchronous system.

These are retained as rejected or deferred hypotheses, not fallback recommendations disguised as novel projects.

## 8. Verification and reproducibility

All experiments use Python 3's standard library and synthetic inputs. No private datasets, human participants, external accounts, paid compute or hardware purchases are required. The formal methods are being screened, not deployed in safety-critical systems.

From the repository root:

```sh
python3 research/cycle_quotient_experiment.py
python3 research/algebra_logic_exhaustive.py
python3 research/experiments/systems_privacy_toy_checks.py
python3 research/independent_generation_interval_experiments.py
python3 research/independent_generation_interval_experiments.py --checks
python3 research/schur_improved_colourings.py
python3 research/schur_verify.py
python3 research/schur_block_search.py 1 15000 3
```

Captured outputs are in `research/cycle_quotient_results.json` and `research/results/`. The modular experiment compares 8,190 cases across brute force, residue recurrence and polynomial multiplication; the run-probability experiment compares 36 exact Fraction cases with enumeration. These are finite correctness checks of known mechanisms. None is evidence of general performance or research novelty. The cycle prototype's independent review is in `research/cycle-quotient-review.md`. It found no correctness counterexample under the stated exact-arithmetic, consistent-dimension and rank-at-most-two assumptions, but flagged the SCC/rank interpretation caveat now incorporated above. Its additional bounded matrix and multigraph checks are reviewer-reported checks, not part of the saved reproduction script. The parent reran all four listed scripts, matched the cycle JSON, checked the interval CSV against the documented finite formula and counts, and compiled the Python files successfully. No runtime-speed or practical-prevalence claim follows from these checks.

For any actual student project, freeze a version of code and generator, preserve failures as well as successes, record hardware/software versions, declare timeouts, and publish exact reproduction commands. Separate development cases from evaluation cases. Compare algorithms under matched semantics and stopping rules, and do not compare a Python prototype to a compiled library as if the language difference were a mathematical improvement.

## 9. Student ownership, cost and SciFest context

The natural software budget is zero; reserve the available money for presentation/travel needs rather than buying compute. This is not a quotation for printing or travel. The student must independently learn, implement, test and explain the chosen contribution, record which ideas/code came from this investigation or other assistance, and distinguish baseline replication from their own extensions. These scripts are research scaffolding, not work to present as independently authored by the student.

The official **provisional SciFest@College 2027 student rules**, checked directly rather than via stale search snippets, state **Thursday 11 March 2027** as the entry deadline. They include mathematics and computer science within Physical Sciences; fourth-year students fall in Intermediate. They prohibit plagiarism and require acknowledgement of external supervision. Category and final rules should be confirmed with the supervising teacher before entry.

The teacher-resource hub's “Computer Programming Project” rubric is explicitly a **SciFest@School** sheet with Scratch-style sprite/block criteria. It is not evidence that every @College algorithmic research project must use Scratch, nor a universal scoring rubric for this report. The inspected provisional student rules do not specify an AI-use policy; that absence is not blanket permission. Keep a transparent assistance log and confirm the applicable competition rules, including any separate national/international requirements.

### Bounded go/no-go pilot, if pursuing lead 1

- First stage: the student explains and independently reproduces the triangle example, the quantifier distinction, and ordinary negative-cycle feasibility; read the closest papers with a teacher/mentor.
- Second stage: reproduce the tiny oracle comparisons, understand rank reduction, and add certificate extraction and SCC preprocessing only if the student can justify them.
- Final decision: write a one-paragraph contribution claim that states exactly what existing work does not provide. Reject it if it is merely “combine known tools,” if practical structure cannot be justified, or if a fair baseline already subsumes the method.

Passing this pilot would justify committing to a research question—not asserting novelty in advance. Failing it is a reason to stop that direction rather than spend the remaining school term polishing an unoriginal system.

## 10. Bibliography and limits of the audit

Reading depth is explicit. “Relevant full-text sections” means those sections, not every proof or reference in a paper. Specialist reports contain fuller source lists and access limitations.

1. Cimatti, Micheli & Roveri. *An SMT-based approach to weak controllability for disjunctive temporal problems with uncertainty.* Artificial Intelligence (2015). https://doi.org/10.1016/j.artint.2015.03.002 — primary PDF introduction and vertex/incremental-strategy sections read.
2. Sumic & Vidal. *A More Efficient and Informed Algorithm to Check Weak Controllability of Simple Temporal Networks with Uncertainty.* TIME 2024. https://doi.org/10.4230/LIPIcs.TIME.2024.8 — primary PDF definitions, cycle/algorithm/complexity and experiment sections read.
3. Ferrez, Fukuda & Liebling. *Solving the fixed rank convex quadratic maximization in binary variables by a parallel zonotope construction algorithm.* Author preprint dated 2002. https://www.cs.mcgill.ca/~fukuda/download/paper/qpzono0210.pdf — abstract/introduction and relevant reduction material read; not a new zonotope algorithm here.
4. Murray et al. *A Column Generation Approach to Correlated Simple Temporal Networks.* ICAPS 2023. https://doi.org/10.1609/icaps.v33i1.27207 — accepted-manuscript abstract, introduction and definitions read.
5. Sadraddini & Tedrake. *Linear Encodings for Polytope Containment Problems.* https://arxiv.org/html/1903.05214v1 — relevant containment lemmas/theorems read; exact versus sufficient conditions distinguished.
6. Dankelmann, Key & Rodrigues. *A characterization of graphs by codes from their incidence matrices.* Electronic Journal of Combinatorics 20(3), 2013. https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i3p18/pdf — reviewer downloaded and text-extracted the primary PDF; Result 2(1) explicitly gives the binary incidence-code parameters for every connected graph. This directly subsumes the distance equivalence after the prefix transform.
7. Dahl. *Polytopes related to interval vectors and incidence matrices.* 2011. https://doi.org/10.1016/j.laa.2011.05.026 — abstract/introduction extract; adjacent structural prior art.
8. Axiotis et al. *Fast and Simple Modular Subset Sum.* https://arxiv.org/abs/2008.10577 — reviewer read HTML algorithm sections; duplicate/support mechanisms overlap.
9. Demirović et al. *Pseudo-Boolean Reasoning About States and Transitions to Certify Dynamic Programming and Decision Diagram Algorithms.* CP 2024. https://doi.org/10.4230/LIPIcs.CP.2024.9 — indexed paper abstract/introduction and software statement checked.
10. Koutras. *On a Markov chain approach for the study of reliability structures.* 1996. https://doi.org/10.1017/S0021900200099770 — abstract/references checked; exact run-reliability framework is established.
11. Günther, Salmon & Tierny. *Mandatory Critical Points of 2D Uncertain Scalar Fields.* 2014. https://doi.org/10.1111/cgf.12359 — abstract checked, direct uncertainty/topology overlap.
12. Zhang, Agarwal & Mukherjee. *Contour Trees of Uncertain Terrains.* 2015. https://doi.org/10.1145/2820783.2820823 — abstract checked.
13. Bendich, Edelsbrunner & Kerber. *Computing Robustness and Persistence for Images.* 2010. https://doi.org/10.1109/TVCG.2010.139 — abstract checked; further non-uniform-error literature in geometry report.
14. Holohan et al. *The Bounded Laplace Mechanism in Differential Privacy.* https://arxiv.org/html/1808.10410 — reviewer read relevant full-text sections and appendix; discrete example is a reproduction of the normalization issue, not their continuous formula applied unchanged.
15. Cormode, Kulkarni & Srivastava. *Constrained Private Mechanisms for Count Data.* https://doi.org/10.1109/TKDE.2019.2912179 — abstract/introduction checked; LP mechanism optimization already exists.
16. Xu et al. *Quality-aware schedulers for weak consistency key-value data stores.* https://doi.org/10.1007/s10619-013-7136-4 — abstract checked; full publisher text inaccessible in reviewer run.
17. Lyerly et al. *Skybridge: Bounded Staleness for Distributed Caches.* OSDI 2025. https://www.usenix.org/conference/osdi25/presentation/lyerly — official abstract and indexed extract checked; reported percentile performance is not an outage-independent deterministic guarantee.
18. SciFest official entry rules hub: https://www.scifest.ie/Page/SciFest@College-Entry-Rules-and-Guidelines/3627/Index.html and provisional 2027 PDF: https://storage.googleapis.com/iclasscrm_files/59/Images/Content/2026/203/bx80-Rules_amd_Guidelines_for_Students_2027.pdf — all five pages read.
19. SciFest teacher resources: https://www.scifest.ie/Page/Teacher-Resources/3685/Index.html — linked programming rubric downloaded and its @School/Scratch scope checked.
20. Thanatipanonda. *On the monochromatic Schur triples type problem.* Electronic Journal of Combinatorics 16 (2009) #R14; arXiv:0801.0798v2 (2016). https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r14 — full text read (both versions); Section 4 greedy bounds and Section 5 Conjecture 2 quoted in round 15.
21. Mao, Robertson, Wang, Yang & Yang. *Gallai–Schur triples and related problems.* Journal of Combinatorics (2024). https://math.colgate.edu/~aaron/pap/OnGallaiSchurTriplesJCombRevised.pdf — Sections 4–5 read in full; Corollary 4.4 gives n²/276 < T(n) < 2.08n²/276 with the upper bound from Thanatipanonda.
22. Butler, Costello & Graham. *Finding patterns avoiding many monochromatic constellations.* Experimental Mathematics (2010). https://mathweb.ucsd.edu/~ronspubs/10_13_constellations.pdf — full text read; two colours only, r > 2 explicitly left to future work.

The investigation searched papers, preprints and selected public software documentation, including PRISM, Honu and persistence tools. It did not build every competing implementation, exhaust all dissertations/paywalled proceedings, complete a patent search or establish absence of prior art. Domain-qualified searches sometimes returned irrelevant/off-domain results and are recorded as inconclusive. No “first,” “never done before,” publication acceptance or prize outcome is claimed.

**Final assessment:** after fifteen rounds, one software-only candidate meets the original-contribution gate with exact, reproducible evidence: the Schur-triple colouring problem (round 15). Its recommendation rests on a refuted published conjecture and an improved refereed bound, not on an argument that known tools were recombined. Every other lead remains at C or below, exactly as the earlier audit concluded.
