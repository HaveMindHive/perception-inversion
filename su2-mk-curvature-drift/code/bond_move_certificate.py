"""Bond-move certificate for the SU(2) Migdal-Kadanoff step (heat-kernel likelihood-ratio inequality).
Run: python3 bond_move_certificate.py [quick]      (one core; all asserts must pass; about 5 minutes)

Conventions: theta = SU(2) half-angle, x = cos theta, K_t = sum (n+1) e^{-n(n+2)t/4} U_n(x),
q = e^{-t/4}, a_n = q^{2n-1}, b_n = 2 a_n/((1 - a_n)^2 + 2 a_n (1 + x)) = 1/(c_n + x), c_n = cosh((2n-1)t/4).
Jacobi triple product: K_t = C(t) prod_n u_n(x) * B,  L_t := d/dx log K_t = B - S2/B = 2 e2/B,
S_k = sum b_n^k, e2 = sum_{i<j} b_i b_j.  m_lam = monomial symmetric function of the b_n (sum over DISTINCT indices).

 A  chain bookkeeping: flow range, parameter ranges a = sigma(t), 2 sigma(t) needed by the decimation link
 B  side result: T[L_a] := 3L + 5x L' - (1-x^2) L'' >= 0 certified for a in [0.125, 3], x in [-1, 1]
    (cancellation-free form B^3 T[L] = sum_lam k_lam(x) m_lam; each m_lam is decreasing in a and in x)
 C  bond move K_t^4 >=_LR K_sigma, 1/sigma = 4/t - 1/2 + 1/50, certified for t in [0.48828125, 3.4034]
    (4 e2(t) B(sigma) <= e2(sigma) B(t) on [-1, 1])        <- the chain link used in the paper
 K  kill checks: enclosures contain independent 50-digit values; false strengthened targets are rejected
 D  numerics only (not a certificate): quadrant lemma S1 on a float grid + 20-digit spot checks, and the score
    lemma on random extreme members of D_a
"""
import math
import os
import sys
import time

import mpmath as mp
import numpy as np
from mpmath import iv

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("CERT_CACHE", os.path.join(HERE, "cache"))   # scratch tables; set CERT_CACHE to a fresh
#                                                                       directory to force full recomputation
DATA = os.path.join(CACHE, "bond_move")
os.makedirs(DATA, exist_ok=True)
iv.dps = 40
U = 2.0 ** -53
INFL = 1e-10  # relative inflation covering all float roundings of the positive DP sums (<= ~2e4 roundings * u)

# =====================================================================================================================
# rigorous inputs: a_n and 1 - a_n as float enclosures (mpmath.iv), tail bound
# =====================================================================================================================
_AC = {}


def a_encl(t):
    """float arrays al <= a_n <= ah, ol <= 1 - a_n <= oh (n = 1..N), and tau >= sum_{n>N} b_n (all x in [-1, 1])"""
    key = float(t)
    if key in _AC:
        return _AC[key]
    ti = iv.mpf(key)  # t is a dyadic float: exact
    N = int(math.ceil((4 * 60 / key + 1) / 2)) + 2  # a_{N+1} <= e^{-60}
    q = iv.exp(-ti / 4)
    q2 = q * q
    an = q
    al, ah, ol, oh = (np.empty(N) for _ in range(4))
    for n in range(N):
        om = 1 - an  # 40 digits: relative accuracy of 1 - a_n >= 1e-35 for a_1 >= 1 - 0.04
        al[n], ah[n] = float(mp.mpf(an.a)), float(mp.mpf(an.b))
        ol[n], oh[n] = float(mp.mpf(om.a)), float(mp.mpf(om.b))
        an = an * q2
    al, ol = np.nextafter(al, -np.inf), np.nextafter(ol, -np.inf)
    ah, oh = np.nextafter(ah, np.inf), np.nextafter(oh, np.inf)
    # tail: b_n <= 2 a_n/(1 - a_n)^2 <= 2 a_n/(1 - a_{N+1})^2, sum_{n > N} a_n = a_{N+1}/(1 - q^2)
    aN = float(mp.mpf(an.b))
    tau = 2 * aN / (1 - aN) ** 2 / float(mp.mpf((1 - q2).a)) * (1 + 1e-6)
    _AC[key] = (al, ah, ol, oh, tau)
    return _AC[key]


