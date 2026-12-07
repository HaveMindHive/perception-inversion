"""Rigorous certificate of the quadrant lemma S1 at the high end (theta -> pi) on rungs k = 38..48 (a <= 0.2173).
Run:  nice -n 10 python3 quadrant_lemma_high_end.py run [procs]   (certificate, rungs 38..48 [+ 37]; ~2.5 min/rung)
      nice -n 10 python3 quadrant_lemma_high_end.py kill         (kill checks K1-K4)
      python3 quadrant_lemma_high_end.py verify                  (re-check the log)
      python3 quadrant_lemma_high_end.py spot k                  (recompute rung k from scratch, compare with the log)
Imports quadrant_lemma_endpoints.py and quadrant_lemma_middle.py. The only new ingredient (paper, certification
section): the endpoint script's node chart used
corner + (h^2/8) sup|F_uu| + (h/2) sup|F_eps|; here the eps direction is also second order,
corner + (h^2/8)(sup|F_uu| + sup|F_ee|), with the eps = 0 corner of the first cell given by the proven limit
F0(u) = -int_0^u B + Y1(u, 0, 0)/3 (Arb point values, midpoint rule with rigorous remainder).
Notation: h = tau c(eps) Z1(s, q) + eps Y2(s, q, eps), q = eps tau/2, c = eps/sin eps,
Z1 = -(1/2) sin s sinc(q) [Phi(al) + Phi(be)] f0, f0 = Gp(al) Gp(be), al = s + q, be = pi - s + q,
Y2 = -[(1/2) te(eps) W + psi(eps) f0], W = (Phi(al) cos al + Phi(be) cos be) f0, te = tan(eps/2)/eps,
psi = phi_2a(pi - eps)/eps.
"""
import importlib.util as ilu
import json
import math
import os
import sys
import time

import numpy as np
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("CERT_CACHE", os.path.join(HERE, "cache"))   # scratch tables; set CERT_CACHE to a fresh
#                                                                       directory to force full recomputation
DATA = os.path.join(CACHE, "high_end")
os.makedirs(DATA, exist_ok=True)
LOG = os.path.join(HERE, "logs", "quadrant_lemma_high_end_log.jsonl")


def _load(name, fn):
    sp = ilu.spec_from_file_location(name, os.path.join(HERE, fn))
    m = ilu.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


END = _load("END", "quadrant_lemma_endpoints.py")
MID = END.MID
ctx.prec = 160
ctx.cap = 24
assert ctx.cap >= 24
PI = arb.pi()
I, iadd, isub, imul, iscale, imag_, a2f = MID.I, MID.iadd, MID.isub, MID.imul, MID.iscale, MID.imag_, MID.a2f
dn, up = MID.dn, MID.up
N = END.N
HN = math.pi / N
NF = END.NF
RUNGS4 = list(range(38, 49))


# =====================================================================================================================
# tables: the endpoint script's fine tables (Gp0..2, Phi0..3) + Gp''' on the same fine cells (Arb series at the cell ball)
# =====================================================================================================================
def tables4(a, Emax=0.16):
    Tb = END.HighTables(a, Emax)
    F = END.fine_tables(a)
    path = os.path.join(DATA, f"gp3_{float(a.mid()):.8f}.npz")
    if os.path.exists(path):
        z = np.load(path)
        g3 = (z["lo"], z["hi"])
    else:
        edges = [arb(j) * PI / NF for j in range(NF + 1)]
        g3 = END.gp_cells(a, edges, J=4)[3]
        np.savez(path, lo=g3[0], hi=g3[1])
    for k in ("Phi3",):
        Tb.Q[k] = END.RMQ(F[k])
    Tb.Q["Gp3"] = END.RMQ(g3)
    return Tb


# =====================================================================================================================
# jets in (s, q), all multi-indices (i, j) with i + j <= 3: value = d_s^i d_q^j f (float intervals)
# =====================================================================================================================
IDX = [(i, n - i) for n in range(4) for i in range(n, -1, -1)]


def jmul(f, g):
    out = {}
    for (i, j) in IDX:
        acc = None
        for k in range(i + 1):
            for l in range(j + 1):
                t = imul(f[(k, l)], g[(i - k, j - l)])
                c = math.comb(i, k) * math.comb(j, l)
                if c != 1:
                    t = iscale(t, float(c))
                acc = t if acc is None else iadd(acc, t)
        out[(i, j)] = acc
    return out


def jadd(f, g):
    return {k: iadd(f[k], g[k]) for k in IDX}


def jscale(f, c):
    return {k: iscale(f[k], c) for k in IDX}


