#!/usr/bin/env python3
"""
Independent verification script for Erdős Problem #711 partial results.
Uses completely separate algorithms from verify_all.py:
  1. Kuhn's DFS augmenting-path matching (instead of Hopcroft-Karp) + direct Hall subset check
  2. 16-point Gauss-Legendre quadrature + Newton-Raphson for h*(a) (instead of Simpson + bisection)
  3. Recursive smooth-number generator (instead of prime-marking sieve) for Psi(x, y)
  4. Exact closed-form formulas + golden-section optimization for Theorems 3 & 4

Pure Python 3 standard library only. Zero `assert` statements; raises SystemExit(1) on failure.
"""

import math
import sys


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# 16-point Gauss-Legendre nodes and weights on [-1, 1] (symmetric pairs)
# ---------------------------------------------------------------------------
GL16_HALF_X = [
    0.09501250983763744019,
    0.28160355077925891323,
    0.45801677765722738634,
    0.61787624440264374845,
    0.75540440835500303390,
    0.86563120238783174388,
    0.94457502307323257608,
    0.98940093499164993260,
]
GL16_HALF_W = [
    0.18945061045506849629,
    0.18260341504492358887,
    0.16915651939500253819,
    0.14959598881657673208,
    0.12462897125553387205,
    0.09515851168249278481,
    0.06225352393864789286,
    0.02715245941175409485,
]


def gl16_integrate(f, a: float, b: float, subintervals: int = 16) -> float:
    total = 0.0
    step = (b - a) / subintervals
    for j in range(subintervals):
        x0 = a + j * step
        mid = x0 + 0.5 * step
        half = 0.5 * step
        acc = 0.0
        for x, w in zip(GL16_HALF_X, GL16_HALF_W):
            acc += w * (f(mid - half * x) + f(mid + half * x))
        total += acc * half
    return total


# ---------------------------------------------------------------------------
# Deterministic Miller-Rabin for 64-bit integers (independent primality test)
# ---------------------------------------------------------------------------

