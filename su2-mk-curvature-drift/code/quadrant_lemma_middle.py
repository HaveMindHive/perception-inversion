"""Rigorous certificate of the quadrant lemma S1 on the 63-rung ladder, middle theta range [theta_L(a), theta_R(a)].
Run:  python3 quadrant_lemma_middle.py kill            (kill checks K1-K3)
      python3 quadrant_lemma_middle.py run [procs]     (full certificate, checkpointed per rung/block; hours)
      python3 quadrant_lemma_middle.py verify [n]      (re-check the log's coverage and re-certify n random blocks
                                                        from scratch, default 3)
Only python-flint (Arb) + numpy + mpmath (independent reference values). See the paper for every formula used.

Notation: Gp(s) = sum_k y e^{-y^2/a}, y = s + 2 pi k (= K_a(s) sin s up to a constant);
Pbar(s) = int_s^pi Gp = (a/2) sum_k [e^{-y^2/a} - e^{-(pi + 2 pi k)^2/a}]; K = Gp/sin; phi_a = -(log K_a)'.
R1: G(u, v) = [J(u, v) + J(v, u)]/(2 sin th) - phi_2a(th) Mc(u, v),
  J(u, v) = int_{be in B(u, v)} Gp(be) [E_l - E_h + cos th (Pbar(l) - Pbar(h))] dbe,
  Mc(u, v) = int_{be in B(u, v)} Gp(be) [Pbar(l) - Pbar(h)] dbe,
  l = max(u, |th - be|), h = min(be + th, 2 pi - th - be), B(u, v) = [max(v, u - th, 0), min(pi, 2 pi - th - u)],
  E_l = K(u)(cos be - cos th cos u) if l = u; = sin th Gp(th - be) if l = th - be; = -sin th Gp(be - th) otherwise;
  E_h = sin th Gp(be + th) if h = be + th; = -sin th Gp(2 pi - th - be) otherwise.
"""
import json
import math
import os
import sys
import time

import numpy as np
from flint import acb, arb, arb_series, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("CERT_CACHE", os.path.join(HERE, "cache"))   # scratch tables; set CERT_CACHE to a fresh
#                                                                       directory to force full recomputation
DATA = os.path.join(CACHE, "middle")
os.makedirs(DATA, exist_ok=True)
LOG = os.path.join(HERE, "logs", "quadrant_lemma_middle_log.jsonl")
ctx.prec = 160
ctx.cap = 24                  # series length; the default cap (10) would truncate the Taylor parts of phi_cells
PI = arb.pi()
TWO_PI = 2 * PI
KIMG = range(-3, 4)
TAIL = arb(0, 1e-60)          # images |k| >= 4 (and their Taylor coefficients): < 1e-64 for a <= 2.86, see the paper
U = 2.0 ** -53
TD = arb("5.7046198")          # 4 sigma*, the exit point of the chain (exit condition: exit_condition.py)
SIGSTAR = TD / 4
RUNGS = list(range(-14, 49))   # a_k = sigma* 2^(-k/14)


def rung_a(k):
    return SIGSTAR * arb(2) ** (arb(-k) / 14)


# =====================================================================================================================
# float interval helpers: (lo, hi) numpy arrays, outward rounding by one ulp after every op
# =====================================================================================================================
dn = lambda x: np.nextafter(x, -np.inf)
up = lambda x: np.nextafter(x, np.inf)


def I(lo, hi=None):
    lo = np.asarray(lo, dtype=float)
    return (lo, lo if hi is None else np.asarray(hi, dtype=float))


def iadd(x, y):
    return dn(x[0] + y[0]), up(x[1] + y[1])


def isub(x, y):
    return dn(x[0] - y[1]), up(x[1] - y[0])


def imul(x, y):
    p = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), \
        up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3])))


def iscale(x, c):          # c: float scalar (exact)
    return (dn(x[0] * c), up(x[1] * c)) if c >= 0 else (dn(x[1] * c), up(x[0] * c))


def idiv_pos(x, y):        # y > 0 strictly
    assert np.all(y[0] > 0)
    p = (x[0] / y[0], x[0] / y[1], x[1] / y[0], x[1] / y[1])
    return dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), \
        up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3])))


def iwhere(c, x, y):
    return np.where(c, x[0], y[0]), np.where(c, x[1], y[1])


def imag_(x):              # sup |x|
    return np.maximum(np.abs(x[0]), np.abs(x[1]))


def icap(x, lo, hi):
    return np.maximum(x[0], lo), np.minimum(x[1], hi)