def b_lo_hi(t, x, lower):
    """b_n(t, x) lower (or upper) bounds, shape (len(x), N); exact b_n = 2a/((1-a)^2 + 2a(1+x)) is increasing in a"""
    al, ah, ol, oh, tau = a_encl(t)
    xp = (1.0 + np.asarray(x, dtype=float))[:, None]  # x dyadic: 1 + x exact
    if lower:
        v = 2 * al / (oh * oh + 2 * ah * xp) * (1 - 8 * U)
    else:
        v = 2 * ah / (ol * ol + 2 * al * xp) * (1 + 8 * U)
    return v, tau


# =====================================================================================================================
# monomial symmetric functions by a positive DP (no subtraction anywhere)
# =====================================================================================================================
STATES = sorted([(c1, c2, c3) for c1 in range(5) for c2 in range(4) for c3 in range(3)
                 if c1 + 2 * c2 + 3 * c3 <= 6 and c1 + c2 + c3 <= 4], key=lambda c: -(c[0] + 2 * c[1] + 3 * c[2]))


def msym(b, states=STATES):
    """dict state (c1, c2, c3) -> m_lam(b) for lam = 1^c1 2^c2 3^c3, b of shape (P, N).
    Positive DP over items, vectorized: v_c[:, n] = sum_{k <= n} sum_p v_{c - e_p}[:, k - 1] b_k^p (cumsum, all terms >= 0)"""
    P, N = b.shape
    pw = (None, b, b * b, b * b * b)
    full = {}
    for c in sorted(states, key=lambda c: c[0] + 2 * c[1] + 3 * c[2]):
        if c == (0, 0, 0):
            full[c] = np.ones((P, N))
            continue
        acc = np.zeros((P, N))
        for p in (1, 2, 3):
            if c[p - 1] >= 1:
                d = list(c)
                d[p - 1] -= 1
                d = tuple(d)
                if d in full:
                    prev = np.empty((P, N))
                    prev[:, 0] = 1.0 if d == (0, 0, 0) else 0.0
                    prev[:, 1:] = full[d][:, :-1]
                    acc += prev * pw[p]
        full[c] = np.cumsum(acc, axis=1)
    return {c: v[:, -1].copy() for c, v in full.items()}


def tail_add(val, tau):
    """upper-bound correction: m_lam(all n) - m_lam(n <= N) <= len(lam) * tau * prod_{other parts}(S_p + tau)"""
    S = {1: val[(1, 0, 0)], 2: val[(0, 1, 0)], 3: val[(0, 0, 1)]}
    big = np.maximum.reduce([S[1], S[2], S[3], np.ones_like(S[1])]) + tau
    out = {}
    for c, v in val.items():
        k = sum(c)
        out[c] = v + (k * tau * big ** max(k - 1, 0) if k else 0)
    return out


# B^3 T[L] = N0 + 5x N1 + (1 - x^2) N2 with (exact integer coefficients; symbolic expansion, kill-checked in part K):
N0 = {(4, 0, 0): 72, (2, 1, 0): 30, (0, 2, 0): 12, (1, 0, 1): 6}           # 3 B^2 (B^2 - S2)
N1 = {(3, 1, 0): -6, (1, 2, 0): -8, (2, 0, 1): -2, (0, 1, 1): -4}          # 2 S3 B^2 - S2 B^3 - S2^2 B
N2 = {(0, 3, 0): 12, (3, 0, 1): -12, (1, 1, 1): -12, (0, 0, 2): -16}       # 6S4B^2 - 6S2S3B + 2S2^3 - 2S3B^3


def lin_bounds(coef, lo, hi):
    """bounds of sum coef * m given m in [lo, hi] (componentwise), plus magnitude for rounding"""
    L_ = sum((c * lo[s] if c > 0 else c * hi[s]) for s, c in coef.items())
    H_ = sum((c * hi[s] if c > 0 else c * lo[s]) for s, c in coef.items())
    M_ = sum(abs(c) * hi[s] for s, c in coef.items())
    return L_, H_, M_


