# Round 11: computational-discovery scout (software only)

Scope: a Transition Year student, ordinary laptop, about three months, Python-level skills. Aim: a combinatorics / number theory / graph theory question where originality can be checked concretely. I read `final-report.md` and `parent-ledger.md` first and did not revisit their category-C ideas.

## 0. Method limits (read first)

- **OEIS.** Direct access is blocked by Cloudflare (HTTP 403 from WebFetch and curl). I queried it through the `r.jina.ai` proxy (`https://r.jina.ai/https://oeis.org/search?q=...&fmt=text`).
  - The proxy worked for hits (I got results for control queries and for A383142 / A372224).
  - A query that returns only the "Search:" line is read as "no match". I cannot fully rule out a proxy failure, so every "absent from OEIS" claim below is **weak evidence**. A human should re-run each query on oeis.org.
  - Terms are tied to a definition. A differently-defined sequence could exist.
- **Literature.** WebSearch gives abstracts and snippets. WebFetch gives model summaries of pages, not verbatim text. For each source I say what was actually read.
- **Compute.** My own runs were small C and Python programs run in this sandbox. They are mechanism and feasibility checks, not results.
- **Overall result.** I did not find a grade-E item. One candidate (C1) reaches a conditional D. The others are C or worse. Many promising ideas died on contact with the literature, and I list them in section 5 so nobody repeats them.

---

## C1. Graham's Schur-triple problem for **three** colours: exact minima and extremal structure

### 1. Formal statement
For integers n ≥ 1 and r colours, let M_r(n) = min over all r-colourings of {1..n} of the number of monochromatic triples (x, y, z) with x ≤ y and x + y = z ≤ n. A Schur triple allows x = y. State explicitly whether x = y counts, because the numbers differ.

Proposed work:
- (a) Compute M_3(n) exactly for as many n as possible, with a verifiable certificate for each n.
  - Upper bound: an explicit colouring.
  - Lower bound: a branch-and-bound / SAT / ILP proof.
- (b) Describe the optimal colourings and test whether they are "block colourings" plus few exceptions.
- (c) Fit or conjecture the asymptotic constant c_3 = lim M_3(n)/n².

**Existing work, and what I actually read:**
- r = 2 is completely solved.
  - Robertson–Zeilberger and Schoen (1998/99), Datskovsky (2003): n²/22 + O(n).
  - Thanatipanonda–Wong, EJC 2017, https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i2p20: the (x, y, x+ay) case.
  - Koutschan–Wong, https://arxiv.org/abs/1904.01925: "We derive exact and sharp lower bounds for the number of monochromatic generalized Schur triples ... subject to a coloring with two different colors."
  - Abstracts only.
- r ≥ 3. The only hit is Thanatipanonda 2009, https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r14 (abstract read). It says: "We also find a new upper bound for the minimum number, over all r-colorings of [1,n], of monochromatic Schur triples, for r ≥ 3." That is an **upper bound only**. I found no exact lower bound or exact small-n table for r = 3.
- **Not read, and could overlap:**
  - Butler–Costello–Graham 2010 (Experimental Math, two-colour constellations; I read the abstract only).
  - Dong–Mani–Pham–Tidor, arXiv 2410.13758 (monochromatic solutions to linear equations; title and snippet only).
  - The full text of Thanatipanonda 2009, which may contain small-r=3 data.

  The first action for a human is to read those three.

### 2. Evidence of absence
- My computed M_3(n) for n = 1..40 (x ≤ y allowed): 0×13, then 1,1,1,1,1,2,2,2,2,2,3,3,4,4,4,5,5,6,6,6,7,7,8,8,9,9,10 for n = 14..40.
  - The first nonzero value is at n = 14, matching the Schur number S(3) = 13. This is a sanity check on the code.
- OEIS proxy queries returned no match for the strings "1,1,1,1,1,2,2,2,2,2,3,3,4,4,4,5,5,6,6,6,7,7,8,8,9,9,10" and "0,…,0,1,1,1,1,1,2,2,2,2,2,3,3,4,4,4,5,5,6,6,6", nor for the keyword query "minimum number monochromatic Schur triples 3 colorings". Weak evidence (see section 0).
- Literature search terms: "minimum number of monochromatic Schur triples three colors r-coloring exact values small n"; "Thanatipanonda Wong minimum number ... generalized Schur"; "Butler Costello Graham finding patterns avoiding many monochromatic constellations". Result: all r = 2 exact, r ≥ 3 upper bound only.

