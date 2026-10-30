"""Individual Migdal-Kadanoff trajectories from Wilson starts, SU(2) and U(1) (paper, Remark (a) and Section 6).
Run: python3 mk_trajectories.py        (a few minutes; all asserts must pass)

Function space: a normalized class function W = sum_n b_n chi_{n/2}, b_n = (n+1) c_n, c_0 = 1, is enclosed as
(p, eta): an interval vector p_0..p_N (mpmath.iv, outward rounded) and eta >= ||e||, where W = p* + e for some p* in
the box and ||f|| = sum_n |b_n| (n+1).  This norm is submultiplicative and sup|f| <= ||f||.
MK step (b = 2, d = 4): W -> W^4 / int W^4 (bond moving), then c_n -> c_n^4 (decimation).
Exit test: 18 sup|W - 1| < 1, which implies (Dob) since (M - m)/(M + m) <= sup|W - 1| for a weight with c_0 = 1.

 1. SU(2), Wilson beta_W = 2.5: certified entry into (Dob) after 9 MK steps.
 2. U(1), Wilson beta = 2 (W = sum_n a_n e^{in theta}, Wiener norm): certified c_1 enclosures for 13 MK steps.
 3. U(1) in floating point (not certified): steps until 18 (M - m)/(M + m) < 1 on a 4096-point grid.
"""
import math

import numpy as np
from mpmath import iv, mp


def bessel_I(nu, x, K=None):
    """Enclosure of I_nu(x), x > 0 an interval, nu integer >= 0: series plus geometric remainder."""
    if K is None:
        K = int(float(x.b)) + 40
    h2 = (x / 2) ** 2
    term = (x / 2) ** nu / iv.mpf(math.factorial(nu))
    s = iv.mpf(0)
    for k in range(K):
        s += term
        term = term * h2 / ((k + 1) * (k + 1 + nu))
    q = h2 / ((K + 1) * (K + 1 + nu))
    assert q.b < 0.5
    return s + iv.mpf([0, (term / (1 - q)).b])


# ---------------------------------------------------------------- SU(2)
def wilson(beta, N):
    """exp(beta cos theta), normalized: c_n = I_{n+1}(beta)/I_1(beta).  Tail bound from
    I_m(x) <= (x/2)^m/m! exp(x^2/(4(m+1))) with term ratio <= ((m+1)/m)^2 (x/2)/(m+1) < 1."""
    x = iv.mpf(beta)
    I1 = bessel_I(1, x)
    p = [(n + 1) * bessel_I(n + 1, x) / I1 for n in range(N + 1)]
    m = N + 2
    first = iv.mpf(m) ** 2 * (x / 2) ** m / iv.mpf(math.factorial(m)) * iv.exp(x ** 2 / (4 * (m + 1)))
    q = (iv.mpf(m + 1) / m) ** 2 * (x / 2) / (m + 1)
    assert q.b < 1
    return p, mp.mpf((first / I1 / (1 - q)).b)


def norm_up(v, start=0):
    return mp.mpf(sum((abs(v[n]) * (n + 1) for n in range(start, len(v))), iv.mpf(0)).b)


def mul(A, B, N):
    """Product of enclosures (chi_a chi_b = sum_{c = |a-b|, step 2}^{a+b} chi_c); modes above N go to the tail."""
    p, ep = A
    q, eq = B
    out = [iv.mpf(0) for _ in range(2 * N + 1)]
    for a, pa in enumerate(p):
        for b, qb in enumerate(q):
            pq = pa * qb
            for c in range(abs(a - b), a + b + 1, 2):
                out[c] += pq
    eta = norm_up(out, N + 1) + norm_up(p) * eq + norm_up(q) * ep + ep * eq
    return out[: N + 1], mp.mpf(iv.mpf(eta).b)


def normalize(A):
    """divide by the zero mode (SU(2) and U(1) alike)"""
    p, eta = A
    f0 = p[0] + iv.mpf([-eta, eta])
    assert f0.a > 0
    return [v / f0 for v in p], mp.mpf((iv.mpf(eta) / iv.mpf(f0.a)).b)


def decimate(A, power=4):
    """c_n -> c_n^power on a normalized positive weight (|c_n| <= 1, so the tail can only shrink)."""
    p, eta = A
    newp = []
    for n, v in enumerate(p):
        c = v / (n + 1) + iv.mpf([-eta, eta]) / (n + 1) ** 2
        c = iv.mpf([max(c.a, -1), min(c.b, 1)])
        newp.append((n + 1) * c ** power)
    cmax = min(mp.mpf(1), eta / (len(p) + 1) ** 2)
    newp[0] = iv.mpf(1)
    return newp, eta * cmax ** (power - 1)


def eps_up(A):
    """upper bound on sup|W - 1| for normalized W"""
    p, eta = A
    s = abs(p[0] - 1)
    for n in range(1, len(p)):
        s += abs(p[n]) * (n + 1)
    return mp.mpf(s.b) + eta


def mk_step(A, N):
    A2 = normalize(mul(A, A, N))
    return decimate(normalize(mul(A2, A2, N)))


def flow_mk(beta, N=80, kmax=50):
    A = wilson(beta, N)
    for k in range(kmax + 1):
        e = eps_up(A)
        ch = A[0][1] / 2 + iv.mpf([-A[1], A[1]]) / 4
        print(f"   step {k:2d}: c_1/2 in [{float(ch.a):.10f}, {float(ch.b):.10f}], sup|W - 1| <= {float(e):.4e}")
        if 18 * e < 1:
            return k, e
        A = mk_step(A, N)
    return None, None