def imul(l1, h1, l2, h2):
    c = np.stack([l1 * l2, l1 * h2, h1 * l2, h1 * h2])
    return c.min(0), c.max(0)


def TL_box(a0, a1, x0, x1, kappa=0.0):
    """enclosure [lo, hi] of B^3 (T[L] - kappa L) over boxes [a0, a1] x [x0_i, x1_i] (x0, x1 arrays)
    (kappa: false-target control; B^3 kappa L = kappa/3 * N0-part)"""
    blo, tl = b_lo_hi(a1, x1, True)
    bhi, th = b_lo_hi(a0, x0, False)
    mlo = {c: v * (1 - INFL) for c, v in msym(blo).items()}
    mhi = {c: v * (1 + INFL) for c, v in tail_add(msym(bhi), th).items()}
    c0 = {s: c * (1 - kappa / 3) for s, c in N0.items()}
    l0, h0, M0 = lin_bounds(c0, mlo, mhi)
    l1, h1, M1 = lin_bounds(N1, mlo, mhi)
    l2, h2, M2 = lin_bounds(N2, mlo, mhi)
    x0, x1 = np.asarray(x0), np.asarray(x1)
    f1l, f1h = 5 * x0, 5 * x1
    sq = np.where((x0 <= 0) & (x1 >= 0), 0.0, np.minimum(x0 * x0, x1 * x1))
    f2l, f2h = 1 - np.maximum(x0 * x0, x1 * x1), 1 - sq
    p1l, p1h = imul(f1l, f1h, l1, h1)
    p2l, p2h = imul(f2l, f2h, l2, h2)
    rnd = 64 * U * (M0 + 5 * M1 + M2)  # every float op on these magnitudes, generously
    return l0 + p1l + p2l - rnd, h0 + p1h + p2h + rnd


def certify_TL(a_lo, a_hi, kappa=0.0, h0=None, lev0=4, maxlev=26, log=None, max_slabs=10 ** 6):
    """certify B^3(T[L_a] - kappa L_a) > 0 on [a_lo, a_hi] x [-1, 1]; dyadic slabs and cells (exact floats)"""
    a = a_lo
    nsl, ncell = 0, 0
    while a < a_hi and nsl < max_slabs:
        h = h0 if h0 else 2.0 ** math.floor(math.log2(0.02 * a))
        while True:
            todo = [(lev0, i) for i in range(2 ** lev0)]
            ok, cells = True, 0
            while todo:
                x0 = np.array([-1 + 2 * i / 2 ** l for l, i in todo])
                x1 = np.array([-1 + 2 * (i + 1) / 2 ** l for l, i in todo])
                lo, _ = TL_box(a, a + h, x0, x1, kappa)
                nxt = []
                for j, (l, i) in enumerate(todo):
                    if lo[j] > 0:
                        cells += 1
                    elif l >= maxlev:
                        ok = False
                        break
                    else:
                        nxt += [(l + 1, 2 * i), (l + 1, 2 * i + 1)]
                if not ok:
                    break
                todo = nxt
            if ok:
                break
            h /= 2
            if h < 1e-7:
                return False, a, nsl, ncell
        if log:
            log.write(f"slab [{a:.9f}, {a + h:.9f}] ok, {cells} x-cells\n")
        assert (a + h) - a == h
        a += h
        nsl += 1
        ncell += cells
    return a >= a_hi, a, nsl, ncell


# ---------------------------------------------------------------------------------------------------- bond move
def sigma_iv(t, Delta):
    t = iv.mpf(float(t))
    return 1 / (4 / t - iv.mpf(1) / 2 + Delta)


_SC = {}


def sig_float(t, Delta, lower):
    """dyadic float s with s <= sigma(t) (lower) or s >= sigma(t) (upper); exact dyadic so a_encl caches"""
    s = sigma_iv(t, Delta)
    v = float(mp.mpf(s.a)) if lower else float(mp.mpf(s.b))
    g = 2.0 ** -40
    return (math.floor(v / g) if lower else math.ceil(v / g)) * g


