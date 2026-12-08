# Round 14: mining explicit open-problem lists (software-only SciFest scout)

Scope: what I actually read is stated per item. Several sources failed (erdosproblems.com returned HTTP 403; the Nowakowski/Guy PDFs came back as unreadable compressed data; Open Problem Garden, West's page, House of Graphs, La Jolla, Al Zimmermann were NOT opened). Treat this as a partial sweep, not an exhaustive one.

## Key hostile finding: the frontier is crowded and fast
- The tangram-avoidance problem (Candidate 2) was an explicit open "t(3)=4 or 5" in July 2024. Ochem & Pierron resolved t(3)=t(4)=4 (arXiv 2502.20774, Feb 2025, public C code). A Zenodo preprint dated 1 Dec 2026 (Zixuan He, "Five letters are necessary and sufficient to avoid five-cut tangrams") claims t(5)=5; I saw only its abstract and it is unreviewed. A project aimed at "the next open case" can be scooped within months.
- Search results (erdosproblemaday.com, quantavane.com, cyborgmathematics.com, metafunctor.com, an "OEIS new terms" table) show many people, often AI-assisted, extending exact small cases of Erdős problems and OEIS terms in late 2026. "Extend a finite check one step" is weak on originality and may already be done.

## Candidate 1: anagram-free words, value a(2) (best of a weak set)
1. Source: Dębski, Grytczuk, Pawlik, Przybyło, Śleszyńska-Nowak, "Words Avoiding Tangrams", arXiv 2407.03819 (Annals of Combinatorics 2024); I read the arXiv HTML "Open problems" section. Quote: "Let a(k) denote the least size of an alphabet needed to construct arbitrarily long k-anagram-free words ... So, we know that a(1)=4. This is currently the only known value of this function. Conjecture 1. For every k≥1, we have a(k) ≤ k+3." (k-anagram-free: every factor F has split number α(F) ≥ k+1.) I did NOT check whether a(2) has been determined since (the Ochem–Pierron and He papers concern the different function t(k)). Novelty unverified.
2. Feasibility. I ran a quick Python backtracking (my own reading of the definition: forbid any factor that splits into ≤3 consecutive pieces partitioned into two groups with equal letter counts). Over 4 letters the longest valid word has length 31 (4,037 search nodes, seconds). Sanity check: 3 letters with abelian squares (k=1) gives the known maximum 7. So a(2) ≥ 5 appears to follow from a trivial exhaustive search (definition must be re-verified against the paper). The hard half is a(2) ≤ 5: an infinite 5-letter word. Backtracking on 5 letters did not terminate in 15 s (expected if infinite words exist). Proving infinity needs a morphism plus a finite verification certificate (Ochem's method; generator code is public at lirmm.fr/~ochem/morphisms): advanced for a 15-year-old but codeable. Honest fallbacks: counts of valid words by length, growth-rate estimates, lower-bound-only result.
3. Learn: backtracking with incremental checks, Parikh vectors, Thue/abelian squares, morphisms, finite-certificate proofs. Falsifiable: anyone can rerun the code, reproduce the length-31 maximum, or find a forbidden factor in a claimed word.
4. Grade D at best, only if a literature check shows a(2) is still open; a lower-bound-only outcome is C (too easy to count as a discovery). Scores (1–5): originality 2–3, depth 3, significance 2, testability 5, feasibility 3 (upper bound) / 5 (lower bound), evaluation quality 4, explainability 4. Main risk: professionals with better code.

## Candidate 2: t(5) tangram alphabet size (rejected)
Quote (emergentmind summary of Ochem–Pierron §4, not the paper itself): "determine t(5) ... 4 ≤ t(5) ≤ 6." Already claimed t(5)=5 by the 2026-12-01 preprint. Proof needs entropy compression/morphism machinery. Grade A/B (probably scooped).

## Candidate 3: smallest 7-regular graph with independent exact r-covers for all r≤7 (rejected: feasibility)
Source read: arXiv 2501.05854 (Chau, Jan 2025). Quote: "d=7 is therefore the smallest open case, for which we have a gap of a factor of 2 between the lower and upper bounds." Known minima: d=4: 210, d=5: 6048, d=6: 9240. Implied d=7 bounds ≈ 8.6M–17.3M vertices (my inference from the formula the page showed, not stated numerically). Millions-of-vertices algebraic constructions: not student scale. Grade C, feasibility 1.

## Candidate 4: sorting networks, 13-channel size (43–45) / 18-channel depth (10 or 11) (rejected)
Sources read: lacker.io problem page; Harder arXiv 2012.04400 (s(11)=35, s(12)=39 via SAT, Isabelle-checked). s(13) is SAT/cluster scale; upper-bound improvements are the territory of SorterHunter and SAT groups. Grade A/B for naive attempts, feasibility 1.

## Candidate 5: others sampled through emergentmind.com summaries (all rejected)
- λ-fold near-factorizations (arXiv 2503.09325): listed cases are already settled by exhaustive search (orders ≤35); the open part is a theoretical proof.
- Exact non-negative rank of regular n-gon slack matrices, n=25: specialist background.
- Friedman stationary-weight functional, 8-state synchronizing automata (arXiv 2609.21603, Sep 2026): exhaustive to n≤7; 8 states is a huge space; obscure.
- R(3,10), R(4,6), R(5,5): SAT+CAS cluster scale.
- Erdős #340 (greedy Sidon/Mian–Chowla growth): asymptotic question; term extension is OEIS-style.

## Not covered
Open Problem Garden, West's list, House of Graphs, La Jolla covering repository, Golomb rulers, Costas arrays, Al Zimmermann, chromatic number of the plane, Guy/Nowakowski game problems (PDF unreadable). Costas (enumeration to n=29) and Golomb (OGR-28 distributed) being cluster-scale is from general knowledge, not pages read this round.

## Verdict
No candidate reaches a solid D. Best lead is Candidate 1 (D conditional, C realistic): finite lower-bound half is laptop-trivial, upper-bound half is the real, uncertain contribution. Caution: open-case extension in late 2026 competes with professional code and AI-assisted amateurs.
