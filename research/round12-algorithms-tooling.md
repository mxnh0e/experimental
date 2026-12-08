# Round 12: algorithms and developer tooling (software-only scout)

Scope: software only, ordinary laptop, ~3 months, Python-level student. Reading depth is stated per source. Most reads were search-returned abstracts or page summaries from WebFetch (a small model summarised the pages); none was a full-text paper read. No claim of worldwide novelty. Round 1–10 topics were not revisited.

## Verdict
Only one lead survives: **solving reduced Brandubh (Irish tafl) variants exactly by retrograde analysis** (Candidate 1). It is a software-only project with a verifiable result about an Irish game, and no solution turned up in my searches. Its weakness is that the method is textbook. The originality lies in the **result**, not the algorithm. I grade it **D−/C+**. That is the best this domain produced, and it is still no discovery of a new algorithm.

Search coverage was thin. Search-engine results are not proof of absence, and the game-solving community (ICGA, Ludii, hobby tablebase builders) is poorly indexed. Before the student claims "first", someone should ask the Tafl community and Ludii/Maastricht directly.

---
## Candidate 1: exact game-theoretic values for reduced Brandubh (survives, weak)

**Problem.** Brandubh is a 7×7 Irish tafl game: a king plus 4 defenders against 8 attackers. The king wins by reaching a corner. Attackers win by capturing the king. Captures are custodial, so they are by sandwiching. Rules follow the published World Tafl Federation text (https://aagenielsen.dk/brandubh2_rules_en.pdf; search snippet only). For a family of **material-reduced and board-reduced variants**, compute the exact value of every legal position (win, loss or draw by repetition handling) with side to move. Do this by retrograde analysis over canonicalised states (8-fold board symmetry, bitboards).

Two deliverables:
- (a) Complete value tables, and the optimal-play value of the standard start, for variants small enough to enumerate (5×5 and 6×6 boards, and 7×7 with a small number of pieces).
- (b) A **threshold curve**: the minimum number of attackers (and defenders) at which the result flips on each board. This gives the student a headline figure, such as "on 7×7, k attackers is the least material for which the attackers can force a capture".

**Claimed contribution.** First strong solutions of named tafl variants. No new algorithm is claimed.

**What exists (checked).**
- Compy et al. 2020/21, "An Upper Bound on the State-Space Complexity of Brandubh", https://arxiv.org/abs/2106.05353. Abstract read. Quote: "the upper bound complexity for solving the game is around 10^14 states … should make it tractable for strong solving." It measures size and does not solve.
- Galassi 2021, https://arxiv.org/abs/2101.11934. Abstract only. Quote: Tablut "has not been solved nor properly studied yet".
- Burke & Tennenhouse, forced-capture Hnefatafl, https://arxiv.org/abs/2301.06127. Abstract only. It proves PSPACE-hardness for a modified game and is not a solution.
- https://hnefataflgame.com/is-hnefatafl-solved/ is a secondary web page and not a peer-reviewed source. It claims "As of 2026, no tafl game has been solved", including Brandubh, and does not mention small-board solves.
- Aage Nielsen's measured balances, https://aagenielsen.dk/tafl_balances.php, are tournament statistics between humans, not proofs.
- GitHub engines exist (brenjohn/Brandubh, which uses AlphaGo-style methods; bunburya/hnefatafl-rs; kevinnowland/brandub) and are play or learning engines. I found none that does retrograde solving. I did not read their code.
- Ludii (https://ludii.games/details.php?keyword=Brandub) implements Brandub. I did not check whether it ships any solving or analysis of it.

**Search terms used.** "Brandubh solved game-theoretic value retrograde analysis"; "Brandubh OR hnefatafl endgame tablebase OR strongly solved OR weakly solved reduced board"; "solved small tafl variant 5x5 OR 6x6 OR Tablut endgame tablebase"; "tafl game solver github retrograde brandub". They returned only the state-space papers, the "unsolved" web page and play engines. A null result like this is weak evidence.

**Honest originality.** Retrograde analysis is textbook (Thompson chess endgames; Schaeffer's checkers; Gasser's Nine Men's Morris). Solving a reduced variant of an unsolved game is a legitimate **new fact**, but the variant is chosen by the student, which weakens its significance. A judge can fairly say "you solved a toy". The result is more defensible if the variants are principled: for example, Brandubh with the attackers' count reduced one at a time, so the full game sits at the end of the curve.

**Feasibility.**
- States for 7×7 with K+2D+4A are about 49·C(48,2)·C(46,4) ≈ 9·10^9, or about 1.1·10^9 after 8× symmetry. The count is my arithmetic, not checked by running code. At 2 bits per state that is roughly 300 MB, which is fine for a laptop but needs numba or C-like loops, not pure Python.
- 5×5 with K+2D+4A: 25·C(24,2)·C(22,4) ≈ 5·10^7 (my arithmetic). That is trivial.
- Full Brandubh at about 10^14 states is not feasible on a laptop, so the project should not promise it. A weak solution of the full game via proof-number search is an unquantified stretch goal.
- The student must learn bitboards, move generation with custodial captures, canonicalisation by symmetry, the retrograde loop (iterate on unresolved states, with draws at the fixed point) and numba. About 3 months is tight but plausible.

**Baselines and metrics.**
- Cross-check every table against an independent alpha-beta search with a transposition table, on random positions and on all positions of the smallest variant.
- Cross-check against a second, independently written move generator, ideally by a different person or a different library such as hnefatafl-rs.
- Report positions solved, the win/draw/loss split, and the longest forced win (depth to conquest).
- Report the threshold curve per board.
- Test sensitivity to rule choices: throne rules, armed king, edge-fort rules, repetition. Report which rule changes flip the result.
- Report a rule-set sensitivity table as a headline, because the rules are historically disputed.

**Kill criteria.**
- Someone has already published or hosted the same solves. Search again, including Ludii forums, the tafl subreddit and Aage Nielsen's site.
- The two move generators disagree and cannot be reconciled.
- All reduced variants are trivially lopsided, so there is no interesting threshold.
- The 7×7 reduced tablebases do not fit in memory after the 8× symmetry reduction.

**How a judge falsifies it.** The tables can be checked in four ways. Re-run the alpha-beta cross-check. Load a published position and compare the verdict. Ask why this variant. Ask why the value is not simply a rule artefact, which the rule-sensitivity table answers.

**Grade D− (plausible distinct result, routine method).**
Scores (1–5):

| Criterion | Score |
|---|---|
| Originality | 3 |
| Depth | 3 |
| Significance | 2 |
| Testability | 5 |
| Feasibility | 3 |
| Evaluation quality | 4 |
| Explainability | 5 |

An Irish game also suits a SciFest storyline.

---
## Candidate 2: extending OEIS sequences ("more terms" needed) (reject as category C)
**Statement.** Pick an OEIS counting sequence tagged "more", and compute new terms with a faster transfer-matrix or DP algorithm.

**Findings.** Leo-Y-Zhang/OEISHeadroom (https://github.com/Leo-Y-Zhang/OEISHeadroom, README summarised by WebFetch) systematically did this. It reports 7 sequences extended by 123 terms, all said to be accepted into OEIS (README claims, not independently confirmed). The OEIS pool is also now being worked by AI agents (https://othermindset.com/table/oeis-new-terms; page summary). Quote on the effect: "AI agents under the author's direction" run the table. Kauers, Koutschan and Spahn (http://www.koutschan.de/data/gerry/, snippet only) show the research-level version of the same activity, for example A348456.

**Verdict.** The new terms are real facts and are verifiable, but the method is routine and the pool is contested. A fresh specialised sequence would need a student-designed algorithm, which is a different (harder) project and is no longer easy. Originality 2 (grade C). I did not search for specific open sequences because OEIS returned 403 to WebFetch. A **bounded variant**: a student-chosen enumeration problem with a new transfer-matrix state compression is a possibility, but I could not identify one.

---
## Candidate 3: metamorphic / differential testing of routing or GTFS tools (reject)
**Findings.**
- Metamorphic testing of mapping and navigation software is already published: Brown, Zhou and Chow, "Metamorphic Testing of Navigation Software: A Pilot Study with Google Maps" (HICSS 2018, https://doi.org/10.24251/hicss.2018.713, abstract) and "Metamorphic Testing of Mapping Software" (2019).
- Metamorphic testing of OpenStreetMap data (Almendros-Jiménez et al., https://doi.org/10.1016/j.infsof.2021.106631, snippet).
- Metamorphic testing of path-planning algorithms (https://doi.org/10.1109/prdc47002.2019.00046).
- GTFS error surveys (Devunuri and Lehe 2024, https://doi.org/10.32866/001c.116694) and MobilityData's validator with an acceptance-test framework (https://github.com/MobilityData/gtfs-validator).
- Differential testing of file-format parsers is established, for example Möller et al. on JSON parsers (https://dl.acm.org/doi/pdf/10.1145/3634737.3657003).

**Verdict.** A student could find real bugs by applying known metamorphic relations to open routing engines. That would be a good empirical project, but the technique is old and the contribution would be bug reports. Originality 2 (grade B/C).

---
## Candidate 4: test-case reduction for relational data (e.g. GTFS), plus PBT shrinking (reject)
**Findings.**
- Validity-preserving delta debugging is covered: Ren et al., TOSEM 2025 (https://doi.org/10.1145/3705305, abstract).
- Database test reduction is covered: FlexMin (Morton and Bruno); Tuya et al. (https://doi.org/10.1109/tse.2016.2519032, snippet).
- Probabilistic and weighted ddmin: WDD (ICSE 2025), plus 2025 work on probabilistic monotonicity.
- Hypothesis keeps improving its shrinker in public (PR #4203 and #4216).
- A GTFS-specific reducer would be an application. I did not search for one on GitHub and PyPI beyond one query. Originality 2.

**Verdict.** Reject.

---
## Other leads checked and dropped
- **GTFS timetable compression.** Prior art: Wandelt et al., "Lossless Compression of Public Transit Schedules" (IEEE T-ITS 2016, abstract); Bast and Storandt on frequency compression (SoCS 2013 abstract, https://ojs.aaai.org/index.php/SOCS/article/download/18302/18093/21818); Kasperovičs et al. 2008. Trip patterns are in the Definitive Guide to GTFS. Reject.
- **Irish-language mutation-aware fuzzy matching on Logainm.** Prior art: Scannell, "Neural Models for Predicting Celtic Mutations" (https://aclanthology.org/2020.sltu-1.1.pdf, abstract), plus Gaois tooling. A mutation-aware edit distance is a small variant, probably routine. I did not search PyPI exhaustively. Reject as C.
- **Numerical library testing.** Prior art: Hatfield-Dodds, "Falsify your Software" (SciPy 2020); Vanover et al., "Discovering discrepancies in numerical libraries" (ISSTA 2020); the 2025 agentic PBT paper (https://arxiv.org/html/2510.09907). Crowded. Reject.

## Bottom line
- **Top candidate:** Candidate 1, Brandubh reduced-variant solving. Overall **D−** originality (new result, standard method).
- The unquantified risk is that the "unsolved" claim rests on a search and a secondary web page. Verify it with the tafl community and Ludii before any "first" claim goes on a poster.
- Nothing in this domain reaches grade D or higher on a new algorithm or new capability. Ideas in developer tooling mostly collapse into known techniques with a new target.