def BE_bounds(t, x, lower):
    b, tau = b_lo_hi(t, x, lower)
    st = [(2, 0, 0), (1, 0, 0), (0, 0, 0)]
    m = msym(b, st)
    if lower:
        return m[(1, 0, 0)] * (1 - INFL), m[(2, 0, 0)] * (1 - INFL)
    Bv = m[(1, 0, 0)] + tau
    return Bv * (1 + INFL), (m[(2, 0, 0)] + tau * Bv) * (1 + INFL)


def bond_box(t0, t1, x0, x1, Delta):
    """upper bound of 4 e2(t) B(sigma) - e2(sigma) B(t) over [t0, t1] x [x0_i, x1_i]  (sigma increasing in t)"""
    s0 = sig_float(t0, Delta, True)
    s1 = sig_float(t1, Delta, False)
    Bt_hi, Et_hi = BE_bounds(t0, x0, False)
    Bs_hi, Es_hi = BE_bounds(s0, x0, False)
    Bt_lo, Et_lo = BE_bounds(t1, x1, True)
    Bs_lo, Es_lo = BE_bounds(s1, x1, True)
    return 4 * Et_hi * Bs_hi * (1 + 8 * U) - Es_lo * Bt_lo * (1 - 8 * U)


def certify_bond(t_lo, t_hi, Delta, lev0=5, maxlev=24, log=None, max_slabs=10 ** 6, hmin=1e-7):
    t = t_lo
    nsl, ncell = 0, 0
    while t < t_hi and nsl < max_slabs:
        h = 2.0 ** math.floor(math.log2(4e-4 * t * t))
        while True:
            todo = [(lev0, i) for i in range(2 ** lev0)]
            ok, cells = True, 0
            while todo:
                x0 = np.array([-1 + 2 * i / 2 ** l for l, i in todo])
                x1 = np.array([-1 + 2 * (i + 1) / 2 ** l for l, i in todo])
                up_ = bond_box(t, t + h, x0, x1, Delta)
                nxt = []
                for j, (l, i) in enumerate(todo):
                    if up_[j] < 0:
                        cells += 1
                    elif l >= maxlev:
                        ok = False
                        break
                    else:
                        nxt += [(l + 1, 2 * i), (l + 1, 2 * i + 1)]
                if not ok:
                    break
                todo = nxt
            if ok:
                break
            h /= 2
            if h < hmin:
                return False, t, nsl, ncell
        if log:
            log.write(f"bond slab [{t:.9f}, {t + h:.9f}] ok, {cells} x-cells\n")
        assert (t + h) - t == h
        t += h
        nsl += 1
        ncell += cells
    return t >= t_hi, t, nsl, ncell


# =====================================================================================================================
# independent high-precision references (plain formulas, mp floats)
# =====================================================================================================================
def ref_sums(t, x, K=5):
    t, x = mp.mpf(t), mp.mpf(x)
    q = mp.e ** (-t / 4)
    M = int(300 / float(t)) + 20
    b = [2 * q ** (2 * n - 1) / (1 + q ** (4 * n - 2) + 2 * q ** (2 * n - 1) * x) for n in range(1, M)]
    return [mp.fsum(v ** k for v in b) for k in range(1, K + 1)]


def ref_TL(t, x):
    B, S2, S3, S4, _ = ref_sums(t, x)
    x = mp.mpf(x)
    L = B - S2 / B
    L1 = -S2 + 2 * S3 / B - S2 ** 2 / B ** 2
    L2 = 2 * S3 - 6 * S4 / B + 6 * S2 * S3 / B ** 2 - 2 * S2 ** 3 / B ** 3
    return 3 * L + 5 * x * L1 - (1 - x * x) * L2, B, L


def ref_L_series(t, x, N=None):
    """L_t(x) = K'/K from the character series (independent of the product form; 150 digits: K(-1) ~ e^{-pi^2/t})"""
    dps0 = mp.mp.dps
    mp.mp.dps = 150
    t, x = mp.mpf(t), mp.mpf(x)
    N = N or int(40 / float(t) ** 0.5) + 60
    U0, U1, d0, d1 = mp.mpf(1), 2 * x, mp.mpf(0), mp.mpf(2)
    Kv, Kd = mp.mpf(1), mp.mpf(0)
    for n in range(1, N + 1):
        c = (n + 1) * mp.e ** (-n * (n + 2) * t / 4)
        Kv += c * U1
        Kd += c * d1
        U0, U1, d0, d1 = U1, 2 * x * U1 - U0, d1, 2 * U1 + 2 * x * d1 - d0
    r = Kd / Kv
    mp.mp.dps = dps0
    return +r


