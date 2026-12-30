**Repository:** https://github.com/palmentropyc/erdos-711

### Statement
For $n \ge 1$ and $m \ge 0$, let $f(n, m)$ be the least integer $L \ge 1$ such that $(m, m+L)$ contains pairwise distinct $a_1, \dots, a_n$ with $i \mid a_i$ for $1 \le i \le n$ (half-open notation: $f_{\mathrm{cl}}(n, m) = f(n, m) - 1$; $F(n) = \max_m f_{\mathrm{cl}}(n, m)$). Erdős Problem #711 asks (i) whether $F(n) \le n^{1+o(1)}$ (open, ₹1,000 prize) and (ii) whether $\max_m (f(n, m) - f(n, n)) \to \infty$ (proved by van Doorn, `arXiv:2601.16972`).

### Known
Globally, $n \exp((\frac{1}{2}\log 2 - o(1))\log n/\log\log n) \le F(n) \ll n^{4/3}/(\log 2n)^{1/3}$ by Chen–Korsky (`arXiv:2607.26450v2`) and Shin (`La5u/erdos-711`), with moderate-start exponents for $m \le \exp(n^\xi)$ by Shin and Montero Canete (`mocca95/erdos-711-distinct-multiples`). At $m = \lfloor a n \log n \rfloor$, Kominers (`arXiv:2607.10431`) applied $\Psi(n, y) - \Psi(E/y, y) > \Psi(E, y) - \Psi(m, y) \implies f_{\mathrm{cl}}(n, m) > E - m$ with $y = d \log n$ to prove $f(n, \lfloor a n\log n\rfloor) \ge (h_{\mathrm{Kom}}(a) - o(1)) n \log n$ ($\sup_a h_{\mathrm{Kom}}(a) = 1/e$), while their Proposition 6.2 gave only $\max_{m \le n^C} f(n, m) \le n \exp((G(C)+1)\log n/\log\log n)$. Kominers (p. 17) posed as an open goal *"to establish the $1/e$ ceiling over a broader class of smooth-type certificates."*

### Result
We prove four all-$n$ theorems by hand (Part (i) for arbitrary $m$ stays open):
1. **Logarithmic and sub-logarithmic heights (Theorem 1).** For every $a > 0$, let $h^*(a) \in (0, 1)$ solve $\int_a^{a+h} \frac{ds}{s \log(1+1/s)} = 1$. Uniformly for $0 \le m \le a n \log n$,
   $$f(n, m) \le \bigl(h^*(a) + o_a(1)\bigr) n \log n,$$
   with $a_i / i$ prime for all $1 \le i \le n$. Thus $f(n, \lfloor a n \log n\rfloor) = \Theta_a(n \log n)$ for every $a > 0$ ($h^*(a)/h_{\mathrm{Kom}}(a) \to e$; e.g., $h^*(1) = 0.74719\dots$ vs $h_{\mathrm{Kom}}(1) = 0.26052\dots$). For any $1 \le M(n) = o(\log n)$, uniformly for $0 \le m \le n M$, $f(n, m) \le n (\log n)(M/\log n)^{1/e - o(1)} = o(n \log n)$.
2. **Polylogarithmic and sub-polynomial heights (Theorem 2).** Any $(n, m, H)$ with $m + H \ge 2$ and $\min_{1 \le i \le n} (\vartheta((m+H)/i) - \vartheta(m/i)) \ge \log(m+H)$ admits a prime-quotient matching in $(m, m+H]$ ($f(n, m) \le H + 1$). Via Huxley (1972), for every $\gamma \in (1, 12/7)$:
   $$\left(\frac{1}{e} - o(1)\right) n \log n \le \max_{0 \le m \le n (\log n)^\gamma} f(n, m) \le (1 + o(1)) n \log n,$$
   and $f(n, m) \le (1+\varepsilon) n \max\{\log(m+n\log n+2), C_{\theta,\varepsilon}(m/n)^\theta\}$ ($\theta > 7/12$). Via Baker–Harman–Pintz (2001), $\max_{0 \le m \le n (\log n)^\gamma} f(n, m) \le (\frac{100}{9}+o(1)) n \log n$ for $\gamma < 40/21$, and $f(n, m) \ll n \log(m+n\log n+2) + n(m/n)^{0.525}$, giving polylogarithmic bounds $O_A(n(\log n)^{\max(1, 0.525 A)})$ for all $m \le n(\log n)^A$ (improving Kominers Prop. 6.2 exponentially in $\log\log n$).