def jets(Tb, s, q):
    """jets of Z1, W, f0 on boxes s x q (interval arrays); al = s + q, be = pi - s + q clipped to [0, pi]
    (clipping only removes points outside the integration region, see the paper)"""
    al = iadd(s, q)
    bp = isub(s, q)
    al = (np.clip(al[0], 0, math.pi), np.clip(al[1], 0, math.pi))
    bp = (np.clip(bp[0], 0, math.pi), np.clip(bp[1], 0, math.pi))
    be = (math.pi - bp[1], math.pi - bp[0])
    sh = s[0].shape
    Z = (np.zeros(sh), np.zeros(sh))
    neg = lambda x: (-x[1], -x[0])
    r = lambda nm, x: Tb.rng(nm, x[0], x[1])

    def f_al(name):
        d = [r(f"{name}{n}", al) for n in range(4)]
        return {(i, j): d[i + j] for (i, j) in IDX}

    def f_be(name):
        d = [r(f"{name}{n}", be) for n in range(4)]
        return {(i, j): (d[i + j] if i % 2 == 0 else neg(d[i + j])) for (i, j) in IDX}

    def trig_n(c0, s0, n):           # n-th derivative of cos: cos, -sin, -cos, sin
        return [c0, neg(s0), neg(c0), s0][n]

    GA, GB, PA, PB = f_al("Gp"), f_be("Gp"), f_al("Phi"), f_be("Phi")
    ca, sa = END._cos_rng(al), END._sin_rng(al)
    cbp, sbp = END._cos_rng(bp), END._sin_rng(bp)
    cb, sb = neg(cbp), sbp                                    # cos(pi - b') = -cos b', sin(pi - b') = sin b'
    CA = {(i, j): trig_n(ca, sa, i + j) for (i, j) in IDX}
    CB = {(i, j): (trig_n(cb, sb, i + j) if i % 2 == 0 else neg(trig_n(cb, sb, i + j))) for (i, j) in IDX}
    ss, cs = END._sin_rng(s), END._cos_rng(s)
    sin_d = [ss, cs, neg(ss), neg(cs)]
    SN = {(i, j): (sin_d[i] if j == 0 else Z) for (i, j) in IDX}
    qh = up(imag_(q))
    sinc_d = [(dn(1 - qh * qh / 6), np.ones(sh)), (-up(qh / 3), up(qh / 3)), (np.full(sh, -1 / 3), np.full(sh, 1 / 3)),
              (-up(qh / 5 * 1.01), up(qh / 5 * 1.01))]
    SC = {(i, j): (sinc_d[j] if i == 0 else Z) for (i, j) in IDX}
    f0 = jmul(GA, GB)
    Z1 = jscale(jmul(jmul(SN, SC), jmul(jadd(PA, PB), f0)), -0.5)
    W = jmul(jadd(jmul(PA, CA), jmul(PB, CB)), f0)
    return Z1, W, f0


def eps_consts(Tb, eh):
    """bounds for eps in [0, eh] (eh <= 0.16): c = eps/sin eps <= ch, |c'| <= c1, |c''| <= c2; te <= teh, |te'| <= eh/10,
    |te''| <= 0.09; |psi| <= psih, |psi'| <= eh M3/3, |psi''| <= M3/3 (phi_2a odd about pi, see the paper)"""
    assert np.all(eh <= 0.16)
    ch = up(eh / np.sin(np.maximum(eh, 1e-300)) * (1 + 1e-13))
    ch = np.where(eh > 0, ch, 1.0)
    c1 = up(eh / 3 * (1 + 0.3 * eh * eh))
    c2 = up(1 / 3 + 0.3 * eh * eh)
    teh = up(0.5 + eh * eh / 24 * 1.01)
    ps = Tb.psi(eh)
    psih = up(np.maximum(np.abs(ps[0]), np.abs(ps[1])))
    M3 = Tb.M3pi
    return dict(ch=ch, c1=c1, c2=c2, teh=teh, te1=up(eh / 10), te2=0.09, psih=psih, ps1=up(eh * M3 / 3),
                ps2=up(M3 / 3 * (1 + 1e-12)))