# =====================================================================================================================
# score lemma / quadrant lemma S1 (float numerics)
# =====================================================================================================================
def Gp(t, x):
    y = x[..., None] + 2 * np.pi * np.arange(-7, 8)
    return np.sum(y * np.exp(-y ** 2 / t), -1)


def phi(t, x):
    x = np.asarray(x, dtype=float)
    y = x[..., None] + 2 * np.pi * np.arange(-7, 8)
    e = np.exp((x[..., None] ** 2 - y ** 2) / t)
    return 1 / np.tan(x) - np.sum((1 - 2 * y ** 2 / t) * e, -1) / np.sum(y * e, -1)


GX, GWT = np.polynomial.legendre.leggauss(240)


def bridge(a, th, n=None):
    """Gauss nodes on R_theta (alpha+beta in [th, 2pi - th], |alpha-beta| <= th): alpha, beta, f0*weight, score g"""
    gx, gw = (GX, GWT) if n is None else np.polynomial.legendre.leggauss(n)
    Sg, Dl = np.meshgrid(th + (np.pi - th) * (gx + 1), th * gx, indexing="ij")
    al, be = (Sg + Dl) / 2, (Sg - Dl) / 2
    f0 = Gp(a, al) * Gp(a, be) * np.outer(gw, gw)          # K_a(al) K_a(be) sin al sin be (up to constants)
    cE = (np.cos(be) - np.cos(th) * np.cos(al)) / (np.sin(th) * np.sin(al))
    cX = (np.cos(al) - np.cos(th) * np.cos(be)) / (np.sin(th) * np.sin(be))
    tg = phi(2 * a, np.array(th))
    g = 0.5 * phi(a, al) * cE + 0.5 * phi(a, be) * cX - tg
    return al, be, f0, g, tg


def S1_max(a, th, nu=97):
    """max over a (u, v) grid of G(u, v)/(phi_2a(theta) * mass) and the (0, 0) value (heat-bridge identity)"""
    al, be, f0, g, tg = bridge(a, th)
    w = (g * f0).ravel()
    mass = f0.sum() * tg
    us = np.linspace(0, np.pi, nu)
    ia = np.searchsorted(us, al.ravel(), side="right")   # alpha >= u_k  <=>  k < ia
    ib = np.searchsorted(us, be.ravel(), side="right")
    H = np.zeros((nu + 1, nu + 1))
    np.add.at(H, (ia, ib), w)
    Hm = np.zeros((nu + 1, nu + 1))
    np.add.at(Hm, (ia, ib), f0.ravel())
    cum = lambda A: A[::-1, ::-1].cumsum(0).cumsum(1)[::-1, ::-1][1:, 1:]   # [k, l]: alpha >= u_k, beta >= u_l
    G = cum(H) / mass
    Mq = cum(Hm) / f0.sum()                                # quadrant mass fraction
    k, l = np.unravel_index(np.argmax(G), G.shape)
    cond = np.where(Mq > 1e-6, G / np.maximum(Mq, 1e-300), -np.inf)  # conditional mean of g / phi_2a on the quadrant
    cond[0, 0] = -np.inf                                   # (0, 0): the heat-bridge identity, = 0
    return G.max(), G[0, 0], us[k], us[l], G, cond.max()


