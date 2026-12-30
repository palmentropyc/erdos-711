# Erdős Problem #711: Prime-Quotient Upper Bounds and the $1/e$ Smooth-Obstruction Ceiling

Partial result on Erdős Problem #711 (distinct multiples of $1, \dots, n$ in intervals $(m, m+L)$). Part (i) of the problem ($\max_m f(n, m) \le n^{1+o(1)}$) remains open; Part (ii) was previously settled by van Doorn (`arXiv:2601.16972`).

## Main Results (all proved by hand in `PROOF.md`)
- **Theorem 1:** Uniformly for $0 \le m \le a n \log n$, $f(n, m) \le (h^*(a) + o_a(1)) n \log n$ via prime-quotient matchings, where $\int_a^{a+h^*(a)} \frac{ds}{s\log(1+1/s)} = 1$ ($h^*(a) \in (0, 1)$), matching Kominers's lower bound up to a constant factor ($\to e$) and yielding $f(n, m) \le n (\log n)(M/\log n)^{1/e - o(1)} = o(n\log n)$ for $m \le n M$ ($M = o(\log n)$).
- **Theorem 2:** Exact prime-quotient Hall criterion ($m + H \ge 2$) plus Huxley (1972) and Baker–Harman–Pintz (2001) give $\max_{0 \le m \le n(\log n)^\gamma} f(n, m) = \Theta(n\log n)$ for $\gamma \in (1, 12/7)$ (with upper constant $1+o(1)$) and polylogarithmic bounds $O_A(n (\log n)^{\max(1, 0.525 A)})$ for all $m \le n(\log n)^A$.
- **Theorem 3:** Unconditional $1/e$ ceiling (and sharper $(1-\alpha(n,y))^{1/\alpha(n,y)}$ ceiling) for all unweighted smooth-number obstructions $\Psi(n,y)-\Psi(E/y,y) > \Psi(E,y)-\Psi(m,y)$ across all $1 < y \le o((\log n)^2/\log\log n)$ and all $1 \le m < E$, directly answering Kominers (`arXiv:2607.10431`, p. 17).
- **Theorem 4:** Exact $1/e$ variational ceiling for all non-increasing prime-weight profiles $\phi(p/\log n)$ and all source/target profiles $(u, v)$, showing that non-increasing weights cannot surpass $1/e$ (with a non-monotone counterexample breaking $1/e$).

## Reproduction
Run `sh run_all.sh` (bare Python 3 standard library, ~0.25 s). It executes two independent verification scripts (`verify_all.py` and `verify_independent.py`) with zero `assert` statements and explicit positive and negative controls.

## Use of AI
This repository, including the proofs in `PROOF.md`, the summary in `body.md`, and the verification scripts, was written by Google Gemini in Antigravity at Daniel Seijo's request, verified with Python scripts, and has not been reviewed by a human mathematician.