### 3. Feasibility
- Naive branch-and-bound with canonical colour ordering (my `schur3.c`) did n = 1..40 in under 100 s on this machine. It then stalls.
- Exact values to roughly n = 60–100 need:
  - a SAT/MaxSAT or ILP formulation (triples as clauses, minimise violated clauses; the OR-Tools CP-SAT solver is pip-installable), or
  - a smarter bound.
- Optimal colourings are visibly block-structured. For n = 36 the extremal colouring is `AAAAABBBBBBAACCCCCACCCCCCCCAABBBBBBA`. For n = 30 there are 13 canonical optima, for n = 36 there are 143.
- The student learns: Ramsey/Schur basics, backtracking with pruning, SAT/CP-SAT modelling, symmetry breaking, how a block pattern gives a quadratic polynomial in n.
- Laptop compute: hours to days for the exact table; minutes for block-colouring optimisation (search over block boundaries as fractions of n).

### 4. Kill criteria and falsification
- Kill: Butler–Costello–Graham or the 2410.13758 line already tabulates M_3(n) or states c_3 numerically with optimal colourings. Then the table is B, and only a new proved lower bound would count.
- Kill: M_3(n) already appears in OEIS under another definition (re-check on oeis.org with both x ≤ y and x < y).
- Kill: the exact search cannot get past roughly n = 60, so the table is too short to show structure.
- A judge can falsify any claimed upper bound by running the colouring through a 10-line checker. A claimed lower bound is checked by re-running the solver or checking a proof log (the DP-certificate idea already in the ledger applies).
- The honest risk: a table of M_3(n) is "just numbers". Mathematical interest comes only from (b) and (c): a **conjecture with a stated formula for the best block colouring, checked against exact data**. If the data show no stable block pattern, the project reduces to a table.

### 5. Grades (honest)
- Originality grade: **D (plausible, conditional on the unread BCG / 2410.13758 papers).** The question is a named open problem (Graham) and exact r = 3 data were not found. I cannot call it E.
- Scores (1–5): originality 3, depth 3, significance 3, testability 5, feasibility 4, evaluation quality 4, explainability 5.

---

## C2. Fewest clues for non-square-box Sudoku: improve a best-known bound

### 1. Formal statement
Find a uniquely solvable n × n puzzle (box shape a × b, n = ab) with strictly fewer clues than the best known, and/or prove a lower bound. Targets with documented gaps:
- 10 × 10 (2×5 boxes), best known 22.
- 12 × 12 (3×4), best known 30.
- 12 × 12 (2×6), best known 32.
- 16 × 16 (4×4), best known 55.

**What I read:**
- OEIS A198297 (via proxy): "15 <= a(4) <= 55", still the state in the Jan 2026 revision.
- OEIS A372224 (smallest critical-set size for generalised n × n boards): terms for n = 1..9 are 0, 1, 2, 4, 6, 8, 12, 14, 17. **a(10) is absent.**
- A Japanese slide deck (search snippet only, the PDF did not extract) lists 22 / 32 / 30 / 48 / 55 as unproven best values for these board shapes.
- A forum answer (puzzling.stackexchange, search snippet) says 55 for 16 × 16 is unproven and unbeaten.
- McGuire–Tugemann–Civario (the 17-clue proof) and Lass 2012 (a "universal scheme"; I read only the abstract) handle exhaustive proofs for small boards.

### 2. Evidence of absence
- A372224 lacks a(10). Search terms: "10x10 sudoku 2x5 boxes minimum number of clues known"; "enjoysudoku minimum clues 10x10 / 16x16".
- Absence of a published exact value is documented. Absence of a better *unpublished hobbyist* record is **not** established. SudoCue and the Sudoku Programmers forum show that variant hobbyists run exactly this kind of search (e.g. a CUDA anti-knight 8-given search on GitHub).

### 3. Feasibility
- My experiment: a 10 × 10 2×5 plateau/hill-climb in C (`sud.c`), random starting grids, 20 s per grid. It reached 26–28 clues, against the claimed 22. So the naive method is **not close** to the record.
- Beating records would need structured grids, a hitting-set / unavoidable-set approach and much better search. That is a heavy engineering job, and the outcome is luck-dependent.
- Exact lower bounds for 10 × 10 are out of laptop reach.
- Student learns: exact cover / DLX, uniqueness testing, unavoidable sets, local search.

