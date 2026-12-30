#!/usr/bin/env python3
"""
Primary verification script for Erdős Problem #711 partial results:
  - Theorem 1: Prime-quotient upper bound at logarithmic & sub-logarithmic heights
  - Theorem 2: Polylogarithmic/sub-polynomial upper bounds via Prime-Quotient Hall Criterion
  - Theorem 3: Unconditional 1/e ceiling for unweighted smooth-number obstructions
  - Theorem 4: Exact 1/e variational ceiling for non-increasing weighted smooth certificates

Pure Python 3 standard library only. Zero `assert` statements; every check raises
SystemExit(1) on failure. Includes explicit positive and negative controls.
"""

import math
import sys
from collections import deque


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# Basic arithmetic utilities (sieve of Eratosthenes + primality)
# ---------------------------------------------------------------------------

def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    r = int(math.isqrt(limit))
    for i in range(2, r + 1):
        if is_p[i]:
            start = i * i
            is_p[start : limit + 1 : i] = bytearray(((limit - start) // i) + 1)
    return [i for i, v in enumerate(is_p) if v]


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    if n % 3 == 0:
        return n == 3
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def prime_factors_distinct(n: int, primes: list[int]) -> list[int]:
    out = []
    x = n
    for p in primes:
        if p * p > x:
            break
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
    if x > 1:
        out.append(x)
    return out


# ---------------------------------------------------------------------------
# Hopcroft-Karp maximum bipartite matching (Method A)
# ---------------------------------------------------------------------------

def hopcroft_karp(n_left: int, adj: list[list[int]]) -> tuple[int, list[int]]:
    """
    Left vertices: 1..n_left (index 0 unused).
    Right vertices: arbitrary hashable ints mapped to 0..R-1 internally.
    Returns (matching_size, pair_left) where pair_left[i] is matched right value or -1.
    """
    right_vals = sorted({v for i in range(1, n_left + 1) for v in adj[i]})
    r_index = {v: idx + 1 for idx, v in enumerate(right_vals)}
    n_right = len(right_vals)

    g = [[] for _ in range(n_left + 1)]
    for i in range(1, n_left + 1):
        g[i] = [r_index[v] for v in adj[i]]

    pair_u = [0] * (n_left + 1)
    pair_v = [0] * (n_right + 1)
    dist = [0] * (n_left + 1)
    INF = 10**9

    def bfs() -> bool:
        q = deque()
        found = False
        for u in range(1, n_left + 1):
            if pair_u[u] == 0:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = INF
        while q:
            u = q.popleft()
            du = dist[u]
            for v in g[u]:
                pu = pair_v[v]
                if pu == 0:
                    found = True
                elif dist[pu] == INF:
                    dist[pu] = du + 1
                    q.append(pu)
        return found

    def dfs(u: int) -> bool:
        du = dist[u]
        for v in g[u]:
            pu = pair_v[v]
            if pu == 0 or (dist[pu] == du + 1 and dfs(pu)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = INF
        return False

    matching = 0
    while bfs():
        for u in range(1, n_left + 1):
            if pair_u[u] == 0 and dfs(u):
                matching += 1

    pair_left = [-1] * (n_left + 1)
    for u in range(1, n_left + 1):
        if pair_u[u] != 0:
            pair_left[u] = right_vals[pair_u[u] - 1]
    return matching, pair_left


# ---------------------------------------------------------------------------
# 1. Verify Lemma 2.1 (Prime-Quotient Hall Criterion) & exact matchings
# ---------------------------------------------------------------------------

def verify_prime_quotient_criterion() -> None:
    print("[1/4] Verifying Prime-Quotient Hall Criterion & exact matchings (Hopcroft-Karp)...")
    max_p_needed = 30000
    primes = sieve_primes(max_p_needed)

    # Positive instances: (n, m, H) where min_i (theta((m+H)/i) - theta(m/i)) >= log(m+H)
    test_cases = [
        (25, 100, 185),
        (40, 200, 330),
        (60, 450, 625),
        (100, 900, 1050),
        (120, 2000, 1500),
    ]
    for n, m, H in test_cases:
        E = m + H
        log_E = math.log(E)
        # Check fractional Hall condition directly
        min_out = float("inf")
        adj = [[] for _ in range(n + 1)]
        in_flow: dict[int, float] = {}
        for i in range(1, n + 1):
            lo = m // i + 1
            hi = E // i
            out_i = 0.0
            for q in range(lo, hi + 1):
                if is_prime_trial(q):
                    k = i * q
                    w = math.log(q) / log_E
                    out_i += w
                    adj[i].append(k)
                    in_flow[k] = in_flow.get(k, 0.0) + w
            if out_i < min_out:
                min_out = out_i

        max_in = max(in_flow.values()) if in_flow else 0.0
        check(
            min_out >= 1.0 - 1e-12,
            f"Positive case (n={n}, m={m}, H={H}) failed min_out >= 1: got {min_out:.6f}",
        )
        check(
            max_in <= 1.0 + 1e-12,
            f"Positive case (n={n}, m={m}, H={H}) exceeded max_in <= 1: got {max_in:.6f}",
        )

        # Build actual prime-quotient matching via Hopcroft-Karp
        size, pair_left = hopcroft_karp(n, adj)
        check(size == n, f"Expected full prime-quotient matching for (n={n}, m={m}, H={H}), got {size}")
        seen = set()
        for i in range(1, n + 1):
            k = pair_left[i]
            check(m < k <= E, f"Matched value {k} outside ({m}, {E}]")
            check(k % i == 0, f"{i} does not divide {k}")
            check(is_prime_trial(k // i), f"Quotient {k // i} is not prime")
            check(k not in seen, f"Duplicate matched value {k}")
            seen.add(k)
        print(
            f"  PASS (n={n:3d}, m={m:4d}, H={H:4d}): min_out={min_out:.4f}, "
            f"max_in={max_in:.4f}, exact prime-quotient matching={size}/{n}"
        )

    # Also verify weighted fractional criterion (Theorem 1 weight) on (n=80, m=175, H=420)
    n, m, H = 80, 175, 420
    E = m + H
    nlogn = n * math.log(n)
    out_w = [0.0] * (n + 1)
    in_w: dict[int, float] = {}
    adj_w = [[] for _ in range(n + 1)]
    for i in range(1, n + 1):
        for q in range(m // i + 1, E // i + 1):
            if is_prime_trial(q):
                k = i * q
                s = k / nlogn
                w = (math.log(q) / q) / math.log(1.0 + 1.0 / s)
                out_w[i] += w
                in_w[k] = in_w.get(k, 0.0) + w
                adj_w[i].append(k)
    # Verify exact Discrete Bathtub Lemma on every k in (m, E]
    for k in range(m + 1, E + 1):
        x = k / n
        p_div = [p for p in prime_factors_distinct(k, primes) if p >= x]
        lhs_bt = sum(math.log(p) / p for p in p_div)
        # Consecutive primes >= x with sum log q >= log k
        budget = math.log(k)
        acc_log = 0.0
        rhs_bt = 0.0
        for p in primes:
            if p < x:
                continue
            acc_log += math.log(p)
            rhs_bt += math.log(p) / p
            if acc_log >= budget - 1e-12:
                break
        check(
            lhs_bt <= rhs_bt + 1e-12,
            f"Discrete Bathtub Lemma failed at k={k}: {lhs_bt} > {rhs_bt}",
        )
    size_w, _ = hopcroft_karp(n, adj_w)
    check(size_w == n, f"Weighted case failed matching: {size_w}/{n}")
    print(f"  PASS Discrete Bathtub Lemma on all {H} integers in ({m}, {E}] and matching {size_w}/{n}")

    # Negative control 1: Known deficient window from Erdős #711 (n=28, m=421828, H=65 -> open length 66)
    # f(28, 421828) = 67 (open interval), so (421828, 421828+65] has NO matching for all divisibility edges!
    n_neg, m_neg, H_neg = 28, 421828, 65
    E_neg = m_neg + H_neg
    adj_all = [[] for _ in range(n_neg + 1)]
    for i in range(1, n_neg + 1):
        first = ((m_neg // i) + 1) * i
        for k in range(first, E_neg + 1, i):
            adj_all[i].append(k)
    sz_neg, _ = hopcroft_karp(n_neg, adj_all)
    check(sz_neg < n_neg, f"Negative control failed: expected deficient window at n=28, m=421828, H=65, got {sz_neg}")
    # Also verify prime-quotient out-flow fails (< 1) on this window
    min_out_neg = min(
        sum(
            math.log(q) / math.log(E_neg)
            for q in range(m_neg // i + 1, E_neg // i + 1)
            if is_prime_trial(q)
        )
        for i in range(1, n_neg + 1)
    )
    check(min_out_neg < 1.0, f"Negative control expected min_out < 1, got {min_out_neg}")
    print(
        f"  PASS Negative control (n={n_neg}, m={m_neg}, H={H_neg}): "
        f"max matching={sz_neg}/{n_neg} < {n_neg}, min_out={min_out_neg:.4f} < 1"
    )


# ---------------------------------------------------------------------------
# 2. Verify Theorem 1 integral curve h*(a) via composite Simpson + bisection
# ---------------------------------------------------------------------------

def simpson_integral(f, a: float, b: float, n_panels: int = 2000) -> float:
    if n_panels % 2 == 1:
        n_panels += 1
    h = (b - a) / n_panels
    s = f(a) + f(b)
    for k in range(1, n_panels):
        x = a + k * h
        s += (4.0 if k % 2 == 1 else 2.0) * f(x)
    return s * h / 3.0


def phi_th1(s: float) -> float:
    return 1.0 / (s * math.log(1.0 + 1.0 / s))


def solve_h_star(a: float) -> float:
    lo, hi = 1e-12, 1.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        val = simpson_integral(phi_th1, a, a + mid, 1000)
        if val < 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_h_star_curve() -> None:
    print("[2/4] Verifying Theorem 1 curve h*(a) (composite Simpson + bisection)...")
    a_list = [0.001, 0.01, 0.05, 0.1, 0.2, 0.4, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0]
    prev_h = 0.0
    for a in a_list:
        h = solve_h_star(a)
        check(0.0 < h < 1.0, f"h*({a}) = {h} not in (0, 1)")
        check(h > prev_h, f"h* not strictly increasing at a={a}: {h} <= {prev_h}")
        # Negative control: h - 1e-4 must give integral strictly < 1
        val_minus = simpson_integral(phi_th1, a, a + max(1e-12, h - 1e-4), 1000)
        check(val_minus < 1.0 - 1e-5, f"Negative control failed at a={a}: integral={val_minus}")
        prev_h = h
        if a in (0.01, 0.1, 0.4, 1.0, 10.0, 50.0):
            print(f"  a={a:6.3f}: h*(a) = {h:.8f}")

    # Check small-a asymptotic h*(a) ~ a^{1/e}
    h_small = solve_h_star(1e-5)
    asymp_small = (1e-5) ** (1.0 / math.e)
    rel_small = abs(h_small - asymp_small) / asymp_small
    check(rel_small < 0.01, f"Small-a asymptotic mismatch: {h_small} vs {asymp_small}")
    # Check large-a asymptotic h*(a) = 1 - 1/(2a) + O(1/a^2)
    h_big = solve_h_star(100.0)
    asymp_big = 1.0 - 1.0 / 200.0
    check(abs(h_big - asymp_big) < 1e-4, f"Large-a asymptotic mismatch: {h_big} vs {asymp_big}")
    print(
        f"  PASS asymptotics: h*(1e-5)={h_small:.6f} vs (1e-5)^(1/e)={asymp_small:.6f}; "
        f"h*(100)={h_big:.6f} vs 1-1/200={asymp_big:.6f}"
    )


# ---------------------------------------------------------------------------
# 3. Verify Theorem 3: Unweighted smooth-number obstructions & saddle point
# ---------------------------------------------------------------------------

def smooth_prefix_counts(max_x: int, y: int, primes: list[int]) -> list[int]:
    """Compute Psi(k, y) for 0 <= k <= max_x using sieve/marking (Method A)."""
    is_smooth = bytearray(b"\x01") * (max_x + 1)
    is_smooth[0] = 0
    for p in primes:
        if p > y:
            if p > max_x:
                break
            is_smooth[p : max_x + 1 : p] = bytearray(((max_x - p) // p) + 1)
    pref = [0] * (max_x + 1)
    acc = 0
    for k in range(1, max_x + 1):
        acc += is_smooth[k]
        pref[k] = acc
    return pref


def solve_discrete_saddle(log_x: float, primes_y: list[int]) -> float:
    """Solve sum_{p <= y} log(p) / (p^alpha - 1) = log_x for alpha > 0."""
    def F(a: float) -> float:
        s = 0.0
        for p in primes_y:
            lp = math.log(p)
            s += lp / math.expm1(a * lp)
        return s

    lo, hi = 1e-9, 2.0
    while F(hi) > log_x:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if F(mid) > log_x:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_smooth_ceiling() -> None:
    print("[3/4] Verifying Theorem 3 (discrete Psi(x,y) scan + discrete saddle point)...")
    inv_e = 1.0 / math.e

    # Part A: Exact finite scan of smooth obstructions for n = 1500
    n = 1500
    max_y = 25
    max_E = n * max_y
    primes_all = sieve_primes(max_E)
    best_ratio = 0.0
    best_tuple = None
    for y in [3, 5, 7, 11, 13, 17, 19, 23]:
        E_cap = n * y - 1
        pref = smooth_prefix_counts(E_cap, y, primes_all)
        psi_n = pref[n]
        # For each E in (n, E_cap], largest m < E is found by maximizing E - m
        # subject to pref[E] - pref[m] < psi_n - pref[E // y], i.e.,
        # pref[m] >= pref[E] - (psi_n - pref[E // y]) + 1.
        # Build first-occurrence inverse table for pref
        first_idx: dict[int, int] = {}
        for idx, val in enumerate(pref):
            if val not in first_idx:
                first_idx[val] = idx
        for E in range(n + 1, E_cap + 1):
            lhs = psi_n - pref[E // y]
            if lhs <= 0:
                continue
            target_pref_m = pref[E] - lhs + 1
            if target_pref_m <= 0:
                m_min = 1
            else:
                m_min = first_idx.get(target_pref_m, E)
            if m_min < E:
                length = E - m_min
                ratio = length / (n * math.log(n))
                if ratio > best_ratio:
                    best_ratio = ratio
                    best_tuple = (y, m_min, E, length)
    check(best_tuple is not None, "Expected at least one finite smooth obstruction at n=1500")
    check(
        best_ratio < inv_e,
        f"Finite smooth obstruction at n=1500 exceeded 1/e: {best_ratio} >= {inv_e}",
    )
    print(
        f"  PASS finite exact scan (n={n}, y<=23): max (E-m)/(n log n) = {best_ratio:.6f} < 1/e={inv_e:.6f} "
        f"at (y={best_tuple[0]}, m={best_tuple[1]}, E={best_tuple[2]})"
    )

    # Part B: Verify exact saddle-point properties on real primes up to y <= 50000
    primes_50k = sieve_primes(50000)
    for log_n in [50.0, 200.0, 1000.0]:
        for y in [int(0.5 * log_n), int(log_n), int(5 * log_n), int(log_n ** 1.5)]:
            if y < 5 or y > 50000:
                continue
            py = [p for p in primes_50k if p <= y]
            a_n = solve_discrete_saddle(log_n, py)
            # Check exact monotonicity of alpha * F(alpha) -> alpha(x1,y)/alpha(x2,y) < log(x2)/log(x1)
            log_x1 = log_n - 5.0
            a_x1 = solve_discrete_saddle(log_x1, py)
            check(a_x1 > a_n, f"alpha not decreasing in x: {a_x1} <= {a_n}")
            check(
                a_x1 / a_n < log_n / log_x1,
                f"Exact alpha ratio bound failed: {a_x1/a_n} >= {log_n/log_x1}",
            )
            # Check (1 - a)^{1/a - 1} * y^{1 - a} / log_n < (1 - a)^{1/a} < 1/e (for a < 1)
            if a_n < 0.99:
                c_exact = ((1.0 - a_n) ** (1.0 / a_n - 1.0)) * (y ** (1.0 - a_n)) / log_n
                c_bound = (1.0 - a_n) ** (1.0 / a_n)
                check(c_bound < inv_e, f"(1-a)^(1/a) not < 1/e at a={a_n}")
                check(c_exact < inv_e, f"Discrete saddle C_exact={c_exact} >= 1/e at log_n={log_n}, y={y}")

    # Negative control: convexity inequality 1 - theta^alpha >= alpha*(1 - theta) holds for alpha in (0, 1]
    # and FAILS for alpha > 1
    for alpha in [0.1, 0.5, 0.99]:
        for theta in [0.01, 0.5, 0.99]:
            check(1.0 - theta ** alpha >= alpha * (1.0 - theta) - 1e-12, "Convexity bound failed for alpha <= 1")
    viol = (1.0 - 0.5 ** 1.5) - 1.5 * (1.0 - 0.5)
    check(viol < -0.05, f"Negative control for alpha=1.5 did not violate inequality: diff={viol}")
    print(f"  PASS discrete saddle-point bounds & convexity negative control (alpha=1.5 diff={viol:.4f} < 0)")


# ---------------------------------------------------------------------------
# 4. Verify Theorem 4: Weighted variational 1/e ceiling + non-monotone control
# ---------------------------------------------------------------------------

def solve_L_phi(phi_vals: list[float], du: float, phi0: float | None = None) -> float:
    if phi0 is None:
        phi0 = max(phi_vals)
    # Check if integral at phi0 + eps is <= 1
    def F(L: float) -> float:
        return sum(v / (L - v) for v in phi_vals if v > 0.0) * du

    if F(phi0 + 1e-9) <= 1.0:
        return phi0
    lo = phi0 + 1e-9
    hi = max(phi0 + 2.0, sum(phi_vals) * du * 2.0 + phi0)
    while F(hi) > 1.0:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if F(mid) > 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_variational_barrier() -> None:
    print("[4/4] Verifying Theorem 4 (variational 1/e barrier + non-monotone negative control)...")
    inv_e = 1.0 / math.e
    U_MAX = 60.0
    N = 6000
    du = U_MAX / N
    grid = [(k + 0.5) * du for k in range(N)]

    families = [
        ("step_d40", [1.0 if u <= 40.0 else 0.0 for u in grid]),
        ("two_step", [1.0 if u <= 5.0 else (0.6 if u <= 35.0 else 0.0) for u in grid]),
        ("exp_0.2", [math.exp(-0.2 * u) for u in grid]),
        ("power_p2", [(1.0 + u / 10.0) ** (-2.0) for u in grid]),
        (
            "turturean",
            [((1.0 - math.sqrt(u / 30.0)) / (1.0 + math.sqrt(u / 30.0))) if u < 30.0 else 0.0 for u in grid],
        ),
        (
            "singular_L_eq_phi0",
            [max(0.0, 1.0 - 2.5 * math.sqrt(u)) if u <= 0.16 else 0.0 for u in grid],
        ),
    ]

    for name, pvals in families:
        L = solve_L_phi(pvals, du, phi0=1.0)
        mass = sum(pvals) * du
        check(L > mass, f"{name}: L={L} not > integral(phi)={mass}")
        # Check bathtub inequality & s*I(s)/L < 1/e across s
        best_val = 0.0
        # Precompute suffix integrals for A(s) and I(s)
        suff_A = [0.0] * (N + 1)
        suff_I = [0.0] * (N + 1)
        for k in range(N - 1, -1, -1):
            suff_A[k] = suff_A[k + 1] + pvals[k] * du
            suff_I[k] = suff_I[k + 1] + (pvals[k] / grid[k]) * du
        for k in range(5, N, 5):
            s = k * du
            h = pvals[k]
            A = suff_A[k]
            I_s = suff_I[k]
            if h > 1e-12:
                bt_rhs = h * math.log(1.0 + A / (s * h))
                check(
                    I_s <= bt_rhs + 1e-3,
                    f"{name} at s={s}: Bathtub violated I(s)={I_s} > {bt_rhs}",
                )
            ratio = s * I_s / L
            if ratio > best_val:
                best_val = ratio
        check(best_val < inv_e, f"{name}: sup s*I(s)/L = {best_val} >= 1/e")
        print(f"  PASS {name:18s}: L={L:8.4f}, mass={mass:8.4f}, max s*I(s)/L = {best_val:.6f} < 1/e")

    # Negative control: non-monotone weight phi(u) = 1_{[10, 20]}(u) MUST break 1/e!
    non_mono = [1.0 if 10.0 <= u <= 20.0 else 0.0 for u in grid]
    L_nm = solve_L_phi(non_mono, du)  # exact L = 1 + 10 = 11
    idx_10 = int(10.0 / du)
    I_10 = sum(non_mono[k] / grid[k] for k in range(idx_10, N)) * du
    ratio_nm = 10.0 * I_10 / L_nm
    check(
        ratio_nm > 0.60 > inv_e,
        f"Negative control (non-monotone weight) failed to exceed 1/e: got {ratio_nm}",
    )
    print(
        f"  PASS Negative control (non-monotone 1_[10,20]): L={L_nm:.4f}, "
        f"10*I(10)/L = {ratio_nm:.6f} >> 1/e={inv_e:.6f}"
    )


def main() -> None:
    verify_prime_quotient_criterion()
    verify_h_star_curve()
    verify_smooth_ceiling()
    verify_variational_barrier()
    print("ALL VERIFICATION CHECKS PASSED (verify_all.py).")


if __name__ == "__main__":
    main()