def G_mp(a, th, u, v, dps=30):
    """independent route: G(u, v)/(phi_2a mass) with mpmath quadrature in (alpha, beta) coordinates"""
    mp.mp.dps = dps
    a, th, u, v = (mp.mpf(z) for z in (a, th, u, v))
    PI = mp.pi
    Gm = lambda z: mp.fsum((z + 2 * PI * m) * mp.e ** (-(z + 2 * PI * m) ** 2 / a) for m in range(-5, 6))
    ph = lambda t_, z: -mp.diff(lambda w: mp.log(mp.fsum((w + 2 * PI * m) * mp.e ** (-(w + 2 * PI * m) ** 2 / t_)
                                                         for m in range(-5, 6))) - mp.log(mp.sin(w)), z)
    tg = ph(2 * a, th)

    def inner(al, with_g):
        lo, hi = max(abs(th - al), v), min(th + al, 2 * PI - th - al)
        if hi <= lo:
            return mp.mpf(0)

        def f(be):
            w = Gm(al) * Gm(be)
            if not with_g:
                return w
            cE = (mp.cos(be) - mp.cos(th) * mp.cos(al)) / (mp.sin(th) * mp.sin(al))
            cX = (mp.cos(al) - mp.cos(th) * mp.cos(be)) / (mp.sin(th) * mp.sin(be))
            return w * (ph(a, al) * cE / 2 + ph(a, be) * cX / 2 - tg)
        return mp.quad(f, [lo, hi])
    kinks = lambda lo: sorted({lo, PI} | {z for z in (th, PI - th, th + v, th - v, v - th, 2 * PI - th - v) if lo < z < PI})
    num = mp.quad(lambda al: inner(al, True), kinks(u))
    v0, v = v, mp.mpf(0)
    den = mp.quad(lambda al: inner(al, False), kinks(mp.mpf(0)))
    v = v0
    return num / (den * tg)


def member(a, sig, TH):
    f = phi(a, TH) * sig
    lw = -np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(TH))])
    return np.exp(lw - lw.max())