def fee_tables(Tb, E, ns, nbE=16, nt=8):
    """per (eps-block, s-cell of width HN): sup over tau in [-1, 1] of |h_ss|, |h_se|, |h_ee|; tau-integrals of the
    bounds of |b_s|, |b_e|, |b_ee|. Each tau-cell [t0, t1] uses the symmetric box |tau| <= t1 (q in [-qh, qh])."""
    ea, eb = END._cells(0.0, E, nbE)
    sa = np.arange(ns) * HN
    shp = (nbE, ns)
    S = END._rng(sa[None, :], sa[None, :] + HN, shp)
    eh = up(np.broadcast_to(eb[:, None], shp).copy())
    K = eps_consts(Tb, eh)
    ch, c1, c2, teh, te1, te2, psih, ps1, ps2 = (K[k] for k in ("ch", "c1", "c2", "teh", "te1", "te2", "psih", "ps1",
                                                                 "ps2"))
    out = {k: np.zeros(shp) for k in ("hss", "hse", "hee", "bs", "be", "bee")}
    dt = 1.0 / nt
    for j in range(nt):
        t1 = (j + 1) / nt
        qh = up(eh * t1 / 2)
        Z1, W, f = jets(Tb, S, (-qh, qh))
        M = {nm + str(k): imag_(J[k]) for nm, J in (("Z", Z1), ("W", W), ("f", f)) for k in IDX}
        g = lambda nm, i, jj: M[nm + str((i, jj))]
        hss = t1 * ch * g("Z", 2, 0) + eh * (0.5 * teh * g("W", 2, 0) + psih * g("f", 2, 0))
        hse = (t1 * (c1 * g("Z", 1, 0) + ch * t1 / 2 * g("Z", 1, 1)) + 0.5 * teh * g("W", 1, 0) + psih * g("f", 1, 0)
               + eh * (0.5 * te1 * g("W", 1, 0) + 0.5 * teh * t1 / 2 * g("W", 1, 1) + ps1 * g("f", 1, 0)
                       + psih * t1 / 2 * g("f", 1, 1)))
        dY2 = 0.5 * te1 * g("W", 0, 0) + 0.5 * teh * t1 / 2 * g("W", 0, 1) + ps1 * g("f", 0, 0) + psih * t1 / 2 * g("f", 0, 1)
        d2Y2 = (0.5 * (te2 * g("W", 0, 0) + te1 * t1 * g("W", 0, 1) + teh * t1 * t1 / 4 * g("W", 0, 2))
                + ps2 * g("f", 0, 0) + ps1 * t1 * g("f", 0, 1) + psih * t1 * t1 / 4 * g("f", 0, 2))
        hee = t1 * (c2 * g("Z", 0, 0) + c1 * t1 * g("Z", 0, 1) + ch * t1 * t1 / 4 * g("Z", 0, 2)) + 2 * dY2 + eh * d2Y2
        Zq3 = g("Z", 0, 3)
        bs = t1 * t1 * ch * g("Z", 1, 1) + 2 * (0.5 * teh * g("W", 1, 0) + psih * g("f", 1, 0))
        be_ = (t1 * t1 * (c1 * g("Z", 0, 1) + ch * t1 / 2 * qh / 3 * Zq3) + te1 * g("W", 0, 0) + 2 * ps1 * g("f", 0, 0)
               + t1 / 2 * (teh * qh * g("W", 0, 2) + 2 * psih * qh * g("f", 0, 2)))
        bee = (t1 * t1 * (c2 * g("Z", 0, 1) + c1 * t1 * qh / 3 * Zq3 + ch * t1 * t1 / 12 * Zq3)
               + 0.5 * (2 * te2 * g("W", 0, 0) + 2 * te1 * t1 * qh * g("W", 0, 2) + 2 * teh * t1 * t1 / 4 * g("W", 0, 2))
               + 2 * ps2 * g("f", 0, 0) + 2 * ps1 * t1 * qh * g("f", 0, 2) + 2 * psih * t1 * t1 / 4 * g("f", 0, 2))
        for k, v in (("hss", hss), ("hse", hse), ("hee", hee)):
            out[k] = np.maximum(out[k], v)
        for k, v in (("bs", bs), ("be", be_), ("bee", bee)):
            out[k] += dt * v
    for k in out:
        out[k] = up(out[k] * (1 + 1e-9))           # covers float rounding of the (positive) bound arithmetic above
        assert np.all(np.isfinite(out[k])), k
    return out, ea, eb


# =====================================================================================================================
# eps = 0 corner: F0(u) = -int_0^u B + Y1(u, 0, 0)/3 (proven limit, endpoint limit, see paper)
# =====================================================================================================================
def _pt(a, x):
    """Arb values Phi, Phi', Gp, Gp' at the point x (0 < x < pi)"""
    _, cP = MID.phi_ser(a, x, 2)
    g = MID.gp_ser(a, x, 2).coeffs()
    return cP[0], cP[1], g[0], g[1]


def psi0(a):
    """psi(0) = -phi_2a'(pi): enclosure from the endpoint script's derivative cells on [pi - 1e-9, pi]"""
    d = END.deriv_cells(2 * a, [PI - arb("1e-9"), PI], K=1)
    return arb(-0.5 * (d["phi1"][0][0] + d["phi1"][1][0]), 0.5 * (d["phi1"][1][0] - d["phi1"][0][0]) * 1.01 + 1e-300)


def B_point(a, x, p0):
    P, P1, G, G1 = _pt(a, x)
    Q, Q1, H, H1 = _pt(a, PI - x)
    f = G * H
    Z1q = -(x.sin() / 2) * ((P1 + Q1) * f + (P + Q) * (G1 * H + G * H1))
    return Z1q / 3 - x.cos() * (P - Q) * f / 2 - 2 * p0 * f


def Y1_point(a, x):
    P, _, G, _ = _pt(a, x)
    Q, _, H, _ = _pt(a, PI - x)
    return -(x.sin() / 2) * (P + Q) * G * H


