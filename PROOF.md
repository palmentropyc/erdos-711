# Erdős Problem #711: Prime-Quotient Upper Bounds at Sub-Logarithmic, Logarithmic, and Polylogarithmic Heights, and the $1/e$ Smooth-Obstruction Ceiling

## 1. Statement and Conventions

For positive integers $n \ge 1$ and integers $m \ge 0$, let $f(n, m)$ be the least integer $L \ge 1$ such that the open interval $(m, m + L)$ contains pairwise distinct integers $a_1, \dots, a_n$ satisfying $i \mid a_i$ for all $1 \le i \le n$. Equivalently, in the half-open convention $f_{\mathrm{cl}}(n, m)$ of Erdős–Pomerance (1980), van Doorn (2026), and Kominers (2026) — the least $h \ge 0$ such that $(m, m + h]$ contains such $a_1, \dots, a_n$ — one has the exact identity
$$
f(n, m) = f_{\mathrm{cl}}(n, m) + 1.
$$
Set $F(n) := \max_{m \ge 0} f_{\mathrm{cl}}(n, m) = \max_{m \ge 0} f(n, m) - 1$. Periodicity modulo $\operatorname{lcm}(1, \dots, n)$ ensures that $F(n)$ is finite and attained.

**Erdős Problem #711** consists of two questions from Erdős–Pomerance (1980) and Erdős (1992):
1. *(Open)* Prove that $F(n) \le n^{1 + o(1)}$.
2. *(Solved)* Prove that $\max_m (f(n, m) - f(n, n)) \to \infty$ as $n \to \infty$.

Throughout this document, $\log$ denotes the natural logarithm, $p$ always ranges over primes, $\pi(x) = \sum_{p \le x} 1$, $\vartheta(x) = \sum_{p \le x} \log p$, $P^+(k)$ is the largest prime factor of $k \ge 2$ (with $P^+(1) = 1$), and
$$
\Psi(x, y) := \bigl|\{k \in \mathbb{N} : k \le x,\; P^+(k) \le y\}\bigr|
$$
counts $y$-smooth integers up to $x$. All theorems below are proved by hand; the open Part (i) of Problem #711 ($F(n) \le n^{1+o(1)}$ for arbitrary $m$) remains open.

---

## 2. What Was Known

- **Erdős and Pomerance (1980)** established $F(n) \ll n^{3/2}$ and $(2/\sqrt{e} + o(1)) n\sqrt{\log n / \log\log n} < f(n, n) < (2 + o(1)) n\sqrt{\log n}$, and showed via a divisor-valence argument that $f(n, m) \le n^{1+o(1)}$ for almost all $m \bmod \operatorname{lcm}(1, \dots, n)$.
- **W. van Doorn (2026, `arXiv:2601.16972`)** settled Part (ii) by proving $\max_m (f(n, m) - f(n, n)) > 0.36\, n \log n / \log\log n$ for all sufficiently large $n$.
- **S. D. Kominers (2026, `arXiv:2607.10431`)** deployed the Erdős–Pomerance smooth-number obstruction
  $$
  \Psi(n, y) - \Psi(E/y, y) > \Psi(E, y) - \Psi(m, y) \implies f_{\mathrm{cl}}(n, m) > E - m \tag{2.1}
  $$
  at starting points $m = \lfloor a n \log n \rfloor$ with $y = d \log n$ ($0 < a < b < d$), using Hildebrand–Tenenbaum's local saddle-point estimates to prove
  $$
  \liminf_{n \to \infty} \frac{F(n) - f(n, n)}{n \log n} \ge \frac{1}{e} \approx 0.367879\dots
  $$
  and, for each fixed $a > 0$, $f(n, \lfloor a n \log n \rfloor) \ge (h_{\mathrm{Kom}}(a) - o(1)) n \log n$, where
  $$
  h_{\mathrm{Kom}}(a) := \sup_{d > a} \left(a^{\frac{1+d}{2+d}} d^{\frac{1}{2+d}} - a\right).
  $$
  In Section 6.3 (Proposition 6.2), Kominers adapted Erdős–Pomerance's divisor-valence bound to every polynomial height $m \le n^C$, proving
  $$
  \max_{0 \le m \le n^C} f(n, m) \le n \exp\!\left((G(C) + 1)\frac{\log n}{\log\log n}\right) = n^{1+o(1)},
  $$
  where $G(\tau) = \log(1+\tau) + \tau\log(1 + 1/\tau)$. Kominers also proved (Remark 5.2) that $1/e$ is the supremum within their fixed three-parameter family $(d, a, b)$ and explicitly highlighted as a tractable intermediate goal (p. 17): *"to establish the $1/e$ ceiling over a broader class of smooth-type certificates."*
- **K. Chen and S. Korsky (2026, `arXiv:2607.26450v2`)** proved the global upper bound $F(n) \le n^{4/3} \exp(O(\log n/\log\log n))$, the prime upper bound $h_{\mathbb{P}}(n) \ll n^{4/3}/(\log n)^{1/3}$, and the super-polylogarithmic lower bound $F(n) \ge h_{\mathbb{P}}(n) \ge n \exp((\frac{1}{2}\log 2 - o(1)) \log n/\log\log n)$ (using huge CRT starting points $m$ of order $\exp(n^{1-o(1)})$).
- **L. Shin (`La5u/erdos-711`, Dec 2026)** and **T. Montero Canete (`mocca95/erdos-711-distinct-multiples`, Dec 2026)** improved the global bound to $F(n) \ll n^{4/3}/(\log 2n)^{1/3}$, proved $f(n, m) \le n^{1+o(1)}$ for $m \le \exp(n^{o(1)})$, lowered the moderate-start exponent for $m \le \exp(n^\xi)$ ($\xi < 1/3$) to $1 + \max(\xi, 1/(5-\alpha)) + o(1)$, and studied prime-to-general exponent transfer and lower-bound refinements.

Notice two striking gaps left open by this literature:
1. Even at logarithmic and polylogarithmic starting points $m \asymp n \log n$ or $m \le n (\log n)^A$, the best upper bound in print (Kominers Proposition 6.2) was super-polylogarithmic, $n \exp(O(\log n / \log\log n))$, leaving an unbounded multiplicative gap above Kominers's $(1/e - o(1)) n \log n$ lower bound.
2. Kominers's $1/e$ ceiling for smooth-number obstructions (2.1) was proved only within the fixed-parameter family $y = d \log n$, $m \sim a n \log n$, $E \sim b n \log n$ with unweighted smooth counts; it was left open whether allowing arbitrary $m < E$, super-logarithmic smoothness thresholds $y \gg \log n$, or weighted smooth certificates (analogous to the weighted obstructions that beat unweighted smooth bounds by $\sqrt{\log\log n}$ at $m = n$ in Erdős Problem #710) could surpass $1/e$.

---

## 3. Main Results

We close both gaps via four theorems proved completely by hand.

### Theorem 1 (Prime-Quotient Upper Bound at Logarithmic and Sub-Logarithmic Heights)
For every real $a > 0$, let $h^*(a) \in (0, 1)$ be the unique positive solution of
$$
\int_a^{a + h^*(a)} \frac{ds}{s \log(1 + 1/s)} = 1. \tag{3.1}
$$
Then $h^* : (0, \infty) \to (0, 1)$ is strictly increasing, satisfies $h^*(a) = a^{1/e}(1 + o(1))$ as $a \to 0^+$ and $h^*(a) = 1 - \frac{1}{2a} + O(a^{-2})$ as $a \to \infty$, and for every fixed $a > 0$, uniformly over all integers $0 \le m \le a n \log n$:
$$
f(n, m) \le \bigl(h^*(a) + o_a(1)\bigr)\, n \log n \qquad (n \to \infty). \tag{3.2}
$$
In fact, the matching $a_1, \dots, a_n \in (m, m + (h^*(a) + o_a(1)) n \log n]$ can be chosen so that $a_i / i$ is **prime** for every $1 \le i \le n$.

**Corollary 1.1 (Exact Order at Logarithmic Heights).** Combining Theorem 1 with Kominers's lower bound (2026, Proposition 4.1), for every fixed $a > 0$,
$$
\bigl(h_{\mathrm{Kom}}(a) - o(1)\bigr) n \log n \le f(n, \lfloor a n \log n \rfloor) \le \bigl(h^*(a) + o(1)\bigr) n \log n,
$$
with explicit ratio $h^*(a)/h_{\mathrm{Kom}}(a) \to e = 2.71828\dots$ as $a \to \infty$ (for all sufficiently large $n$: at $a = 0.4$, $0.20108 \le f(n, \lfloor 0.4 n\log n\rfloor)/(n\log n) \le 0.60952$; at $a = 1$, $0.26052 \le \cdot \le 0.74720$).

**Corollary 1.2 (Sub-Logarithmic Heights).** Let $M = M(n) \ge 1$ satisfy $M(n) = o(\log n)$ as $n \to \infty$. Then uniformly over all $0 \le m \le n M$,
$$
f(n, m) \le n (\log n)\left(\frac{M}{\log n}\right)^{1/e - o(1)} = o(n \log n). \tag{3.3}
$$
In particular, for every fixed $\beta \in [0, 1)$, $\max_{0 \le m \le n (\log n)^\beta} f(n, m) \le n (\log n)^{1 - (1 - \beta)/e + o(1)}$.

---

### Theorem 2 (Polylogarithmic and Sub-Polynomial Heights via Short-Interval Primes)
For every integer $n \ge 2$, $m \ge 0$, and $H \ge 1$ with $E := m + H \ge 2$:

- **(a) Exact Prime-Quotient Hall Criterion (Lemma 4.1).** If
  $$
  \min_{1 \le i \le n} \Bigl(\vartheta\!\left(\frac{m + H}{i}\right) - \vartheta\!\left(\frac{m}{i}\right)\Bigr) \ge \log(m + H), \tag{3.4}
  $$
  then $(m, m + H]$ contains pairwise distinct $a_1, \dots, a_n$ with $a_i / i$ prime for all $1 \le i \le n$, hence $f(n, m) \le H + 1$.