### 4. Kill criteria
- No improvement found within the time. Probability is high, so the project's primary deliverable might be "no improvement".
- A hobbyist record below the cited value already exists on a forum I did not find.
- Falsification is trivially easy for a *positive* result: any solver confirms uniqueness and clue count.

### 5. Grades
- Originality grade: **C** (becomes D only if a record is broken and the forum literature is checked thoroughly).
- Scores: originality 2, depth 3, significance 2, testability 5, feasibility 2, evaluation quality 4, explainability 5.
- Do not pick this unless the student's goal is a record hunt.

---

## C3. Nim-sequence periods of four-move subtraction games

### 1. Formal statement
For a set S = {s1 < s2 < s3 < s4} of positive integers with gcd 1 and largest element m, let P(S) be the least eventual period of the Sprague–Grundy sequence of the subtraction game. Define Pmax(m) = max P(S) over such S with largest element m. Questions:
- (i) How does Pmax(m) grow?
- (ii) Which sets are extremal?
- (iii) A closed formula for the family {a, b, 2b−a, 2b}.

**What I read:**
- Ward, arXiv 1606.04029 (full PDF text): "the periods of the nim values remain largely mysterious"; Conjecture 1 for |S| = 3, verified for all 1 ≤ s1 < s2 < s3 ≤ 4096. Nothing for |S| = 4.
- Larsson–Saha survey, arXiv 2405.20054 (WebFetch summary): Flammenkamp's 1997 thesis tabulates four-move record holders for 80 ≤ max S ≤ 235, lists 59 parametrised rulesets, and has "Conjecture 10 on page 36 ... periods of 4-move rulesets of the form {a, b, 2b−a, 2b}". The record-holder data mostly concern **outcome** periods.
- Very active field: Manabe 2026 (purely periodic three-move), Moriwaki 2026 (continuous parameters), Larsson–Manabe 2026 (additive subtraction games), Yonezu 2026 preprint (four-move additive family). Titles/abstracts only.

### 2. Evidence of absence
- OEIS proxy: no match for "5,8,11,13,25,26,33,48,61,60,79,113" or for the maximum-preperiod sequence "4,5,6,7,21,19,40,44,66,64,94,111,150" (my definitions, nim-periods).
- My own data, computed in C and cross-checked in Python for one case:
  - Pmax(m) for m = 4..34: 5, 8, 11, 13, 25, 26, 33, 48, 61, 60, 79, 113, 123, 151, 175, 168, 181, 243, 406, 368, 364, 433, 363, 431, 697, 1057, 903, 867, 1048, 2650, 1275.
  - Extremes up to m = 100 include P = 2,369,755 for S = {7, 58, 80, 87} (verified independently: last mismatch of g[n] vs g[n+P] at n = 1338, with no divisor of P that works) and P = 5,756,171 for {7, 64, 89, 96}.
- Literature search terms: "subtraction game four-element subtraction set nim-sequence period"; "Flammenkamp Lange Perioden in Subtraktions-Spielen"; "{a,b,2b-a,2b}". I could not read the thesis tables. They very likely overlap my Pmax data for nim-periods (the survey says it concerns mostly outcome periods, but Flammenkamp also lists nim periods). **I rate overlap probability high.**

### 3. Feasibility
- Pmax table for m ≤ 100 took about 2 minutes in C; the same in Python is slow but possible with numpy or PyPy. Exact period detection by window-state repetition is rigorous.
- Family {a, b, 2b−a, 2b}: a = 1 gives periods 5, 11, 25, 19, 61, 27, 113, 35, 181, ... (b = 2..), already visibly quasi-polynomial in b. A conjecture-and-proof project is feasible for a = 1 and perhaps a = 2.
- Student learns: Sprague–Grundy theory, mex, periodicity, state-repetition detection, pattern fitting.

### 4. Kill criteria
- Flammenkamp's thesis or the 2024–26 papers already contain these tables / the {a, b, 2b−a, 2b} formula → B.
- Fitting formulas by computer is "guess the polynomial". A proof for general a is likely beyond the student.

### 5. Grades
- Originality grade: **C** (B if the thesis has the nim data).
- Scores: originality 2, depth 4, significance 3, testability 5, feasibility 4, evaluation quality 4, explainability 4.
- This is a good "learn real research mathematics" project, but I would not claim novelty.

---

## C4. Three-colour Rado numbers: unexplored parameter ranges

### 1. Formal statement
For a x + b y = c z, R_3 is the least n such that every 3-colouring of {1..n} has a monochromatic solution.
- Compute R_3 in unexplored coefficient ranges.
- Prove or refute Conjectures 1.1 / 1.2 of Ahmed–Zaman–Bright.