# ---------------------------------------------------------------- U(1): a_{-n} = a_n, a_0 = 1, stored for n >= 0
def u1_wilson(beta, N):
    x = iv.mpf(beta)
    I0 = bessel_I(0, x)
    p = [bessel_I(n, x) / I0 for n in range(N + 1)]
    m = N + 1
    first = (x / 2) ** m / iv.mpf(math.factorial(m)) * iv.exp(x ** 2 / (4 * (m + 1)))
    q = (x / 2) / (m + 1)
    assert q.b < 1
    return p, mp.mpf((2 * first / I0 / (1 - q)).b)


def u1_norm(p, start=0):
    s = sum((abs(v) for v in p[max(start, 1):]), iv.mpf(0)) * 2
    return mp.mpf((s + (abs(p[0]) if start == 0 else 0)).b)


def u1_mul(A, B, N):
    p, ep = A
    q, eq = B
    g = lambda v, n: v[abs(n)] if abs(n) < len(v) else iv.mpf(0)
    out = [sum((g(p, m) * g(q, n - m) for m in range(-N, N + 1)), iv.mpf(0)) for n in range(2 * N + 1)]
    return out[: N + 1], mp.mpf(iv.mpf(u1_norm(out, N + 1) + u1_norm(p) * eq + u1_norm(q) * ep + ep * eq).b)


def u1_decimate(A, power=4):
    p, eta = A
    newp = [iv.mpf(1)]
    for v in p[1:]:
        c = v + iv.mpf([-eta, eta]) / 2
        newp.append(iv.mpf([max(c.a, -1), min(c.b, 1)]) ** power)
    return newp, eta * min(mp.mpf(1), eta / 2) ** (power - 1)


def u1_float_steps(beta, kmax, N=120, grid=4096):
    """floating point only: MK steps until 18 (M - m)/(M + m) < 1, M, m = max, min of W on a grid"""
    from scipy.special import ive
    a = ive(np.arange(N + 1), beta) / ive(0, beta)
    cos = np.cos(np.outer(np.arange(1, N + 1), np.linspace(0, math.pi, grid)))
    for k in range(kmax + 1):
        with np.errstate(all="ignore"):     # spurious BLAS flags on some platforms; finiteness checked below
            W = 1 + 2 * a[1:] @ cos
        assert np.isfinite(W).all()
        M, m = W.max(), W.min()
        if 18 * (M - m) / (M + m) < 1:
            return k, a[1]
        full = np.concatenate([a[:0:-1], a])
        w = np.convolve(full, full)
        w = np.convolve(w, w)
        c = len(w) // 2
        a = np.clip(w[c:c + N + 1] / w[c], 0, 1) ** 4
    return None, a[1]


if __name__ == "__main__":
    mp.dps = iv.dps = 40
    for nu, x in [(0, 2.5), (1, 2.5), (5, 10), (30, 10)]:
        I = bessel_I(nu, iv.mpf(x))
        assert I.a <= mp.besseli(nu, x) <= I.b
    N = 60
    A = wilson(2.5, N)
    A4 = normalize(mul(normalize(mul(A, A, N)), normalize(mul(A, A, N)), N))
    B = wilson(10.0, N)                          # W_beta^4 = W_{4 beta}: exact identity, tests mul/normalize/tail
    for n in range(N + 1):
        assert abs(A4[0][n] - B[0][n]).b <= A4[1] + B[1] + (A4[0][n].b - A4[0][n].a) + (B[0][n].b - B[0][n].a) + mp.mpf(10) ** -25
    print("machinery checks pass (Bessel enclosures, W_2.5^4 = W_10)")

    print("1. SU(2), Wilson beta_W = 2.5, certified MK trajectory, exit test 18 sup|W - 1| < 1")
    mp.dps = iv.dps = 120            # interval widths grow about like ||W||^2 per squaring
    k, e = flow_mk(2.5, N=80)
    print(f"   certified entry into (Dob) after {k} MK steps (18 sup|W - 1| <= {float(18 * e):.4f})")
    assert k == 9

    print("2. U(1), Wilson beta = 2, certified MK trajectory")
    mp.dps = iv.dps = 80
    N = 60
    A = u1_wilson(2.0, N)
    c1 = []
    for k in range(14):
        c = A[0][1] + iv.mpf([-A[1], A[1]])
        c1.append(c)
        print(f"   step {k:2d}: c_1 in [{float(c.a):.8f}, {float(c.b):.8f}]")
        if k == 13:
            break
        A2 = normalize(u1_mul(A, A, N))
        A = u1_decimate(normalize(u1_mul(A2, A2, N)))
    assert c1[13].a > 0.76 and c1[13].b < 0.77      # after 13 steps c_1 is still about 0.768

    print("3. U(1) in floating point (not certified)")
    res = {}
    for beta, kmax in [(1.0, 3000), (1.2, 3000), (2.0, 3000)]:
        k, a1 = res[beta] = u1_float_steps(beta, kmax)
        print(f"   beta = {beta}: " + (f"enters (Dob) after {k} steps" if k is not None else f"not in (Dob) after {kmax} steps, c_1 = {a1:.8f}"))
    assert res[1.0][0] == 1397 and res[1.2][0] is None and res[2.0][0] is None
    print("all asserts pass")
