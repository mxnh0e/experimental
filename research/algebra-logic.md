# Research rounds 2–3: number theory/algebra, probability/logic

**Scope and standard.** This is a scoped prior-art investigation for an Irish Transition Year SciFest entrant (one student, ordinary laptop, €100–150). The goal is an algorithmic contribution, not a software wrapper. Classifications use the requested scale: **A** established; **B** equivalent to known work; **C** incremental/too weakly distinct; **D** plausible distinction needing verification; **E** strongly supported distinction. No candidate below earns D or E on the evidence collected. “No defensible novelty found” is a research result, not a claim that no opportunity exists anywhere.

## Coverage and source-reading audit

I investigated (i) modular subset sum and its algebraic/gcd structure, (ii) proof certificates for subset-sum/knapsack dynamic programming and the boundary between yes- and no-certificates, and (iii) exact rational and statistical probability verification for finite-state random processes. These span number theory/algebra, probability, logic/proof complexity, and a coding/reliability application. The mathematical mechanisms were compared rather than treating implementation differences as new algorithms.

**Primary sources read via extracted full-text pages or accessible paper text:**

* Axiotis et al., *Fast and Simple Modular Subset Sum*, arXiv:2008.10577 (full HTML fetched; Sections 1–4 algorithm descriptions and definitions extracted): <https://arxiv.org/html/2008.10577>.
* Nederlof, *A short note on Merlin-Arthur protocols for subset sum*, arXiv:1602.01819 (full HTML fetched; theorem and protocol extracted): <https://arxiv.org/html/1602.01819>.
* Włodarczyk, *Does Subset Sum Admit Short Proofs?*, arXiv:2409.03526 (full HTML fetched; formal question and main results extracted): <https://arxiv.org/html/2409.03526>.
* Belova et al., *Improved Space Bounds for Subset Sum*, arXiv:2402.13170 (full HTML fetched; abstract and theorem overview extracted): <https://arxiv.org/html/2402.13170>.
* Demirović et al., *Pseudo-Boolean Reasoning About States and Transitions to Certify Dynamic Programming and Decision Diagram Algorithms*, CP 2024, LIPIcs 307, Article 9 (Dagstuhl search-indexed full paper text, abstract/introduction and supplementary software statement examined): <https://drops.dagstuhl.de/storage/00lipics/lipics-vol307-cp2024/LIPIcs.CP.2024.9/LIPIcs.CP.2024.9.pdf>; software DOI <https://doi.org/10.5281/zenodo.12574620>.
* Budde et al., *An Efficient Statistical Model Checker for Nondeterminism and Rare Events*, STTT 22 (2020), 769–787 (article search-indexed abstract/introduction and a Modest Toolset documentation page examined; direct page fetch was blocked by a client challenge): <https://doi.org/10.1007/s10009-020-00563-2>; <https://www.modestchecker.net/docs/modes-tool.html>.
* Giro, *Efficient computation of exact solutions for quantitative model checking*, QAPL 2012 (search-indexed paper excerpt from the author's/PRISM-hosted PDF examined; direct PDF extraction failed): <https://www.prismmodelchecker.org/papers/qapl12.pdf>; DOI page <https://doi.org/10.4204/eptcs.85.2>.
* Koutras, *On a Markov chain approach for the study of reliability structures*, Journal of Applied Probability 33(2), 357–367 (1996), abstract and references from indexed record: <https://doi.org/10.1017/S0021900200099770>.

**Repository/tool searches:** searched GitHub-indexed results for PRISM exact checking, modular subset-sum implementations, and rare-event importance splitting. PRISM is an active public source repository (<https://github.com/prismmodelchecker/prism>); its current manual documents DTMC/MDP model checking and iterative solution methods (<https://prismmodelchecker.org/manual/ConfiguringPRISM/SolutionMethodsAndOptions/>). The 2024 proof-logging paper supplies reproducible software through Zenodo. The modular-subset-sum paper gives algorithms and a short Python implementation, but the search did not surface an authoritative standalone maintained repository for its specific implementations. These were searches, not local source builds or independent code audits. Patent databases were not searched: the investigated topics are established mathematical algorithms and there is no practical patent-novelty claim here.

**Source limitation:** the modes Springer page was not directly readable in this run; the abstract/introduction were read from its search result, corroborated by the Modest documentation. The Giro PDF could not be cleanly extracted by the fetch tool; the returned indexed excerpt suffices for the stated method/limitation but not detailed reproduction. These are not represented as full-paper reads.

## Round 2 — number theory and algebra: modular subset sum

### Limitation examined

Given a multiset `X=(a_1,...,a_n)` of residues in `Z/mZ`, determine whether target residue `t` is a sum of a subset of *copies* (each copy usable at most once). More informatively, compute the count vector

`C[r]` is the number of subsets `I` of `{1,...,n}` for which the sum of the selected residues is congruent to `r` modulo `m`.

Feasibility is the support predicate `C[t] > 0`; exact probabilities for independent Bernoulli inclusion of item `i` with rational probability `p_i` follow by replacing the factor `1+x^a_i` with `(1-p_i)+p_i x^a_i`. The tempting opportunity is “gcd or repeated-residue structure leaves a hidden fast algorithm.” The hostile issue: additive structure can help, but 0–1 subset sums are not generally a subgroup, and modern modular-subset-sum algorithms already exploit support structure.

### Three distinct mechanisms for the same task

1. **Bellman residue DP / bitset update.** Maintain support (S_0=\{0\}), then (S_i=S_{i-1}\cup(S_{i-1}+a_i)\pmod m). A count version uses (C_i[r]=C_{i-1}[r]+C_{i-1}[r-a_i]). Cost (O(nm)) arithmetic and (O(m)) memory; support can be bit-parallel. This gives a simple deterministic baseline and witness reconstruction by storing predecessors.
2. **Generating-function multiplication.** Compute (\prod_i(1+x^{a_i})\) in the quotient ring (\mathbb Z[x]/(x^m-1)); coefficient (r) is (C[r]). Naive cyclic convolution costs (O(nm)) (or faster convolution where suitable); coefficient bit lengths grow to at most (n+1) bits. For support alone, coefficients may be saturated to ({0,1}), but ordinary polynomial arithmetic cannot simply be used over the Boolean semiring with FFT. This is algebraically a different representation, not a new answer.
3. **Meet in the middle.** Split items in halves, enumerate each half's subset residues, and test whether (u+v=t\pmod m), usually by sorting or a hash table. (O(2^{n/2})) generated residues/time and space; especially useful when (n) is small and (m) huge. Can retain witness copies or frequencies for counts.

### Closest prior art and audit

Axiotis et al. define exactly the cyclic-group problem and compute all attainable residues. Their 2020 paper describes randomized rolling-hash algorithms in (O(m\log^2m)) time with high probability, and a deterministic dynamic-strings algorithm in (O(m\operatorname{polylog}m)); the extracted full paper also reports support-sensitive bounds and reconstruction of a target witness. The paper's own contribution is the fast implementation of Bellman iteration, not merely bitset DP. Its proof also reduces multiplicities: when a residue appears at least three times, two copies can be replaced by one copy of twice that residue, preserving attainable support. This immediately sinks proposals for “compress duplicate weights” or “compute all modular subset sums faster by residues.”

Potępa's *Faster Deterministic Modular Subset Sum* (ESA 2021), <https://doi.org/10.4230/LIPIcs.ESA.2021.76>, search excerpt gives deterministic (O(m\log m\,\alpha(m))) and Monte Carlo (O(m\log m)) methods. Koiliaris–Xu and earlier Axiotis et al. work are also explicitly cited by the 2020 paper. Thus a student-scale implementation/benchmark of a faster modular support solver would be a reproduction/engineering exercise, not an original algorithm.

**Classification of “gcd-normalize / duplicate-compress modular subset sum”: A/B.** Gcd normalization is elementary group arithmetic; duplicate compression is already used by the fast modular paper. Changing modulus, input families, language, or data structure does not establish novelty.

**A tempting but false invariant:** “attainable residues are a subgroup generated by the input residues.” With (m=7), one item ([1]) has support ({0,1}), not all of (\langle1\rangle=\mathbb Z_7). This rules out a naive gcd-only solution. It is not a new theorem.

### Candidate 1 — structure-sensitive exact modular subset-sum *benchmark*, not a novelty claim

**Question.** For which reproducible input regimes (modulus factorization, duplicate multiplicities, residue gcd, support density, and (n/m)) does Bellman bitset DP, cyclic generating-function multiplication, or meet-in-the-middle win, and how much do exact counts cost over support-only decisions?

**Proposed system/input/output.** A small independent Python or C++ program takes (m), a list of residue copies, and optional rational inclusion weights; returns reachable residues or the exact rational distribution and a witness for a queried target. Baselines are all three mechanisms above, plus the paper's published result as a theoretical reference (do not claim to reproduce its asymptotic implementation unless implementing it faithfully). Generate fixed-seed families: uniform residues, repeated values, values in a proper subgroup, adversarial sparse supports, and random moduli with controlled factors. Publish all seeds and exact instance-generation rules.

**Falsifiable hypotheses.** (H1) Duplicate and gcd structure predict DP state/support reduction; measure correlation against exact support density, not just wall time. (H2) The best method changes across a measurable (n,m) boundary; record runtime, peak memory, count bit length, and verification correctness. (H3) The count variant has materially higher cost than support because arbitrary-precision counts grow with (n). Falsify if performance differences are within run noise or the proposed features do not predict crossover.

**Guarantees/complexity.** DP exact support and counts in (O(nm)) additions, (O(m)) entries; MITM in (O(2^{n/2})) expected hash operations and memory; naive polynomial multiplication is (O(nm)) coefficient updates. These are standard guarantees. Avoid presenting benchmarks as asymptotic results.

**Novelty audit / classification.** **C** as a SciFest algorithm contribution; possibly a good transparent computational-mathematics study, but it is too close to known algorithm comparisons absent a genuinely new theorem or method. The closest paper is Axiotis et al.; its random/deterministic accelerated methods and duplicate preprocessing overlap the likely mechanisms. A D-level claim would require a verified, genuinely distinct structural parameter and proven advantage outside that paper's model. No such parameter was established here.

**Learning, risks, judge questions.** Learn modular arithmetic, recurrence invariants, generating functions, big integers, and fair benchmarking. Risks: comparing Python and C++ instead of algorithms; cherry-picking one random distribution; confusing support (Boolean) with number of representations (integer coefficients); not accounting for input generation and memory. Judges will ask whether the algorithm is already known (yes, the baselines are), why modulus factorization matters, and whether exact counts rather than existence are truly new (no, the product polynomial is standard).

## Round 3 — probability and logic: certificates and exact verification

### Limitation examined A: trustworthy negative combinatorial answers

For subset sum/knapsack, a yes-answer has a short witness (list of chosen items; (O(n)) bits, checked by addition). A no-answer is the harder direction. A project might propose a short proof of infeasibility by logging a dynamic-programming table, a polynomial fingerprint, or a SAT proof.

#### Three mechanisms and costs

1. **Replayable DP table.** For subset sum with weights `a_i` and target `T`, publish the Boolean rows `D_i[s]`, where `D_i[s] = D_(i-1)[s] OR D_(i-1)[s-a_i]`. A checker can verify every recurrence and final `D_n[T] = 0`, but the uncompressed certificate has `Theta(nT)` bits and checker cost `Theta(nT)`; unless recomputing the DP is cheap, the certificate may not improve the original computation.
2. **Algebraic fingerprint / interactive randomness.** Encode subset counts as `F(z)=prod_i(1+z^a_i)` modulo a prime and evaluate at a random field element; polynomial identity testing can check claims with bounded error. This is not a deterministic short proof. Nederlof's 2016 paper proves a Merlin–Arthur protocol for the *number of subsets* summing to a target: the theorem gives proof size and verifier runtime `O*(sqrt(t))` (`O*` suppresses factors polynomial in input length; the certificate construction samples about `sqrt(nt)` coefficients). The ACM abstract has the looser `O*(t)` bound. The stated total error is at most `1/2`. The paper explicitly says it does not claim innovation.
3. **Pseudo-Boolean proof logging.** Translate combinatorial DP states and transitions into a VeriPB/PB proof whose validity is checked independently. The 2024 CP paper provides a general framework and certifying implementations for knapsack, longest path, interval scheduling, and a CP knapsack propagator. The source includes a supplementary software DOI. Therefore, “make dynamic programming produce a proof” is directly prior art, not a gap.

#### Prior art and hard boundary

Furst–Kannan, “Succinct Certificates for Almost All Subset Sum Problems,” SIAM J. Comput. 18 (1989), <https://doi.org/10.1137/0218037>, treats short nonmembership certificates for a vast majority of no-instances, not all instances. DRAT/LRAT proof certificates are a mature route for SAT encodings; Lammich's verified DRAT checker paper is <https://doi.org/10.1007/s10817-019-09525-z>. The 2024 CP work is even closer to DP-based knapsack proof logging.

Włodarczyk (ISAAC 2024), arXiv:2409.03526, asks whether general Subset Sum parameterized by (k=\log t) has a polynomial-in-(k)-bit certificate; the question remains open. The ordinary (n)-bit chosen-subset witness is not a polynomial-in-(\log t) certificate when (n) is large. The paper gives an ETH-based lower limit against (o(\log t))-bit certificates, equivalence under nondeterministic polynomial parameter transformations to other problems (including Boolean ILP by number of constraints and cyclic-group subset sum), and an (O(\log^2t))-bit certificate for **unbounded** subset sum. This is a warning against trying to solve the general short-certificate question at SciFest.

### Candidate 2 — verifiable certificates for a restricted DP (reject as novelty; usable as a learning project)

**Precise task.** Given positive integer weights `a_1,...,a_n`, profits `p_1,...,p_n`, capacity `T`, and claimed optimum `V`, produce a machine-checkable proof that no subset has total weight at most `T` and total profit greater than `V`. Inputs/outputs are the knapsack instance, a solver's answer and certificate, and a trusted checker returning accept/reject.

**Mechanisms.** (1) Full recurrence table + local checker. (2) PB/VeriPB proof log from state transitions, with a standard proof checker. (3) Encode small instances to CNF and use SAT plus DRAT/LRAT certificate checking. These differ technically (explicit state completeness, linear inequalities, clausal reasoning) but all have direct prior art.

**Hypothesis and experiment.** On fixed-seed small instances, a replay checker rejects deliberately corrupted certificates and verifies valid outputs; measure certificate bytes, solver time, checker time, and peak memory against instance size and (T). Hypothesis: certificates that are smaller than the DP table can be produced on some structured instance family without increasing solver/checker cost more than a predeclared factor. Falsification: no compression on tested family, or checker correctness depends on trusting the solver's table construction. This experiment tests engineering tradeoffs, not new proof complexity.

**Complexity and guarantee.** DP solver (O(nT)) time and (O(T)) rolling memory for standard 0/1 knapsack; a full table carries (O(nT)) bits; a checker can validate the complete table in (O(nT)). SAT/PB proof size is instance-dependent; no universal polynomially small no-certificate guarantee follows. The small-student proof checker can be kept simple enough to inspect, but independently checking the checker is outside scope.

**Classification.** **B** for “DP proof logging for knapsack” (the 2024 CP paper demonstrates it, including hybrid CP), **A/B** for generic SAT proof checking. **C** for a student implementation or comparison without a new certificate theorem or representation. Do not claim short certificates for all no-instances.

**Learning/risk.** Learn 0/1 knapsack recurrence, soundness vs completeness, proof logs and checker trust. Main danger is confusing “we tested a checker on many cases” with a proof of soundness. Judges can ask whether the certificate is independently checked and whether its size is smaller than simply rerunning DP; include exact sizes and honest answer.

### Limitation examined B: exact probability vs statistical estimates

For a finite stochastic model with rational transition probabilities and a target event, model-checking asks for an exact probability or a threshold decision (P\geq\lambda). Numerical iteration can return a nearby decimal; Monte Carlo estimates need many samples for rare events. Yet both exact verification and rare-event statistical methods already have mature literature and software.

#### Three mechanisms

1. **Acyclic finite-horizon exact DP.** For state (s), horizon (h), event target (G), compute (v_0(s)=1_{s\in G}) and (v_{h+1}(s)=\sum_{s'}P(s,s')v_h(s')), or use an absorbing-state recurrence. With rational (P), all values are exact fractions. Cost (O(h|E|)) rational operations and (O(|S|)) rolling memory; numerator/denominator bit lengths can grow with (h).
2. **Absorbing-chain linear equations / transfer matrix.** For transient states (Q) and one-step target vector (b), solve ((I-Q)x=b). Exact Gaussian elimination costs (O(s^3)) field/rational operations for (s) transient states (bit complexity depends on coefficient growth). Structured run/pattern events can use a small automaton and matrix powers (O(|S|^3\log h)) arithmetic operations for horizon (h), or sparse recurrences. This is classical model checking and reliability analysis.
3. **Monte Carlo / statistical model checking.** Run (N) traces and estimate event probability; for absolute error (epsilon) and confidence (1-\delta), a Hoeffding-style sample bound scales as (N=O(\epsilon^{-2}\log(1/\delta))). Rare events create a high relative error or zero observed hits. Importance splitting and scheduler sampling mitigate this; the modes paper documents automated rare-event splitting and nondeterministic scheduler sampling. They do not turn estimates into exact rational values.

### Candidate 3 — when does rational exactness change a reliability decision?

**Problem.** For a finite sequence of components whose failures are dependent according to a specified first-order Markov model, calculate the probability of a failure pattern (for example, at least `k` consecutive failures within `n` positions) and decide whether it crosses a rational threshold `lambda`. Compare exact finite-state analysis with conventional simulation and an independence approximation.

**Model/specification.** Input `n,k`, initial failure probability `pi`, rational transition matrix `P` (2x2), and rational threshold `lambda`. Output exact reduced fraction `q`, Boolean `q >= lambda`, plus a trace-level witness/certificate (e.g., the recurrence states and exact rational operations) for independent checking. State is current run length `0,...,k-1`, with a separate absorbing “event occurred” state; for a Markov-dependent component stream, include previous component state, giving at most `2k+1` combined states.

**Three approaches to investigate.** (1) Exact rational DP over the product automaton (per-step (O(k)) transitions, (O(nk)) operations). (2) Transfer matrix or symbolic generating function for the same automaton, using matrix exponentiation for many (n) values. (3) Monte Carlo plus a predeclared exact binomial confidence interval (e.g. Clopper–Pearson) and the incorrect-i.i.d. baseline; compare reliability decisions near (\lambda). Algorithms 1–2 must agree exactly; algorithm 3 gives intervals, never the exact answer.

**Falsifiable hypotheses.** (H1) For some rational Markov parameters and thresholds, the independence assumption changes the threshold decision; exact fractions will establish examples and map the region of disagreement. (H2) At low event probability, a fixed simulation budget often yields a confidence interval straddling (\lambda), while exact DP decides it; report the full distribution of interval widths over preregistered seeds and parameter grids. (H3) A Markov-dependent model can change run-event risk materially in either direction; if all tested cases match the i.i.d. risk within a chosen threshold, the proposed narrative is falsified. Use exact enumeration for small (n), then exact DP for larger (n), with Monte Carlo as a measured baseline.

**Prior art and exact-equivalence audit.** Koutras (1996) gives a Markov-chain embedding framework for reliability structures and generating functions; run-pattern probabilities via finite-state automata / transfer matrices are classic. PRISM is a widely used probabilistic model checker; its manual covers exact/parametric checking, while the current solution-method documentation says many probabilities are computed by iterative numerical methods with configured convergence tolerances. Giro's paper explicitly motivates exact methods because MDP solutions often use finite precision and exact LP methods scale poorly; its proposed route recovers exact results from a candidate scheduler. Budde et al. / modes addresses rare-event estimates via importance splitting and nondeterminism. PRISM's public repo and the Modes documentation mean a generic “probability calculator” or “rare-event simulator” is not new.

The **narrow research contribution, if any**, is an experimentally rigorous, transparent map of when a simple exact rational run-pattern analyzer changes finite-horizon threshold decisions relative to (i) the independence assumption and (ii) a stated simulation budget, across a specified rational parameter grid. The algorithms themselves are known. It can be a defensible SciFest mathematical-computing investigation only if the student contributes a specific analysis (e.g. exact parameter-region boundaries for a restricted 2-state Markov chain), not just code and charts.

**Classification.** **A/B** for exact finite-state probability and Markov-embedded reliability methods; **C** for a generic exact calculator, Monte Carlo comparison, or run-length DP. A parameter-boundary theorem for a carefully restricted model is **D (hypothesis only)** until literature search and proof establish a nontrivial new boundary; no evidence here supports E or a first-ever claim. In this scoped search, I did not find a claim that exact risk *threshold phase diagrams for this exact restricted Markov run family* are absent; this absence from search results is not proof of a gap.

**Experiment and baselines.** Use all rational transition probabilities with denominators up to a disclosed limit (for example (1/2) through (1/10)), (n\leq 200), (k\leq 10), and a fixed grid of (\lambda) values; enumerate the grid deterministically. Compare (a) exact Markov DP, (b) exact iid/binomial/run recurrence, (c) an independent brute-force path enumeration for (n\leq 16), and (d) seeded Monte Carlo at multiple fixed sample counts. Report exact discrepancies, fraction of cases with changed decisions, CI coverage on known exact answers, runtime, peak memory, numerator/denominator bit size, and seed list. Do not tune the grid after inspecting outcomes. Validate each exact DP implementation against brute-force enumeration on all small cases.

**Guarantees, risk, and feasibility.** The exact recurrence is deterministic and exact under valid rational input; floating-point versions and simulations are not. Complexity is polynomial in (n) and state count in arithmetic operations, but rational integer growth is the practical scaling cost. No specialist hardware or paid data required. Risks are model validity (the transition matrix is an assumed model, not measured disease data), hidden dependence-state omission, expensive reduced fractions, and novelty being only a known model put into a new interface. Do not use patient data or imply real-world medical risk.

**Learning/judge questions.** Learn conditional probability, Markov chains, recurrence invariants, rational arithmetic, confidence intervals, and model-vs-reality limits. Judges will ask why exact fractions matter if decimals look stable; show a case where exact (q\) lies close to (\lambda) or simulation intervals are inconclusive. They will ask why the dependence model is valid; answer that this is a mathematical sensitivity study, not an empirically validated component-failure model. They will ask what is new; answer “the restricted quantitative comparison / any proved boundary,” not “Markov chains” or “exact arithmetic.”

## Exhaustive micro-experiment

I wrote and ran `research/algebra_logic_exhaustive.py`, a dependency-free Python 3 cross-check. It exhaustively considered all ordered input lists of length (0\)–(5) over residues (0,1,2,3), for each modulus (2\)–(7): **8,190 modular subset-sum instances**. Brute-force subset enumeration, the residue-count recurrence, and multiplication by ((1+x^a)) in (\mathbb Z[x]/(x^m-1)) gave identical exact integer count vectors. It also checked **36** exact `Fraction` probabilities for a run-of-(k)-ones event ((n=0\ldots8,k=1\ldots4,p=2/5)) by comparing a run-length forward DP against all (2^n) outcome strings. All assertions passed. The script confirms implementation-level equivalence on these finite ranges; it proves neither general correctness nor novelty nor performance.

One explicit adverse test is recorded in the same script: modulus (7), one item (1), reachable residues are only ({0,1}), disproving the simplistic claim that 0–1 subset-sum support is the subgroup generated by the items. No timing conclusions are drawn from this tiny correctness test.

## Hostile review, ranking, and recommendation

| Rank | Candidate | Originality | Technical depth | Feasible/testable | Five-gate screen | Decision |
|---|---|---|---|---|---|---|
| 1 | Exact-vs-statistical threshold map for Markov-dependent run reliability | Low for algorithms; potentially C/D only for a proved restricted parameter-boundary result | Medium-high for a TY student with mentorship | High; exact grid and fixed-seed simulation | Fails strict algorithm-originality gate as currently phrased; passes testability, feasibility, student-understanding with scope | Best *researchable question* from these rounds, but must make a narrow analytic contribution rather than present a calculator. |
| 2 | Modular subset-sum structure benchmark | Established baselines, low originality | Medium algebra / algorithms | Very high | Passes feasibility/testability; fails originality and “beyond implementation” | Use only as a learning pilot or baseline, not SciFest finalist alone. |
| 3 | DP no-solution certificates for knapsack | Established direct prior art | High proof theory, technically demanding | Possible only on small instances | Fails novelty; learning curve and checker trust are risks | Reject any claim of new DP proof logging or universal short no-certificates. |

Applying the requested weights qualitatively, the reliability-threshold study ranks first for combined depth, testability, and feasibility but remains weak on originality; the modular benchmark ranks next for feasibility and clean measurement but weak on originality and depth; DP certificates offer the most proof-theory depth but poor novelty and solo-feasibility. These scores are screening judgments, not evidence that any candidate passes all five gates.

**Most defensible handoff:** pursue candidate 3 only as a novelty-seeking exploration, initially ask whether one can derive exact threshold/disagreement regions for the two-state Markov run model, then search that exact formulation and attempt to prove the expression. If the derivation reduces to a standard transfer-matrix calculation or literature already contains the same boundary, reject the novelty claim and combine with another round's genuinely distinct opportunity. Do not force this into the final shortlist as an original algorithm without that next step.

### References (bibliographic anchors)

1. Axiotis, Backurs, Bringmann, Jin, Nakos, Tzamos, Wu. “Fast and Simple Modular Subset Sum.” arXiv:2008.10577 (2020): <https://arxiv.org/abs/2008.10577>.
2. Potępa. “Faster Deterministic Modular Subset Sum.” ESA 2021: <https://doi.org/10.4230/LIPIcs.ESA.2021.76>.
3. Nederlof. “A short note on Merlin-Arthur protocols for subset sum.” arXiv:1602.01819; Inf. Process. Lett. 117 (2017): <https://arxiv.org/abs/1602.01819>.
4. Furst and Kannan. “Succinct Certificates for Almost All Subset Sum Problems.” SIAM J. Comput. 18 (1989): <https://doi.org/10.1137/0218037>.
5. Włodarczyk. “Does Subset Sum Admit Short Proofs?” ISAAC 2024; arXiv:2409.03526: <https://arxiv.org/abs/2409.03526>.
6. Demirović et al. “Pseudo-Boolean Reasoning About States and Transitions to Certify Dynamic Programming and Decision Diagram Algorithms.” CP 2024: <https://doi.org/10.4230/LIPIcs.CP.2024.9>.
7. Belova, Chukhin, Kulikov, Mihajlin. “Improved Space Bounds for Subset Sum.” arXiv:2402.13170 (2024): <https://arxiv.org/abs/2402.13170>.
8. Lammich. “Efficient Verified (UN)SAT Certificate Checking.” J. Automated Reasoning 64 (2020): <https://doi.org/10.1007/s10817-019-09525-z>.
9. Koutras. “On a Markov chain approach for the study of reliability structures.” J. Applied Probability 33 (1996): <https://doi.org/10.1017/S0021900200099770>.
10. Budde, D’Argenio, Hartmanns, Sedwards. “An efficient statistical model checker for nondeterminism and rare events.” STTT 22 (2020): <https://doi.org/10.1007/s10009-020-00563-2>.
11. Giro. “Efficient computation of exact solutions for quantitative model checking.” QAPL 2012: <https://doi.org/10.4204/eptcs.85.2>.
12. PRISM model checker source and manual: <https://github.com/prismmodelchecker/prism>; <https://prismmodelchecker.org/manual/>.