3. **Unconditional $1/e$ ceiling for unweighted smooth obstructions (Theorem 3).** Uniformly over all $1 < y \le Y(n) = o((\log n)^2/\log\log n)$ and all $1 \le m < E$, any solution of $\Psi(n, y) - \Psi(E/y, y) > \Psi(E, y) - \Psi(m, y)$ satisfies $(E - m)/(n \log n) \le 1/e + o(1)$, and whenever $y \ge (\frac{1}{e} + \delta)\log n$ ($\delta > 0$ fixed), $(E - m)/(n \log n) \le (1 - \alpha(n, y))^{1/\alpha(n, y)} + o(1) < 1/e + o(1)$, where $\alpha(n, y)$ is the saddle-point exponent. At $y = (\log n)^\gamma$ ($\gamma \in (1, 2)$), the ceiling drops strictly below $1/e$ to $(1/\gamma)^{\gamma/(\gamma-1)}$.
4. **Exact $1/e$ variational ceiling for weighted smooth certificates (Theorem 4).** For any non-increasing measurable $\phi : (0, \infty) \to [0, \infty)$ with $\phi(0^+) < \infty$ and $0 < \int_0^\infty \phi < \infty$, let $L(\phi) = \inf\{L > \phi(0^+) : \int_0^\infty \frac{\phi(u)}{L-\phi(u)} du \le 1\}$ and $I_\phi(s) = \int_s^\infty \phi(w) dw/w$. Then $s I_\phi(s) / L(\phi) < 1/e$ for all $s > 0$, and every $(u, v) \ge 0$ with $u(t) \le \phi(s/t) v(s)$ on $(0, 1] \times [a, b]$ and $\int_0^1 u(t) dt/t > L(\phi) \int_a^b v(s) ds/s$ forces $b - a < 1/e$. Unlike Problem #710 at $m = n$, non-increasing prime weights cannot surpass $1/e$.

### Method
Theorems 1–2 apply fractional Hall matching to prime-quotient edges with $w(i, ip) = \frac{\log p}{p}/\log(1 + \frac{n\log n}{ip})$ and $w(i, ip) = \frac{\log p}{\log E}$, using a discrete bathtub bound for prime divisors $p \ge k/n$ of $k$, Stieltjes summation via PNT/Mertens, and short-interval prime theorems. Theorem 3 pairs Hildebrand–Tenenbaum's Theorem 3 with exact monotonicity of $\alpha F_y(\alpha)$, $y^{1-\alpha}/(1-\alpha) \le (1+o(1))\log n$, and $\max_r (r^{1-\alpha} - r)/\alpha = (1-\alpha)^{1/\alpha - 1}$. Theorem 4 proves $L(\phi) > \int_0^\infty \phi$, applies the continuous bathtub bound to $I_\phi(s)$, and integrates $v(s) \ge U/I_\phi(s)$ against $ds/s$.

### How to check
All four theorems are proved by hand in `PROOF.md`. `sh run_all.sh` runs two independent pure-Python 3 stdlib scripts (`verify_all.py`, `verify_independent.py`; Hopcroft–Karp vs Kuhn DFS, Simpson vs Gauss–Legendre, sieve vs recursive smooth enumeration, closed-form variational checks; positive and negative controls) in ~0.25 s.

### What is not ours
Smooth obstruction (2.1), $h_{\mathrm{Kom}}(a)$, and Prop. 6.2 are Kominers (2026); Hildebrand–Tenenbaum (1986, Thm. 3), Huxley (1972), Baker–Harman–Pintz (2001), Mertens, PNT, and Hall are classical; global $n^{4/3}/(\log 2n)^{1/3}$ and $\exp((\frac{1}{2}\log 2-o(1))\log n/\log\log n)$ bounds are Chen–Korsky (2026) and Shin (2026).

### Status
Partial result on Erdős Problem #711 (Part (i) stays open). Drafted with Google Gemini in Antigravity at Daniel Seijo's request and verified with Python scripts; not reviewed by a human mathematician.
