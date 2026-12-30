# Research Notes — Erdős Problem #711

## 1. Initial Triage & Status Check
- `python3 ops/mm.py 711`: `711 | open for partials | counted partials: 8 | set aside: 2`.
- `python3 ops/status.py 711`: `711 | status: open | claim: none | updated 2026-11-25 | claims 3: 2026_01_05_van_doorn, 2026_07_11_kominers, 2026_07_29_chen_korsky`.
- Checked backups `#13` (status: solved by Bedert 2023), `#18` (status: solved by Howe et al. & Kominers 2026), `#647` (open, dominated by GPU $10^{23}$ range exclusions). Selected `#711` as strongest open $1000-prize target for clean all-$n$ hand-proved theorems.
- Inspected `kit/problems/710/` (Daniel Seijo's prior work on #710): strictly about the diagonal $m = n$ and $g_\kappa(n)$ at the $n\sqrt{\log n}$ scale. Our #711 results have zero overlap: they address off-diagonal starting points $m \le n(\log n)^A$, prime-quotient fractional Hall matching, and the $1/e$ smooth-obstruction ceiling at $m \asymp n\log n$ and $y \le o((\log n)^2/\log\log n)$.

## 2. Existing Submissions on #711 Read in Full (`ops/rev.py`)
1. `b57c4a` (Martini, Dec 28, VERIFIED): explicit linear-slope lower bounds $M(n) > 4(n+1), 17(n+1)/4, 9(n+1)/2$ for $n \ge 26500, 49000, 74000$.
2. `jzso1a` (Rosales, Dec 27, VERIFIED): stretched-exponential exceptional-set bounds for bad starts $m$.
3. `qdene6` (thealex9817, Dec 26, VERIFIED): finite witness $M(28) \ge 67$.
4. `7z48yu` (Ameztoy, Dec 27, VERIFIED): explicit linear slopes $3n+2, 3(n+1), 7(n+1)/2, 15(n+1)/4$ from $n \ge 103..463$.
5. `nk2wbu` (Beltran, Dec 25, VERIFIED): exact finite values $M(27) = 64, M(28) = 67$.
6. `t3xuf5` (Martini, Dec 26, VERIFIED): Golomb-ruler linear bound $M(n) \ge 4n - 204\cdot 47\# + 5$ and 10 finite witnesses.
7. `vg1v6c` (Balsa, Dec 25, VERIFIED): finite lower bound $M(27) \ge 64$.
8. `vktcqp` (Montero Canete, Dec 23, PARTIAL): moderate-start exponent $1+\max(\xi, 1/(5-\alpha))+o(1)$ for $m \le \exp(n^\xi)$, prime-to-general comparison $(A(\theta), B(\theta))$, path configurations, lower-bound refinement of Chen–Korsky Thm. 1.3.
9. `z8dwud` (itsfinidi, Dec 21, PARTIAL): $O(n^{3/2})$ constant refinement, exact $M(1..26)$, $K_{3,2}$ construction.
10. `n39ps7` (jesus, Dec 21, PARTIAL): $F(n) \ll n^{4/3}(\log 2n)^{1/3}$ (beaten by Shin's $n^{4/3}/(\log 2n)^{1/3}$).

## 3. Literature & Prior-Art Searches (Sections 1 and 4 of BRIEF.md)
- Opened and read in full:
  - `FormalConjectures/ErdosProblems/711.lean` (open-interval convention `HasDivisibleDistinctTuple`).
  - W. van Doorn, `arXiv:2601.16972` (PDF).
  - S. D. Kominers, `arXiv:2607.10431` (PDF, all 19 pages — source of smooth obstruction Lemma 2.1, $1/e$ lower bound, Prop. 6.2 polynomial-height bound, and p. 17 open goal on the $1/e$ ceiling).
  - K. Chen & S. Korsky, `arXiv:2607.26450v2` (PDF, all 10 pages).
  - L. Shin, `La5u/erdos-711` (`README.md`, `paper/erdos711.tex`, branches checked: `main` only).
  - T. Montero Canete, `mocca95/erdos-711-distinct-multiples` (`README.md`, `RESEARCH.md`, `moderate.tex`, `fibres.tex`, branches checked: `main` only).
  - C. Davis, `1337isnot1337/solved-conjectures` (`results/erdos-711-distinct-multiples/README.md`, issue `#1367`).
  - `nil-commits/erdos711-half-cauchy` (branches checked: `main` only).
- `python3 ops/ghtree.py 711`: found `MATH-PROGRAMME`, `solved-conjectures`, `erdos-resultados`, `open-math-agents`, `lean-genius` (none addressing logarithmic/polylogarithmic prime-quotient upper bounds or the $1/e$ smooth-obstruction ceiling).
- `sh ops/ghprior.sh 711`: returned 17 repositories (all screened above; none contains Theorems 1–4).
- `python3 -I ops/ztitle.py 711`: 41 records (2 unrelated Zenodo `Prog-KON-711` files; 0 relevant).
- `python3 -I ops/hexagrep.py '711' 'Erdős.*Pomerance|distinct multiples|matching.*interval'` and `python3 -I ops/hexagrep.py 'Kominers' '711|f\(n,m\)|distinct multiples'`: 0 matches.
- `grep -i -E '711|Pomerance|distinct multiples|f\(n,m\)' ops/nistal.txt`: 0 matches.
- `python3 -I ops/prior.py 'Erdos Problem 711' 'distinct multiples in another interval'`: DataCite 0 / 173 (unrelated Working Notes / Yang-Mills hits; OpenAlex 429).
- `sh ops/ghname.sh`:
  - `'711 polynomial'`, `'711 moderate'`, `'Erdos Pomerance interval'`, `'distinct multiples moderate'`, `'van Doorn 711'`, `'Kominers 711'`: 0 matching results for our theorems.
  - `'Kominers 1/e'`, `'smooth obstruction 711'`, `'Hildebrand Tenenbaum 711'`, `'Psi 711'`, `'smooth certificate 711'`, `'1/e ceiling'`: 0 relevant math hits.
  - `'711 Baker'`, `'711 Huxley'`, `'711 Kominers'`, `'711 log n'`, `'f(n,m) n log n'`, `'distinct multiples prime quotient'`: 0 matching results (only unrelated `nil-commits` $n^{4/3}$ repos).
- `python3 -I ops/dcs.py`:
  - `'descriptions.description:"distinct multiples" AND descriptions.description:"Kominers"'`: 0.
  - `'descriptions.description:"smooth-number obstruction"'`: 1 (`arXiv:2607.10431` itself).
  - `'creators.name:Kominers'`: 68 (includes `arXiv:2607.10431`; no follow-up on the $1/e$ ceiling or prime-quotient upper bounds).
  - `'descriptions.description:"prime-quotient" AND descriptions.description:"711"'`: 0.
- `gh api -X GET search/issues`: searched `repo:1337isnot1337/solved-conjectures 711` (issue `#1367` inspected, focuses on prime-to-general transfer and arithmetic Kakeya), `"Erdos 711" Kominers` (0), `"711" "1/e"` (0 math hits).

## 4. Failed Attempts & Discarded Ideas
1. **Improving Montero Canete's $r=2$ exponent $1/(5-\alpha) = 0.300763$ for $m \le \exp(n^\xi)$ ($\xi \in (0.15, 0.30)$):** Formulated the full linear program with $\delta_i \le \min(h_i - \lambda, \xi)$, least-degree trimming $g_1, g_2$, and auxiliary pivots. At $\xi > 0.1504$, the extremal configuration $h_1 = h_2 = 1/2$, $g_1 = g_2 = \delta_1 = \delta_2 = 0.1504$, $z_1 = z_2 = 0$ still has only $n^{0.1504}$ prime divisors per point, which fits inside $\exp(n^\xi)$, so the bound cannot improve over $1/(5-\alpha)$ via these inequalities alone.
2. **Improving Shin's $g(\xi) = \max_{r\ge 1}\min(r\xi, 1/(r+1))$ at $r = 3$ via single-prime or nested two-prime fibrations:** At $\xi = 1/12$, single-prime fibration gives $0.2597 > 0.25$ and nested two-prime fibration gives $(5-\alpha)\lambda \le 2/3 + (1+\alpha)\xi \implies \lambda \le 0.2676 > 0.25$. Discarded.
3. **Restricting Chen–Korsky's Section 5 lower bound to $D = \lfloor n^\xi \rfloor$:** Immediately gives $\max_{m \le \exp(n^\xi)} h_{\mathbb{P}}(n, m) \ge n \exp((\frac{\xi \log 2}{2} - o(1))\log n/\log\log n)$, but this is a 5-line parameter tweak of Chen–Korsky, not a substantial standalone theorem. Discarded per `BRIEF.md`.
4. **Extending Theorem 3 unconditionally past $y = (\log n)^2/\log\log n$ via Hildebrand's identity $\sum \log a = \sum \log p \cdot \Delta\Psi$:** At $y = (\log n)^{10}$ and $H = n\log n$, the prime-step interval $(m/k, E/k]$ has endpoints $\approx (\log n)^{10}$ and length $\approx \log n = X^{0.1}$, below unconditional short-interval prime thresholds. We therefore state Theorem 3 cleanly and honestly for the full unconditional Hildebrand–Tenenbaum Theorem 3 range $1 < y \le o((\log n)^2/\log\log n)$, where every step is 100% rigorous.
5. **Initial slip on $y = (\log n)^\gamma$ saddle-point ratio:** Initially omitted the exact $O(\log\log y / \log y)$ error in $\alpha(n, y) \log(m/n)$ when guessing $(1-\alpha)^{1/\alpha - 1}$ instead of $(1-\alpha)^{1/\alpha}$. Caught immediately by numerical saddle-point check (`C_max` dropped below $1/e$ for all $\gamma > 1$), which led directly to the exact one-line bound $y^{1-\alpha}/(1-\alpha) \le (1+o(1))\log n$ and the true sharp curve $(1-\alpha)^{1/\alpha} < 1/e$.

## 5. Verification Plan
- `verify_all.py`: Hopcroft–Karp matching + trial-division primality + exact fractional flows + Discrete Bathtub check + composite Simpson/bisection for $h^*(a)$ + prime-marking sieve for finite $\Psi(x, y)$ scan + discrete saddle-point equation over primes $\le 50000$ + midpoint quadrature over 6 non-increasing weight families + negative controls (deficient window $n=28, m=421828, H=65$; convexity failure at $\alpha = 1.5$; non-monotone weight $\mathbf{1}_{[10, 20]}$ breaking $1/e$).
- `verify_independent.py`: Kuhn DFS matching + deterministic Miller–Rabin + 16-point Gauss–Legendre/Newton–Raphson for $h^*(a)$ and $h_{\mathrm{Kom}}(a)$ + recursive smooth-number generation + golden-section optimization of $(r^{1-\alpha}-r)/\alpha$ + closed-form two-step variational check + negative controls (Hall witness $\{21..27\}$ on $n=27, m=37550594907, H=62$; $h^*(1)$ perturbed down to $0.74$; exact closed-form non-monotone weight $\mathbf{1}_{[100, 110]}$ giving $0.866456 > 1/e$).
- Both scripts use bare Python 3 stdlib only, zero `assert` statements, and run in ~0.25 s via `sh run_all.sh`.