def F0_nodes(a, Tb, imin, imax, sub=4):
    """upper bounds of F0(u_i), u_i = i pi/N, i in [imin, imax]. For u <= pi/2 the complement-form limit
    F0 = -int_0^u B + Y1(u, 0, 0)/3, for u > pi/2 the window-form limit F0 = int_u^pi B + Y1(u, 0, 0)/3 (endpoint limit, see paper:
    Gamma/eps^2 -> int_u^pi B - E(u)/6; both forms are limits of exact identities), so the quadrature error is never
    accumulated over the bulk. Integrals by the midpoint rule on cells pi/(sub N):
    int_cell B = h B(mid) + (h^3/24) B''(xi), |B''| <= sup|Z1_qss|/3 + sup|W_ss|/2 + 2|psi0| sup|f_ss| (jets at q = 0)"""
    nc = sub * N
    hc = PI / (sub * N)
    p0 = psi0(a)
    need = [c for c in range(nc) if (c < sub * min(imax, N // 2)) or (c >= sub * max(imin, N // 2 + 1))]
    e0 = np.arange(nc) * (math.pi / (sub * N))
    Z1, W, f = jets(Tb, (dn(e0), up(e0 + math.pi / (sub * N))), (np.zeros(nc), np.zeros(nc)))
    p0m = float(abs(p0).upper())
    B2 = up(imag_(Z1[(2, 1)]) / 3 + imag_(W[(2, 0)]) / 2 + 2 * p0m * imag_(f[(2, 0)]))
    h3 = float((hc ** 3 / 24).upper())
    cell = {c: hc * B_point(a, (2 * c + 1) * hc / 2, p0) + arb(0, float(up(h3 * B2[c]))) for c in need}
    out = {}
    acc = arb(0)
    for c in range(sub * min(imax, N // 2)):
        acc += cell[c]
        i = (c + 1) // sub
        if (c + 1) % sub == 0 and i >= imin:
            out[i] = -acc + Y1_point(a, arb(i) * PI / N) / 3
    acc = arb(0)
    for c in range(nc - 1, sub * max(imin, N // 2 + 1) - 1, -1):
        acc += cell[c]
        i = c // sub
        if c % sub == 0 and i <= imax:
            out[i] = acc + Y1_point(a, arb(i) * PI / N) / 3
    return out, cell


# =====================================================================================================================
# node chart with second-order interpolation in eps (replaces the endpoint script's high_nodes_certify)
# =====================================================================================================================
def _idx(x, ns):
    return min(max(int(math.floor(x / HN)), 0), ns - 1)


def tri_weighted(row, x0, x1, elo, ehi, ns):
    """upper bound of (1/2) int_{-1}^{1} (1 - rho) sup_tau f(x + e rho/2) drho over x in [x0, x1], e in [elo, ehi]
    (the triangle T has tau-length 1 - rho in both forms), row = sup over s-cells of the integrand bound. Each s-cell c
    covers the rho-range {2(s - x)/e: s in cell c, x, e in their ranges}; summing over cells overcounts (valid)."""
    c0, c1 = _idx(x0 - ehi / 2 - HN, ns), _idx(x1 + ehi / 2 + HN, ns)
    tot = 0.0
    for c in range(c0, c1 + 1):
        d, d2 = c * HN - x1, (c + 1) * HN - x0
        rlo = (2 * d / ehi if d >= 0 else (2 * d / elo if elo > 0 else -1.0))
        rhi = (2 * d2 / elo if d2 > 0 and elo > 0 else (1.0 if d2 > 0 else 2 * d2 / ehi))
        rlo, rhi = max(rlo - 1e-12, -1.0), min(rhi + 1e-12, 1.0)          # guard against float rounding
        if rlo >= rhi:
            continue
        tot += 0.5 * ((rhi - rlo) - (rhi * rhi - rlo * rlo) / 2) * row[c]
    return tot * (1 + 1e-12)


def cell_bounds(tabs, cumbee, blks, x0, x1, elo, ehi, ns):
    """sup|F_uu|, sup|F_ee| on the node cell x in [x0, x1], eps in [elo, ehi] (x = u for u <= pi/2, else pi - u):
    F_uu = -b_s(U) - (1/2) int int_T h_ss; F_ee = -int_L^U b_ee + b_e(U) + b_e(L) + (b_s(L) - b_s(U))/4
    - (1/2) int int_T [(rho^2/4) h_ss + rho h_se + h_ee], U = x - e/2, L = e/2. Triangle terms: min of the plain sup
    bound (area 2) and the (1 - rho)-weighted bound."""
    t = {k: tabs[k][blks].max(0) for k in tabs}
    uA, uB = _idx(x0 - ehi / 2 - HN, ns), _idx(x1 - elo / 2 + HN, ns)          # one guard cell each side
    lA, lB = _idx(elo / 2 - HN, ns), _idx(ehi / 2 + HN, ns)
    wA, wB = _idx(x0 - ehi / 2 - HN, ns), _idx(x1 + ehi / 2 + HN, ns)
    bsU, beU = t["bs"][uA:uB + 1].max(), t["be"][uA:uB + 1].max()
    bsL, beL = t["bs"][lA:lB + 1].max(), t["be"][lA:lB + 1].max()
    hss_row = t["hss"]
    hmix_row = 0.25 * t["hss"] + t["hse"] + t["hee"]
    triU = min(hss_row[wA:wB + 1].max(), tri_weighted(hss_row, x0, x1, elo, ehi, ns))
    triE = min(hmix_row[wA:wB + 1].max(), tri_weighted(hmix_row, x0, x1, elo, ehi, ns))
    cb = max(cumbee[b][uB + 1] for b in blks)
    Fuu = up(bsU + triU)
    Fee = up(cb + beU + beL + 0.25 * (bsL + bsU) + triE)
    return float(Fuu), float(Fee)


def nodes_certify4(k, Tb, u_a, skip=1.0, T=None, false_c=None):
    """Gamma(u) <= 0 for u in [u_a, pi - u_a], eps in (0, E] with min(u, pi - u) >= skip * eps (cell-wise).
    false_c: K2 mode, target F + c E(u)/6 <= 0 instead of F <= 0."""
    a = MID.rung_a(k)
    mR = END.middle_coverage()[k][1]
    J = N - mR + 2
    E = J * HN
    ns = N // 2 + 4 * (J + 2)
    tabs, ea, eb = fee_tables(Tb, E * (1 + 1e-12), ns)
    nb = len(ea)
    cumbee = np.concatenate([np.zeros((nb, 1)), np.cumsum(tabs["bee"] * HN, 1)], 1)
    cumbee = up(cumbee * (1 + 1e-12))
    T = T or MID.build_tables(a, N)
    F = np.full((N + 1, J + 1), np.nan)
    Flo = np.full((N + 1, J + 1), np.nan)
    FeeA = np.full((N, J), np.nan)
    for j in range(1, J + 1):
        G, _ = MID.node_G(T, N - j, 1)
        e2 = a2f((arb(j) * PI / N) ** 2)
        Flo[:, j], F[:, j] = MID.idiv_pos((G[0][:, 0], G[1][:, 0]), I(np.full(N + 1, e2[0]), np.full(N + 1, e2[1])))
    i_lo = int(math.floor(u_a / HN)) - 1
    F0, _ = F0_nodes(a, Tb, i_lo, N - i_lo)
    for i, v in F0.items():
        F[i, 0] = float(up(float(v.upper())))
    Eu = None
    if false_c is not None:            # sup of E(u)/6 = -Y1(u,0,0)/3 >= 0 on u-cells, from box ranges
        ua = np.arange(N) * HN
        Z1, _, _ = jets(Tb, (dn(ua), up(ua + HN)), (np.zeros(N), np.zeros(N)))
        Eu = up(imag_(Z1[(0, 0)]) / 3)          # |Y1(u,0,0)| = |Z1(u, 0)| (c(0) = 1)
    fails, ncell, worst = [], 0, 0.0
    share = []
    for i in range(N):
        u0, u1 = i * HN, (i + 1) * HN
        if u0 < u_a - 1e-12 or u1 > math.pi - u_a + 1e-12:
            continue
        x0 = u0 if u1 <= math.pi / 2 + 1e-12 else math.pi - u1
        for j in range(J):
            e_hi = (j + 1) * HN
            if x0 < skip * e_hi - 1e-12:
                continue
            blk = min(int(e_hi / (E / nb) - 1e-9), nb - 1)
            blks = sorted({min(int(j * HN / (E / nb) + 1e-9), nb - 1), blk})   # eps-blocks meeting the cell
            ctr = int(math.floor(x0 / HN + 1e-9))
            w = int(math.ceil(e_hi / 2 / HN)) + 1
            lo, hi = max(ctr - w, 0), min(ctr + w + 2, ns)
            Fuu, Fee = cell_bounds(tabs, cumbee, blks, x0, x0 + HN, j * HN, e_hi, ns)
            FeeA[i, j] = Fee
            corner = max(F[i, j], F[i, j + 1], F[i + 1, j], F[i + 1, j + 1])
            assert np.isfinite(corner), (k, i, j)
            rem = up(HN * HN / 8 * (Fuu + Fee) * (1 + 1e-12))
            bnd = up(corner + rem)
            if false_c is not None:
                bnd = up(bnd + false_c * Eu[i])
            ncell += 1
            worst = max(worst, rem / max(-corner, 1e-300))
            share.append(Fee / max(Fuu + Fee, 1e-300))
            if bnd > 0:
                fails.append((i, j))
    return {"rung": k, "J": J, "E": E, "ncells": ncell, "nfail": len(fails), "fail": fails[:10],
            "rem_over_corner": worst, "fee_share_max": float(max(share)) if share else None,
            "F0_vs_node1_maxrel": float(np.nanmax(np.abs(F[i_lo + 1:N - i_lo, 0] - F[i_lo + 1:N - i_lo, 1])
                                                  / np.abs(F[i_lo + 1:N - i_lo, 1]))),
            "_F": F, "_Flo": Flo, "_Fee": FeeA}


def high_certify4(k):
    """the endpoint script's high_certify with skip = 1 (vertex chart u <= 3 eps, endpoint script) and the node chart replaced by nodes_certify4"""
    a = MID.rung_a(k)
    J = N - END.middle_coverage()[k][1] + 2
    E = J * HN
    Tb = tables4(a)
    rec = {"rung": k, "a": float(a.mid()), "end": "high", "eps_hi": E, "theta_lo": math.pi - E}
    vx = END.high_vertex(Tb, E * (1 + 1e-12), Xmax=3.0, nX=96, fine=1)
    rec["vertex_Xmax"] = 3.0
    rec["vertex_fail"] = {f: int((vx[f] > 0).sum()) for f in vx}
    u_a = None
    for cand in (0.06, 0.045, 0.03, 0.02, 0.015, 0.01):
        md = END.high_middle(Tb, u_v=cand)
        if all((md[f] <= 0).all() for f in md):
            u_a = cand
            break
    rec["u_a"] = u_a
    if u_a is None:
        rec.update(status="fail", reason="middle chart")
        return rec
    nd = nodes_certify4(k, Tb, u_a)
    rec["nodes"] = {kk: v for kk, v in nd.items() if not kk.startswith("_")}
    w, xa = END.high_narrow_strip(Tb, E * (1 + 1e-12), s_a=u_a)
    rec["narrow_fail"] = int((w > 0).sum())
    ok = not any(rec["vertex_fail"].values()) and nd["nfail"] == 0 and rec["narrow_fail"] == 0
    rec["status"] = "ok" if ok else "fail"
    return rec


def _job(k):
    path = os.path.join(DATA, f"high4_{k:+03d}.json")
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time()
    rec = high_certify4(k)
    rec["sec"] = round(time.time() - t0, 1)
    json.dump(rec, open(path, "w"), default=float)
    return rec


# =====================================================================================================================
# kill checks
# =====================================================================================================================
def kill_checks():
    import mpmath as mp
    mp.mp.dps = 30
    out = []
    rng = np.random.default_rng(1729)

    def mpfuncs(am):
        Gm, phm = END._mp_funcs(am, mp)
        Phm = lambda z: phm(am, z) / mp.sin(z)
        return Gm, phm, Phm

    # K1a / K1b: B point values and F0 nodes vs independent 30-digit mpmath
    for k in (38, 43, 48):
        a = MID.rung_a(k)
        am = mp.mpf(a.mid().str(50, radius=False))
        Gm, phm, Phm = mpfuncs(am)
        g = lambda z: Gm(am, z)
        p0m = mp.diff(lambda z: phm(2 * am, z), mp.pi - mp.mpf("1e-15"))   # phi_2a''(pi) = 0: offset error O(1e-30)
        Bm = lambda x: (-(mp.sin(x) / 2) * mp.diff(lambda q: (Phm(x + q) + Phm(mp.pi - x + q)) * g(x + q) * g(mp.pi - x + q),
                                                   0) / 3
                        - mp.cos(x) * (Phm(x) - Phm(mp.pi - x)) * g(x) * g(mp.pi - x) / 2
                        + 2 * p0m * g(x) * g(mp.pi - x))
        p0 = psi0(a)
        for x in (0.05, 0.4, 1.1, 2.3):
            v = B_point(a, arb(x), p0)
            ref = Bm(mp.mpf(x))
            mid, rad = mp.mpf(v.mid().str(45, radius=False)), mp.mpf(v.rad().str(10, radius=False))
            dig = -mp.log10(abs(ref - mid) / abs(ref)) if ref != mid else 45
            ok = abs(ref - mid) <= rad + mp.mpf("1e-20") * abs(ref)
            out.append(f"K1a rung {k} B({x}) = {v.str(15)} ref {mp.nstr(ref, 20)} agree {float(dig):.1f} digits {ok}")
            assert ok, out[-1]
        if k == 48:
            Tb = tables4(a)
            F0, _ = F0_nodes(a, Tb, 1, 1599)
            for i in (40, 300, 800, 1300):
                u = mp.pi * i / N
                ref = -mp.quad(Bm, [0, u]) - (mp.sin(u) / 6) * (Phm(u) + Phm(mp.pi - u)) * g(u) * g(mp.pi - u)
                v = F0[i]
                ok = float(v.lower()) - 1e-15 * abs(ref) <= ref <= float(v.upper()) + 1e-15 * abs(ref)
                out.append(f"K1b rung 48 F0(u={float(u):.4f}) = {v.str(10)} ref {mp.nstr(ref, 15)} contained={ok}")
                assert ok, out[-1]
            # K1c: jets / bound tables contain direct values
            for _ in range(8):
                sv, qv = rng.uniform(0.1, 1.5), rng.uniform(-0.02, 0.02)
                wdt = 1e-9
                Z1, W, f = jets(Tb, (np.array([sv - wdt]), np.array([sv + wdt])), (np.array([qv - wdt]), np.array([qv + wdt])))
                svm, qvm = mp.mpf(sv), mp.mpf(qv)
                z1 = lambda s_, q_: -(mp.sin(s_) / 2) * (mp.sin(q_) / q_ if q_ != 0 else 1) * \
                    (Phm(s_ + q_) + Phm(mp.pi - s_ + q_)) * g(s_ + q_) * g(mp.pi - s_ + q_)
                r3 = mp.diff(lambda q_: z1(svm, q_), qvm, 3)
                r21 = mp.diff(lambda s_, q_: z1(s_, q_), (svm, qvm), (2, 1))
                ok = Z1[(0, 3)][0][0] <= r3 <= Z1[(0, 3)][1][0] and Z1[(2, 1)][0][0] <= r21 <= Z1[(2, 1)][1][0]
                out.append(f"K1c rung 48 s={sv:.4f} q={qv:+.4f}: Z1_qqq {mp.nstr(r3, 10)} in [{Z1[(0, 3)][0][0]:.6e}, "
                           f"{Z1[(0, 3)][1][0]:.6e}], Z1_ssq {mp.nstr(r21, 10)} in [{Z1[(2, 1)][0][0]:.6e}, "
                           f"{Z1[(2, 1)][1][0]:.6e}] {ok}")
                assert ok, out[-1]
            # b_ee and h_ee: 30-digit direct second eps-derivatives within the table bounds
            E = 0.05
            tabs, ea, eb = fee_tables(Tb, E, 900, nbE=16)
            phi2 = lambda z: phm(2 * am, z)

            def hm(s_, tau, e):
                al, be = s_ + e * tau / 2, mp.pi - s_ + e * tau / 2
                th = mp.pi - e
                cE = (mp.cos(be) - mp.cos(th) * mp.cos(al)) / (mp.sin(th) * mp.sin(al))
                cX = (mp.cos(al) - mp.cos(th) * mp.cos(be)) / (mp.sin(th) * mp.sin(be))
                return (phm(am, al) * cE / 2 + phm(am, be) * cX / 2 - phi2(th)) * g(al) * g(be)

            mp.mp.dps = 30
            for _ in range(3):
                sv, tv, ev = rng.uniform(0.2, 1.4), rng.uniform(-1, 1), rng.uniform(0.005, 0.045)
                ic, ib = int(sv / HN), int(ev / (E / 16))
                hee = mp.diff(lambda e: hm(mp.mpf(sv), mp.mpf(tv), e), mp.mpf(ev), 2)
                ok = abs(hee) <= tabs["hee"][ib, ic]
                out.append(f"K1c rung 48 h_ee(s={sv:.3f}, tau={tv:+.3f}, eps={ev:.4f}) = {mp.nstr(hee, 8)}, bound "
                           f"{tabs['hee'][ib, ic]:.4e} {ok}")
                assert ok, out[-1]
                if _ == 0:
                    mp.mp.dps = 20
                    bfun = lambda e: mp.quad(lambda t: hm(mp.mpf(sv), t, e), [-1, 1]) / e
                    bee = mp.diff(bfun, mp.mpf(ev), 2)
                    mp.mp.dps = 30
                    okb = abs(bee) <= tabs["bee"][ib, ic]
                    out.append(f"K1c rung 48 b_ee(s={sv:.3f}, eps={ev:.4f}) = {mp.nstr(bee, 8)}, bound "
                               f"{tabs['bee'][ib, ic]:.4e} {okb}")
                    assert okb, out[-1]
    # K1d: middle-range node values at eps nodes on rung 48 contain the independent 30-digit (alpha, beta) quadrature
    BM = _load("BM", "bond_move_certificate.py")
    a = MID.rung_a(48)
    T = MID.build_tables(a, N)
    am = mp.mpf(a.mid().str(50, radius=False))
    Gm, phm = END._mp_funcs(am, mp)
    for m, i in ((1595, 200), (1580, 700)):
        G, _ = MID.node_G(T, m, 1)
        th, u = mp.pi * m / N, mp.pi * i / N
        ratio = BM.G_mp(am, th, u, 0, dps=30)
        mp.mp.dps = 30
        Gref = ratio * phm(2 * am, th) * mp.sqrt(mp.pi / 32) * am ** 1.5 * Gm(2 * am, th)
        ok = G[0][i, 0] <= Gref <= G[1][i, 0]
        out.append(f"K1d rung 48 eps={float(mp.pi - th):.5f} u={float(u):.4f}: [{G[0][i, 0]:.12e}, {G[1][i, 0]:.12e}] "
                   f"ref {mp.nstr(Gref, 15)} {ok}")
        assert ok, out[-1]
    # K2: false target on rung 48
    Tb = tables4(a)
    res = {}
    for c in (1.3, 0.5):
        r_ = nodes_certify4(48, Tb, 0.015, T=T, false_c=c)
        res[c] = (r_["nfail"], r_["ncells"])
    out.append(f"K2 rung 48: false target F + 1.3 E/6 <= 0 -> {res[1.3][0]} of {res[1.3][1]} cells fail "
               f"(REJECTED={res[1.3][0] > 0}); c = 0.5 -> {res[0.5][0]} fail (resolution)")
    assert res[1.3][0] > 0
    # K4: F_ee bound dominates second differences of node values; F0 vs eps = h node
    r_ = nodes_certify4(48, Tb, 0.015, T=T)
    F, Flo, Fee = r_["_F"], r_["_Flo"], r_["_Fee"]
    viol, tot, ratio = 0, 0, 0.0
    for i in range(N):
        for j in range(2, r_["J"]):
            if not (np.isfinite(Fee[i, j - 1]) and np.isfinite(Fee[i, j])):
                continue
            d2 = (abs(F[i, j - 1] - 2 * F[i, j] + F[i, j + 1]) - 4 * (F[i, j - 1:j + 2] - Flo[i, j - 1:j + 2]).max()) / HN ** 2
            bnd = max(Fee[i, j - 1], Fee[i, j])            # eps-cells [j-1, j], [j, j+1] of u-cell i (node u_i in it)
            tot += 1
            viol += int(d2 > bnd)
            ratio = max(ratio, d2 / bnd)
    out.append(f"K4 rung 48: second differences of node values / h^2 vs the F_ee bound: {viol} violations in {tot} "
               f"triples, max ratio {ratio:.3e}; F0 vs node at eps = pi/1600: max rel diff {r_['F0_vs_node1_maxrel']:.3e}")
    assert viol == 0
    assert r_["F0_vs_node1_maxrel"] < 0.01
    # K3: overlap with the middle range (its certify_cells) and with the endpoint script (its high_certify on rung 37)
    cov = END.middle_coverage()
    for k in (38, 43, 48):
        mL, mR = cov[k]
        Tk = MID.build_tables(MID.rung_a(k), N)
        okR, _ = MID.certify_cells(Tk, list(range(mR - 2, mR)), 4)
        out.append(f"K3 rung {k}: middle-range code re-certifies theta-cells [{mR - 2}, {mR}] (pi/N): {okR}; this certificate starts at {mR - 2}")
        assert okR
    r37 = END.high_certify(37, skip=2.0)
    out.append(f"K3 rung 37: the endpoint script's high_certify (second attempt, as in its log): status {r37['status']}, "
               f"node fails {r37['nodes']['nfail']}, vertex fails {r37['vertex_fail']}")
    assert r37["status"] == "ok"
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "kill"
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    assert mode in ("one", "spot") or procs <= 4
    if mode == "run":
        from multiprocessing import Pool
        ks = RUNGS4[::-1] + [37]
        with Pool(procs) as pool:
            for rec in pool.imap_unordered(_job, ks):
                print(json.dumps({kk: rec.get(kk) for kk in ("rung", "status", "vertex_fail", "u_a", "nodes",
                                                             "narrow_fail", "sec")}, default=float), flush=True)
    if mode == "one":
        print(json.dumps(_job(int(sys.argv[2])), default=float))
    if mode == "log":
        with open(LOG, "w") as f:
            for k in [37] + RUNGS4:
                p = os.path.join(DATA, f"high4_{k:+03d}.json")
                if os.path.exists(p):
                    f.write(json.dumps(json.load(open(p)), default=float) + "\n")
        print("log written", LOG)
    if mode == "verify":
        recs = {r["rung"]: r for r in map(json.loads, open(LOG))}
        assert all(recs[k]["status"] == "ok" for k in RUNGS4), {k: recs.get(k, {}).get("status") for k in RUNGS4}
        assert all(recs[k]["nodes"]["nfail"] == 0 and recs[k]["narrow_fail"] == 0 and not any(recs[k]["vertex_fail"].values())
                   for k in RUNGS4)
        cov = END.middle_coverage()
        assert all(recs[k]["eps_hi"] >= (N - cov[k][1] + 2) * HN * (1 - 1e-12) for k in RUNGS4)   # overlap with middle range
        print("verify: rungs 38..48 high end ok in the log (no failing cell, overlap with the middle range)")
    if mode == "spot":
        k = int(sys.argv[2])
        t0 = time.time()
        rec = high_certify4(k)                    # computed from scratch (never reads the cached per-rung json)
        ref = {r["rung"]: r for r in map(json.loads, open(LOG))}[k]
        assert rec["status"] == "ok" and rec["nodes"]["nfail"] == 0, rec["status"]
        assert rec["nodes"]["ncells"] == ref["nodes"]["ncells"] and rec["u_a"] == ref["u_a"]
        print(f"spot: rung {k} recomputed from scratch: status ok, {rec['nodes']['ncells']} node cells, 0 failing, "
              f"max remainder/|corner| {rec['nodes']['rem_over_corner']:.3f} (log {ref['nodes']['rem_over_corner']:.3f}) "
              f"({time.time() - t0:.0f} s)")
    if mode == "kill":
        with open(os.path.join(DATA, "kill.out"), "w") as f:
            for line in kill_checks():
                print(line, flush=True)
                f.write(line + "\n")
        print("all kill checks pass")
