# Systems and privacy opportunity screen — 7 December 2026

## Scope and verdict

This is a research-opportunity screen for a small, self-contained student investigation, not a claim of priority or novelty. The two strongest technically precise directions found were (1) recovery scheduling under a finite repair budget after a partition, and (2) privacy/utility for bounded integer count outputs. After checking the closest work, **neither currently clears a novelty bar above category C (incremental/reproduction/application); do not pitch either as a new algorithm**. The best honest project is a rigorous, reproducible comparative study with a narrow, pre-registered claim—or continued literature search until a distinct theorem/mechanism is found.

The companion script, [`systems_privacy_toy_checks.py`](experiments/systems_privacy_toy_checks.py), contains an exact finite-output DP check and a small partition counterexample. These are sanity checks, not evidence of performance or priority.

## Candidate 1 — Workload-weighted recovery after a partition

**Status: C / not yet a novelty candidate.**

### Limitation and research question

Eventual consistency and probabilistic staleness estimates do not by themselves say how quickly a bandwidth-limited replica should recover *after a known outage*, especially when keys have different repair sizes and read rates. A narrow, testable question is: for a finite set of missed key updates, a fixed post-heal transfer budget, and an explicit read trace, how much stale-read exposure do simple repair policies incur relative to an offline optimum? Define exposure as the number or weight of reads served before that key's missing version is repaired; report convergence time and bytes separately.

This is a **workload/fault-model comparison**, not a proposal for a new general consistency model. Avoid claiming a hard staleness bound for an asynchronous system: during an unbounded partition, a replica cannot receive a remote write; after healing, bounded recovery additionally needs a bound on queued bytes, a lower bound on repair service, and an arrival/burst assumption.

### Three distinct mechanisms / baselines