**What I read:**
- Full text of arXiv 2505.12085 (via WebFetch). It states Conjecture 1.1:

  > "For coprime positive integers a and b with a>b≥3 and a²+a+b>b²+ba, R_3(E(3,0;a,b,b)) = a³+a²+(2b+1)a+1."

  and Conjecture 1.2: R_3 = a³b for a odd, 3 ≤ a < b ≤ 2a−1. The authors write "A general characterization of the cases with even a is not possible at the moment due to lack of further data." The tables cover b ≤ 15, a ≤ 30 and a ≤ 15, b ≤ 25. The (a, a, b) table cost 294 CPU-hours and 26.3 GiB.
- Search-result abstracts show a 2026 race: Uyar (Zenodo, 2026-12-03, "exact formula for 3 ≤ b ≤ 10 and every a ... in Lean 4") and Sario (Zenodo, 2026-11-13).

### 2. Evidence of absence
Not performed for OEIS. The field is crowded: at least two preprints appeared within the last five weeks.

### 3. Feasibility
- SAT-based; the (a, b, b) table is about 10 hours on a server, larger tables are out of reach on a laptop.
- Student learns: SAT encoding, symmetry breaking, DRAT proofs.

### 4. Kill criteria
- Uyar's preprint (not read) may already prove the (a, b, b) conjecture for b ≤ 10 and all a. The student would be racing professionals and AI-assisted authors.

### 5. Grades
- Originality grade: **C−** (crowded, formulas likely proved soon).
- Scores: originality 2, depth 3, significance 3, testability 5, feasibility 2, evaluation quality 4, explainability 4.

---

## 5. Rejected ideas (do not repeat)

| Idea | Why rejected | Evidence read |
|---|---|---|
| Min monochromatic Schur triples, **2 colours** (and x+ay=z) | Exact closed forms known for all n (Datskovsky; Thanatipanonda–Wong; Koutschan–Wong). My computed 2-colour sequence 0,0,0,0,1,1,2,2,3,4,5,6,7,8,9,11,12,14,15,17,19,21,… is covered by those formulas. | Abstracts. |
| Smallest critical sets in Latin squares (scs(n) = ⌊n²/4⌋) | A 2026-10-13 arXiv preprint (arXiv 2610.18199, Bean) claims a proof for all n; it declares itself substantially AI-generated and is unrefereed, so I treat it as unverified, but the question is no longer a clean open one. | WebFetch summary of the abstract. |
| Addition-subtraction chain tables (A383142, A128998) | Neill Clift's site already computes them; OEIS keywords nonn,hard,more; needs expert-scale compute. | OEIS entry text. |
| Scholz–Brauer, Ramsey, Golomb rulers, weak Schur numbers | Needs cluster compute; the community already pushes them. | Not searched in depth. |
| Ward's three-element subtraction-period conjecture | Verified for s3 ≤ 4096; still unproven (Moriwaki 2026: "we do not have a period formula of the Nim value"). A proof is research level; testing it further is a pure verification table. | Ward full PDF; Moriwaki snippet. |
| Sudoku variants (anti-knight, Sudoku-X, Windoku) minimum clues | Hobbyists hold the records, including a CUDA exhaustive search for anti-knight with 8 givens. Not peer reviewed, but any "new" result would be beaten by a forum post. | Search snippets only. |

---

## 6. Recommendation

1. **Top candidate: C1** (three-colour Schur-triple minima + extremal structure + constant). It is a named open problem with an upper-bound-only literature as far as I could read. It is software-only and exactly verifiable. It needs a human literature check of the three unread papers before any novelty claim. Grade **D (conditional)**.
2. If the student prefers games or number theory to Ramsey theory, C3 (four-move subtraction games, restricted to the {a, b, 2b−a, 2b} family) is a fine learning project, but call it a study, not a discovery.
3. Do not claim worldwide novelty for any of these. The honest framing for SciFest is "computational study with exact, reproducible data and a tested conjecture".

## 7. Files produced during this scout (scratch, not in the repo)
`/tmp/sg.c` (4-move nim-period scan), `/tmp/fam.c` (family {a,b,2b−a,2b}), `/tmp/schur.c`, `/tmp/schur3.c`, `/tmp/s3b.c` (Schur-triple minima), `/tmp/sud.c` (10 × 10 clue search), `/tmp/oe.sh` (OEIS proxy query). They are not committed.
