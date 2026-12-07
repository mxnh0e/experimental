# Parent research ledger — 7 December 2026

## Scope and evidence policy
This is an opportunity-discovery session, not a completed student investigation. No claim of global novelty, priority, competition success or clinical validity. Source discovery is distinguished from reading primary text. All quantitative experiments are small mechanism checks, not performance evidence. The student must independently learn, implement, extend and document a chosen project, with assistance disclosed according to applicable competition rules.

## Round 1: broad mathematical landscape
Searches covered test cover/identification, spectral and uncertain graph sparsification, Boolean-network control, dependent rounding, proof certificates, explorable uncertainty, Petri nets and chemical pathway realizability.

Specific findings and rejected hypotheses:
- Selecting the fewest binary measurements to distinguish items is Test Cover, not a new diagnostic algorithm. Crowston et al., *Parameterized Study of the Test Cover Problem*, https://arxiv.org/abs/1212.0117; bounded-test variants https://arxiv.org/abs/1209.6528. Search-returned abstract and introduction read. A/B, reject bare mechanism.
- Sparsifying uncertain networks is established: Parchas et al., *Uncertain Graph Sparsification*, https://arxiv.org/html/1611.04308v4. Search-returned abstract/introduction read. Effective resistance sparsification is also established (Spielman–Srivastava https://epubs.siam.org/doi/10.1137/080734029). A/B, reject claim that uncertainty alone establishes novelty.
- Boolean-network target/phenotype control with model checking exists (Cifuentes-Fontanals et al. 2022, https://www.frontiersin.org/journals/applied-mathematics-and-statistics/articles/10.3389/fams.2022.838546/full), as does node/edge control using trap spaces (2025, https://doi.org/10.1186/s12859-025-06135-y). Abstract-level screening, reject generic control app.
- Preserving stochastic-matrix support while assigning a stationary distribution already has sparse LP algorithms: Gillis/Van Dooren https://arxiv.org/abs/2312.16011 (2024 journal version); cycle-based dependent rounding is established (Gandhi et al., 2006 https://doi.org/10.1145/1147954.1147956). Abstract/introduction screening only; no new rounding claim survives yet.
- Minimum-size negative-cycle refutations and weighted variants are established, not new explainable constraint solving: Subramani 2009 https://doi.org/10.1007/s10817-009-9139-4; Subramani/Williamson/Gu 2011 https://doi.org/10.1007/s00165-011-0186-3; Caskurlu et al. 2018 https://doi.org/10.1007/s10878-018-0292-8. Search-returned definitions and abstract read.
- Minimum query verification under uncertain edge weights is established: Erlebach/Hoffmann https://doi.org/10.1007/978-3-319-12340-0_14; Dürr et al., *Set Selection with Uncertain Weights: Non-Adaptive Queries and Thresholds* https://doi.org/10.1007/978-3-032-27732-9_20. Search indexing dates require checking against actual editions. No claim that querying only relevant edges is novel.
- Stoichiometric balance does not by itself prove a reaction ordering exists. Direct overlap: Andersen et al., *Pathway Realizability in Chemical Networks*, https://doi.org/10.1089/cmb.2024.0521 (2025; arxiv 2309.10629). Leroux 2010 supplies general non-reachability certificates via Presburger invariants https://doi.org/10.2168/lmcs-6(3:22)2010. These discoveries passed to geometry/science reviewer.

## Round 8: relaxing assumptions — correlated bounds in difference constraints
Question: can many uncertain edge weights have few *cycle-relevant* uncertainty directions, allowing exact robust consistency checking without independently pessimising every edge?

Formal target is forall theta in [-1,1]^d, exists x: x_v-x_u <= c_e+a_e.theta. This is adjustable/weak feasibility with full parameter revelation, NOT a causal online schedule and NOT one common robust schedule. Failing to state quantifiers would invalidate the application.

Three mechanisms under consideration:
1. Remove uncertainty that is a vertex potential (telescopes around all cycles), factor the remaining coefficient matrix exactly, and enumerate vertices of the projected uncertainty zonotope. Restrict prototype to residual rank <=2. Known ingredients: graph potential reweighting, Gaussian elimination, zonotope vertices, Bellman–Ford. Potential distinction is the exact certificate-producing rank-sensitive pipeline and its evaluated structural regime; this may still be only C, not D.
2. For each parameter-space cell, use a feasible potential at its centre plus per-edge affine residual bounds as a sufficient whole-cell certificate; subdivide only uncertified cells. This is interval branch-and-bound / affine arithmetic and must not be sold as new alone. Possible certificate-sharing optimization unproven.
3. Enumerate directed simple cycles (tiny graphs) and compute exact robust margin c_C - ||sum_e a_e||_1; retain irredundant cycle inequalities or violated-cycle separation for larger problems. Established robust counterpart/separation framework; use as independent oracle, not originality claim.

Mathematical pitfall identified before implementation: residual rank q does NOT justify testing 2^q corners of a coordinate box. A rank-two projection of a cube can be a hexagon. Axis-aligned boxing can give false alarms; selecting only four original sign patterns can miss a real failure. Preserve the zonotope exactly.

Prior-art leads:
- Murray et al., *A Column Generation Approach to Correlated Simple Temporal Networks*, ICAPS 2023 https://doi.org/10.1609/icaps.v33i1.27207. Search abstract describes probabilistic strong controllability with log-concave distributions, distinct quantifiers from our target. Primary PDF fetch hit a bot challenge; do not count it as full text read.
- Cimatti/Micheli/Roveri, *An SMT-based approach to weak controllability for disjunctive temporal problems with uncertainty*, AI 2015 https://doi.org/10.1016/j.artint.2015.03.002. Critical threat: already exact weak feasibility and strategy synthesis; comparison must be structural acceleration, not newly solving the problem.
- Zorzenon/Komenda/Raisch, *The non-positive circuit weight problem in parametric graphs: a solution based on dioid theory*, https://doi.org/10.1016/j.dam.2022.03.008. One-parameter max-plus graph problem. Search-returned definitions read.
- Goldberg/Poss/Shtern, *Smooth Uncertainty Sets*, https://arxiv.org/html/2510.08843v1. Main-section extraction read through web_fetch: uncertainty is bounded node values with pairwise difference limits; worst-case linear objective dualizes to min-cost flow. This is not the proposed cycle quotient but strong surrounding overlap.
- Ferrez/Fukuda/Liebling, fixed-rank binary quadratic maximization via zonotopes https://www.cs.mcgill.ca/~fukuda/download/paper/qpzono0210.pdf. Already exploits O(d^(q-1)) extreme points instead of 2^d for fixed projected rank. Projection enumeration is established, not novel.
- Rada/Černý, cell enumeration/zonotope vertices https://nb.vse.cz/~cernym/preprinty/p1.pdf. Another direct algorithm baseline for general rank.

## SciFest context
Official resource hub https://www.scifest.ie/Page/Teacher-Resources/3685/Index.html lists a Computer Programming project rubric. Official 2026 award page says national STEM Champion eligibility requires applicable ISEF rules; that does not establish the future 2027 entry deadline or rules. Do not repeat 2026 dates as upcoming dates. No human/animal studies or medical deployments needed for these projects.

## Parallel rounds
Rounds 2–3: algebra-logic reviewer. Rounds 4/6: systems-privacy reviewer. Rounds 5/7: geometry-science reviewer. Round 9: independent generation reviewer. Round 10 will cross-examine surviving specifications after their reports arrive. These are logical research rounds, not claims of ten chronological full sessions.