- **(b) Huxley Regime.** For every fixed $\theta \in (7/12, 1)$ and $\varepsilon > 0$, there exist $C_{\theta, \varepsilon} > 0$ and $n_0(\theta, \varepsilon)$ such that for all $n \ge n_0(\theta, \varepsilon)$ and all integers $m \ge 0$,
  $$
  f(n, m) \le (1 + \varepsilon)\, n \max\!\left\{\log(m + n \log n + 2),\; C_{\theta, \varepsilon} \left(\frac{m}{n}\right)^\theta\right\} + 1. \tag{3.5}
  $$
  In particular, for every fixed $\gamma \in (1, 12/7)$ ($\frac{12}{7} = 1.71428\dots$),
  $$
  \left(\frac{1}{e} - o(1)\right) n \log n \le \max_{0 \le m \le n (\log n)^\gamma} f(n, m) \le (1 + o(1))\, n \log n. \tag{3.6}
  $$
- **(c) Baker–Harman–Pintz Regime.** Using Baker–Harman–Pintz (2001) ($\theta_0 = 0.525$, constant $9/100$), for every fixed $\gamma \in [1, 40/21)$ ($\frac{40}{21} = 1.90476\dots$),
  $$
  \max_{0 \le m \le n (\log n)^\gamma} f(n, m) \le \left(\frac{100}{9} + o(1)\right) n \log n,
  $$
  and uniformly over all $n \ge 2$ and $m \ge 0$,
  $$
  f(n, m) \ll n \log(m + n \log n + 2) + n \left(\frac{m}{n}\right)^{0.525}. \tag{3.7}
  $$
  Consequently, for every fixed polylogarithmic height $A > 0$, $\max_{0 \le m \le n (\log n)^A} f(n, m) \ll_A n (\log n)^{\max(1,\, 0.525 A)}$ (improving Kominers's Proposition 6.2 exponentially in $\log\log n$), and $f(n, m) = o(n^{4/3}/(\log n)^{1/3})$ uniformly for $0 \le m \le n^{1.634}$.

---

### Theorem 3 (Unconditional $1/e$ Ceiling for All Unweighted Smooth-Number Obstructions up to $y = o((\log n)^2/\log\log n)$)
Let $Y(n)$ be any positive function satisfying $Y(n) = o\bigl((\log n)^2 / \log\log n\bigr)$ as $n \to \infty$. For each $n \ge 3$ and $y \ge 2$, let $\alpha(n, y) > 0$ be the unique solution of the saddle-point equation
$$
\sum_{p \le y} \frac{\log p}{p^{\alpha(n, y)} - 1} = \log n. \tag{3.8}
$$
Then uniformly over all real $1 < y \le Y(n)$ and all real $1 \le m < E$ satisfying the Erdős–Pomerance–Kominers smooth-number obstruction (2.1),
$$
\frac{E - m}{n \log n} \le \frac{1}{e} + o(1) \qquad (n \to \infty). \tag{3.9}
$$
More sharply, whenever $y \in \bigl((\frac{1}{e} + \delta) \log n,\; Y(n)\bigr]$ (for any fixed $\delta > 0$) and (2.1) holds, one has $\alpha(n, y) \in (0, 1/2)$ for all large $n$ and
$$
\frac{E - m}{n \log n} \le \bigl(1 - \alpha(n, y)\bigr)^{1 / \alpha(n, y)} + o(1) < \frac{1}{e} + o(1). \tag{3.10}
$$
In particular, at any super-logarithmic smoothness scale $y = (\log n)^\gamma$ with $\gamma \in (1, 2)$, $\alpha(n, y) = 1 - \frac{1}{\gamma} + o(1)$ and the smooth-obstruction ceiling drops strictly below $1/e$ to $(1/\gamma)^{\gamma / (\gamma - 1)}$ (e.g., $8/27 = 0.29629\dots$ at $\gamma = 3/2$).

---

### Theorem 4 (Exact $1/e$ Variational Ceiling for Weighted Smooth-Type Certificates)
Let $\phi : (0, \infty) \to [0, \infty)$ be any non-increasing measurable function with $\phi(0^+) := \lim_{u \to 0^+} \phi(u) < \infty$ and $0 < \int_0^\infty \phi(u)\, du < \infty$ (modeling the prime-weight profile $\rho(p) = \phi(p / \log n)$ of an arbitrary non-increasing completely multiplicative weight). Define its saddle-point scale factor
$$
L(\phi) := \inf\left\{\, L > \phi(0^+) \;:\; \int_0^\infty \frac{\phi(u)}{L - \phi(u)}\, du \le 1 \,\right\}. \tag{3.11}
$$
Then:
1. $L(\phi) \in [\phi(0^+), \infty)$ is finite and satisfies the strict lower bound $L(\phi) > \int_0^\infty \phi(u)\, du$.
2. For every $s > 0$, putting $I_\phi(s) := \int_s^\infty \frac{\phi(w)}{w}\, dw$,
   $$
   \frac{s\, I_\phi(s)}{L(\phi)} < \frac{1}{e}. \tag{3.12}
   $$
3. For any $0 < a < b$ and any measurable $u : (0, 1] \to [0, \infty)$ and $v : [a, b] \to [0, \infty)$ satisfying the prime-quotient edge constraint
   $$
   u(t) \le \phi(s / t)\, v(s) \qquad \text{for all } t \in (0, 1],\; s \in [a, b]
   $$
   together with the weighted Hall obstruction inequality
   $$
   \int_0^1 u(t)\,\frac{dt}{t} > L(\phi) \int_a^b v(s)\,\frac{ds}{s}, \tag{3.13}
   $$
   one necessarily has the strict inequality
   $$
   b - a < \frac{1}{e}. \tag{3.14}
   $$
4. *(Tightness and necessity of monotonicity.)* The constant $1/e$ is sharp: the unweighted step weights $\phi_d = \mathbf{1}_{(0, d]}$ achieve $b - a \to 1/e$ as $d \to \infty$ (recovering Kominers's family). Conversely, without the non-increasing assumption, (3.12) fails dramatically: for $\phi = \mathbf{1}_{[100, 110]}$, $L(\phi) = 11$ and $100\, I_\phi(100) / L(\phi) = \frac{100}{11} \log(1.1) = 0.866456\dots > 1/e$.

*Remark (Contrast with Erdős Problem #710).* At the diagonal $m = n$, passing from unweighted smooth obstructions (ceiling $\frac{2}{\sqrt{e}} n \sqrt{\log n / \log\log n}$) to non-increasing completely multiplicative weighted obstructions gains a factor $\sqrt{\log\log n}$ and reaches $\frac{\sqrt{2}}{e} n \sqrt{\log n}$. Theorem 4 shows that at height $m \asymp n \log n$, no non-increasing completely multiplicative prime weight $\phi(p/\log n)$ and no source/target profile pair $(u, v)$ can improve upon the unweighted smooth-number ceiling $1/e$.

---

## 4. Proofs

### 4.1 Fractional Hall's Theorem and Lemma 4.1 (Proof of Theorem 2(a))

**Lemma 4.1 (Fractional Hall Matching).** *Let $G = (A, B, E_G)$ be a finite bipartite graph and let $w : E_G \to [0, \infty)$ be edge weights. Suppose there exist constants $\lambda > 0$ and $\mu > 0$ with $\lambda \ge \mu$ such that*
$$
\sum_{k : (i, k) \in E_G} w(i, k) \ge \lambda \quad (\forall i \in A), \qquad \sum_{i : (i, k) \in E_G} w(i, k) \le \mu \quad (\forall k \in B).
$$
*Then $G$ admits a matching saturating $A$.*

*Proof.* For any subset $S \subseteq A$, let $\Gamma(S) \subseteq B$ be its neighborhood in $G$. Double-counting edge weights between $S$ and $\Gamma(S)$ gives
$$
\lambda |S| \le \sum_{i \in S} \sum_{k \in \Gamma(S)} w(i, k) = \sum_{k \in \Gamma(S)} \sum_{i \in S} w(i, k) \le \sum_{k \in \Gamma(S)} \mu = \mu |\Gamma(S)|.
$$
Since $\lambda \ge \mu > 0$, $|\Gamma(S)| \ge (\lambda / \mu) |S| \ge |S|$ for every $S \subseteq A$. By Hall's marriage theorem, $G$ has a matching saturating $A$. $\square$

*Proof of Theorem 2(a).* Take $A = \{1, \dots, n\}$, $B = (m, m + H] \cap \mathbb{Z}$, and let $E_G$ consist of all **prime-quotient edges** $(i, k)$ with $k = i p$ for some prime $p$. Set $E := m + H$ and define $w(i, i p) := (\log p) / \log E$.
- For every $k \in B$, the primes $p$ such that $(k/p, k) \in E_G$ are distinct prime divisors of $k$, so $\prod_{p \mid k} p \mid k$ implies
  $$
  \sum_{i : (i, k) \in E_G} w(i, k) = \frac{1}{\log E} \sum_{\substack{p \mid k \\ k/p \le n}} \log p \le \frac{1}{\log E} \sum_{p \mid k} \log p \le \frac{\log k}{\log E} \le 1.
  $$
- For every $i \in A$, the primes $p$ with $m < i p \le E$ are precisely those in $(m/i, E/i]$, so
  $$
  \sum_{k : (i, k) \in E_G} w(i, k) = \frac{\vartheta(E/i) - \vartheta(m/i)}{\log E} \ge 1
  $$
  by hypothesis (3.4).

Applying Lemma 4.1 with $\lambda = \mu = 1$ yields a matching $i \mapsto a_i \in (m, m + H]$ in $G$ with $a_i / i$ prime for all $1 \le i \le n$. In particular $i \mid a_i$, and since $(m, m + H] \subset (m, m + H + 1)$, we obtain $f(n, m) \le H + 1$. $\square$

---

### 4.2 Proof of Theorem 1 and Corollaries 1.1–1.2

We first prove a discrete rearrangement lemma that tightly bounds the in-flow of our weighted prime-quotient graph.

**Lemma 4.2 (Discrete Bathtub Bound).** *Let $k \ge 2$ be an integer and $x > 0$ be real. Let $P_k := \{p \text{ prime} : p \mid k,\; p \ge x\}$. Let $q_1 < q_2 < \cdots < q_r$ be the smallest consecutive primes $\ge x$ such that $\sum_{j=1}^r \log q_j \ge \log k$ (so $r \ge 1$ and $\sum_{j=1}^{r-1} \log q_j < \log k$, with the empty sum $0$). Then*
$$
\sum_{p \in P_k} \frac{\log p}{p} \le \sum_{j=1}^r \frac{\log q_j}{q_j}. \tag{4.1}
$$

*Proof.* Put $Q := \{q_1, \dots, q_r\}$, $A := P_k \cap Q$, $B := P_k \setminus Q$, and $C := Q \setminus P_k$. Since $Q$ consists of the $r$ smallest primes $\ge x$, every $p \in B$ satisfies $p > q_r$ (so $1/p < 1/q_r$), whereas every $q \in C$ satisfies $q \le q_r$ (so $1/q \ge 1/q_r$). Because $\prod_{p \in P_k} p \mid k$,
$$
\sum_{p \in A} \log p + \sum_{p \in B} \log p = \sum_{p \in P_k} \log p \le \log k \le \sum_{j=1}^r \log q_j = \sum_{p \in A} \log p + \sum_{q \in C} \log q,
$$
and therefore $\sum_{p \in B} \log p \le \sum_{q \in C} \log q$. Consequently,
$$
\sum_{p \in B} \frac{\log p}{p} \le \frac{1}{q_r} \sum_{p \in B} \log p \le \frac{1}{q_r} \sum_{q \in C} \log q \le \sum_{q \in C} \frac{\log q}{q}.
$$
Adding $\sum_{p \in A} \frac{\log p}{p}$ to both sides gives (4.1). $\square$

**Lemma 4.3 (Properties of $h^*(a)$).** *Define $\varphi(s) := \bigl(s \log(1 + 1/s)\bigr)^{-1}$ for $s > 0$. Then:*
1. *$\varphi$ is strictly decreasing and satisfies $\varphi(s) > 1$ for all $s > 0$.*
2. *For every $a > 0$, there is a unique $h^*(a) \in (0, 1)$ solving $\int_a^{a + h^*(a)} \varphi(s)\, ds = 1$, and $h^*$ is strictly increasing on $(0, \infty)$.*
3. *As $a \to 0^+$, $h^*(a) = a^{1/e}(1 + o(1))$. As $a \to \infty$, $h^*(a) = 1 - \frac{1}{2a} + O(a^{-2})$.*

*Proof.*
1. Put $u = 1/s > 0$. The function $g(u) := u^{-1}\log(1 + u)$ satisfies $g'(u) = u^{-2}\bigl(\frac{u}{1+u} - \log(1+u)\bigr) < 0$ because $\log(1+u) > \frac{u}{1+u}$ for all $u > 0$. Thus $s \log(1 + 1/s) = g(1/s)$ is strictly increasing in $s$, and $\log(1 + u) < u$ gives $g(u) < 1$, so $\varphi(s) = 1/g(1/s) > 1$ and $\varphi$ is strictly decreasing.
2. Since $\varphi > 1$ is continuous, $h \mapsto \int_a^{a+h} \varphi(s)\,ds$ increases strictly from $0$ at $h = 0$ to $> 1$ at $h = 1$, giving a unique $h^*(a) \in (0, 1)$. By the implicit function theorem, $(h^*)'(a) = \varphi(a)/\varphi(a + h^*(a)) - 1 > 0$.
3. For $a \to 0^+$, set $b = a + h^*(a)$. Since $\int_0^{b_0} \frac{ds}{s\log(1+1/s)} = \infty$ for every $b_0 > 0$, we must have $b \to 0^+$ as $a \to 0^+$. On $(0, b]$, $\log(1 + 1/s) = \log(1/s) + \log(1 + s)$ with $0 < \log(1+s) \le s$, so
   $$
   \frac{1}{s \log(1/s)} - \frac{1}{(\log(1/s))^2} \le \varphi(s) \le \frac{1}{s \log(1/s)}.
   $$
   Integrating over $[a, b]$ and noting $\int_0^b \frac{ds}{(\log(1/s))^2} = O\bigl(b / (\log(1/b))^2\bigr) = o(1)$ yields
   $$
   1 = \log\!\left(\frac{\log(1/a)}{\log(1/b)}\right) + O\!\left(\frac{b}{(\log(1/b))^2}\right).
   $$
   Hence $\log(1/b) = e^{-1}\log(1/a) + O\bigl(b / \log(1/b)\bigr)$, so $b = a^{1/e}(1 + o(1))$ and $h^*(a) = b - a = a^{1/e}(1 + o(1))$.
   For $a \to \infty$, $\log(1 + 1/s) = s^{-1} - \frac{1}{2} s^{-2} + O(s^{-3})$, hence $\varphi(s) = 1 + \frac{1}{2s} + O(s^{-2})$. Integrating over $[a, a + h^*(a)]$ gives $1 = h^*(a) + \frac{1}{2} \log\bigl(1 + h^*(a)/a\bigr) + O(a^{-2}) = h^*(a) + \frac{h^*(a)}{2a} + O(a^{-2})$, whence $h^*(a) = 1 - \frac{1}{2a} + O(a^{-2})$. $\square$

**Lemma 4.4 (Prime Reciprocal Sum from Plain PNT).** *Let $S(t) := \sum_{p \le t} \frac{\log p}{p}$ for $t \ge 1$. Then:*
1. *(Mertens's first theorem)* $S(t) = \log t + r_M(t)$ with $|r_M(t)| \le C_M$ for all $t \ge 1$.
2. *(From PNT $\vartheta(t) = t + o(t)$)* *For every fixed $M_1 > 1$, uniformly over all $X \to \infty$ and all $Y \in [X, M_1 X]$,*
   $$
   S(Y) - S(X) = \log\!\left(\frac{Y}{X}\right) + o_{M_1}(1).
   $$
   *More generally, for any $C^1$ monotone function $f : [X, Y] \to [0, \infty)$ with $1 \le Y/X \le M_1$,*
   $$
   \sum_{X < p \le Y} f(p)\,\frac{\log p}{p} = \int_X^Y f(t)\,\frac{dt}{t} + O\!\left(\bigl(f(X) + f(Y)\bigr)\,\varepsilon(X) \log(2 M_1)\right),
   $$
   *where $\varepsilon(X) := \sup_{t \ge X} |\vartheta(t) - t|/t \to 0$ as $X \to \infty$.*

*Proof.* Part (1) is classical (Mertens 1874; note $S(1) = 0 = \log 1$). For Part (2), write $E(t) := \vartheta(t) - t$, so $|E(t)| \le \varepsilon(X) t$ for all $t \ge X$. By Stieltjes integration by parts,
$$
\sum_{X < p \le Y} f(p)\,\frac{\log p}{p} = \int_X^Y \frac{f(t)}{t}\, d\vartheta(t) = \int_X^Y \frac{f(t)}{t}\, dt + \left[\frac{f(t)}{t} E(t)\right]_X^Y - \int_X^Y E(t)\, d\!\left(\frac{f(t)}{t}\right).
$$
Since $|E(t)| \le \varepsilon(X) t$ on $[X, Y]$, the boundary terms have absolute value at most $(f(X) + f(Y))\varepsilon(X)$, and since $f$ is monotone and nonnegative,
$$
\left|\int_X^Y E(t)\, d\!\left(\frac{f(t)}{t}\right)\right| \le \varepsilon(X) \int_X^Y \left(t \frac{|f'(t)|}{t} + t \frac{f(t)}{t^2}\right) dt \le \varepsilon(X)\Bigl(|f(Y) - f(X)| + \max(f(X), f(Y))\log M_1\Bigr),
$$
giving the stated bound. Setting $f \equiv 1$ gives $S(Y) - S(X) = \log(Y/X) + O(\varepsilon(X)(1 + \log M_1))$. $\square$

*Proof of Theorem 1.* Fix $a > 0$ and $\varepsilon \in (0, 1/4)$. Choose $\delta \in (0, a)$ so small that
$$
\delta + h^*(\delta) + \frac{\varepsilon}{2} < h^*(a) + \varepsilon,
$$
which is possible by Lemma 4.3(3) since $\delta + h^*(\delta) \to 0$ as $\delta \to 0^+$. Set $h := h^*(a) + \varepsilon$.

First suppose $m$ is an integer with $\delta n \log n \le m \le a n \log n$. Put $a_n := m / (n \log n) \in [\delta, a]$, $E := m + \lfloor h n \log n \rfloor$, and $b_n := E / (n \log n) = a_n + h + O(1/(n\log n))$. Because $\varphi$ is strictly decreasing (Lemma 4.3(1)),
$$
\int_{a_n}^{a_n + h} \varphi(s)\, ds \ge \int_a^{a + h^*(a) + \varepsilon} \varphi(s)\, ds = 1 + 2\eta
$$
for a constant $\eta = \eta(a, \varepsilon) > 0$ independent of $m$ and $n$.

Consider the prime-quotient bipartite graph $G$ between $A = \{1, \dots, n\}$ and $B = (m, E] \cap \mathbb{Z}$, with edge weights
$$
w(i, i p) := \frac{1}{\log\!\left(1 + \frac{n \log n}{i p}\right)}\,\frac{\log p}{p} = \frac{\log p}{p} \cdot \frac{s}{\varphi(s)^{-1}/s} = g\!\left(\frac{i p}{n \log n}\right)\frac{\log p}{p},
$$
where $g(s) := \bigl(\log(1 + 1/s)\bigr)^{-1} = s\,\varphi(s)$ is smooth, positive, and strictly increasing on $(0, \infty)$.

- **Left-vertex out-flow ($1 \le i \le n$).** Set $X_i := m/i$ and $Y_i := E/i$. Since $i \le n$ and $m \ge \delta n \log n$,
  $$
  X_i \ge \delta \log n \to \infty \quad \text{and} \quad 1 < \frac{Y_i}{X_i} = \frac{b_n}{a_n} \le \frac{a + h}{\delta} =: M_1
  $$
  uniformly over all $1 \le i \le n$ and all $m \in [\delta n \log n, a n \log n]$. Applying Lemma 4.4(2) with the increasing function $f_i(t) := g\bigl(i t / (n \log n)\bigr)$ on $[X_i, Y_i]$ (whose values lie in $[g(\delta), g(a + h)]$) gives, uniformly in $i$ and $m$,
  $$
  \sum_{k : (i, k) \in E_G} w(i, k) = \int_{X_i}^{Y_i} g\!\left(\frac{i t}{n \log n}\right)\frac{dt}{t} + O_{a, \delta, \varepsilon}\bigl(\varepsilon(\delta \log n)\bigr).
  $$
  Substituting $s = i t / (n \log n)$ (so $dt/t = ds/s$ and $g(s)/s = \varphi(s)$) turns the integral into
  $$
  \int_{a_n}^{b_n} \varphi(s)\, ds = \int_{a_n}^{a_n + h} \varphi(s)\, ds + O\!\left(\frac{1}{n\log n}\right) \ge 1 + 2\eta - o(1) \ge 1 + \eta
  $$
  for all $n \ge n_1(a, \varepsilon)$.

- **Right-vertex in-flow ($k \in (m, E]$).** Fix $k \in (m, E]$ and put $s := k / (n \log n) \in [a_n, b_n] \subseteq [\delta, a + h]$ and $x := k / n = s \log n \ge \delta \log n$. Every edge $(i, k) \in E_G$ corresponds to a prime $p \mid k$ with $i = k/p \le n$, i.e., $p \ge x$. Thus
  $$
  \sum_{i : (i, k) \in E_G} w(i, k) = \frac{1}{\log(1 + 1/s)} \sum_{\substack{p \mid k \\ p \ge x}} \frac{\log p}{p}.
  $$
  By Lemma 4.2, $\sum_{p \mid k,\, p \ge x} \frac{\log p}{p} \le \sum_{j=1}^r \frac{\log q_j}{q_j}$, where $q_1 < \cdots < q_r$ are the consecutive primes $\ge x$ with $\sum_{j=1}^{r-1} \log q_j < \log k \le \sum_{j=1}^r \log q_j$. Set $X := x - 1/2$ (so every prime $p \ge x$ satisfies $p > X$, and $X \sim x \ge \delta \log n$). If $r = 1$, then $q_1 = (1 + o(1)) x$ by PNT, so $\log q_1 / q_1 = o(1)$. For $r \ge 2$, since $\log k \le \log E = \log n + \log\log n + \log(a + h)$, we have
  $$
  \vartheta(q_{r-1}) - \vartheta(X) < \log n + \log\log n + O_{a, \varepsilon}(1).
  $$
  By the Prime Number Theorem $\vartheta(t) = (1 + o(1)) t$ and $X \sim x \ge \delta \log n \to \infty$, it follows that $q_{r-1} - X \le (1 + o(1)) \log n$, and since $q_r = (1 + o(1)) q_{r-1}$,
  $$
  q_r \le x + (1 + o(1)) \log n = (s + 1 + o(1)) \log n,
  $$
  uniformly over $k \in (m, E]$. Applying Lemma 4.4(2) on $[X, q_r]$ (with $q_r / X \le 1 + 1/\delta + o(1)$ bounded) yields
  $$
  \sum_{j=1}^r \frac{\log q_j}{q_j} \le \log\!\left(\frac{q_r}{x}\right) + o(1) \le \log\!\left(1 + \frac{1}{s}\right) + o(1).
  $$
  Since $\log(1 + 1/s) \ge \log(1 + 1/(a + h)) > 0$ is bounded below, dividing by $\log(1 + 1/s)$ gives
  $$
  \sum_{i : (i, k) \in E_G} w(i, k) \le 1 + o_{a, \delta, \varepsilon}(1) \le 1 + \frac{\eta}{2}
  $$
  uniformly over all $k \in (m, E]$ for all $n \ge n_2(a, \varepsilon)$.

By Lemma 4.1 (with $\lambda = 1 + \eta > 1 + \eta/2 = \mu$), $G$ has a matching saturating $\{1, \dots, n\}$, so $f(n, m) \le E - m + 1 \le (h^*(a) + \varepsilon) n \log n + 1$ uniformly for all $\delta n \log n \le m \le a n \log n$.

Finally, suppose $0 \le m < \delta n \log n$. Set $m' := \lfloor \delta n \log n \rfloor \ge m$. Applying the case just proved to $m'$ (with $a$ replaced by $\delta$ and $\varepsilon$ replaced by $\varepsilon/2$), the sub-interval $\bigl(m',\; m' + \lfloor (h^*(\delta) + \varepsilon/2) n \log n \rfloor\bigr]$ admits a prime-quotient matching of $\{1, \dots, n\}$ for all large $n$. By our choice of $\delta$,
$$
m' + \lfloor (h^*(\delta) + \varepsilon/2) n \log n \rfloor \le m + \bigl(\delta + h^*(\delta) + \varepsilon/2\bigr) n \log n < m + \bigl(h^*(a) + \varepsilon\bigr) n \log n.
$$
Hence the same prime-quotient matching lies inside $\bigl(m,\; m + \lfloor (h^*(a) + \varepsilon) n \log n \rfloor\bigr]$. Since $\varepsilon > 0$ was arbitrary, (3.2) follows uniformly over all $0 \le m \le a n \log n$. $\square$

*Proof of Corollary 1.1.* Immediate from Theorem 1 and Kominers (2026, Proposition 4.1). As $a \to \infty$, Lemma 4.3(3) gives $h^*(a) \to 1$; meanwhile Kominers's lower bound at $d = e a$ gives $h_{\mathrm{Kom}}(a) \ge a(e^{1/(2 + ea)} - 1) \ge a/(2 + ea) \to 1/e$, while Kominers Remark 5.2 / Lemma 5.1 gives $h_{\mathrm{Kom}}(a) \le 1/e$, so $h_{\mathrm{Kom}}(a) \to 1/e$ and $h^*(a)/h_{\mathrm{Kom}}(a) \to e$. $\square$

*Proof of Corollary 1.2.* Fix $\varepsilon \in (0, 1/(2e))$ and put $\theta := \frac{1}{e} - \varepsilon \in (0, 1/e)$. Let $M = M(n) \ge 1$ satisfy $M = o(\log n)$, and let $0 \le m \le n M$. Put $m_1 := \lceil n M \rceil \ge m$ and
$$
E := \left\lfloor n (\log n) \left(\frac{M}{\log n}\right)^\theta \right\rfloor.
$$
Then $a_n := m_1 / (n \log n) \sim M / \log n \to 0$, $b_n := E / (n \log n) \sim (M / \log n)^\theta \to 0$, and $a_n / b_n \to 0$, so $m \le m_1 < E$ for all sufficiently large $n$. Consider the same prime-quotient weighted graph $G$ on $\{1, \dots, n\} \times (m_1, E]$ with $w(i, ip) = g\bigl(ip/(n\log n)\bigr) \frac{\log p}{p}$.

- **Left-vertex out-flow ($1 \le i \le n$).** Here $X_i := m_1/i \ge M \ge 1$ and $Y_i := E/i > X_i$. Using Mertens's first theorem $S(t) = \log t + r_M(t)$ with $|r_M(t)| \le C_M$ for all $t \ge 1$ (Lemma 4.4(1)) and Stieltjes integration by parts with the increasing function $f_i(t) = g\bigl(it/(n\log n)\bigr)$:
  $$
  \sum_{X_i < p \le Y_i} f_i(p)\,\frac{\log p}{p} = \int_{X_i}^{Y_i} f_i(t)\,\frac{dt}{t} + \bigl[f_i(t) r_M(t)\bigr]_{X_i}^{Y_i} - \int_{X_i}^{Y_i} f_i'(t) r_M(t)\, dt.
  $$
  Because $f_i$ is nonnegative and increasing, the error is bounded in magnitude by $2 C_M f_i(Y_i) = 2 C_M g(b_n) = 2 C_M / \log(1 + 1/b_n) = o(1)$ uniformly in $i$. The main integral is
  $$
  \int_{a_n}^{b_n} \frac{ds}{s \log(1 + 1/s)} \ge \frac{1}{1 + b_n} \int_{a_n}^{b_n} \frac{ds}{s \log(1/s)} = \frac{1}{1 + b_n} \log\!\left(\frac{\log(1/a_n)}{\log(1/b_n)}\right) \longrightarrow \log\!\left(\frac{1}{\theta}\right) = 1 + \log\!\left(\frac{1}{1 - e\varepsilon}\right) > 1.
  $$
- **Right-vertex in-flow ($k \in (m_1, E]$).** Put $s = k/(n\log n) \in (a_n, b_n]$ and $x = k/n > m_1/n \ge 1$. By Lemma 4.2, $\sum_{p \mid k,\, p \ge x} \frac{\log p}{p} \le \sum_{j=1}^r \frac{\log q_j}{q_j}$ with $\vartheta(q_{r-1}) - \vartheta(x^-) < \log k \le \log n + \log\log n$. By PNT, $q_r \le x + (1 + o(1)) \log n = (s + 1 + o(1)) \log n$. Applying Mertens's first theorem (Lemma 4.4(1)) on $[x^-, q_r]$ (valid since $x > 1$):
  $$
  \sum_{j=1}^r \frac{\log q_j}{q_j} \le \log\!\left(\frac{q_r}{x}\right) + 2 C_M \le \log\!\left(1 + \frac{1}{s}\right) + O(1).
  $$
  Since $s \le b_n \to 0$, we have $\log(1 + 1/s) \ge \log(1/b_n) \to \infty$, so dividing by $\log(1 + 1/s)$ yields $\sum_{i : (i, k) \in E_G} w(i, k) \le 1 + o(1)$ uniformly in $k \in (m_1, E]$.

By Lemma 4.1, $(m_1, E] \subseteq (m, E]$ admits a prime-quotient matching of $\{1, \dots, n\}$ for all sufficiently large $n$, giving $f(n, m) \le E - m + 1 \le E + 1 \le n (\log n)^{1 - 1/e + \varepsilon} M^{1/e - \varepsilon} + 1$. Letting $\varepsilon \to 0^+$ yields (3.3). $\square$

---

### 4.3 Proof of Theorem 2(b)–(c)

*Proof of Theorem 2(b).* Fix $\theta \in (7/12, 1)$ and $\varepsilon \in (0, 1)$. By Huxley's theorem (1972, *Invent. Math.* 15, pp. 164–170), there exists $X_0 = X_0(\theta, \varepsilon) \ge 2$ such that for all $X \ge X_0$ and all $\Delta \ge X^\theta$,
$$
\vartheta(X + \Delta) - \vartheta(X) \ge \left(1 - \frac{\varepsilon}{4}\right)\Delta.
$$
By the Prime Number Theorem, choose $X_0' \ge X_0$ large enough that for all $0 \le X < X_0$ and all $\Delta \ge X_0'$:
$$
\vartheta(X + \Delta) - \vartheta(X) \ge \vartheta(\Delta) - \vartheta(X_0) \ge \left(1 - \frac{\varepsilon}{4}\right)\Delta.
$$
For any $n \ge 2$ and $m \ge 0$, define
$$
H := \left\lceil \max\!\left\{\frac{1 + \varepsilon/2}{1 - \varepsilon/4}\, n \log(m + n \log n + 2),\; n \left(\frac{m}{n}\right)^\theta,\; n X_0'\right\} \right\rceil.
$$
Notice that $m + H \le O_{\theta, \varepsilon}(1)\cdot (m + n \log n + 2)$ uniformly over all $n \ge 2$ and $m \ge 0$: if $m \ge n$, then $n(m/n)^\theta \le m$, while if $m < n$, then $n(m/n)^\theta < n$ and $n X_0' \le X_0' n \log n$ for $n \ge 3$. Consequently, there exists $n_0(\theta, \varepsilon)$ such that for all $n \ge n_0(\theta, \varepsilon)$ and all $m \ge 0$,
$$
\log(m + H) \le \left(1 + \frac{\varepsilon}{2}\right) \log(m + n \log n + 2) \le \left(1 - \frac{\varepsilon}{4}\right)\frac{H}{n}.
$$
Now check condition (3.4) of Theorem 2(a) for every $1 \le i \le n$. Put $X_i := m/i$ and $\Delta_i := H/i$.
- If $X_i \ge X_0$, then since $i \le n$ and $1 - \theta > 0$,
  $$
  \frac{\Delta_i}{X_i^\theta} = \frac{H / n}{(m / n)^\theta} \left(\frac{n}{i}\right)^{1 - \theta} \ge 1 \cdot 1 = 1,
  $$
  so $\Delta_i \ge X_i^\theta$ and Huxley's estimate gives $\vartheta(X_i + \Delta_i) - \vartheta(X_i) \ge (1 - \varepsilon/4) \Delta_i \ge (1 - \varepsilon/4) H/n \ge \log(m + H)$.
- If $X_i < X_0$, then $\Delta_i = H/i \ge H/n \ge X_0'$, so the small-$X$ estimate likewise gives $\vartheta(X_i + \Delta_i) - \vartheta(X_i) \ge (1 - \varepsilon/4) \Delta_i \ge \log(m + H)$.

Hence (3.4) holds (with $m + H \ge n X_0' \ge 2$), and Theorem 2(a) gives $f(n, m) \le H + 1$. Rescaling $\varepsilon$ establishes (3.5).

For (3.6), fix $\gamma \in (1, 12/7)$ and choose $\theta \in (7/12, 1/\gamma)$. For $0 \le m \le n (\log n)^\gamma$, we have $(m/n)^\theta \le (\log n)^{\gamma \theta} = o(\log n)$ and $\log(m + n \log n + 2) = (1 + o(1)) \log n$, so (3.5) yields $f(n, m) \le (1 + o(1)) n \log n$. The lower bound in (3.6) is Kominers (2026, Theorem 1.1), whose certified starting points satisfy $m = \lfloor a n \log n \rfloor \le n (\log n)^\gamma$ for any fixed $a > 0$ and all sufficiently large $n$ (since $\gamma > 1$). $\square$

*Proof of Theorem 2(c).* By Baker, Harman, and Pintz (2001, *Proc. LMS* 83, Theorem 1), there exists $X_1 \ge 2$ such that for all $X \ge X_1$,
$$
\pi(X + X^{0.525}) - \pi(X) \ge \frac{9}{100}\,\frac{X^{0.525}}{\log X}.
$$
Since every prime $p \in (X, X + X^{0.525}]$ satisfies $\log p \ge \log X$, this implies $\vartheta(X + X^{0.525}) - \vartheta(X) \ge \frac{9}{100} X^{0.525}$ for all $X \ge X_1$.

To handle arbitrary $\Delta \ge M_0 X^{0.525}$, fix $\delta \in (0, 1/100)$ and choose $M_0 = M_0(\delta) \ge 10$ large enough that $2^{0.525}/M_0 \le \delta$. Let $X \ge X_1$ and $\Delta \ge M_0 X^{0.525}$.
- If $\Delta \ge X$, plain PNT (enlarging $X_1$ if needed) gives $\vartheta(X + \Delta) - \vartheta(X) \ge \frac{1}{2} \Delta \ge \frac{9}{100}(1 - \delta) \Delta$.
- If $M_0 X^{0.525} \le \Delta < X$, define recursively $x_0 := X$ and $x_{j+1} := x_j + x_j^{0.525}$ while $x_{j+1} \le X + \Delta$, stopping at $x_K \le X + \Delta < x_K + x_K^{0.525}$. Since $x_K \le X + \Delta < 2X$, the remaining gap is less than $(2X)^{0.525} = 2^{0.525} X^{0.525} \le \delta \Delta$, so $x_K - X \ge (1 - \delta) \Delta$. Summing $\vartheta(x_{j+1}) - \vartheta(x_j) \ge \frac{9}{100}(x_{j+1} - x_j)$ over $0 \le j < K$ gives
  $$
  \vartheta(X + \Delta) - \vartheta(X) \ge \frac{9}{100}(x_K - X) \ge \frac{9}{100}(1 - \delta)\Delta.
  $$

Now run the exact same argument as in Theorem 2(b) with
$$
H := \left\lceil \max\!\left\{\frac{100}{9}\,\frac{1 + \delta}{1 - \delta}\, n \log(m + n \log n + 2),\; M_0\, n \left(\frac{m}{n}\right)^{0.525},\; n X_1'\right\} \right\rceil,
$$
where $X_1' \ge X_1$ is chosen so that $\vartheta(X + \Delta) - \vartheta(X) \ge \frac{9}{100} \Delta$ whenever $0 \le X < X_1$ and $\Delta \ge X_1'$. Since $(H/n) / (m/n)^{0.525} \ge M_0$ and $(n/i)^{0.475} \ge 1$, every $1 \le i \le n$ satisfies $\vartheta((m+H)/i) - \vartheta(m/i) \ge \log(m + H)$ for all large $n$. Theorem 2(a) yields $f(n, m) \le H + 1$. Taking $\delta \to 0^+$ yields both claims of Theorem 2(c). $\square$

---

### 4.4 Proof of Theorem 3 (Unconditional $1/e$ Ceiling for Smooth-Number Obstructions)

We collect three elementary properties of the saddle-point exponent $\alpha(x, y)$ defined by $F_y(\alpha) = \log x$, where
$$
F_y(\alpha) := \sum_{p \le y} \frac{\log p}{p^\alpha - 1} \qquad (\alpha > 0,\; y \ge 2).
$$

**Lemma 4.5 (Exact Saddle-Point Bounds).** *Let $y \ge 2$ and $x > 1$.*
1. *(Exact variation of $\alpha$.)* *The function $\alpha \mapsto \alpha F_y(\alpha)$ is strictly decreasing on $(0, \infty)$. Consequently, for all $1 < x_1 < x_2$,*
   $$
   1 < \frac{\alpha(x_1, y)}{\alpha(x_2, y)} < \frac{\log x_2}{\log x_1}. \tag{4.2}
   $$
2. *(Exact lower bound on $y^\alpha$.)* *$y^{\alpha(x, y)} \ge 1 + \frac{\vartheta(y)}{\log x}$, and hence $\alpha(x, y) \ge \frac{\log(1 + \vartheta(y)/\log x)}{\log y}$.*
3. *(Upper bound on $y^{1-\alpha}$ and $\alpha$.)* *For every fixed $c_0 > 0$, uniformly over all $n \to \infty$ and all $y \in [c_0 \log n,\; (\log n)^2 / \log\log n]$, we have $\alpha(n, y) < 1/2$ for all large $n$, and*
   $$
   \frac{y^{1 - \alpha(n, y)}}{1 - \alpha(n, y)} \le (1 + o(1)) \log n. \tag{4.3}
   $$

*Proof.*
1. Differentiating term-by-term,
   $$
   \frac{d}{d\alpha}\bigl(\alpha F_y(\alpha)\bigr) = \sum_{p \le y} \frac{\log p}{(p^\alpha - 1)^2}\Bigl((p^\alpha - 1) - \alpha p^\alpha \log p\Bigr).
   $$
   Putting $t = \alpha \log p > 0$, we have $e^t - 1 - t e^t = e^t(1 - t - e^{-t}) < 0$ because $e^{-t} > 1 - t$ for all $t > 0$. Thus every summand is strictly negative, so $\alpha F_y(\alpha)$ is strictly decreasing. If $1 < x_1 < x_2$, then $F_y(\alpha(x_1, y)) = \log x_1 < \log x_2 = F_y(\alpha(x_2, y))$ gives $\alpha(x_1, y) > \alpha(x_2, y)$ (since $F_y$ is strictly decreasing), while strict monotonicity of $\alpha F_y(\alpha)$ gives $\alpha(x_1, y) \log x_1 < \alpha(x_2, y) \log x_2$, which is (4.2).
2. For every prime $p \le y$, $p^{\alpha(x, y)} - 1 \le y^{\alpha(x, y)} - 1$, so $\log x = F_y(\alpha(x, y)) \ge \vartheta(y) / (y^{\alpha(x, y)} - 1)$, giving $y^{\alpha(x, y)} \ge 1 + \vartheta(y)/\log x$.
3. First check $\alpha(n, y) < 1/2$: if $\alpha \ge 1/2$ and $y \le (\log n)^2 / \log\log n$, then using $p^{1/2} - 1 \ge \frac{1}{4} p^{1/2}$ (for $p \ge 2$) and Chebyshev's bound $\vartheta(t) \le 2 t$,
   $$
   F_y(\alpha) \le F_y(1/2) \le 4 \sum_{p \le y} \frac{\log p}{p^{1/2}} = 4 \left(\frac{\vartheta(y)}{y^{1/2}} + \frac{1}{2} \int_2^y \frac{\vartheta(t)}{t^{3/2}}\, dt\right) \le 24 y^{1/2} \le \frac{24 \log n}{\sqrt{\log\log n}} < \log n
   $$
   for all large $n$, contradicting $F_y(\alpha(n, y)) = \log n$. Thus $\alpha := \alpha(n, y) < 1/2$ for all large $n$.

   Next, since $p^\alpha - 1 < p^\alpha$,
   $$
   \log n = \sum_{p \le y} \frac{\log p}{p^\alpha - 1} > \sum_{p \le y} \frac{\log p}{p^\alpha} = \frac{\vartheta(y)}{y^\alpha} + \alpha \int_2^y \frac{\vartheta(t)}{t^{1+\alpha}}\, dt.
   $$
   Fix any $\delta \in (0, 1/2)$. By PNT there is $T_0(\delta) \ge 2$ such that $\vartheta(t) \ge (1 - \delta) t$ for all $t \ge T_0(\delta)$. Since $y \ge c_0 \log n \ge T_0(\delta)$ for large $n$,
   $$
   \sum_{p \le y} \frac{\log p}{p^\alpha} \ge (1 - \delta)\left(y^{1-\alpha} + \alpha \int_{T_0(\delta)}^y t^{-\alpha}\, dt\right) = (1 - \delta)\,\frac{y^{1-\alpha} - \alpha T_0(\delta)^{1-\alpha}}{1 - \alpha}.
   $$
   Because $\alpha < 1/2$, we have $y^{1-\alpha} \ge (c_0 \log n)^{1/2} \to \infty$, while $\alpha T_0(\delta)^{1-\alpha} \le T_0(\delta) = o(y^{1-\alpha})$. Letting $\delta \to 0^+$ yields (4.3). $\square$

**Lemma 4.6 (Elementary Inequalities).** *For all $\alpha \in (0, 1)$:*
1. *For every $\theta \in [0, 1]$, $1 - \theta^\alpha \ge \alpha(1 - \theta)$.*
2. *For every $r \in (0, 1)$ and $\eta \ge 0$, $0 \le r^\alpha - r^{\alpha(1+\eta)} \le \eta(1 - r^\alpha)$.*
3. *$\max_{r \in (0, 1)} \frac{r^{1-\alpha}(1 - r^\alpha)}{\alpha} = (1 - \alpha)^{\frac{1}{\alpha} - 1}$, attained at $r = (1 - \alpha)^{1/\alpha}$.*
4. *$(1 - \alpha)^{1/\alpha}$ is strictly decreasing on $(0, 1)$ and satisfies $\lim_{\alpha \to 0^+} (1 - \alpha)^{1/\alpha} = 1/e$, hence $(1 - \alpha)^{1/\alpha} < 1/e$ for all $\alpha \in (0, 1)$.*

*Proof.*
1. Set $h(\theta) = 1 - \theta^\alpha - \alpha(1 - \theta)$ on $[0, 1]$. Then $h(1) = 0$ and $h'(\theta) = \alpha(1 - \theta^{\alpha - 1}) \le 0$ on $(0, 1]$, so $h(\theta) \ge 0$.
2. By the mean value theorem on $t \mapsto r^{\alpha(1+t)}$, $0 \le r^\alpha - r^{\alpha(1+\eta)} \le \eta\, r^\alpha \log(r^{-\alpha})$. Putting $u = r^\alpha \in (0, 1)$, we have $u \log(1/u) \le 1 - u$ (since $t e^{-t} \le 1 - e^{-t} \iff t \le e^t - 1$ for $t = \log(1/u) > 0$).
3. Differentiating $g(r) = (r^{1-\alpha} - r)/\alpha$ gives $g'(r) = ((1-\alpha) r^{-\alpha} - 1)/\alpha$, which vanishes uniquely at $r_0 = (1-\alpha)^{1/\alpha} \in (0, 1)$, where $g(r_0) = r_0 (r_0^{-\alpha} - 1)/\alpha = (1-\alpha)^{1/\alpha} \cdot \frac{\alpha/(1-\alpha)}{\alpha} = (1-\alpha)^{\frac{1}{\alpha} - 1}$.
4. Writing $\log\bigl((1-\alpha)^{1/\alpha}\bigr) = \frac{\log(1-\alpha)}{\alpha} = -\sum_{k=1}^\infty \frac{\alpha^{k-1}}{k}$, every term for $k \ge 2$ is strictly decreasing in $\alpha \in (0, 1)$, and the limit as $\alpha \to 0^+$ is $-1$. $\square$

*Proof of Theorem 3.* Fix any $Y(n) = o\bigl((\log n)^2 / \log\log n\bigr)$ and any $\varepsilon \in (0, 1/10)$. We prove that for all sufficiently large $n$, whenever $1 < y \le Y(n)$ and $1 \le m < E$ satisfy (2.1), one has $E - m < (\frac{1}{e} + \varepsilon) n \log n$, and in fact (3.10) holds whenever $y \ge (\frac{1}{e} + \delta) \log n$.

Suppose (2.1) holds for some $1 < y \le Y(n)$ and $1 \le m < E$ with $H := E - m \ge c_1 n \log n$, where $c_1 > 0$ is a fixed constant (for (3.9), take $c_1 = \frac{1}{e} + \varepsilon$; for (3.10) when $y \ge (\frac{1}{e} + \delta) \log n$, assume for contradiction that $H \ge \bigl((1 - \alpha(n, y))^{1/\alpha(n, y)} + \varepsilon\bigr) n \log n$, which still implies $H \ge \varepsilon n \log n$, so take $c_1 = \varepsilon$).

**Step 1 (Range of $y$ and $r$).** Since the right-hand side of (2.1) is nonnegative, (2.1) forces $\Psi(n, y) > \Psi(E/y, y)$, hence $E/y < n$ and $E < n y$. In particular, for (3.9), if $y \le (\frac{1}{e} + \varepsilon) \log n$, then $E - m < E < n y \le (\frac{1}{e} + \varepsilon) n \log n$, proving (3.9) immediately. Thus we may assume in both cases that
$$
c_0 \log n \le y \le Y(n) = o\!\left(\frac{(\log n)^2}{\log\log n}\right), \qquad E < n y, \qquad H = E - m \ge c_1 n \log n,
$$
where $c_0 = \frac{1}{e} + \varepsilon$ (for (3.9)) or $c_0 = \frac{1}{e} + \delta$ (for (3.10)). Put $r := E / (n y) \in (0, 1)$, so $E = r n y$ and $E/y = r n$. Since $E > H \ge c_1 n \log n$, we have
$$
r > \frac{c_1 \log n}{y} \gg \frac{\log\log n}{\log n}.
$$
Hence $E/y = r n \ge n / \log n > y$ for all large $n$, and $\log(r n) = \log n - O(\log\log n)$.

Put $\alpha := \alpha(n, y)$. By Lemma 4.5(2)–(3), for all large $n$ we have $\alpha < 1/2$, and using $\vartheta(y) \ge \frac{1}{2} y$ and $\log y \le 2 \log\log n$:
- $\alpha \ge \frac{\log(1 + c_0/2)}{2 \log\log n}$ throughout $y \in [c_0 \log n, Y(n)]$;
- $\alpha \ge \frac{1}{25}$ whenever $y \ge (\log n)^{1.1}$.

We invoke the uniform local estimate of Hildebrand and Tenenbaum (1986, Theorem 3; quoted as eq. (3.2) in Kominers 2026): uniformly for $x \ge y \ge 2$ and $1 \le c \le y$,
$$
\Psi(c x, y) = \Psi(x, y)\, c^{\alpha(x, y)}\left(1 + O\!\left(\frac{1}{u} + \frac{\log y}{y}\right)\right), \qquad u = \frac{\log x}{\log y}. \tag{4.4}
$$
At every base point $x$ with $\log x = \log n + O(\log\log n)$ and $y \in [c_0 \log n, Y(n)]$, we have $1/u + (\log y)/y \ll (\log\log n)/\log n =: \eta_n$.

**Step 2 (Excluding $m \le n$).** Suppose $m \le n$. Then $\Psi(m, y) \le \Psi(n, y)$, so (2.1) implies
$$
\frac{\Psi(E, y)}{\Psi(n, y)} + \frac{\Psi(r n, y)}{\Psi(n, y)} < 2. \tag{4.5}
$$
Apply (4.4) twice:
1. With $x = n$ and $c = E/n = r y \in (1, y)$ (since $E > c_1 n \log n > n$ and $E < n y$):
   $$
   \frac{\Psi(E, y)}{\Psi(n, y)} = \left(\frac{E}{n}\right)^\alpha (1 + O(\eta_n)).
   $$
2. With $x = r n \ge y$ and $c = 1/r < y / (c_1 \log n) < y$ (for large $n$):
   $$
   \frac{\Psi(r n, y)}{\Psi(n, y)} = r^{\alpha(r n, y)} (1 + O(\eta_n)).
   $$
By Lemma 4.5(1), $\alpha < \alpha(r n, y) < \alpha \frac{\log n}{\log(r n)} = \alpha (1 + O(\eta_n))$, so $|\alpha(r n, y) - \alpha|\cdot |\log r| \ll \eta_n \log\log n = o(1)$, and hence $r^{\alpha(r n, y)} = (1 + o(1)) r^\alpha$. Thus the left-hand side of (4.5) is
$$
(1 + o(1))\left(\frac{E}{n}\right)^\alpha \bigl(1 + y^{-\alpha}\bigr).
$$
- If $\alpha \ge \frac{4}{\log\log n}$, then $(E/n)^\alpha \ge (c_1 \log n)^\alpha \ge e^{3.5} > 30 > 2$ for large $n$, contradicting (4.5).
- If $\alpha < \frac{4}{\log\log n}$, then Lemma 4.5(2) forces $y \le (\log n) e^{8} = O(\log n)$, so $(E/n)^\alpha = (c_1 \log n + \cdots)^\alpha \ge (1 - o(1)) y^\alpha$, and therefore
  $$
  \left(\frac{E}{n}\right)^\alpha (1 + y^{-\alpha}) \ge (1 - o(1))(y^\alpha + 1) \ge (1 - o(1))\left(2 + \frac{\vartheta(y)}{\log n}\right) \ge 2 + \frac{c_0}{2} > 2
  $$
  for all large $n$, again contradicting (4.5). Hence we must have $m > n$.

**Step 3 (Main case $n < m < E$).** Since $n < m < E < n y$, we have $m > y$, $\log m \in (\log n, \log n + 2 \log\log n)$, and $1 < E/m < E/n < y$. Put $\theta := m/E \in (0, 1)$, so $1 - \theta = H/E > c_1 (\log n) / y$.

Apply (4.4) at $x = m$ with $c = E/m = 1/\theta \in (1, y)$:
$$
\Psi(E, y) - \Psi(m, y) = \Psi(E, y)\left(1 - \theta^{\alpha(m, y)}\bigl(1 + O(\eta_n)\bigr)\right).
$$
By Lemma 4.5(1), $\alpha > \alpha(m, y) > \alpha \frac{\log n}{\log m} = \alpha(1 - O(\eta_n))$. Applying Lemma 4.6(1) to $\beta := \alpha(m, y) \in (0, 1/2)$ gives
$$
1 - \theta^{\alpha(m, y)} \ge \alpha(m, y)(1 - \theta) = (1 - O(\eta_n))\, \alpha \frac{H}{E}.
$$
Let us verify that $\eta_n = o\bigl(\alpha H/E\bigr)$ uniformly over $y \in [c_0 \log n, Y(n)]$:
- If $c_0 \log n \le y \le (\log n)^{1.1}$, then $\alpha \gg 1/\log\log n$ and $H/E > c_1 (\log n)/y \ge c_1 (\log n)^{-0.1}$, so $\alpha H / E \gg (\log n)^{-0.1}/\log\log n \gg (\log\log n)/\log n = \eta_n$.
- If $(\log n)^{1.1} < y \le Y(n)$, then $\alpha \ge 1/25$ and $H/E > c_1 (\log n)/Y(n) \gg (\log\log n)/\log n = \eta_n$ because $Y(n) = o((\log n)^2/\log\log n)$.

Therefore $\eta_n = o(\alpha H/E)$ uniformly across the entire range, and combining with $\Psi(E, y) = \Psi(n, y) (r y)^\alpha (1 + O(\eta_n))$ gives
$$
\frac{\Psi(E, y) - \Psi(m, y)}{\Psi(n, y)} \ge (1 - o(1))\, (r y)^\alpha \alpha \frac{H}{r n y} = (1 - o(1))\, \alpha r^{\alpha - 1} y^{\alpha - 1} \frac{H}{n}. \tag{4.6}
$$

For the left-hand side of (2.1), applying (4.4) at $x = r n$ with $c = 1/r \in (1, y)$ gives
$$
\frac{\Psi(n, y) - \Psi(r n, y)}{\Psi(n, y)} = 1 - r^{\alpha(r n, y)}\bigl(1 + O(\eta_n)\bigr).
$$
By Lemma 4.5(1), $\alpha < \alpha(r n, y) < \alpha(1 + C_1 \eta_n)$ for an absolute constant $C_1 > 0$. By Lemma 4.6(2), $r^\alpha - r^{\alpha(r n, y)} \le C_1 \eta_n (1 - r^\alpha)$, so
$$
\frac{\Psi(n, y) - \Psi(r n, y)}{\Psi(n, y)} \le (1 + C_1 \eta_n)(1 - r^\alpha) + O(\eta_n). \tag{4.7}
$$
Since $(r y)^\alpha > 1$ (because $r y = E/n > 1$), the right-hand side of (4.6) is $\gg \alpha H / E \gg \eta_n$. Hence the $O(\eta_n)$ term in (4.7) is $o(1)$ times the right-hand side of (4.6). Comparing (4.6) and (4.7) via (2.1) yields
$$
(1 + o(1))(1 - r^\alpha) > (1 - o(1))\, \alpha r^{\alpha - 1} y^{\alpha - 1} \frac{H}{n},
$$
and rearranging gives
$$
\frac{H}{n} \le (1 + o(1))\, \frac{r^{1 - \alpha}(1 - r^\alpha)}{\alpha}\, y^{1 - \alpha}.
$$
Applying Lemma 4.6(3) and then Lemma 4.5(3) yields
$$
\frac{H}{n \log n} \le (1 + o(1))\, (1 - \alpha)^{\frac{1}{\alpha} - 1} \cdot \frac{y^{1 - \alpha}}{\log n} \le (1 + o(1))\, (1 - \alpha)^{1/\alpha}.
$$
By Lemma 4.6(4), $(1 - \alpha)^{1/\alpha} < 1/e$, yielding both (3.9) and (3.10) — contradicting our assumption on $H$ in each case.

Finally, for the super-logarithmic specialization $y = (\log n)^\gamma$ with $\gamma \in (1, 2)$, notice that by PNT $\sum_{p \le y} \frac{\log p}{p^\alpha - 1} = (1 + o(1)) \frac{y^{1-\alpha}}{1-\alpha}$ for $\alpha$ bounded away from $0$ and $1$, so $\log n = \sum_{p \le y} \frac{\log p}{p^\alpha - 1}$ forces $(1 - \alpha)\gamma \log\log n = \log\log n + O(\log\log\log n)$, i.e., $\alpha(n, y) = 1 - 1/\gamma + o(1)$, whence $(1 - \alpha)^{1/\alpha} = (1/\gamma)^{\gamma / (\gamma - 1)} + o(1)$. $\square$

---

### 4.5 Proof of Theorem 4 (Variational $1/e$ Ceiling for Weighted Smooth Certificates)

*Proof of Theorem 4.*
1. **Existence and strict lower bound for $L(\phi)$.** Put $M := \int_0^\infty \phi(u)\, du \in (0, \infty)$ and $\phi_0 := \phi(0^+) \in (0, \infty)$. For $L > \phi_0$, the integrand $\frac{\phi(u)}{L - \phi(u)}$ is nonnegative, measurable, strictly decreasing in $L$, and dominated by $\frac{\phi(u)}{L - \phi_0} \in L^1(0, \infty)$. As $L \to \infty$, $\int_0^\infty \frac{\phi(u)}{L - \phi(u)}\, du \le \frac{M}{L - \phi_0} \to 0$, so the set in (3.11) is nonempty and $L(\phi) \in [\phi_0, \infty)$.

   Take any sequence $L_k \downarrow L(\phi)$ with $L_k > \phi_0$ and $\int_0^\infty \frac{\phi(u)}{L_k - \phi(u)}\, du \le 1$. Using the algebraic identity $\frac{x}{L_k - x} = \frac{x}{L_k} + \frac{x^2}{L_k(L_k - x)} \ge \frac{x}{L_k} + \frac{x^2}{L_k^2}$ (valid for $0 \le x < L_k$), we obtain
   $$
   1 \ge \int_0^\infty \frac{\phi(u)}{L_k - \phi(u)}\, du \ge \frac{1}{L_k} \int_0^\infty \phi(u)\, du + \frac{1}{L_k^2} \int_0^\infty \phi(u)^2\, du.
   $$
   Multiplying by $L_k$ and letting $k \to \infty$ gives
   $$
   L(\phi) \ge \int_0^\infty \phi(u)\, du + \frac{1}{L(\phi)} \int_0^\infty \phi(u)^2\, du > \int_0^\infty \phi(u)\, du,
   $$
   where $\int_0^\infty \phi(u)^2\, du > 0$ because $M > 0$ implies $\phi > 0$ on a set of positive measure.

2. **Pointwise Bathtub Bound (3.12).** Fix any $s > 0$ and put $h := \phi(s) \ge 0$ and $A := \int_s^\infty \phi(u)\, du \ge 0$.
   - If $h = 0$, then since $\phi$ is non-increasing and nonnegative, $\phi(u) = 0$ for all $u \ge s$, so $I_\phi(s) = 0$ and $s I_\phi(s) / L(\phi) = 0 < 1/e$.
   - Suppose $h > 0$. Set $c := s + A / h \ge s$. On $[s, c]$, $h - \phi(u) \ge 0$ (since $\phi$ is non-increasing) and $1/u \ge 1/c$, while on $[c, \infty)$, $\phi(u) \ge 0$ and $1/u \le 1/c$. Therefore
     $$
     \int_s^c \frac{h - \phi(u)}{u}\, du \ge \frac{1}{c} \int_s^c \bigl(h - \phi(u)\bigr)\, du = \frac{1}{c}\left(A - \int_s^c \phi(u)\, du\right) = \frac{1}{c} \int_c^\infty \phi(u)\, du \ge \int_c^\infty \frac{\phi(u)}{u}\, du.
     $$
     Rearranging gives
     $$
     I_\phi(s) = \int_s^c \frac{\phi(u)}{u}\, du + \int_c^\infty \frac{\phi(u)}{u}\, du \le \int_s^c \frac{h}{u}\, du = h \log\!\left(\frac{c}{s}\right) = h \log\!\left(1 + \frac{A}{s h}\right).
     $$
     On the other hand, since $\phi(u) \ge \phi(s) = h$ for all $u \in (0, s]$, Part (1) gives
     $$
     L(\phi) > \int_0^s \phi(u)\, du + \int_s^\infty \phi(u)\, du \ge s h + A = s h \left(1 + \frac{A}{s h}\right).
     $$
     Setting $x := 1 + \frac{A}{s h} \ge 1$: if $A = 0$, then $I_\phi(s) = 0$ and $\frac{s I_\phi(s)}{L(\phi)} = 0 < \frac{1}{e}$; otherwise $x > 1$ and $s h \log x > 0$, so using $\frac{\log x}{x} \le \frac{1}{e}$ for all $x \ge 1$ (since $e \log x \le x \iff \log(x/e) \le x/e - 1$), we conclude
     $$
     \frac{s\, I_\phi(s)}{L(\phi)} < \frac{s h \log x}{s h \cdot x} = \frac{\log x}{x} \le \frac{1}{e}.
     $$

3. **Profile-Integration Barrier (3.14).** Put $U := \int_0^1 u(t)\,\frac{dt}{t}$ and $V := \int_a^b v(s)\,\frac{ds}{s}$. By (3.13), $U > L(\phi) V \ge 0$; in particular $V < \infty$ (otherwise $L(\phi) V = \infty$, contradicting $U > L(\phi) V$) and $U > 0$. Since $V < \infty$, there exists $s_0 \in [a, b]$ with $v(s_0) < \infty$. For every $s \in [a, b]$, substituting $w = s/t$ ($dt/t = -dw/w$) in the edge constraint $u(t) \le \phi(s/t) v(s)$ gives
   $$
   U = \int_0^1 u(t)\,\frac{dt}{t} \le v(s) \int_0^1 \phi(s/t)\,\frac{dt}{t} = v(s)\, I_\phi(s). \tag{4.8}
   $$
   Evaluating (4.8) at $s = s_0$ shows $U \le v(s_0) I_\phi(s_0) \le \frac{v(s_0)}{s_0} \int_0^\infty \phi(w)\, dw < \infty$, so $0 < U < \infty$. Moreover, since $U > 0$, (4.8) forces $I_\phi(s) > 0$ and $v(s) \ge U / I_\phi(s)$ for every $s \in [a, b]$. Integrating against $ds/s$ over $[a, b]$ and applying (3.12) at every $s \in [a, b]$ gives
   $$
   L(\phi) V = L(\phi) \int_a^b v(s)\,\frac{ds}{s} \ge L(\phi)\, U \int_a^b \frac{ds}{s\, I_\phi(s)} > L(\phi)\, U \int_a^b \frac{e}{L(\phi)}\, ds = e (b - a)\, U.
   $$
   Combining this with $U > L(\phi) V$ and dividing by $U \in (0, \infty)$ gives $e(b - a) < 1$, i.e., $b - a < 1/e$.

4. **Tightness and non-monotone counterexample.** For $\phi_d = \mathbf{1}_{(0, d]}$ ($d > 0$), $\int_0^\infty \frac{\phi_d(u)}{L - \phi_d(u)}\,du = \frac{d}{L - 1} = 1 \iff L(\phi_d) = 1 + d$. Taking $r = \bigl(\frac{d+1}{d+2}\bigr)^{d+1}$, $b = d r$, $a = b r^{1/(1+d)} + \delta$ (with small $\delta > 0$), $u(t) = \mathbf{1}_{(b/d, 1]}(t)$, and $v(s) = 1$, we have $u(t) \le \phi_d(s/t) v(s)$ for all $(t, s) \in (0, 1] \times [a, b]$, while $\int_0^1 u(t)\,\frac{dt}{t} = \log(d/b) > (1 + d)\log(b/a) = L(\phi_d) \int_a^b v(s)\,\frac{ds}{s}$, and $b - a \to \frac{d}{d+2}\bigl(\frac{d+1}{d+2}\bigr)^{d+1} \to 1/e$ as $\delta \to 0^+$ and $d \to \infty$.

   Conversely, for the non-monotone weight $\phi = \mathbf{1}_{[100, 110]}$ (taking $L > \|\phi\|_\infty = 1$ in (3.11)), $\int_{100}^{110} \frac{du}{L - 1} = \frac{10}{L - 1} = 1$ gives $L(\phi) = 11$, while $I_\phi(100) = \int_{100}^{110} \frac{du}{u} = \log(1.1)$, so $\frac{100\, I_\phi(100)}{L(\phi)} = \frac{100}{11} \log(1.1) = 0.866456\dots > 1/e$. $\square$

---

## 5. What Is Computational

All four theorems above are **proved completely by hand**; no theorem relies on computer output. Two independent pure-Python 3 standard-library scripts (`verify_all.py` and `verify_independent.py`, invoked by `sh run_all.sh`, total runtime ~0.25 s) provide independent numerical and finite checks with explicit positive and negative controls:

- **Finite exact matchings & Lemma 4.1 / Lemma 4.2:** `verify_all.py` uses Hopcroft–Karp matching and trial-division primality; `verify_independent.py` uses Kuhn's DFS augmenting-path matching and deterministic Miller–Rabin primality. Both confirm exact prime-quotient matchings on 5 finite instances satisfying (3.4) (from $(n, m, H) = (25, 100, 185)$ to $(120, 2000, 1500)$), verify the Discrete Bathtub Lemma (4.1) on all 420 integers in $(175, 595]$, and confirm negative controls on known deficient windows of #711 ($(n, m, H) = (28, 421828, 65)$ and $(27, 37550594907, 62)$ with Hall witness $\{21, \dots, 27\}$).
- **Theorem 1 curve $h^*(a)$:** `verify_all.py` computes $h^*(a)$ via composite Simpson's rule + bisection; `verify_independent.py` computes $h^*(a)$ via 16-point Gauss–Legendre quadrature + Newton–Raphson, confirming agreement to $< 10^{-10}$, strict monotonicity, small-$a$ and large-$a$ asymptotics, $h_{\mathrm{Kom}}(a) < h^*(a) < 1$, and negative controls where perturbing $h^*(a)$ downward drives the integral strictly below $1$.
- **Theorem 3 discrete smooth-number & saddle-point checks:** `verify_all.py` computes $\Psi(x, y)$ via a prime-marking sieve and solves the exact discrete saddle-point equation (3.8) over real primes up to $50{,}000$; `verify_independent.py` enumerates smooth numbers via recursive multiplication and verifies $\max_{r \in (0,1)} (r^{1-\alpha} - r)/\alpha = (1-\alpha)^{1/\alpha - 1}$ by golden-section search, plus a negative control showing Lemma 4.6(1) fails for $\alpha = 1.5 > 1$.
- **Theorem 4 variational barrier:** `verify_all.py` numerically checks 6 non-increasing weight families (step, two-step, exponential, power-law, Turturean-type, and a singular weight with $L(\phi) = \phi(0^+) = 1$) plus the non-monotone negative control $\mathbf{1}_{[10, 20]}$ (giving $0.6301 > 1/e$); `verify_independent.py` checks exact closed-form two-step solutions, Kominers's $C_{10000} = 0.367824 \to 1/e$, and the exact closed-form non-monotone control $\mathbf{1}_{[100, 110]}$ (giving $\frac{100}{11}\log(1.1) = 0.866456 > 1/e$).

---

## 6. Credits, Scope, and Limits

### What is not ours
- The smooth-number obstruction Lemma (2.1), its $n \log n$ deployment at $m \asymp n \log n$, the lower bound $\liminf (F(n) - f(n, n))/(n \log n) \ge 1/e$, and the polynomial-height bound Proposition 6.2 are due to **Kominers (2026, `arXiv:2607.10431`)**, building on **Erdős and Pomerance (1980)** and **van Doorn (2026, `arXiv:2601.16972`)**.
- The local smooth-number estimate (4.4) is **Hildebrand and Tenenbaum (1986, Theorem 3)** (cited via Kominers 2026, eq. (3.2)).
- The short-interval prime estimates used in Theorem 2(b)–(c) are **Huxley (1972)** and **Baker, Harman, and Pintz (2001)**; Mertens's first theorem, the Prime Number Theorem, and Hall's marriage theorem are classical.
- The global upper bound $F(n) \ll n^{4/3}/(\log 2n)^{1/3}$ and the global lower bound $F(n) \ge h_{\mathbb{P}}(n) \ge n \exp((\frac{1}{2}\log 2 - o(1))\log n/\log\log n)$ are due to **Chen and Korsky (2026, `arXiv:2607.26450v2`)** and **Shin (`La5u/erdos-711`, Dec 2026)**.

### Limits and what remains open
1. **Erdős Problem #711(i) remains open:** Theorem 2 beats $n^{4/3}/(\log n)^{1/3}$ only for starting points $m \le n^{1.634}$ and does not address worst-case starting points $m$ near $\operatorname{lcm}(1, \dots, n) = e^{(1+o(1)) n}$.
2. **Constant gap at logarithmic heights:** At $m = \lfloor a n \log n \rfloor$, Corollary 1.1 brackets $f(n, m) / (n \log n)$ between $h_{\mathrm{Kom}}(a)$ and $h^*(a)$ (ratio approaching $e$ as $a \to \infty$). Closing the factor-$e$ gap — even determining whether $\lim_{n\to\infty} f(n, \lfloor a n \log n \rfloor)/(n \log n)$ exists — remains open.
3. **Unweighted smooth obstructions above $y = (\log n)^2 / \log\log n$:** Theorem 3 establishes the $1/e$ ceiling unconditionally for all $1 < y \le o((\log n)^2 / \log\log n)$ and all $1 \le m < E$. Extending Theorem 3 unconditionally to larger $y$ (such as $y = (\log n)^{10}$) would require unconditional short-interval lower bounds for $\Psi(m + H, y) - \Psi(m, y)$ at relative length $H/m \approx (\log m)^{-9}$ where $H/m$ lies far below the error term $O(1/u + (\log y)/y)$ of Hildebrand–Tenenbaum's Theorem 3.
4. **Continuous vs. discrete weighted smooth certificates:** Theorem 4 proves the exact variational $1/e$ barrier in the continuous saddle-point limit for all non-increasing prime-weight profiles $\phi(p/\log n)$ and all source/target profiles $(u, v)$; we do not prove a general weighted Hildebrand–Tenenbaum local asymptotic transferring every finite-$n$ completely multiplicative weight $\rho$ to the continuous functional (3.13).

---

## 7. References

- R. C. Baker, G. Harman, and J. Pintz, *The difference between consecutive primes, II*, Proc. London Math. Soc. (3) **83** (2001), 532–562.
- K. Chen and S. Korsky, *Improved Bounds for Distinct Multiples in Intervals*, `arXiv:2607.26450v2` (2026).
- C. Davis, *Distinct multiples in every interval*, `1337isnot1337/solved-conjectures` (`results/erdos-711-distinct-multiples`, Dec 2026).
- P. Erdős, *Some of my forgotten problems in number theory*, Hardy–Ramanujan J. **15** (1992), 34–50.
- P. Erdős and C. Pomerance, *Matching the natural numbers up to $n$ with distinct multiples in another interval*, Indag. Math. **42** (1980), 147–161.
- A. Hildebrand and G. Tenenbaum, *On integers free of large prime factors*, Trans. Amer. Math. Soc. **296** (1986), 265–290 (Theorem 3 cited via Kominers 2026, eq. (3.2)).
- M. N. Huxley, *On the difference between consecutive primes*, Invent. Math. **15** (1972), 164–170.
- S. D. Kominers, *Long Intervals Without Distinct Multiples of the First $n$ Positive Integers*, `arXiv:2607.10431v1` (2026).
- T. Montero Canete, *Distinct multiples in translated intervals*, `mocca95/erdos-711-distinct-multiples` (Dec 2026).
- L. Shin, *On a matching problem of Erdős and Pomerance*, `La5u/erdos-711` (Dec 2026).
- W. van Doorn, *On the length of an interval that contains distinct multiples of the first $n$ positive integers*, Integers **26** (2026), #A7 (`arXiv:2601.16972v1`).