# =====================================================================================================================
if __name__ == "__main__":
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    T0 = time.time()
    log = open(os.path.join(DATA, "bond_move_run.log"), "w")

    # ------------------------------------------------------------------ A. chain bookkeeping
    Delta = mp.mpf(1) / 50
    d = mp.mpf(1) / 8 - Delta / 4                 # per-step drift with the certified bond move and exact additivity
    TD = mp.mpf("5.7046198")                      # 4 sigma*: exit point of the chain (see exit_condition.py)
    t0s = [1 / (mp.mpf(b) / 2 + mp.mpf(1) / 6) for b in ("2.2", "3.67")]
    tstar = 1 / (1 / TD + d)                       # inputs t < t* still need a step; 4 sigma(t*) = T_D
    sig = lambda t: 1 / (4 / t - mp.mpf(1) / 2 + Delta)
    a_need = (sig(min(t0s)), 2 * sig(tstar))
    assert abs(4 * sig(tstar) - TD) < 1e-12
    assert mp.mpf("0.49") < min(t0s) and tstar < mp.mpf("3.4")
    assert mp.mpf("0.125") < a_need[0] and a_need[1] < 3
    steps = [1 + int(mp.ceil((1 / t0 - 1 / tstar) / d)) for t0 in t0s]
    print(f"A  flow: t0 in [{mp.nstr(min(t0s), 6)}, {mp.nstr(max(t0s), 6)}] (beta_W 3.67 .. 2.2), drift d = 1/8 - Delta/4"
          f" = {mp.nstr(d, 4)}, last input t* = {mp.nstr(tstar, 6)}; bond move needed on [0.49, 3.4];"
          f" decimation needed at a in [{mp.nstr(a_need[0], 5)}, {mp.nstr(a_need[1], 5)}] (sigma, 2 sigma); steps <= {steps}")

    # ------------------------------------------------------------------ K. kill checks (run first)
    mp.mp.dps = 50
    # K1: the integer-coefficient m_lam form equals B^3 T[L] from the plain derivative formulas (50 digits)
    for t_, x_ in (("0.13", "-1"), ("0.13", "-0.9990234375"), ("0.5", "0.25"), ("1.7", "-0.5"), ("3", "1"), ("0.25", "0.875")):
        TLr, Br, _ = ref_TL(t_, x_)
        al, ah, ol, oh, _ = a_encl(float(t_))
        tt, xx = mp.mpf(t_), mp.mpf(x_)
        qq = mp.e ** (-tt / 4)
        bm = [2 * qq ** (2 * n - 1) / ((1 - qq ** (2 * n - 1)) ** 2 + 2 * qq ** (2 * n - 1) * (1 + xx)) for n in range(1, int(300 / float(tt)) + 20)]
        val = {c: mp.mpf(0) for c in STATES}
        val[(0, 0, 0)] = mp.mpf(1)
        for bn in bm:
            for c in STATES:
                for p in (1, 2, 3):
                    if c[p - 1] >= 1:
                        dd = list(c)
                        dd[p - 1] -= 1
                        if tuple(dd) in val:
                            val[c] += val[tuple(dd)] * bn ** p
        E = sum(cf * val[s] for s, cf in N0.items()) + 5 * xx * sum(cf * val[s] for s, cf in N1.items()) + \
            (1 - xx * xx) * sum(cf * val[s] for s, cf in N2.items())
        assert abs(E / Br ** 3 - TLr) < mp.mpf(10) ** -35 * abs(TLr), (t_, x_)
        # K2: the float box enclosure (tiny box around the point) contains the 50-digit value
        a0 = float(t_)
        x0 = float(x_)
        lo, hi = TL_box(a0, a0, np.array([x0]), np.array([x0]))
        assert lo[0] <= E <= hi[0] and (hi[0] - lo[0]) < 1e-6 * abs(E), (t_, x_, lo, hi, E)
        # K3: product-form L = 2 e2/B equals the character series (independent route)
        assert abs((Br - ref_sums(t_, x_, 2)[1] / Br) - ref_L_series(t_, x_)) < mp.mpf(10) ** -30 * Br
    # K4: false strengthened target T[L] >= 1.5 L must be rejected (true ratio at x = 1 is about 1.35)
    TLr, _, Lr = ref_TL("0.5", "1")
    assert 1.3 < TLr / Lr < 1.45
    assert not certify_TL(0.5, 0.5 + 2 ** -10, kappa=1.5, h0=2 ** -10, maxlev=14, max_slabs=1)[0]
    assert certify_TL(0.5, 0.5 + 2 ** -10, kappa=1.25, h0=2 ** -10, max_slabs=1)[0]   # resolution: 1.25 < 1.35 ok
    # K5: bond move with Delta = -1/50 (drift 1/8 + 0.005) is false at x = 1 (Wilson-inclusion formula: 4L_t(1) - L_s(1) = -2 Delta + O(e^{-4pi^2/t})):
    assert not certify_bond(0.5, 0.5 + 2 ** -12, -mp.mpf(1) / 50, maxlev=14, max_slabs=1)[0]
    # and the 50-digit value of 4 L_t - L_sigma at x = 1 has the predicted sign for both Deltas
    for Dl in (Delta, -Delta):
        s_ = 1 / (4 / mp.mpf("0.5") - mp.mpf(1) / 2 + Dl)
        v = 4 * ref_L_series("0.5", 1) - ref_L_series(s_, 1)
        assert (v < 0) == (Dl > 0) and abs(v + 2 * Dl) < 1e-20
    print(f"K  kill checks: m_lam form = B^3 T[L] (50 digits, 6 points); float box enclosures contain the 50-digit values;"
          f" product form = character series; false targets T[L] >= 1.5 L and drift 1/8 + 0.005 REJECTED, T[L] >= 1.25 L"
          f" accepted ({time.time() - T0:.0f} s)")

    # ------------------------------------------------------------------ B. side result: T[L_a] >= 0
    t1 = time.time()
    rng_hi = 0.125 + 2 ** -7 if quick else 3.0
    okB, aend, nsl, nc = certify_TL(0.125, rng_hi, log=log)
    assert okB, ("T[L] certification failed at", aend)
    print(f"B  side result CERTIFIED: T[L_a] >= 0 (strictly) on a in [0.125, {aend:.4f}], x in [-1, 1]: {nsl} a-slabs, {nc} boxes"
          f" ({time.time() - t1:.0f} s)")

    # ------------------------------------------------------------------ C. bond move
    t1 = time.time()
    rng_hi = 0.48828125 + 2 ** -9 if quick else 3.4
    okC, tend, nsl, nc = certify_bond(0.48828125, rng_hi, Delta, log=log)
    assert okC, ("bond-move certification failed at", tend)
    print(f"C  bond move CERTIFIED: K_t^4 >=_LR K_sigma(t), 1/sigma = 4/t - 1/2 + 1/50, on t in [0.48828125, {tend:.4f}]: {nsl} t-slabs,"
          f" {nc} boxes ({time.time() - t1:.0f} s)")

    # ------------------------------------------------------------------ D. score lemma / S1 (numerical only)
    t1 = time.time()
    worst = (-1, None)
    a_list = [0.13, 0.2, 0.35, 0.6, 1.0, 1.6, 2.3, 2.9]
    th_list = [0.05, 0.15, 0.4, 0.8, 1.3, 1.9, 2.5, 2.9, 3.05, 3.12]
    if quick:
        a_list, th_list = a_list[::3], th_list[::3]
    for a_ in a_list:
        for th_ in th_list:
            gmax, g00, u_, v_, G, cmax = S1_max(a_, th_)
            assert abs(g00) < 1e-9, (a_, th_, g00)            # heat-bridge identity (quadrature check)
            if cmax > worst[0] or worst[1] is None:
                worst = (cmax, (a_, th_))
            assert gmax < 1e-9, ("S1 violated?", a_, th_, gmax, u_, v_)
    # 30-digit spot checks of G (independent quadrature route) at three interior (u, v)
    spots = []
    for a_, th_, u_, v_ in ((1.0, 1.3, 0.6, 0.9), (0.35, 0.8, 0.3, 1.2), (2.3, 2.5, 1.0, 0.4)):
        gm = G_mp(a_, th_, u_, v_, dps=20)
        al, be, f0, g, tg = bridge(a_, th_, 400)
        gf = (g * f0 * ((al >= u_) & (be >= v_))).sum() / (f0.sum() * tg)
        spots.append((float(gm), float(gf)))
        assert gm < 0 and abs(gm - gf) < 2e-3 * abs(gm) + 1e-6, (a_, th_, u_, v_, gm, gf)
    mp.mp.dps = 50
    # the score lemma itself on random bang-bang members of D_a (W1 = W2 and W1 != W2), a = b
    rng = np.random.default_rng(1729)
    TH = np.linspace(1e-4, np.pi - 1e-4, 4001)
    slack = []
    for _ in range(10 if quick else 60):
        a_ = float(rng.uniform(0.13, 2.9))
        sg = []
        for _k in range(2):
            ns = rng.integers(1, 6)
            pts = np.sort(rng.uniform(0.1, 3.0, ns))
            vals = rng.choice([0.0, 1.0], ns + 1)
            vals[0] = 1.0
            s = np.full_like(TH, vals[0])
            for p_, v0, v1 in zip(pts, vals[:-1], vals[1:]):
                s += (v1 - v0) / (1 + np.exp(-(TH - p_) / 0.03))
            sg.append(member(a_, np.clip(s, 0, 1), TH))
        if rng.random() < 0.5:
            sg[1] = sg[0]
        for th_ in (0.2, 0.9, 1.7, 2.6, 3.05):
            al, be, f0, g, tg = bridge(a_, th_, 160)
            K0 = Gp(a_, al) * Gp(a_, be) / (np.sin(al) * np.sin(be))
            w = np.interp(al, TH, sg[0]) * np.interp(be, TH, sg[1]) / K0     # rho1(al) rho2(be)
            slack.append(-(g * f0 * w).sum() / ((f0 * w).sum() * tg))
    slack = np.array(slack)
    assert slack.min() > -1e-6
    print(f"D  (NUMERICAL ONLY): quadrant lemma S1 on {len(a_list)} x {len(th_list)} (a, theta), 97^2 (u, v) each:"
          f" max G <= 0 everywhere (= 0 only at (0, 0) and on empty quadrants); largest conditional mean"
          f" E[g | quadrant]/phi_2a over quadrants of mass > 1e-6 and (u, v) != (0, 0): {worst[0]:.2e} at (a, theta) = {worst[1]}; 20-digit mp routes vs float {[(f'{x:.5f}', f'{y:.5f}') for x, y in spots]};"
          f" score lemma on {len(slack)} random bang-bang (a = b) points: min relative slack {slack.min():.1e}"
          f" ({time.time() - t1:.0f} s)")
    log.close()
    print(f"\nall asserts pass ({time.time() - T0:.0f} s)")