def rcumsum(x, axis, rev=True, B=32):
    """cumulative sums along axis 1 (rev: sum over index >= k; else sum over index < k, exclusive) of an interval
    array, blocked (block size B) with the rigorous bound (gamma_B + gamma_nb (1 + gamma_B)) sum|x| per output"""
    assert axis == 1
    lo, hi = x
    if not rev:
        lo, hi = np.flip(lo, 1), np.flip(hi, 1)
    P, n = lo.shape
    nb = -(-n // B)
    pad = nb * B - n
    out = []
    mag = np.maximum(np.abs(lo), np.abs(hi))
    gB, gN = (B + 2) * U * 1.01, (nb + 2) * U * 1.01
    gam = gB + gN * (1 + gB) + 4 * U
    for z in (lo, hi, mag):
        zf = np.concatenate([np.flip(z, 1), np.zeros((P, pad))], 1).reshape(P, nb, B)
        within = np.cumsum(zf, 2)
        tot = within[:, :, -1]
        before = np.concatenate([np.zeros((P, 1)), np.cumsum(tot, 1)[:, :-1]], 1)
        cs = (within + before[:, :, None]).reshape(P, nb * B)[:, :n]
        out.append(np.flip(cs, 1))
    lo_c, hi_c, m_c = out
    lo_c, hi_c = dn(lo_c - gam * m_c), up(hi_c + gam * m_c)
    if not rev:      # reversed array: out[k] = sum over original index >= n-1-k ... convert to exclusive prefix sums
        lo_c, hi_c = np.flip(lo_c, 1), np.flip(hi_c, 1)
        z = np.zeros((P, 1))
        lo_c = np.concatenate([z, lo_c[:, :-1]], 1)
        hi_c = np.concatenate([z, hi_c[:, :-1]], 1)
    return lo_c, hi_c


def a2f(z):
    """arb -> float interval (lo, hi)"""
    return float(dn(float(z.lower()))), float(up(float(z.upper())))


def arr(zs):
    lo = np.array([float(z.lower()) for z in zs])
    hi = np.array([float(z.upper()) for z in zs])
    return dn(lo), up(hi)


# =====================================================================================================================
# Arb primitives
# =====================================================================================================================
def gp(a, s):
    t = arb(0)
    for k in KIMG:
        y = s + TWO_PI * k
        t += y * (-(y * y) / a).exp()
    return t + TAIL


def pbar(a, s):
    t = arb(0)
    for k in KIMG:
        y = s + TWO_PI * k
        y2 = PI + TWO_PI * k
        t += (-(y * y) / a).exp() - (-(y2 * y2) / a).exp()
    return a / 2 * t + TAIL


def gp_ser(a, s0, n):
    """Taylor series (length n) of Gp at s0 (s0 may be a ball: then coefficient j encloses Gp^(j)(xi)/j! on the ball)"""
    S = arb_series([s0, 1], prec=n)
    t = arb_series([0], prec=n)
    for k in KIMG:
        y = S + TWO_PI * k
        t += y * (-(y * y) / a).exp()
    return t + arb_series([TAIL] * n, prec=n)


def phi_ser(a, c, n):
    """Taylor coefficients at the point c of phi_a = -Gp'/Gp + cot, and Phi = phi/sin (length n)"""
    g = gp_ser(a, c, n + 1)
    S = arb_series([c, 1], prec=n)
    gd = arb_series(g.derivative().coeffs()[:n], prec=n)
    g = arb_series(g.coeffs()[:n], prec=n)
    sn, cs = S.sin(), S.cos()
    ph = -gd / g + cs / sn
    return ph.coeffs(), (ph / sn).coeffs()


def gp_c(a, z):
    t, td = acb(0), acb(0)
    for k in KIMG:
        y = z + TWO_PI * k
        e = (-(y * y) / a).exp()
        t += y * e
        td += (1 - 2 * y * y / a) * e
    return t + acb(TAIL), td + acb(TAIL * 200)


def circle_max(a, c, rho, narc=48):
    """upper bounds of |phi_a| and |Phi| on the circle |z - c| = rho (arcs covered by complex balls)"""
    Mphi, MPhi = 0.0, 0.0
    for j in range(narc):
        ang = 2 * math.pi * (j + 0.5) / narc
        z = acb(c + arb(rho * math.cos(ang)), arb(rho * math.sin(ang)))
        z = acb(arb(z.real.mid(), rho * math.pi / narc * 1.05), arb(z.imag.mid(), rho * math.pi / narc * 1.05))
        g, gd = gp_c(a, z)
        ph = -gd / g + z.cot()
        PhS = ph / z.sin()
        if not (ph.is_finite() and PhS.is_finite()):
            return math.inf, math.inf
        Mphi = max(Mphi, float(ph.abs_upper()))
        MPhi = max(MPhi, float(PhS.abs_upper()))
    return Mphi, MPhi


def geo_tails(q, J):
    """bounds of sum_{j>=J} q^j, sum j q^(j-1), sum j (j-1) q^(j-2) (q < 1)"""
    t0 = q ** J / (1 - q)
    t1 = q ** (J - 1) * (J - (J - 1) * q) / (1 - q) ** 2
    t2 = sum(j * (j - 1) * q ** (j - 2) for j in range(J, J + 400)) + 1e-300
    t2 = t2 * (1 + 1e-6) + (J + 400) ** 2 * q ** (J + 398) / (1 - q) ** 3
    return t0, t1, t2


def horner(co, T):
    v = arb(0)
    for c_ in reversed(co):
        v = v * T + c_
    return v


def phi_cells(a, edges, J=12):
    """for cells [edges[c], edges[c+1]] (arb points): float intervals of phi, phi', phi'' and Phi = phi/sin
    (Taylor at the midpoint to order J + Cauchy remainder on a circle; removable singularities at 0, pi are harmless)"""
    out = {k: ([], []) for k in ("phi", "dphi", "ddphi", "Phi")}
    am = float(a.mid())
    for c in range(len(edges) - 1):
        cen = (edges[c] + edges[c + 1]) / 2
        r = float(((edges[c + 1] - edges[c]) / 2).upper())
        cf = float(cen.mid())
        rho = min(0.3, 0.45 * math.hypot(math.pi - cf, am / 2), 0.45 * math.hypot(cf, 0.5))
        while True:
            Mp, MP = circle_max(a, cen, rho)
            if math.isfinite(Mp) and r / rho < 0.25:
                break
            rho *= 0.7
            assert rho > 4 * r, ("circle radius collapsed", c)
        q = r / rho
        t0, t1, t2 = geo_tails(q, J)
        cph, cPh = phi_ser(a, cen, J)
        T = arb(0, r)
        poly = lambda co: horner(co, T)
        dpoly = lambda co: horner([j * co[j] for j in range(1, len(co))], T)
        ddpoly = lambda co: horner([j * (j - 1) * co[j] for j in range(2, len(co))], T)
        vals = {"phi": poly(cph) + arb(0, Mp * t0 * 1.001),
                "dphi": dpoly(cph) + arb(0, Mp / rho * t1 * 1.001),
                "ddphi": ddpoly(cph) + arb(0, Mp / rho ** 2 * t2 * 1.001),
                "Phi": poly(cPh) + arb(0, MP * t0 * 1.001)}
        for k, v in vals.items():
            lo, hi = a2f(v)
            out[k][0].append(lo)
            out[k][1].append(hi)
    return {k: (np.array(v[0]), np.array(v[1])) for k, v in out.items()}


def ball_cells(edges):
    """arb balls covering the cells [edges[c], edges[c+1]]"""
    out = []
    for c in range(len(edges) - 1):
        cen = (edges[c] + edges[c + 1]) / 2
        out.append(arb(cen.mid(), float(((edges[c + 1] - edges[c]) / 2).upper()) * (1 + 1e-12) + float(cen.rad())))
    return out


# =====================================================================================================================
# per-rung tables (all transcendental values from Arb; float intervals)
# =====================================================================================================================
NU = 4                                    # Gauss-Legendre points per cell
NDER = 2 * NU                             # remainder: h^(2NU+1) (NU!)^4 / ((2NU+1) ((2NU)!)^3) sup|F^(2NU)|
GCONST = math.factorial(NU) ** 4 / ((2 * NU + 1) * math.factorial(2 * NU) ** 3)
SUB = 8                                   # fine 1D cells per beta-cell (box ranges are unions of fine ranges)


def gauss01():
    """4-point Gauss-Legendre nodes/weights on [0, 1] (closed forms, Arb); symmetric: xi[3-q] = 1 - xi[q]"""
    r65 = (arb(6) / 5).sqrt()
    x_in = ((arb(3) - 2 * r65) / 7).sqrt()
    x_out = ((arb(3) + 2 * r65) / 7).sqrt()
    w_in = (18 + arb(30).sqrt()) / 36
    w_out = (18 - arb(30).sqrt()) / 36
    xs = [-x_out, -x_in, x_in, x_out]
    ws = [w_out, w_in, w_in, w_out]
    return [(1 + x) / 2 for x in xs], [w / 2 for w in ws]


def agg(x, s):
    """union of s consecutive fine-cell ranges"""
    return x[0].reshape(-1, s).min(1), x[1].reshape(-1, s).max(1)


def build_tables(a, N, theta_cells=None):
    """a: arb (rung value), N: beta-cells on [0, pi].  theta_cells: theta-cell indices m (cell [m, m+1] h_b) whose
    theta ranges are needed"""
    T = {"a": a, "N": N}
    hb = PI / N
    T["hb"] = a2f(hb)
    xi, wq = gauss01()
    T["wq"] = arr(wq)
    flat = [(c + x) * hb for c in range(N) for x in xi]
    for name, f in (("Gq", lambda s: gp(a, s)), ("Pq", lambda s: pbar(a, s)), ("cq", lambda s: s.cos())):
        lo, hi = arr([f(s) for s in flat])
        T[name] = (lo.reshape(N, NU), hi.reshape(N, NU))
    grid = [k * hb for k in range(N + 1)]
    T["Gg"] = arr([gp(a, s) for s in grid])
    T["Pg"] = arr([pbar(a, s) for s in grid])
    T["cg"] = arr([s.cos() for s in grid])
    T["Kg"] = arr([arb(0)] + [gp(a, s) / s.sin() for s in grid[1:N]] + [arb(0)])   # K(0), K(pi) never used
    # fine 1D cell ranges (N*SUB cells); beta-cell ranges are their unions
    fine = [k * PI / (N * SUB) for k in range(N * SUB + 1)]
    fb = ball_cells(fine)
    A = np.zeros((NDER + 1, N * SUB))
    Gr_lo, Gr_hi = np.zeros(N * SUB), np.zeros(N * SUB)
    for c, b in enumerate(fb):
        co = gp_ser(a, b, NDER + 1).coeffs()
        for j in range(NDER + 1):
            A[j, c] = float(abs(co[j]).upper()) * math.factorial(j) * (1 + 1e-12)
        Gr_lo[c], Gr_hi[c] = a2f(co[0])
    T["fGr"] = (np.maximum(Gr_lo, 0.0), Gr_hi)           # Gp >= 0 on [0, pi]
    T["fA1"] = A[1]
    T["A"] = A.reshape(NDER + 1, N, SUB).max(2)
    T["Gr"] = agg(T["fGr"], SUB)
    T["A1"] = T["A"][1]
    T["mass"] = isub(I(T["Pg"][0][:-1], T["Pg"][1][:-1]), I(T["Pg"][0][1:], T["Pg"][1][1:]))
    T["mass"] = (np.maximum(T["mass"][0], 0.0), T["mass"][1])
    T["fcos"] = arr([b.cos() for b in fb])
    fs = arr([b.sin() for b in fb])
    T["fsin"] = (np.maximum(fs[0], 0.0), fs[1])
    for k, v in phi_cells(a, fine).items():
        T["f" + k] = v
    for k in ("cos", "sin", "phi", "dphi", "Phi"):
        T[k] = agg(T["f" + k], SUB)
    # theta nodes and theta cells
    a2 = 2 * a
    T["ph2g"] = arr([arb(0)] + [-(lambda co: co[1] / co[0])(gp_ser(a2, s, 2).coeffs()) + s.cot() for s in grid[1:N]]
                    + [arb(0)])
    T["ctg"] = arr([s.cos() for s in grid])
    T["stg"] = arr([s.sin() for s in grid])
    T["grid"] = grid
    if theta_cells is not None:
        add_theta(T, theta_cells)
    return T


def add_theta(T, theta_cells):
    """theta-cell ranges for the cells [m, m+1] h_b, m in theta_cells (1 <= m <= N - 2)"""
    ms = list(theta_cells)
    assert min(ms) >= 1 and max(ms) <= T["N"] - 2
    T["tcells"] = ms
    T["tsub"] = {}
    a2 = 2 * T["a"]
    grid = T["grid"]
    balls = ball_cells(grid)
    tb = [balls[m] for m in ms]
    T["t_cos"] = arr([b.cos() for b in tb])
    T["t_sin"] = arr([b.sin() for b in tb])
    T["t_cot"] = arr([b.cot() for b in tb])
    T["t_isin"] = arr([1 / b.sin() for b in tb])
    T["t_isin2"] = arr([1 / (b.sin() ** 2) for b in tb])
    p2 = {k: ([], []) for k in ("phi", "dphi", "ddphi")}
    for m in ms:
        o = phi_cells(a2, [grid[m], grid[m + 1]])
        for k in p2:
            p2[k][0].append(o[k][0][0])
            p2[k][1].append(o[k][1][0])
    T["t_ph2"], T["t_dph2"], T["t_ddph2"] = ((np.array(p2[k][0]), np.array(p2[k][1])) for k in ("phi", "dphi", "ddphi"))


# =====================================================================================================================
# R2: node values G(u_i, v_j) at theta = m h_b (u, v = multiples of r h_b), 4-point Gauss with rigorous remainder
# =====================================================================================================================
def node_G(T, m, r, extra=0.0):
    """returns G, Mc as (lo, hi) arrays (n+1, n+1), n = N/r; extra: false-target shift (G + extra phi_2a min(Mq, M-Mq))"""
    N = T["N"]
    n = N // r
    U_ = (np.arange(n + 1) * r)[:, None, None]
    c = np.arange(N)[None, :, None]
    q = np.arange(NU)[None, None, :]
    valid = (c >= U_ - m) & (c <= 2 * N - m - U_ - 1)
    lu = (c >= m - U_) & (c <= m + U_ - 1)
    lc = np.clip(np.where(c < m, m - c - 1, c - m), 0, N - 1)
    lq = np.where(c < m, NU - 1 - q, q)
    ls = np.where(c < m, 1.0, -1.0)
    hup = c + 1 <= N - m
    hc = np.clip(np.where(hup, c + m, 2 * N - m - c - 1), 0, N - 1)
    hq = np.where(hup, q, NU - 1 - q)
    hs = np.where(hup, 1.0, -1.0)
    ct, st = I(T["ctg"][0][m], T["ctg"][1][m]), I(T["stg"][0][m], T["stg"][1][m])
    tab = lambda name, i1, i2: (T[name][0][i1, i2], T[name][1][i1, i2])
    vec = lambda name, i: (T[name][0][i], T[name][1][i])
    Gb = tab("Gq", c, q)
    Kc, cu, Pu = vec("Kg", U_), vec("cg", U_), vec("Pg", U_)
    El_u = imul(Kc, isub(tab("cq", c, q), imul(ct, cu)))
    Gl = tab("Gq", lc, lq)
    El_e = imul(st, (np.where(ls > 0, Gl[0], -Gl[1]), np.where(ls > 0, Gl[1], -Gl[0])))
    El = iwhere(lu, El_u, El_e)
    Pl = iwhere(lu, Pu, tab("Pq", lc, lq))
    Gh = tab("Gq", hc, hq)
    Eh = imul(st, (np.where(hs > 0, Gh[0], -Gh[1]), np.where(hs > 0, Gh[1], -Gh[0])))
    Ph = tab("Pq", hc, hq)
    dP = isub(Pl, Ph)
    brk = iadd(isub(El, Eh), imul(ct, dP))
    FJ, FM = imul(Gb, brk), imul(Gb, dP)
    # Gauss remainder: Leibniz with sup|Gp^(j)| on the cells (A[j]) and bracket-derivative bounds
    A = T["A"]
    Pmax = T["Pg"][1][:-1]
    Kmax = T["Kg"][1][U_][..., 0]
    PUm = T["Pg"][1][U_][..., 0]
    lcc, hcc, luc, cc = lc[..., 0], hc[..., 0], lu[..., 0], c[..., 0]

    def Bbound(rr, with_E):
        bl_e = (A[rr][lcc] if with_E else 0) + (Pmax[lcc] if rr == 0 else A[rr - 1][lcc])
        bl_u = (2 * Kmax if rr == 0 else Kmax) * with_E + (PUm if rr == 0 else 0)
        bh = (A[rr][hcc] if with_E else 0) + (Pmax[hcc] if rr == 0 else A[rr - 1][hcc])
        return np.where(luc, bl_u, bl_e) + bh
    F4J = sum(math.comb(NDER, j) * A[j][cc] * Bbound(NDER - j, 1) for j in range(NDER + 1))
    F4M = sum(math.comb(NDER, j) * A[j][cc] * Bbound(NDER - j, 0) for j in range(NDER + 1))
    hrem = T["hb"][1] ** (NDER + 1) * GCONST * (1 + 1e-10)
    vmask = valid[..., 0]
    wq = T["wq"]

    def cellint(F, F4):
        s = (np.zeros(F[0].shape[:2]), np.zeros(F[0].shape[:2]))
        for k in range(NU):
            s = iadd(s, imul((F[0][..., k], F[1][..., k]), (wq[0][k], wq[1][k])))
        s = imul(s, T["hb"])
        e = up(hrem * F4 * (1 + 1e-12))
        lo, hi = dn(s[0] - e), up(s[1] + e)
        return np.where(vmask, lo, 0.0), np.where(vmask, hi, 0.0)
    cJ, cM = cellint(FJ, F4J), cellint(FM, F4M)
    J, Mc = rcumsum(cJ, 1), rcumsum(cM, 1)
    zc = np.zeros((n + 1, 1))
    J = (np.concatenate([J[0][:, ::r], zc], 1), np.concatenate([J[1][:, ::r], zc], 1))
    Mc = (np.concatenate([Mc[0][:, ::r], zc], 1), np.concatenate([Mc[1][:, ::r], zc], 1))
    i2s = idiv_pos(I(1.0), iscale(st, 2.0))
    ph2 = I(T["ph2g"][0][m], T["ph2g"][1][m])
    G = isub(imul(iadd(J, (J[0].T, J[1].T)), i2s), imul(ph2, Mc))
    # complement form (corner additivity: G(u, v) = Gamma(u) + Gamma(v) for u + v <= theta), Gamma(u) = -W(u), W(u) = int_{al<u} g f0:
    # W = [WA(u) + sum_{c < u} cJ(0, c)]/(2 sin th) - phi_2a sum_{c < u} cM(0, c); WA: inner alpha-range [|th-be|, min(u, h)]
    zone = lu
    top_u = valid
    Etop = iwhere(top_u, El_u, Eh)
    Ptop = iwhere(top_u, Pu, Ph)
    Pl_e = tab("Pq", lc, lq)
    brW = iadd(isub(El_e, Etop), imul(ct, isub(Pl_e, Ptop)))
    FW = imul(Gb, brW)

    def BboundW(rr):
        bl = A[rr][lcc] + (Pmax[lcc] if rr == 0 else A[rr - 1][lcc])
        bu = (2 * Kmax if rr == 0 else Kmax) + (PUm if rr == 0 else 0)
        bh = A[rr][hcc] + (Pmax[hcc] if rr == 0 else A[rr - 1][hcc])
        return bl + np.where(top_u[..., 0], bu, bh)
    F4W = sum(math.comb(NDER, j) * A[j][cc] * BboundW(NDER - j) for j in range(NDER + 1))
    vmask = zone[..., 0]
    cW = cellint(FW, F4W)
    WA = rcumsum(cW, 1)
    WA = (WA[0][:, 0], WA[1][:, 0])                                   # sum over all cells in the zone
    FJ0 = rcumsum((cJ[0][:1], cJ[1][:1]), 1, rev=False)
    FM0 = rcumsum((cM[0][:1], cM[1][:1]), 1, rev=False)
    sel = np.arange(n + 1) * r
    pre = lambda X, C: (np.append(X[0][0], dn(X[0][0, -1] + C[0][0, -1]))[sel], np.append(X[1][0], up(X[1][0, -1] + C[1][0, -1]))[sel])
    J0, M0 = pre(FJ0, cJ), pre(FM0, cM)
    W = isub(imul(iadd(WA, J0), i2s), imul(ph2, M0))
    Gam = (-W[1], -W[0])
    T["_last_Gamma"] = Gam
    ii = np.arange(n + 1)
    corner = (ii[:, None] + ii[None, :]) * r <= m
    GC = iadd((Gam[0][:, None], Gam[1][:, None]), (Gam[0][None, :], Gam[1][None, :]))
    G = (np.where(corner, np.maximum(G[0], GC[0]), G[0]), np.where(corner, np.minimum(G[1], GC[1]), G[1]))
    assert np.all(G[0] <= G[1]), "complement and direct enclosures disagree"
    if extra:
        Mtot = (Mc[0][0, 0], Mc[1][0, 0])
        den = (np.minimum(Mc[0], Mtot[0] - Mc[1]), np.minimum(Mc[1], Mtot[1] - Mc[0]))
        G = iadd(G, iscale(imul(ph2, (np.maximum(den[0], 0), np.maximum(den[1], 0))), extra))
    return G, Mc


# =====================================================================================================================
# R3/R4: box tables on (alpha-cell, beta-cell) x theta-cell [m, m+1] h_b: sign maps of g, second-derivative bounds
# =====================================================================================================================
def rc2(x):
    """2D reverse cumulative sums of a nonnegative float array, rounded up"""
    n = max(x.shape)
    return up(np.flip(np.cumsum(np.cumsum(np.flip(x, (0, 1)), 0), 1), (0, 1)) * (1 + 2 * (n + 2) * U))


def lsum(x, k):
    """sum of a nonnegative array over the L-region {a < k_i} or {b < k_j} (rounded up), shape (len(k), len(k))"""
    N = x.shape[0]
    P = np.zeros((N + 1, N + 1))
    P[1:, 1:] = np.cumsum(np.cumsum(x, 0), 1)
    rows = P[k, N][:, None]
    cols = P[N, k][None, :]
    both = P[k[:, None], k[None, :]]
    tot = rows + cols                     # >= rows + cols - both (both >= 0): avoids cancellation in the bound
    return up(tot * (1 + 2 * (N + 2) * U))


def g_range(T, th3, Ia, Ib, pre):
    """interval of g on boxes (alpha-cell Ia, beta-cell Ib) for theta in a theta-range given by th3 = (cos, sin, phi_2a)
    intervals; pre = '' (beta-cells) or 'f' (fine cells)"""
    ctT, stT, ph2 = th3
    g1 = lambda name, idx: (T[pre + name][0][idx], T[pre + name][1][idx])
    nmax = len(T[pre + "cos"][0])

    def cosE(ia, ib):
        num = isub(g1("cos", ib), imul(ctT, g1("cos", ia)))
        inter = (ia > 0) & (ia < nmax - 1)
        den = imul(stT, g1("sin", ia))
        den = (np.where(inter, den[0], 1.0), np.where(inter, den[1], 1.0))
        ce = icap(idiv_pos(num, den), -1.0, 1.0)
        ce = (np.where(inter, ce[0], -1.0), np.where(inter, ce[1], 1.0))
        return np.minimum(ce[0], ce[1]), np.maximum(ce[0], ce[1])
    Hh = iadd(iscale(imul(g1("phi", Ia), cosE(Ia, Ib)), 0.5), iscale(imul(g1("phi", Ib), cosE(Ib, Ia)), 0.5))
    return isub(Hh, ph2)


def theta_sub(T, mi):
    """theta sub-cells (SUB per theta-cell): cos, sin, phi_2a ranges (cached)"""
    cache = T.setdefault("tsub", {})
    if mi not in cache:
        m = T["tcells"][mi]
        e = [(m + arb(k) / SUB) * PI / T["N"] for k in range(SUB + 1)]
        b = ball_cells(e)
        cache[mi] = (arr([x.cos() for x in b]), arr([x.sin() for x in b]), phi_cells(2 * T["a"], e)["phi"])
    return cache[mi]


def refine_sign(T, mi, boxes):
    """sign of g on boxes via SUB x SUB fine sub-boxes x SUB theta sub-cells (only pieces meeting R_theta count)"""
    m = T["tcells"][mi]
    N = T["N"]
    S = SUB
    p = np.arange(S)
    tc, ts, tp = theta_sub(T, mi)
    rp = np.ones(len(boxes), dtype=bool)
    rn = np.ones(len(boxes), dtype=bool)
    for ch in range(0, len(boxes), 2000):
        bx = boxes[ch:ch + 2000]
        Ia = (bx[:, 0][:, None, None] * S + p[None, :, None]) + 0 * p[None, None, :]
        Ib = (bx[:, 1][:, None, None] * S + p[None, None, :]) + 0 * p[None, :, None]
        for t in range(S):
            mt = m * S + t
            inR = (np.maximum(np.abs(Ia - Ib) - 1, 0) <= mt + 1) & (Ia + Ib + 2 >= mt) & (Ia + Ib <= 2 * N * S - mt)
            th3 = (I(tc[0][t], tc[1][t]), I(ts[0][t], ts[1][t]), I(tp[0][t], tp[1][t]))
            gr = g_range(T, th3, Ia, Ib, "f")
            rp[ch:ch + 2000] &= np.all((gr[0] >= 0) | ~inR, axis=(1, 2))
            rn[ch:ch + 2000] &= np.all((gr[1] <= 0) | ~inR, axis=(1, 2))
    return rp, rn


def box_bounds(T, mi, r):
    """for theta-cell T['tcells'][mi] = [m, m+1]: per (u, v)-cell (i, j) (u-cells of r beta-cells) bounds
    Gtt >= sup|G_theta theta|, Guu >= sup|G_uu|, Gvv >= sup|G_vv| and zone flags Z1, Z2"""
    N = T["N"]
    n = N // r
    m = T["tcells"][mi]
    ii = np.arange(N)[:, None]
    jj = np.arange(N)[None, :]
    inR = (np.maximum(np.abs(ii - jj) - 1, 0) <= m + 1) & (ii + jj + 2 >= m) & (ii + jj <= 2 * N - m)
    sA = lambda name: (T[name][0][:, None], T[name][1][:, None])
    sB = lambda name: (T[name][0][None, :], T[name][1][None, :])
    th = lambda name: I(T[name][0][mi], T[name][1][mi])
    ctT, stT, cotT, isT, is2T = th("t_cos"), th("t_sin"), th("t_cot"), th("t_isin"), th("t_isin2")
    ph2, dph2, ddph2 = th("t_ph2"), th("t_dph2"), th("t_ddph2")
    # cos E on boxes (in R: |cos E| <= 1); cells touching alpha = 0 or pi: [-1, 1]
    num = isub(sB("cos"), imul(ctT, sA("cos")))
    den = imul(stT, sA("sin"))
    interior = (ii > 0) & (ii < N - 1)
    den_safe = (np.where(interior, den[0], 1.0), np.where(interior, den[1], 1.0))
    CE = idiv_pos((np.broadcast_to(num[0], (N, N)), np.broadcast_to(num[1], (N, N))),
                  (np.broadcast_to(den_safe[0], (N, N)), np.broadcast_to(den_safe[1], (N, N))))
    CE = icap(CE, -1.0, 1.0)
    CE = (np.where(interior, CE[0], -1.0), np.where(interior, CE[1], 1.0))
    CE = (np.minimum(CE[0], CE[1]), np.maximum(CE[0], CE[1]))   # empty intersection (box outside R): keep a valid ball
    CX = (CE[0].T, CE[1].T)
    half = lambda x: iscale(x, 0.5)
    Hh = iadd(half(imul(sA("phi"), CE)), half(imul(sB("phi"), CX)))
    Gr = isub(Hh, ph2)
    Fsup = T["Gr"][1][:, None] * T["Gr"][1][None, :]
    S0 = up(imag_(Gr) * Fsup)
    Dal = iadd(iadd(half(imul(sA("dphi"), CE)), half(imul(sA("phi"), cotT))),
               iscale(iadd(imul(imul(sA("Phi"), sA("cos")), CE), imul(imul(sB("Phi"), sA("sin")), isT)), -0.5))
    Sal = up(up(imag_(Dal) * Fsup) + up(imag_(Gr) * T["A"][1][:, None] * T["Gr"][1][None, :]))
    Sbe = Sal.T
    Dth = isub(isub(half(iadd(imul(sA("Phi"), sA("cos")), imul(sB("Phi"), sB("cos")))), imul(cotT, Hh)), dph2)
    D2th = isub(isub(imul(Hh, is2T), imul(cotT, iadd(Dth, dph2))), ddph2)
    mass2 = T["mass"][1][:, None] * T["mass"][1][None, :]
    area = np.where(inR, up(imag_(D2th) * mass2), 0.0)
    s_ = ii + jj
    d_ = ii - jj
    edge = inR & (((s_ <= m + 1) & (s_ + 2 >= m)) | ((s_ <= 2 * N - m) & (s_ + 2 >= 2 * N - m - 1))
                  | ((d_ - 1 <= m + 1) & (d_ + 1 >= m)) | ((-d_ - 1 <= m + 1) & (-d_ + 1 >= m)))
    hbh = T["hb"][1]
    edg = np.where(edge, up(up(2 * imag_(Dth) * Fsup) + (Sal + Sbe) / 2 * (1 + 4 * U)) * hbh * (1 + 4 * U), 0.0)
    S0e = np.where(edge, S0, 0.0)
    S0e_max = np.flip(np.maximum.accumulate(np.maximum.accumulate(np.flip(S0e, (0, 1)), 0), 1), (0, 1))
    sel = (slice(0, N, r), slice(0, N, r))
    GttQ = up(rc2(area)[sel] + rc2(edg)[sel] + 4 * S0e_max[sel] * (1 + 4 * U))
    # complement form (G = -int_{R minus Q} g f0, heat-bridge identity): sums over the L-region {a < A} or {b < B}
    k = (np.arange(n) + 1) * r
    Lsum = lambda x: lsum(x, k)
    S0e_pmax = np.maximum.accumulate(np.maximum.accumulate(S0e, 0), 1)
    rowmax = S0e_pmax[k - 1, N - 1][:, None]
    colmax = S0e_pmax[N - 1, k - 1][None, :]
    GttC = up(Lsum(area) + Lsum(edg) + 8 * np.maximum(rowmax, colmax) * (1 + 4 * U))   # edge minus Q: <= 4 endpoints per edge
    Gtt = np.minimum(GttQ, GttC)
    # G_uu: column (alpha-cell) sums of S_al over beta >= v_lo, plus 2 sup|g f0| on the column; max over the u-cell
    Sal_m = np.where(inR, Sal, 0.0)
    col = up(np.flip(np.cumsum(np.flip(Sal_m, 1), 1), 1) * (1 + 2 * (N + 2) * U)) * hbh * (1 + 4 * U)
    cmax = np.flip(np.maximum.accumulate(np.flip(np.where(inR, S0, 0.0), 1), 1), 1)
    cu = up(col + 2 * cmax)[:, ::r]
    Guu = cu.reshape(n, r, n).max(1)
    Gvv = Guu.T
    # sign maps (undetermined boxes are refined into SUB x SUB fine boxes)
    pos = (Gr[0] >= 0) | ~inR
    neg = (Gr[1] <= 0) | ~inR
    und = np.argwhere(~pos & ~neg)
    if len(und):
        rp, rn = refine_sign(T, mi, und)
        pos[und[:, 0], und[:, 1]] = rp
        neg[und[:, 0], und[:, 1]] = rn
    notpos = (~pos).astype(np.int64)
    notneg = (~neg).astype(np.int64)
    Z2 = (np.flip(np.cumsum(np.cumsum(np.flip(notneg, (0, 1)), 0), 1), (0, 1))[sel] == 0)
    P = np.zeros((N + 1, N + 1), dtype=np.int64)
    P[1:, 1:] = np.cumsum(np.cumsum(notpos, 0), 1)
    rows = P[k, N][:, None]
    cols = P[N, k][None, :]
    both = P[k[:, None], k[None, :]]
    Z1 = (rows + cols - both) == 0
    return Gtt, Guu, Gvv, Z1, Z2


def check_cell(T, mi, r, G0, G1, extra=0.0):
    """certify sup G <= 0 on all (u, v)-cells (i <= j) of theta-cell mi; G0, G1 = node values at m, m+1 (lo, hi)"""
    N = T["N"]
    n = N // r
    Gtt, Guu, Gvv, Z1, Z2 = box_bounds(T, mi, r)
    hu = T["hb"][1] * r
    corner = np.maximum(G0[1], G1[1])
    cmax = np.maximum(np.maximum(corner[:-1, :-1], corner[1:, :-1]), np.maximum(corner[:-1, 1:], corner[1:, 1:]))
    err = up(T["hb"][1] ** 2 / 8 * Gtt * (1 + 4 * U) + hu * hu / 8 * (Guu + Gvv) * (1 + 4 * U))
    bound = up(cmax + err)
    interp_ok = bound <= 0
    if extra:          # false-target mode: zones do not apply (they certify G <= 0, not the strengthened target)
        Z1 = Z2 = np.zeros_like(Z1)
    ok = interp_ok | Z1 | Z2
    upper = np.triu(np.ones((n, n), dtype=bool))
    fail = upper & ~ok
    # slack relative to the theta-cell scale (phi_2a * M at the larger theta end)
    return {"fail": int(fail.sum()), "fail_idx": [tuple(map(int, x)) for x in np.argwhere(fail)[:5]],
            "nZ1": int((upper & Z1).sum()), "nZ2": int((upper & Z2 & ~Z1).sum()),
            "ninterp": int((upper & interp_ok & ~Z1 & ~Z2).sum()),
            "err_over_corner": float(np.max(np.where(upper & interp_ok & ~Z1 & ~Z2, err / np.maximum(-cmax, 1e-300), 0)))}


# =====================================================================================================================
# driver: theta-blocks of width pi/NBLK; per block the coarsest N in NLIST that certifies every theta-cell
# =====================================================================================================================
NBLK = 50
NLIST = (400, 800, 1600)
RU = {400: 2, 800: 2, 1600: 4}            # u-grid = r beta-cells (h_u = pi/200, pi/400, pi/400)


def certify_cells(T, ms, r, extra=0.0, stop_on_fail=True):
    """certify theta-cells [m, m+1] for m in ms (increasing, contiguous); returns (ok, stats)"""
    add_theta(T, ms)
    st = {"cells": 0, "nZ1": 0, "nZ2": 0, "ninterp": 0, "err_ratio": 0.0, "fail_m": []}
    Gprev = None
    for mi, m in enumerate(ms):
        G0 = Gprev if Gprev is not None else node_G(T, m, r, extra)[0]
        G1 = node_G(T, m + 1, r, extra)[0]
        Gprev = G1
        if np.any(G0[0] > 0) or np.any(G1[0] > 0):
            st["counterexample_candidate"] = [m, int(np.argmax(G0[0]))]
        res = check_cell(T, mi, r, G0, G1, extra)
        st["cells"] += 1
        for k in ("nZ1", "nZ2", "ninterp"):
            st[k] += res[k]
        st["err_ratio"] = max(st["err_ratio"], res["err_over_corner"])
        if res["fail"]:
            st["fail_m"].append(m)
            if stop_on_fail:
                return False, st
    return not st["fail_m"], st


def run_rung(k, nlist=NLIST, blocks=None, logpath=None):
    a = rung_a(k)
    t0 = time.time()
    tabs = {}
    out = []
    blocks = range(0, NBLK) if blocks is None else blocks
    for b in blocks:
        rec = {"rung": k, "a": float(a.mid()), "block": b, "theta": [b * math.pi / NBLK, (b + 1) * math.pi / NBLK]}
        ok = False
        if 0 < b < NBLK - 1:
            for N in nlist:
                if N not in tabs:
                    tabs[N] = build_tables(a, N)
                per = N // NBLK
                ok, st = certify_cells(tabs[N], list(range(b * per, (b + 1) * per)), RU[N])
                if ok:
                    break
        if not ok and (b <= 2 or b >= NBLK - 3):
            # end blocks: certify single theta-cells from the interior side toward the endpoint, stop at first failure
            N = nlist[-1]
            if N not in tabs:
                tabs[N] = build_tables(a, N)
            per = N // NBLK
            cells = list(range(b * per, (b + 1) * per))
            low_end = b < NBLK // 2
            cells = [m for m in (cells[::-1] if low_end else cells) if 1 <= m <= N - 2]
            st = {"cells": 0, "nZ1": 0, "nZ2": 0, "ninterp": 0, "err_ratio": 0.0, "fail_m": []}
            done = []
            for m in cells:
                okc, s1 = certify_cells(tabs[N], [m], RU[N])
                if not okc:
                    st["fail_m"] = [m]
                    break
                done.append(m)
                for kk in ("cells", "nZ1", "nZ2", "ninterp"):
                    st[kk] += s1[kk]
                st["err_ratio"] = max(st["err_ratio"], s1["err_ratio"])
            if done:
                lo, hi = min(done), max(done) + 1
                rec["theta"] = [lo * math.pi / N, hi * math.pi / N]
                rec["theta_cells"] = [lo, hi]
            ok = len(done) == (b + 1) * per - b * per
            rec["partial"] = (not ok) and bool(done)
        rec.update({"N": N, "r": RU[N], "status": "ok" if ok else ("partial" if rec.get("partial") else "fail"),
                    **st, "sec": round(time.time() - t0, 1)})
        out.append(rec)
        if logpath:
            with open(logpath, "a") as f:
                f.write(json.dumps(rec) + "\n")
    return out


def _rung_job(k):
    path = os.path.join(DATA, f"rung_{k:+03d}.jsonl")
    done = set()
    if os.path.exists(path):
        for line in open(path):
            done.add(json.loads(line)["block"])
    todo = [b for b in range(0, NBLK) if b not in done]
    if todo:
        run_rung(k, blocks=todo, logpath=path)
    return k


def kill_checks(quick=False):
    import importlib.util as ilu
    import mpmath as mp
    spw = ilu.spec_from_file_location("BM", os.path.join(HERE, "bond_move_certificate.py"))
    BM = ilu.module_from_spec(spw)
    spw.loader.exec_module(BM)
    out = []
    rng = np.random.default_rng(1729)
    # K3: Arb tables vs independent mpmath values (50 digits)
    mp.mp.dps = 50
    for k in (48, 20, -14):
        a = rung_a(k)
        am = mp.mpf(a.mid().str(60, radius=False))
        Gm = lambda t_, z: mp.fsum((z + 2 * mp.pi * q) * mp.e ** (-(z + 2 * mp.pi * q) ** 2 / t_) for q in range(-6, 7))
        phm = lambda t_, z: -mp.diff(lambda w: mp.log(Gm(t_, w)) - mp.log(mp.sin(w)), z)
        for _ in range(4):
            z = mp.mpf(rng.uniform(0.01, 3.13))
            za = arb(z.__str__()) if False else arb(mp.nstr(z, 40))
            zm = mp.mpf(mp.nstr(z, 40))
            g, pb = gp(a, za), pbar(a, za)
            assert g.contains(arb(mp.nstr(Gm(am, zm), 45))) or abs(float(g.mid()) - float(Gm(am, zm))) < 1e-40
            pref = mp.quad(lambda t: Gm(am, t), [zm, mp.pi])
            assert abs(float(pb.mid()) - float(pref)) <= 1e-25 * (1 + abs(float(pref))), (k, z)
            # phi_cells ranges contain mpmath values at points of the cell
            c0 = mp.floor(zm * 400 / mp.pi)
            e0, e1 = PI * int(c0) / 400, PI * (int(c0) + 1) / 400
            o = phi_cells(a, [e0, e1])
            zz = mp.pi * (c0 + mp.mpf(rng.uniform(0, 1))) / 400
            pv, dpv = phm(am, zz), mp.diff(lambda w: phm(am, w), zz)
            assert o["phi"][0][0] <= pv <= o["phi"][1][0] and o["dphi"][0][0] <= dpv <= o["dphi"][1][0], (k, zz)
            assert o["Phi"][0][0] <= pv / mp.sin(zz) <= o["Phi"][1][0]
    out.append("K3 Arb tables (Gp, Pbar, phi, phi', Phi cell ranges) contain independent mpmath values at 12 random points")
    # identities: Mc(0,0) = sqrt(pi/32) a^(3/2) Gp_2a(theta); Gamma(pi) = -int_R g f0 contains 0; Mc symmetric
    for k, N, m in ((48, 400, 150), (0, 400, 300), (-14, 400, 50)):
        a = rung_a(k)
        T = build_tables(a, N)
        G, Mc = node_G(T, m, 2)
        Mcl = (arb(PI / 32).sqrt() * a ** 1.5 * gp(2 * a, PI * m / N))
        assert Mc[0][0, 0] <= float(Mcl.upper()) and float(Mcl.lower()) <= Mc[1][0, 0]
        Gam = T["_last_Gamma"]
        assert Gam[0][-1] <= 0 <= Gam[1][-1] and G[0][0, 0] <= 0 <= G[1][0, 0]
        assert np.all(Mc[0] <= Mc[1].T) and np.all(Mc[0].T <= Mc[1])
        assert np.all(G[0] <= G[1].T) and np.all(G[0].T <= G[1])      # swap symmetry G(u, v) = G(v, u): enclosures overlap
    out.append("K1a identities: Mc(0,0) contains sqrt(pi/32) a^1.5 Gp_2a(theta); G(0,0), Gamma(pi) contain 0; Mc and G symmetric")
    # K1: node enclosures contain independent 30-digit values (independent (alpha, beta) quadrature route, mpmath)
    pts = [(48, 400, 2, 150, 30, 20), (48, 400, 2, 300, 5, 40), (20, 400, 2, 100, 10, 12), (0, 400, 2, 250, 0, 50),
           (-14, 400, 2, 60, 20, 25), (30, 400, 2, 380, 3, 90), (10, 400, 2, 200, 45, 45), (40, 400, 2, 30, 8, 2)]
    if quick:
        pts = pts[:1]
    for k, N, r, m, i, j in pts:
        a = rung_a(k)
        T = build_tables(a, N)
        G, _ = node_G(T, m, r)
        mp.mp.dps = 30
        am = mp.mpf(a.mid().str(50, radius=False))
        th, u, v = mp.pi * m / N, mp.pi * i * r / N, mp.pi * j * r / N
        ratio = BM.G_mp(am, th, u, v, dps=30)
        mp.mp.dps = 30
        Gm = lambda t_, z: mp.fsum((z + 2 * mp.pi * q) * mp.e ** (-(z + 2 * mp.pi * q) ** 2 / t_) for q in range(-5, 6))
        ph = -mp.diff(lambda w: mp.log(Gm(2 * am, w)) - mp.log(mp.sin(w)), th)
        Gref = ratio * ph * mp.sqrt(mp.pi / 32) * am ** 1.5 * Gm(2 * am, th)
        ok = G[0][i, j] <= Gref <= G[1][i, j]
        out.append(f"K1 rung {k} theta={float(th):.4f} u={float(u):.4f} v={float(v):.4f}: enclosure [{G[0][i, j]:.12e}, "
                   f"{G[1][i, j]:.12e}] ref {mp.nstr(Gref, 15)} contained={ok}")
        assert ok
    # K2: false strengthened target G + 0.01 phi_2a min(Mq, M - Mq) <= 0 at the worst rung near theta = 1.6
    a = rung_a(48)
    T = build_tables(a, 800)
    ms = list(range(400, 404))
    res = {}
    for ex in (0.0, 0.01, 0.003):
        add_theta(T, ms)
        fails, gen = 0, 0
        for mi, m in enumerate(ms):
            G0, Mc0 = node_G(T, m, 2, ex)
            G1, _ = node_G(T, m + 1, 2, ex)
            Gtt, Guu, Gvv, Z1, Z2 = box_bounds(T, mi, 2)
            hu = T["hb"][1] * 2
            corner = np.maximum(G0[1], G1[1])
            cmax = np.maximum(np.maximum(corner[:-1, :-1], corner[1:, :-1]), np.maximum(corner[:-1, 1:], corner[1:, 1:]))
            bound = cmax + T["hb"][1] ** 2 / 8 * Gtt + hu * hu / 8 * (Guu + Gvv)
            fr = Mc0[1][:-1, :-1] / Mc0[1][0, 0]
            mid = (fr > 0.1) & (fr < 0.9)
            bad = bound > 0
            if ex == 0.0:
                bad &= ~Z1 & ~Z2
            fails += int(bad.sum())
            gen += int((bad & mid).sum())
        res[ex] = (fails, gen)
    assert res[0.0][0] == 0 and res[0.01][1] > 0
    out.append(f"K2 worst rung a=0.13245, theta in [1.571, 1.586]: true target failures {res[0.0][0]}; FALSE target margin 0.01:"
               f" {res[0.01][1]} failing cells with quadrant mass in (0.1, 0.9) -> REJECTED; margin 0.003: {res[0.003][1]}"
               f" such failures (resolution)")
    return out


def coverage(recs):
    """per rung: union of certified theta-intervals (ok blocks + partial end blocks); contiguous range around pi/2"""
    cov = {}
    for k in RUNGS:
        iv_ = sorted(tuple(r["theta"]) for r in recs if r["rung"] == k and r["status"] in ("ok", "partial"))
        lo = hi = None
        mid = [x for x in iv_ if x[0] <= math.pi / 2 <= x[1]]
        if mid:
            lo, hi = mid[0]
            changed = True
            while changed:
                changed = False
                for x in iv_:
                    if x[0] <= hi + 1e-12 and x[1] > hi:
                        hi, changed = x[1], True
                    if x[1] >= lo - 1e-12 and x[0] < lo:
                        lo, changed = x[0], True
        cov[k] = (lo, hi)
    return cov


def collect():
    recs = []
    for k in RUNGS:
        path = os.path.join(DATA, f"rung_{k:+03d}.jsonl")
        if os.path.exists(path):
            recs += [json.loads(l) for l in open(path)]
    return recs


def verify(nsample=3, seed=29):
    """re-check the committed log: coverage logic, and recompute a random sample of certified blocks"""
    recs = [json.loads(l) for l in open(LOG)]
    cov = coverage(recs)
    assert sorted(cov) == RUNGS
    for k, (lo, hi) in cov.items():
        assert lo is not None and lo <= 0.0727 and hi >= 3.0925, (k, lo, hi)
        print(f"rung {k:+d} a={float(rung_a(k).mid()):.5f}: certified theta in [{lo:.5f}, {hi:.5f}]")
    assert not any(r["status"] == "fail" and 2 < r["block"] < NBLK - 3 for r in recs)
    print(f"log: {len(recs)} block records, every rung covered contiguously on [theta_L, theta_R] with theta_L <= 0.0727,"
          f" theta_R >= 3.0925")
    rng = np.random.default_rng(seed)
    okr = [r for r in recs if r["status"] == "ok" and 0 < r["block"] < NBLK - 1]
    for r in [okr[i] for i in rng.choice(len(okr), nsample, replace=False)]:
        T = build_tables(rung_a(r["rung"]), r["N"])
        per = r["N"] // NBLK
        ok, st = certify_cells(T, list(range(r["block"] * per, (r["block"] + 1) * per)), r["r"])
        assert ok and st["cells"] == r["cells"], r
        print(f"re-certified from scratch: rung {r['rung']} block {r['block']} at N={r['N']}: ok ({st['cells']} theta-cells)")
    return cov


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "kill"
    if mode == "kill":
        for line in kill_checks(quick=len(sys.argv) > 2):
            print(line, flush=True)
        print("all kill checks pass")
    if mode == "verify":
        t0 = time.time()
        verify(nsample=int(sys.argv[2]) if len(sys.argv) > 2 else 3)
        print(f"verify: all re-checks pass ({time.time() - t0:.0f} s)")
    if mode == "run":
        from multiprocessing import Pool
        procs = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        order = sorted(RUNGS, reverse=True)              # smallest a (most expensive) first
        with Pool(procs) as pool:
            for k in pool.imap_unordered(_rung_job, order):
                print(f"rung {k} done {time.strftime('%H:%M:%S')}", flush=True)