1. **Age-first repair.** Repair the key whose oldest missing update is oldest. This is simple and makes recency the objective; compare oldest-write-first and per-key FIFO variants.
2. **Workload-risk repair.** Rank each repair by predicted stale-read exposure avoided per byte (e.g., read rate × age-weighted loss divided by transfer size). For a single batch of independent jobs and linear read loss, this reduces to classical weighted-completion-time scheduling (Smith's ratio); explicitly credit that established result rather than claim it.
3. **Outage-aware repair channel.** After reconnect, prioritize a compact version/delta stream or snapshot-plus-delta recovery before normal best-effort anti-entropy. This is a different architecture, but reliable out-of-band bounded-staleness delivery already exists (Skybridge); it is a baseline, not a new idea.

Also compare uniform/random anti-entropy partner choice and adaptive partner selection (bandit-style Honu) as relevant controls. Do not conflate partner selection with object-level byte scheduling: they act at different decision points.

### Closest prior work and overlap

- PBS (Bailis et al., VLDB 2012 / VLDBJ 2014) models probabilistic version- and time-based staleness for partial-quorum stores. It is a strong baseline for expected staleness, not the same objective as deterministic finite-trace repair scheduling.
- Xu et al.'s FIT/AFIT work (2013–14) already allocates resources between foreground queries and background updates using application tolerance to staleness; its abstract describes selective update/query scheduling and QoS/QoD trade-offs. Thus “use reads and freshness to prioritize updates” alone is not new.
- Bengfort, Xirogiannopoulos, and Keleher (ICDCS 2018) already apply reinforcement learning to bilateral anti-entropy partner choice. Honu is an open implementation describing bandit-based adaptive anti-entropy. Thus “learn which replica to synchronize with” is not new either.
- Skybridge (OSDI 2025) directly provides bounded staleness for distributed caches using an out-of-band replication stream. Any claim to introduce bounded-staleness replication, a second stream, or an outage-independent guarantee would overlap directly.

A potentially useful narrow experiment remains: compare **per-object repair order after a finite, explicitly bounded partition** under skewed query traces and unequal object sizes, with the exact offline finite-horizon optimum as an oracle. But its natural heuristics are known scheduling rules and its system architecture overlaps FIT, anti-entropy learning, and Skybridge. That is an evaluation niche, not presently a new algorithm.

### Falsifiable experiment

Build a deterministic trace simulator (no cluster needed): choose 2–3 replicas, a specified partition interval, explicit writes/bytes per key, read arrivals and a post-heal byte budget. Compare (a) random/uniform repair, (b) oldest-missing-first, (c) read-rate × age loss per byte, and (d) exact offline schedule on tiny traces. Add burst sizes and key-size skew as separate factors. Report bytes until catch-up, weighted stale reads, worst per-key staleness, and policy regret against the oracle. Use hand-checkable trace fixtures first; then seeded synthetic workloads. Avoid changing several model assumptions together.

**Kill/interpretation rules:** if workload-weighted order is exactly a known weighted-completion-time rule in the chosen model, call the result a reproduction/application. If one assumes unlimited fair repair, then let partition duration/arrival load and measurement artifacts masquerade as scheduler effects, results are invalid. A useful bound must state outage length, queued-byte maximum, service rate, and post-heal write-arrival envelope. Under unbounded arrivals or an indefinitely disconnected replica, a deterministic wall-clock catch-up bound is impossible.

## Candidate 2 — Exact privacy audit for bounded integer counts

**Status: C / a good replication exercise, not a novel mechanism.**

### Limitation and research question

Count queries have a finite, often semantically constrained output range. A common but unsafe move is to sample noise conditional on the noisy result staying in-range, using the usual unbounded geometric/Laplace calibration. The normalization depends on the true count and can violate DP. A compact project can independently enumerate the exact output distributions for small count domains, audit privacy ratios, and compare utility of valid bounded mechanisms against a finite-domain optimum.

### Three distinct mechanisms / baselines

1. **Add then clamp (post-process).** Add standard two-sided geometric noise and clamp to `[0,N]`. This preserves the original DP guarantee by post-processing, but piles probability at endpoints and may have avoidable boundary bias.
2. **Conditioned/truncated noise with corrected calibration.** Rejection-sample until output lies in `[0,N]`, and recalibrate for the data-dependent normalizer. Holohan et al. derive an implicit fixed-point calibration for bounded Laplace; the discrete analogue must be independently derived or exact-checked, not borrowed without proof.
3. **Finite-domain optimized mechanism.** Solve a linear program over `P(output | count)` subject to normalization and all neighboring-count DP inequalities, minimizing a declared loss (e.g., worst-case absolute error). This gives a small-domain oracle; it is a known mechanism-design technique, not a new one.

### Exact toy result

The companion script sets `N=2`, neighboring counts at distance one, and `epsilon=1`, with two-sided geometric noise ratio `r=e^-1`. It checks all three count outputs exactly (as floating-point expressions with tolerance):

- Clamping the unbounded geometric mechanism has maximum adjacent output probability ratio `e`, as expected from post-processing.
- Rejection/conditioning on `[0,2]` while keeping the *unbounded* calibration has maximum ratio about `3.1388 > e ≈ 2.7183`; it is not 1-DP.

This reproduces a known phenomenon, not a discovery. Holohan et al. already establish that truncation-by-rejection generally needs recalibration; their proof concerns bounded Laplace, while this script is a discrete toy check.

### Prior-art boundary

- Holohan et al., *The Bounded Laplace Mechanism in Differential Privacy* (2018), directly distinguish clamping from conditioning/rejection and derive privacy-preserving recalibration, including a fixed-point solution.
- Croft, Sack, and Shi (2020) already formulate range-adherent interactive numeric mechanisms as a linear program and compare utility with existing mechanisms.
- Cormode, Kulkarni, and Srivastava (2019) already optimize constrained DP mechanisms for count data by LP, with desirable-shape constraints and explicit constructions for some settings.
- Integer Subspace DP (Dharangutte et al., AAAI 2023) directly studies integer outputs preserving external linear invariants; a fixed-sum histogram is a special case. “Noise on a constrained integer lattice” alone is not new.
- Exact finite-domain mechanism optimization, LP auditing, and the general privacy/utility frontier are established. A tiny domain is an accessible teaching experiment, not a novelty argument.

A possible student contribution would have to be a verified new theorem for a carefully selected utility/output constraint (not just rerunning the LP), a provably faster solver for a well-defined family, or a surprising exact structural result across a parameter range. None emerged from this pass. “Compare clamping, calibrated truncation, and LP” is worthwhile only when explicitly labeled replication/comparative analysis.

### Falsifiable experiment

For each small `N` and rational or high-precision `epsilon`, enumerate all neighboring input/output probability ratios. Compare (a) clamping, (b) correctly calibrated conditioning, and (c) an LP optimum for at least absolute and squared error. Verify normalization, all DP inequalities, and objective values independently (e.g. brute-force all vertices for the smallest domains or use a second solver). Sweep `N`, epsilon, and utility; plot endpoint mass and worst-case error. State whether adjacency is add/remove or bounded difference, and whether output range is public and fixed. Do not use private data.

**Kill/interpretation rules:** stop any claim that input-dependent truncation preserves the original epsilon if the exact adjacent-ratio checker finds a violation. Stop an optimality claim if the LP constraints omit a neighbor pair or if the independently evaluated mechanism has worse objective. If a paper already gives the same range, adjacency, objective, and mechanism family, this remains a replication.

## Candidate 3 — Exact quantum query enumeration: reject the obvious version

**Status: A/B overlap; do not pursue “enumerate small Boolean functions for a new algorithm.”**

Montanaro, Jozsa, and Mitchison already report numerical optimal-success enumeration for all Boolean functions through 4 input bits and symmetric functions through 6, alongside explicit small exact algorithms. A separate Matlab/CVX implementation is public. Uyanık (2019) extends the SDP approach to partial functions and reports weight-decision instances through 10 bits. The general adversary bound is a mature lower-bound framework, with a survey and practical SDP implementations available. Repeating small truth-table search, changing a solver, or presenting an adversary calculation as a new bound would not clear novelty. A genuine contribution would need a new function family, proof, or better algorithmic bound, none identified here.

## Sources and reading depth

Primary or institutional sources were preferred. The novelty audit is bounded: abstracts and relevant sections were read where accessible; not every paywalled or adjacent paper was exhaustively surveyed.

### Distributed systems

1. Bailis et al., **Probabilistically Bounded Staleness for Practical Partial Quorums**, PVLDB 5 (2012), https://vldb.org/pvldb/vol5/p776_peterbailis_vldb2012.pdf — primary PVLDB paper; search-index full-text extract read (abstract and introduction were readable; web page fetch could not parse raw PDF). Complementary full text: **Quantifying Eventual Consistency with PBS**, VLDBJ 23 (2014), https://www.bailis.org/papers/pbs-vldbj2014.pdf — primary author-hosted version; abstract and introduction extract reviewed. This is not a claim that every proof section was reread.
2. Xu et al., **Quality-aware schedulers for weak consistency key-value data stores**, DPD 32(4), 535–581 (2014), https://doi.org/10.1007/s10619-013-7136-4 — publisher/author-portal abstract and references read; publisher full text returned HTTP 403. Overlap claims are limited to what the abstract states: query/update scheduling, freshness/tardiness, QoS/QoD, selective scheduling, and state-/operation-transfer models.
3. Xu et al., **Adaptive query scheduling in key-value data stores**, DASFAA 2013, https://doi.org/10.1007/978-3-642-37487-6_9 — institutional HKUST abstract read; AFIT combines selective refreshing with SJF/EDF-like scheduling.
4. Bengfort, Xirogiannopoulos, Keleher, **Anti-Entropy Bandits for Geo-Replicated Consistency**, ICDCS 2018, https://doi.org/10.1109/ICDCS.2018.00145 — abstract and references from indexed result, author publication page, and public Honu README were reviewed. Full conference paper text was not accessible in the fetched results, so no detailed algorithm claim is made.
5. Bilbro, Bengfort, Keleher, **Bilateral Anti-Entropy for Eventual Consistency**, PaPoC 2022, https://doi.org/10.1145/3517209.3524083 — abstract and introductory description from indexed result / author publication listing read; reports production observations and staleness/cost trade-off, not a proven hard bound.
6. **HonuDB**, public source and README, https://github.com/rotationalio/honu — repository README read; describes smart anti-entropy using multi-armed bandits. No source-code audit performed.
7. Lyerly et al., **Skybridge: Bounded Staleness for Distributed Caches**, OSDI 2025, https://www.usenix.org/conference/osdi25/presentation/lyerly — official USENIX abstract and primary-paper indexed extract read. The reported system uses an out-of-band replication stream and reports 2-second staleness for 99.99998% of writes at 0.54% cache-deployment size. This is an empirical percentile claim, not a deterministic guarantee for all partitions. The web fetch of the PDF did not expose body text, so failure details were not inferred.
8. Renesse et al., **Efficient Reconciliation and Flow Control for Anti-Entropy Protocols**, SOSP 2009, https://dl.acm.org/doi/pdf/10.1145/1529974.1529983 — primary-paper indexed full-text extract read; establishes finite anti-entropy capacity and flow control as longstanding concerns.
9. **Negentropy set-reconciliation protocol**, public project docs, https://github.com/hoytech/negentropy — repository overview and protocol introduction read; confirms mature set-reconciliation tooling, not a scheduler baseline in itself.

### Differential privacy

1. Holohan et al., **The Bounded Laplace Mechanism in Differential Privacy**, arXiv:1808.10410, https://arxiv.org/html/1808.10410 — primary HTML read, abstract and Sections 1–6 plus Appendix A.1–A.4 per web extraction; distinguishes clipping from conditioned/rejection sampling and gives a recalibration fixed point.
2. Croft, Sack, Shi, **The Impact of Range Constraints on Utility in the Design of Differentially Private Mechanisms**, TDP 13(3), 171–200 (2020), https://www.tdp.cat/issues16/abs.a378a19.php and PDF https://www.tdp.cat/issues16/tdp.a378a19.pdf — journal abstract and full abstract/method description from search extract read; raw PDF fetch was unreadable, so detailed theorem sections were not independently checked. The abstract directly states LP design of range-adherent interactive numeric mechanisms.
3. Cormode, Kulkarni, Srivastava, **Constrained Private Mechanisms for Count Data**, TKDE (2019), https://doi.org/10.1109/TKDE.2019.2912179 — primary abstract/intro extract read; directly optimizes constrained count mechanisms through LP.
4. Dharangutte, Gao, Gong, Yu, **Integer Subspace Differential Privacy**, AAAI 2023, https://arxiv.org/html/2212.00936 — primary HTML read, Sections 1, 2, 3.1–3.3, 4–6, and appendix comparison; fixed invariants, integer lattice mechanisms, generalized Laplace/Gaussian and MCMC are already treated.
5. Holohan, Leith, Mason, **Differentially Private Response Mechanisms on Categorical Data**, arXiv:1505.07254, https://arxiv.org/html/1505.07254 — primary abstract and introduction extract read; finite mechanisms and optimal worst-case expected error already studied.
6. Kairouz, Oh, Viswanath, **Extremal Mechanisms for Local Differential Privacy**, JMLR 17 (2016), https://jmlr.org/papers/v17/15-135.html — primary abstract read. This is local rather than central DP, so it is general mechanism-design context, not the closest count-query model.

### Quantum query complexity

1. Montanaro, Jozsa, Mitchison, **On exact quantum query complexity**, arXiv:1111.0475, https://arxiv.org/html/1111.0475 — primary HTML reviewed: abstract, Sections 1.1, 3, 5, 6.1–6.2, 7.1, and Appendix A; includes all functions through 4 bits and symmetric functions through 6.
2. Montanaro et al., **Quantum query complexity SDP source**, University of Bristol, https://www.people.maths.bris.ac.uk/~csxam/qc/ — source page read; MATLAB/CVX code offers exact-query SDP cases through 6 variables.
3. Uyanık, **Evaluation of exact quantum query complexities by semidefinite programming**, QIP 18 (2019), https://doi.org/10.1007/s11128-019-2297-3 — abstract and introduction extract read; extends to partial functions and weight-decision cases up to 10 bits.
4. Li and Shirley, **The General Adversary Bound: A Survey**, arXiv:2104.06380, https://arxiv.org/html/2104.06380v1 — primary HTML sections 1, 3–5 read; survey covers the bound, span programs, and tightness results.

## Bottom line

If a student needs a safe buildable project immediately, choose the bounded-integer DP audit as a **replication/comparative study** because its probability distributions and checks are exact and small; say plainly that the underlying warning and LP methods are prior art. If the assignment specifically demands an original research contribution, **neither current avenue is ready**: continue the source audit and seek a new restricted theorem, construction, or measured finding before committing. No contribution should be advertised as first/new based on this scan alone.