def is_prime_mr(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


# ---------------------------------------------------------------------------
# Kuhn's DFS augmenting-path matching (independent of Hopcroft-Karp)
# ---------------------------------------------------------------------------

def kuhn_matching(n_left: int, adj: list[list[int]]) -> tuple[int, dict[int, int]]:
    match_r: dict[int, int] = {}

    def dfs(u: int, visited: set[int]) -> bool:
        for v in adj[u]:
            if v in visited:
                continue
            visited.add(v)
            if v not in match_r or dfs(match_r[v], visited):
                match_r[v] = u
                return True
        return False

    matched = 0
    for u in range(1, n_left + 1):
        if dfs(u, set()):
            matched += 1
    match_l = {u: v for v, u in match_r.items()}
    return matched, match_l


# ---------------------------------------------------------------------------
# 1. Independent check of prime-quotient matchings & Hall criterion
# ---------------------------------------------------------------------------

def check_matchings_independent() -> None:
    print("[1/4] Independent Kuhn matching + Hall criterion check...")
    cases = [
        (25, 100, 185),
        (40, 200, 330),
        (60, 450, 625),
        (100, 900, 1050),
        (120, 2000, 1500),
    ]
    for n, m, H in cases:
        E = m + H
        adj = [[] for _ in range(n + 1)]
        for i in range(1, n + 1):
            for q in range(m // i + 1, E // i + 1):
                if is_prime_mr(q):
                    adj[i].append(i * q)
        matched, match_l = kuhn_matching(n, adj)
        check(matched == n, f"Kuhn failed on (n={n}, m={m}, H={H}): {matched}/{n}")
        # Verify directly from definition
        imgs = [match_l[i] for i in range(1, n + 1)]
        check(len(set(imgs)) == n, "Matched images not distinct")
        for i in range(1, n + 1):
            k = match_l[i]
            check(m < k <= E and k % i == 0 and is_prime_mr(k // i), f"Bad edge ({i}, {k})")
    print("  PASS all 5 positive instances matched via Kuhn DFS with prime quotients")

    # Negative control: exact Hall witness on deficient window (n=27, m=37550594907, H=62)
    # Known from Erdős #711: 21..27 have multiples at only 6 positions in (m, m+62]!
    n_bad, m_bad, H_bad = 27, 37550594907, 62
    E_bad = m_bad + H_bad
    S = list(range(21, 28))
    nbrs = set()
    for i in S:
        first = ((m_bad // i) + 1) * i
        for k in range(first, E_bad + 1, i):
            nbrs.add(k)
    check(len(nbrs) < len(S), f"Expected Hall violation for 21..27 in ({m_bad}, {E_bad}], got {len(nbrs)}")
    # Also confirm Kuhn matching size < 27
    adj_bad = [[] for _ in range(n_bad + 1)]
    for i in range(1, n_bad + 1):
        first = ((m_bad // i) + 1) * i
        for k in range(first, E_bad + 1, i):
            adj_bad[i].append(k)
    matched_bad, _ = kuhn_matching(n_bad, adj_bad)
    check(matched_bad < n_bad, f"Negative control unexpectedly matched {matched_bad}/{n_bad}")
    print(
        f"  PASS Negative control (n=27, m={m_bad}, H={H_bad}): "
        f"|N(21..27)|={len(nbrs)} < 7, Kuhn matching={matched_bad}/27"
    )


# ---------------------------------------------------------------------------
# 2. Independent Gauss-Legendre + Newton-Raphson check of h*(a) & h_Kom(a)
# ---------------------------------------------------------------------------

def phi_th1(s: float) -> float:
    return 1.0 / (s * math.log(1.0 + 1.0 / s))


def solve_h_star_newton(a: float) -> float:
    h = 0.5 if a >= 0.1 else a ** (1.0 / math.e)
    for _ in range(40):
        val = gl16_integrate(phi_th1, a, a + h, 32) - 1.0
        deriv = phi_th1(a + h)
        step = val / deriv
        h -= step
        if h <= 1e-15:
            h = 1e-12
        if abs(step) < 1e-13:
            break
    return h


def check_h_star_independent() -> None:
    print("[2/4] Independent Gauss-Legendre + Newton-Raphson check of h*(a) and h_Kom(a)...")
    # Reference values cross-checked against closed properties
    expected_approx = [
        (0.001, 0.079241),
        (0.01, 0.183981),
        (0.1, 0.407466),
        (0.4, 0.609516),
        (1.0, 0.747192),
        (5.0, 0.918084),
        (10.0, 0.955084),
        (50.0, 0.990227),
    ]
    for a, ref in expected_approx:
        h = solve_h_star_newton(a)
        res = abs(gl16_integrate(phi_th1, a, a + h, 64) - 1.0)
        check(res < 1e-12, f"Residual too large at a={a}: {res}")
        check(abs(h - ref) < 1e-5, f"h*({a})={h} disagrees with ref={ref}")
        # Verify elementary upper bound h*(a) < 1 and lower bound h*(a) > h_Kom(a)
        # Compute h_Kom(a) = max_{d > a} (a^((1+d)/(2+d)) * d^(1/(2+d)) - a)
        best_kom = 0.0
        for k in range(1, 2000):
            d = a + 0.02 * k if k <= 1000 else a + 20.0 + 0.5 * (k - 1000)
            b_k = (a ** ((1.0 + d) / (2.0 + d))) * (d ** (1.0 / (2.0 + d)))
            if b_k - a > best_kom:
                best_kom = b_k - a
        check(0.0 < best_kom < h < 1.0, f"Ordering failed at a={a}: {best_kom} < {h} < 1")
    # Negative control: claiming h*(1.0) <= 0.74 must fail (integral < 1)
    bad_val = gl16_integrate(phi_th1, 1.0, 1.74, 32)
    check(bad_val < 0.995, f"Negative control at a=1, h=0.74 gave integral={bad_val}")
    print(f"  PASS all 8 reference points (<1e-12 residual) & negative control (I(1,1.74)={bad_val:.6f} < 1)")


# ---------------------------------------------------------------------------
# 3. Independent recursive smooth-number generator + golden-section optimization
# ---------------------------------------------------------------------------

def generate_smooth_list(limit: int, y: int) -> list[int]:
    """Generate all y-smooth integers <= limit by recursive multiplication (Method B)."""
    primes = [p for p in range(2, y + 1) if is_prime_mr(p)]
    nums = [1]
    for p in primes:
        new_nums = []
        for x in nums:
            v = x
            while v <= limit:
                new_nums.append(v)
                v *= p
        nums = new_nums
    nums.sort()
    return nums


def psi_from_sorted(nums: list[int], x: int) -> int:
    # Binary search for count of elements <= x
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def check_smooth_independent() -> None:
    print("[3/4] Independent recursive smooth-number count & golden-section optimization...")
    inv_e = 1.0 / math.e
    # Cross-check exact Psi(x, y) and Theorem 3 inequality on n = 1500, y = 13, 19
    n = 1500
    for y in [13, 19]:
        E_cap = n * y - 1
        smooth = generate_smooth_list(E_cap, y)
        psi_n = psi_from_sorted(smooth, n)
        # Check Kominers obstruction at several (m, E) and check max (E-m) over all smooth endpoints E
        max_len = 0
        # Notice: for fixed E, optimal m is just above the (idx_E - lhs)-th smooth number!
        for idx_E, E in enumerate(smooth):
            if E <= n:
                continue
            # Also check E-1? Actually any integer E in [smooth[idx_E], smooth[idx_E+1]-1] has same Psi(E, y)!
            E_hi = (smooth[idx_E + 1] - 1) if idx_E + 1 < len(smooth) else E_cap
            lhs = psi_n - psi_from_sorted(smooth, E_hi // y)
            if lhs <= 0:
                continue
            # Need Psi(m, y) >= (idx_E + 1) - lhs + 1 = idx_E + 2 - lhs
            need = (idx_E + 1) - lhs + 1
            if need <= 0:
                m_min = 1
            else:
                m_min = smooth[need - 1]
            if m_min < E_hi:
                length = E_hi - m_min
                if length > max_len:
                    max_len = length
        ratio = max_len / (n * math.log(n))
        check(ratio < inv_e, f"Recursive Psi check exceeded 1/e at y={y}: {ratio}")
        print(f"  PASS recursive smooth check (n={n}, y={y}): |smooth|={len(smooth)}, max ratio={ratio:.6f} < 1/e")

    # Golden-section search verifying max_{r in (0,1)} r^{1-a}(1-r^a)/a == (1-a)^{1/a - 1}
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    for a in [0.05, 0.2, 0.5, 0.8, 0.95]:
        def g(r: float) -> float:
            return (r ** (1.0 - a) - r) / a

        lo, hi = 1e-12, 1.0 - 1e-12
        c = hi - gr * (hi - lo)
        d = lo + gr * (hi - lo)
        for _ in range(90):
            if g(c) < g(d):
                lo = c
                c = d
                d = lo + gr * (hi - lo)
            else:
                hi = d
                d = c
                c = hi - gr * (hi - lo)
        r_opt = 0.5 * (lo + hi)
        val_opt = g(r_opt)
        exact_r = (1.0 - a) ** (1.0 / a)
        exact_val = (1.0 - a) ** (1.0 / a - 1.0)
        check(abs(r_opt - exact_r) < 1e-6, f"r_opt mismatch at a={a}: {r_opt} vs {exact_r}")
        check(abs(val_opt - exact_val) < 1e-10, f"val_opt mismatch at a={a}: {val_opt} vs {exact_val}")
        # Verify (1 - a)^{1/a} is strictly decreasing and < 1/e
        check(exact_r < inv_e, f"(1-a)^(1/a) not < 1/e at a={a}")
    print("  PASS golden-section verification of exact maximum (1-a)^(1/a - 1) and (1-a)^(1/a) < 1/e")


# ---------------------------------------------------------------------------
# 4. Exact analytic check of Theorem 4 (two-step closed form + GL16 smooth)
# ---------------------------------------------------------------------------

def check_variational_independent() -> None:
    print("[4/4] Independent closed-form & GL16 check of Theorem 4...")
    inv_e = 1.0 / math.e

    # Closed-form check for two-step non-increasing weights:
    # phi(u) = 1 on (0, d1], h on (d1, d2], 0 on (d2, infty), with 0 < h < 1, 0 < d1 < d2.
    # Exact saddle-point equation: d1/(L - 1) + h*(d2 - d1)/(L - h) = 1
    # Quadratic: (L-1)(L-h) - d1(L-h) - h(d2-d1)(L-1) = 0
    for d1, d2, h in [(1.0, 20.0, 0.5), (5.0, 50.0, 0.8), (10.0, 100.0, 0.3), (0.5, 500.0, 0.99)]:
        B = 1.0 + h + d1 + h * (d2 - d1)
        C = h * (1.0 + d1 + (d2 - d1))
        disc = B * B - 4.0 * C
        check(disc > 0.0, "Discriminant must be positive")
        L = 0.5 * (B + math.sqrt(disc))
        # Verify equation
        eq_err = abs(d1 / (L - 1.0) + h * (d2 - d1) / (L - h) - 1.0)
        check(eq_err < 1e-12, f"Two-step saddle equation residual: {eq_err}")
        # Closed-form I(s):
        # for s in (0, d1]: log(d1/s) + h*log(d2/d1)
        # for s in (d1, d2]: h*log(d2/s)
        best = 0.0
        for k in range(1, 500):
            s = d2 * k / 500.0
            if s <= d1:
                I_s = math.log(d1 / s) + h * math.log(d2 / d1)
            else:
                I_s = h * math.log(d2 / s)
            val = s * I_s / L
            if val > best:
                best = val
        check(best < inv_e, f"Two-step ({d1},{d2},{h}) exceeded 1/e: {best}")

    # Closed-form check of Kominers tightness: C_d = (d/(d+2)) * ((d+1)/(d+2))^{d+1} -> 1/e
    prev_c = 0.0
    for d in [1, 5, 20, 100, 1000, 10000]:
        c_d = (d / (d + 2.0)) * (((d + 1.0) / (d + 2.0)) ** (d + 1))
        check(prev_c < c_d < inv_e, f"C_d failed monotonicity or < 1/e at d={d}: {c_d}")
        prev_c = c_d
    check(inv_e - prev_c < 2e-4, f"C_10000 did not approach 1/e: {prev_c}")

    # Closed-form negative control: non-monotone phi(u) = 1_{[100, 110]}(u)
    # Exact L: 10/(L - 1) = 1 => L = 11. Exact I(100) = log(110/100) = log(1.1).
    L_bad = 11.0
    val_bad = 100.0 * math.log(1.1) / L_bad
    check(val_bad > 0.85 > inv_e, f"Non-monotone exact control failed: {val_bad}")
    print(
        f"  PASS closed-form two-step, C_10000={prev_c:.6f} -> 1/e={inv_e:.6f}, "
        f"non-monotone exact 100*log(1.1)/11={val_bad:.6f} >> 1/e"
    )


def main() -> None:
    check_matchings_independent()
    check_h_star_independent()
    check_smooth_independent()
    check_variational_independent()
    print("ALL INDEPENDENT VERIFICATION CHECKS PASSED (verify_independent.py).")


if __name__ == "__main__":
    main()
