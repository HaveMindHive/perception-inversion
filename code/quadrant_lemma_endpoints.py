"""Rigorous certificate of the quadrant lemma S1 at the theta endpoints on the 63-rung ladder.
Run:  python3 quadrant_lemma_endpoints.py low [procs]    (low-end certificate, all rungs)
      python3 quadrant_lemma_endpoints.py high [procs]   (high-end certificate, all rungs)
      python3 quadrant_lemma_endpoints.py kill           (kill checks K1-K3)
      python3 quadrant_lemma_endpoints.py verify         (re-check the log, re-certify 2 random low ends
                                                                    and 1 random high end from scratch)
Imports quadrant_lemma_middle.py (rigorous node values node_G, Arb primitives, float interval helpers).
python-flint (Arb) + numpy; mpmath only for independent reference values. Formulas: see the paper.

Low end (theta -> 0): s = (al + be)/2, tau = (al - be)/theta, p = theta tau/2, H = g f0/theta,
  g/theta = (1/2) cos s cos p T1 [Phi(al) + Phi(be)] + (1/2) tau^2 sin s sinc(p) c2 DD - Ph,
  T1 = tan(th/2)/th, c2 = (th/2) cot(th/2), DD = (Phi(al) - Phi(be))/(al - be), Ph = phi_2a(th)/th.
High end (theta -> pi): eps = pi - theta, al = s + eps tau/2, be = pi - s + eps tau/2, h = g f0 = tau Y1 + eps Y2,
  Y1 = -(1/2) sin s C [Phi(al) + Phi(be)] f0,  C = sinc(q)/(sinc(eps/2) cos(eps/2)), q = eps tau/2,
  Y2 = -[(1/2) (tan(eps/2)/eps) (Phi(al) cos al + Phi(be) cos be) + phi_2a(pi - eps)/eps] f0.
"""
import importlib.util as ilu
import json
import math
import os
import sys
import time

import numpy as np
from flint import arb, arb_series, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("CERT_CACHE", os.path.join(HERE, "cache"))   # scratch tables; set CERT_CACHE to a fresh
#                                                                       directory to force full recomputation
DATA = os.path.join(CACHE, "endpoints")
os.makedirs(DATA, exist_ok=True)
LOG = os.path.join(HERE, "logs", "quadrant_lemma_endpoints_log.jsonl")
_sp = ilu.spec_from_file_location("MID", os.path.join(HERE, "quadrant_lemma_middle.py"))
MID = ilu.module_from_spec(_sp)
_sp.loader.exec_module(MID)
ctx.prec = 160
ctx.cap = 24                 # series length (python-flint default cap = 10 would truncate the Taylor parts)
PI = arb.pi()
I, iadd, isub, imul, iscale, imag_, a2f, arr = MID.I, MID.iadd, MID.isub, MID.imul, MID.iscale, MID.imag_, MID.a2f, MID.arr
dn, up = MID.dn, MID.up
N = 1600                     # the middle-range script's finest beta-grid: theta nodes m pi/N, u nodes (4 m') pi/N
R = 4
HC = math.pi / 400           # s-cells = u-cells
NF = 6400                    # fine cells for Arb ranges
NTAU = 32


def middle_coverage():
    recs = [json.loads(l) for l in open(MID.LOG)]
    cov = MID.coverage(recs)
    return {k: (int(round(lo * N / math.pi)), int(round(hi * N / math.pi))) for k, (lo, hi) in cov.items()}


# =====================================================================================================================
# Arb ranges on fine cells: Gp^(j) (j <= 2), Phi^(k) and phi^(k) (k <= 3), by Taylor at the centre + Cauchy remainder
# =====================================================================================================================
def tail_sum(q, J, k):
    """sum_{j >= J} j!/(j-k)! q^(j-k), q <= 0.25"""
    s, j = 0.0, J
    while True:
        t = math.perm(j, k) * q ** (j - k)
        s += t
        if t < 1e-30 * s or j > J + 3000:
            break
        j += 1
    return s * 1.001 + 1e-300


def deriv_cells(a, edges, K=3, J=14):
    """ranges of phi^(k), Phi^(k) (k = 0..K) on cells [edges[c], edges[c+1]] (arb endpoints). Returns dict of
    float interval arrays 'phi0'..'phiK', 'Phi0'..'PhiK'"""
    out = {f"{n}{k}": ([], []) for n in ("phi", "Phi") for k in range(K + 1)}
    am = float(a.mid())
    for c in range(len(edges) - 1):
        cen = (edges[c] + edges[c + 1]) / 2
        r = float(((edges[c + 1] - edges[c]) / 2).upper()) * (1 + 1e-12) + float(cen.rad())
        cf = float(cen.mid())
        rho = min(0.3, 0.45 * math.hypot(math.pi - cf, am / 2), 0.45 * math.hypot(cf, 0.5))
        while True:
            Mp, MP = MID.circle_max(a, cen, rho)
            if math.isfinite(Mp) and r / rho < 0.25:
                break
            rho *= 0.7
            assert rho > 4 * r, ("circle radius collapsed", c)
        q = r / rho
        cph, cPh = MID.phi_ser(a, arb(cen.mid()), J)
        T = arb(0, r)
        for name, co, M in (("phi", cph, Mp), ("Phi", cPh, MP)):
            for k in range(K + 1):
                poly = MID.horner([math.perm(j, k) * co[j] for j in range(k, J)], T)
                v = poly + arb(0, M / rho ** k * tail_sum(q, J, k))
                lo, hi = a2f(v)
                out[f"{name}{k}"][0].append(lo)
                out[f"{name}{k}"][1].append(hi)
    return {k: (np.array(v[0]), np.array(v[1])) for k, v in out.items()}


def gp_cells(a, edges, J=3):
    """ranges of Gp^(j), j < J, on cells (Arb series at the ball: coefficient j encloses Gp^(j)(xi)/j!)"""
    out = [([], []) for _ in range(J)]
    for b in MID.ball_cells(edges):
        co = MID.gp_ser(a, b, J).coeffs()
        for j in range(J):
            lo, hi = a2f(co[j] * math.factorial(j))
            out[j][0].append(lo)
            out[j][1].append(hi)
    return [(np.array(o[0]), np.array(o[1])) for o in out]


def fine_tables(a):
    path = os.path.join(DATA, f"fine_{float(a.mid()):.8f}.npz")
    if os.path.exists(path):
        z = np.load(path)
        return {k: (z[k + "_lo"], z[k + "_hi"]) for k in {n[:-3] for n in z.files}}
    edges = [arb(j) * PI / NF for j in range(NF + 1)]
    T = deriv_cells(a, edges)
    for j, v in enumerate(gp_cells(a, edges)):
        T[f"Gp{j}"] = v
    T["Gp0"] = (np.maximum(T["Gp0"][0], 0.0), T["Gp0"][1])      # Gp >= 0 on [0, pi]
    np.savez(path, **{k + "_lo": v[0] for k, v in T.items()}, **{k + "_hi": v[1] for k, v in T.items()})
    return T


class RMQ:
    """range min of lo / range max of hi over fine-cell index windows [l, r] (sparse tables)"""

    def __init__(self, x):
        self.lo, self.hi = [x[0]], [x[1]]
        k = 1
        while 2 * k <= len(x[0]):
            a, b = self.lo[-1], self.hi[-1]
            self.lo.append(np.minimum(a[:-k], a[k:]))
            self.hi.append(np.maximum(b[:-k], b[k:]))
            k *= 2

    def __call__(self, l, r):
        n = len(self.lo[0])
        l = np.clip(l, 0, n - 1)
        r = np.clip(r, l, n - 1)
        k = np.floor(np.log2(r - l + 1)).astype(int)
        lo = np.empty(l.shape)
        hi = np.empty(l.shape)
        for kk in np.unique(k):
            m = k == kk
            w = 1 << kk
            lo[m] = np.minimum(self.lo[kk][l[m]], self.lo[kk][r[m] - w + 1])
            hi[m] = np.maximum(self.hi[kk][l[m]], self.hi[kk][r[m] - w + 1])
        return lo, hi


def frange(rmq, x0, x1):
    """range over the fine cells meeting [x0, x1] (clipped to [0, pi]); one extra cell each side (rounding)"""
    l = np.floor(np.maximum(x0, 0.0) / math.pi * NF).astype(int) - 1
    r = np.floor(np.minimum(x1, math.pi) / math.pi * NF).astype(int) + 1
    return rmq(l, r)


def cell_trig(n):
    edges = [arb(j) * PI / n for j in range(n + 1)]
    b = MID.ball_cells(edges)
    return arr([x.cos() for x in b]), arr([x.sin() for x in b])


def two_a(a, Theta):
    """phi_2a'(0) (exact enclosure) and sup |phi_2a'''| on [0, Theta]"""
    a2 = 2 * a
    co = MID.gp_ser(a2, arb(0), 4).coeffs()           # Gp(0)=0: K(0) = Gp'(0), K''(0) = (Gp'''(0) + Gp'(0))/3
    g1, g3 = co[1], co[3] * 6
    d1 = -(g3 + g1) / (3 * g1)
    T = deriv_cells(a2, [arb(0), arb(Theta)])
    return a2f(d1), float(imag_(T["phi3"])[0])


# =====================================================================================================================
# LOW END: box enclosures of H, d_s H, |d_theta H| on (s-cell, tau-cell, theta-block)
# =====================================================================================================================
def low_boxes(a, Theta, nb=16):
    F = fine_tables(a)
    Q = {k: RMQ(v) for k, v in F.items()}
    ns = 400
    cs_c, sn_c = cell_trig(ns)
    cen = [(arb(2 * j + 1) * PI / (2 * ns)) for j in range(ns)]
    cm_c, sm_c = arr([x.cos() for x in cen]), arr([x.sin() for x in cen])
    d1, M3 = two_a(a, Theta)
    S = np.arange(ns)[:, None, None]
    Jt = np.arange(NTAU)[None, :, None]
    Bk = np.arange(nb)[None, None, :]
    s0, s1 = S * HC, (S + 1) * HC
    t0, t1 = Jt / NTAU, (Jt + 1) / NTAU
    th0, th1 = Bk * Theta / nb, (Bk + 1) * Theta / nb
    shape = (ns, NTAU, nb)
    bc = lambda x: np.broadcast_to(x, shape).copy()
    p0, p1 = bc(th0 * t0 / 2 * (1 - 1e-12)), bc(th1 * t1 / 2 * (1 + 1e-12))
    al0, al1 = bc(s0) + p0, bc(s1) + p1
    be0, be1 = bc(s0) - p1, bc(s1) - p0
    R_ = lambda name, x0, x1: frange(Q[name], x0, x1)
    G0a, G0b = R_("Gp0", al0, al1), R_("Gp0", be0, be1)
    G1a, G1b = R_("Gp1", al0, al1), R_("Gp1", be0, be1)
    G2a, G2b = R_("Gp2", al0, al1), R_("Gp2", be0, be1)
    P0a, P0b = R_("Phi0", al0, al1), R_("Phi0", be0, be1)
    P1a, P1b = R_("Phi1", al0, al1), R_("Phi1", be0, be1)
    P1h, P2h, P3h = R_("Phi1", be0, al1), R_("Phi2", be0, al1), R_("Phi3", be0, al1)
    cs = (bc(cs_c[0][:, None, None]), bc(cs_c[1][:, None, None]))
    sn = (bc(sn_c[0][:, None, None]), bc(sn_c[1][:, None, None]))
    cp = (dn(1 - p1 * p1 / 2), np.ones(shape))
    sc = (dn(1 - p1 * p1 / 6), np.ones(shape))
    T1 = (np.full(shape, 0.5), up(0.5 + bc(th1) ** 2 / 24 * 1.01))
    c2 = (dn(1 - bc(th1) ** 2 / 12 * 1.01), np.ones(shape))
    tt = (bc(t0 * t0), up(bc(t1 * t1)))
    Ph = iadd(I(np.full(shape, d1[0]), np.full(shape, d1[1])), (dn(-M3 * bc(th1) ** 2 / 6), up(M3 * bc(th1) ** 2 / 6)))
    A = imul(G0a, G0b)
    pp = (bc(p0 * p0), up(p1 * p1))
    # symmetric Taylor forms: Phi(s+p) + Phi(s-p) in 2 Phi(s) + p^2 [Phi''], DD in Phi'(s) + (p^2/6) [Phi''']
    sm0, sm1 = bc(s0), bc(s1)
    P0s, P1s = R_("Phi0", sm0, sm1), R_("Phi1", sm0, sm1)
    SP = iadd(iscale(P0s, 2.0), imul(pp, P2h))
    DD = iadd(P1s, iscale(imul(pp, P3h), 1.0 / 6.0 * (1 + 1e-15)))
    h = lambda x: iscale(x, 0.5)
    As = iadd(imul(G1a, G0b), imul(G0a, G1b))
    gs1 = imul(imul(cp, T1), iadd(imul(iscale(sn, -1.0), SP), imul(cs, iadd(P1a, P1b))))
    gs2 = imul(imul(imul(tt, sc), c2), iadd(imul(cs, DD), imul(sn, P2h)))
    gs = iadd(h(gs1), h(gs2))
    # gamma on the box by the mean-value form in s around the cell centre sc_ (centre values from the fine cell
    # containing it; (tau, theta) ranges kept): gamma(box) in gamma(sc_, .) + [-HC/2, HC/2] gamma_s(box)
    scen = bc((S + 0.5) * HC)
    P0c, P1c = R_("Phi0", scen, scen), R_("Phi1", scen, scen)
    P2c, P3c = R_("Phi2", scen - p1, scen + p1), R_("Phi3", scen - p1, scen + p1)
    csm = (bc(cm_c[0][:, None, None]), bc(cm_c[1][:, None, None]))
    snm = (bc(sm_c[0][:, None, None]), bc(sm_c[1][:, None, None]))
    SPc = iadd(iscale(P0c, 2.0), imul(pp, P2c))
    DDc = iadd(P1c, iscale(imul(pp, P3c), 1.0 / 6.0 * (1 + 1e-15)))
    gc = isub(iadd(h(imul(imul(imul(csm, cp), T1), SPc)), h(imul(imul(imul(tt, snm), sc), imul(c2, DDc)))), Ph)
    gam = iadd(gc, imul(I(np.full(shape, -HC / 2 * (1 + 1e-12)), np.full(shape, HC / 2 * (1 + 1e-12))), gs))
    H = imul(A, gam)
    Hs = iadd(imul(As, gam), imul(A, gs))
    # |d_theta H| <= |d_th A| |gam| + |A| |d_th gam|   (all O(theta): A, gam even in p and in theta)
    w2 = iadd(isub(imul(G2a, G0b), iscale(imul(G1a, G1b), 2.0)), imul(G0a, G2b))
    tau1, P1 = bc(t1), p1
    dA = up(tau1 / 2 * P1 * imag_(w2) * (1 + 1e-12))
    th1b = bc(th1)
    dg = up(0.5 * imag_(cs) * ((tau1 / 2) * P1 * imag_(T1) * imag_(SP) + th1b / 10 * imag_(SP)
                               + imag_(T1) * tau1 * P1 * imag_(P2h))
            + 0.5 * tau1 ** 2 * imag_(sn) * ((tau1 / 2) * (P1 / 3) * imag_(c2) * imag_(DD) + th1b / 5 * imag_(DD)
                                            + imag_(c2) * (tau1 / 2) * P1 * imag_(P3h) / 3)
            + th1b * M3 / 3)
    dH = up((dA * imag_(gam) + imag_(A) * dg) * (1 + 1e-10))
    return {"H": H, "gam": gam, "Hs": imag_(Hs), "dH": dH, "Theta": Theta, "nb": nb, "d1": d1, "M3": M3}


def low_nodes(T, M, extra=0.0):
    """Gamma/theta^2 and D/theta^2 node enclosures, m = 1..M (arrays (401, M+1); column 0 unused)"""
    n = N // R + 1
    Gam = (np.zeros((n, M + 1)), np.zeros((n, M + 1)))
    D = (np.zeros((n, M + 1)), np.zeros((n, M + 1)))
    for m in range(1, M + 1):
        G, _ = MID.node_G(T, m, R, extra)
        th2 = a2f((arb(m) * PI / N) ** 2)
        for out, val in ((Gam, (G[0][:, 0], G[1][:, 0])), (D, (np.diag(G[0]), np.diag(G[1])))):
            q = MID.idiv_pos(val, I(np.full(n, th2[0]), np.full(n, th2[1])))
            out[0][:, m], out[1][:, m] = q
    return Gam, D


def swmax(x, w):
    """sliding max over index windows [i - w, i + w] along axis 0 (clipped at the ends)"""
    pad = np.concatenate([np.full((w,) + x.shape[1:], -np.inf), x, np.full((w,) + x.shape[1:], -np.inf)])
    return np.lib.stride_tricks.sliding_window_view(pad, 2 * w + 1, axis=0).max(-1)


def fwdmax(x, w):
    """max over index windows [i, i + w] (clipped)"""
    pad = np.concatenate([x, np.full((w,) + x.shape[1:], -np.inf)])
    return np.lib.stride_tricks.sliding_window_view(pad, w + 1, axis=0).max(-1)


def low_certify(k, M, boxes=None, T=None, extra=0.0, nodes=None):
    """S1 for theta in (0, M pi/N] on rung k (theta-blocks = theta-cells [m, m+1] pi/N, m = 0..M-1)."""
    a = MID.rung_a(k)
    hth = math.pi / N
    Theta = M * hth * (1 + 1e-12)
    B = boxes or low_boxes(a, Theta, nb=M)
    gam, H, Hs, dH = B["gam"], B["H"], B["Hs"], B["dH"]
    ns = H[0].shape[0]
    # zones: Z1 = longest prefix of s-cells with gamma >= 0 (all tau, theta); Z2 = longest suffix with gamma <= 0
    pos = np.all(gam[0] >= 0, axis=(1, 2))
    neg = np.all(gam[1] <= 0, axis=(1, 2))
    s1 = (np.argmin(pos) if not pos.all() else ns) * HC          # gamma >= 0 on s <= s1
    s2 = (ns - np.argmin(neg[::-1]) if not neg.all() else 0) * HC  # gamma <= 0 on s >= s2
    if nodes is None:
        T = T or MID.build_tables(a, N)
        nodes = low_nodes(T, M, extra)
    Gam, D = nodes
    dt = 1.0 / NTAU
    tw = np.array([((j + 1) ** 2 - j ** 2) / (2 * NTAU ** 2) for j in range(NTAU)])   # int tau dtau over tau-cells
    Hp = np.maximum(H[1], 0)
    Hm = np.maximum(-H[0], 0)
    Habs = imag_(H)
    bulk = np.flip(np.cumsum(np.flip((2 * dt * HC) * dH.sum(1), 0), 0), 0)           # (ns, M): int_{s >= s_i} |d_th H|
    zone = np.zeros(ns, dtype=int)                                                     # 1 = Z1, 2 = Z2, 0 = interpolate
    u0 = np.arange(ns) * HC
    # zones (in false-target mode the zone cells are skipped, not certified: the test runs on the interpolation cells)
    zone[u0 + HC <= s1 - Theta / 2] = 1
    zone[(u0 >= s2 + Theta / 2) & (zone == 0)] = 2
    mid = np.where(zone == 0)[0]
    assert np.all(u0[mid] >= Theta + 1e-9) and np.all(u0[mid] + HC + Theta <= math.pi), ("clipped edge", k)
    ok = np.ones(ns, dtype=bool)
    first_fail = {}
    worst = 0.0
    t2w = np.array([((j + 1) ** 3 - j ** 3) / (3 * NTAU ** 3) for j in range(NTAU)])  # int tau^2 dtau
    for m in range(M):
        th_hi = (m + 1) * hth
        w = int(math.ceil(th_hi / 2 / HC)) + 1
        top = Habs[ns - w - 1:, :, m].max()
        lo = np.maximum(np.arange(ns) - w, 0)
        # per tau-cell windows: the points s = u -+ theta tau/2 (Gamma), u + theta |tau|/2 (D) of the cell's u-range
        wj = [int(math.ceil(th_hi * (j + 1) / NTAU / 2 / HC + 1e-9)) for j in range(NTAU)]
        Hs_sym = np.stack([swmax(Hs[:, j, m], wj[j]) for j in range(NTAU)], 1)
        Hs_one = np.stack([fwdmax(Hs[:, j, m], wj[j]) for j in range(NTAU)], 1)
        Ha_one = np.stack([fwdmax(Habs[:, j, m], wj[j]) for j in range(NTAU)], 1)
        FuuG = up((2 * dt) * Hs_sym.sum(1))
        FuuD = up((2 * dt) * Hs_one.sum(1))
        FthG = up(bulk[lo, m] + th_hi * (t2w * Hs_sym).sum(1) + top)
        FthD = up(bulk[lo, m] + (tw * Ha_one).sum(1) + top)
        Pp = up(th_hi * (tw * np.stack([swmax(Hp[:, j, m], wj[j]) for j in range(NTAU)], 1)).sum(1))
        Pm = up(th_hi * (tw * np.stack([swmax(Hm[:, j, m], wj[j]) for j in range(NTAU)], 1)).sum(1))
        cols = [1] if m == 0 else [m, m + 1]
        lip = hth if m == 0 else hth / 2
        cG = np.maximum(Gam[1][:-1, cols].max(1), Gam[1][1:, cols].max(1))
        cD = np.maximum(D[1][:-1, cols].max(1), D[1][1:, cols].max(1))
        bG = up(cG + lip * FthG + HC * HC / 8 * FuuG)
        bD = up(cD + lip * FthD + HC * HC / 8 * FuuD)
        band = np.minimum(up(bD + Pp), up(bG + Pm))
        bad = (bG > 0) | ((band > 0) if not extra else False)
        bad &= zone == 0
        for i in np.where(bad & ok)[0]:
            first_fail[int(i)] = m
        ok &= ~bad
        ref = np.maximum(-cG, 1e-300)
        worst = max(worst, float(np.max(np.where(zone == 0, (bG - cG) / ref, 0))))
    fails = sorted(first_fail.items())
    return {"rung": k, "a": float(a.mid()), "end": "low", "M": M, "theta_hi": M * hth, "s1": float(s1),
            "s2": float(s2), "nZ1": int((zone == 1).sum()), "nZ2": int((zone == 2).sum()), "ninterp": int(len(mid)),
            "fail": fails[:10], "nfail": len(fails), "err_over_corner": worst,
            "status": "ok" if not fails else "fail"}


# =====================================================================================================================
# HIGH END (theta -> pi): antipodal rescaled coordinates; generic box evaluator of h/lam^3 and of the band integrand
# =====================================================================================================================
DELTA = 4e-16                       # absolute widening of float cos/sin/sinc values (numpy libm: < 1 ulp)


def _cos_rng(x):                    # x subset of [0, pi]
    return dn(np.cos(np.minimum(x[1], math.pi)) - DELTA), up(np.cos(np.maximum(x[0], 0.0)) + DELTA)


def _sinc_rng(x):                   # x subset of [0, pi]: sinc decreasing
    hi = np.maximum(x[1], 1e-300)
    return dn(np.sin(hi) / hi - DELTA), np.ones_like(hi)


def _sin_rng(x):
    lo, hi = np.maximum(x[0], 0.0), np.minimum(x[1], math.pi)
    l = np.minimum(np.sin(lo), np.sin(hi))
    h = np.where((lo <= math.pi / 2) & (hi >= math.pi / 2), 1.0, np.maximum(np.sin(lo), np.sin(hi)))
    return dn(l - DELTA), up(h + DELTA)


class HighTables:
    def __init__(self, a, Emax):
        F = fine_tables(a)
        self.Q = {k: RMQ(F[k]) for k in ("Gp0", "Gp1", "Gp2", "Phi0", "Phi1", "Phi2")}
        ne = 64
        edges = [PI - arb(Emax) * (ne - j) / ne for j in range(ne + 1)]
        d = deriv_cells(2 * a, edges, K=3)
        self.psi_lo, self.psi_hi = -d["phi1"][1], -d["phi1"][0]   # -phi_2a' on cells [pi - Emax (ne-j)/ne, ...]
        self.M3pi = float(imag_(d["phi3"]).max())                 # sup |phi_2a third derivative| on [pi - Emax, pi]
        self.Emax, self.ne = Emax, ne

    def psi(self, eps_hi):
        """phi_2a(pi - eps)/eps for eps in [0, eps_hi]: hull of -phi_2a' on [pi - eps_hi, pi]"""
        j0 = np.clip(np.floor((1 - eps_hi / self.Emax) * self.ne).astype(int) - 1, 0, self.ne - 1)
        lo = np.array([self.psi_lo[j:].min() for j in range(self.ne)])
        hi = np.array([self.psi_hi[j:].max() for j in range(self.ne)])
        return lo[j0], hi[j0]

    def rng(self, name, x0, x1):
        return frange(self.Q[name], x0, x1)


def hi_eval(Tb, lam, sig, tau, el, scaled, want_d1=False):
    """ranges of hhat = h/lam^3 (and of D1hat = d_q Y1/lam^2 over the box) on boxes. Interval inputs (lo, hi) arrays:
    lam = scale, sig = s/lam, tau, el = eps/lam. scaled: Gp(x)/x mean-value forms (lam may be 0); else lam = 1."""
    s = imul(lam, sig)
    eps = imul(lam, el)
    half = lambda x: iscale(x, 0.5)
    q = half(imul(eps, tau))
    al = iadd(s, q)
    bp = isub(s, q)                                   # b' = pi - be
    al = (np.clip(al[0], 0, math.pi), np.clip(al[1], 0, math.pi))
    bp = (np.clip(bp[0], 0, math.pi), np.clip(bp[1], 0, math.pi))
    be = (math.pi - bp[1], math.pi - bp[0])
    if scaled:
        alr = iadd(sig, half(imul(el, tau)))
        bpr = isub(sig, half(imul(el, tau)))
        alr = (np.maximum(alr[0], 0.0), np.maximum(alr[1], 0.0))
        bpr = (np.maximum(bpr[0], 0.0), np.maximum(bpr[1], 0.0))
        GA = imul(alr, Tb.rng("Gp1", np.zeros_like(al[1]), al[1]))            # Gp(al)/lam = (al/lam) Gp(al)/al
        g1b = Tb.rng("Gp1", math.pi - bp[1], np.full_like(bp[1], math.pi))
        GB = imul(bpr, (-g1b[1], -g1b[0]))                                       # Gp(pi - b')/lam
        SL = imul(sig, _sinc_rng(s))
        GA = (np.maximum(GA[0], 0.0), GA[1])
        GB = (np.maximum(GB[0], 0.0), GB[1])
        # second enclosure Gp(x)/lam = Gp(x-range)/lam-range where lam > 0; intersect (both are valid)
        pos = lam[0] > 0
        lsafe = (np.where(pos, lam[0], 1.0), np.where(pos, lam[1], 1.0))
        for nm, x, G_ in (("A", al, GA), ("B", be, GB)):
            r2 = MID.idiv_pos(Tb.rng("Gp0", x[0], x[1]), lsafe)
            lo2, hi2 = np.where(pos, np.maximum(G_[0], r2[0]), G_[0]), np.where(pos, np.minimum(G_[1], r2[1]), G_[1])
            bad = lo2 > hi2                     # disjoint (never expected): fall back to the hull of both
            lo2 = np.where(bad, np.minimum(G_[0], r2[0]), lo2)
            hi2 = np.where(bad, np.maximum(G_[1], r2[1]), hi2)
            if nm == "A":
                GA = (lo2, hi2)
            else:
                GB = (lo2, hi2)
    else:
        GA = Tb.rng("Gp0", al[0], al[1])
        GB = Tb.rng("Gp0", be[0], be[1])
        SL = _sin_rng(s)
    PA, PB = Tb.rng("Phi0", al[0], al[1]), Tb.rng("Phi0", be[0], be[1])
    ca = _cos_rng(al)
    cb = (-_cos_rng(bp)[1], -_cos_rng(bp)[0])
    eh = up(np.maximum(np.abs(eps[0]), np.abs(eps[1])))
    qh = up(np.maximum(np.abs(q[0]), np.abs(q[1])))
    ce_hi = up((1.0 / ((np.sin(eh / 2) / np.maximum(eh / 2, 1e-300)) * np.cos(eh / 2))) * (1 + 1e-13))
    ce_hi = np.where(eh > 0, ce_hi, 1.0)
    sq = (dn(1 - qh * qh / 6), np.ones_like(qh))
    C = imul(sq, (np.ones_like(qh), ce_hi))
    te = (np.full_like(eh, 0.5), up(0.5 + eh * eh / 24 * 1.01))
    ps = Tb.psi(eh)
    GG = imul(GA, GB)
    SPh = iadd(PA, PB)
    Y1 = iscale(imul(imul(imul(SL, C), SPh), GG), -0.5)
    Y2 = iscale(imul(iadd(half(imul(te, iadd(imul(PA, ca), imul(PB, cb)))), ps), GG), -1.0)
    # h/lam^3 with the Phi(al), Phi(be) terms grouped (their coefficients nearly cancel at the vertex corners)
    tsc = imul(imul(tau, SL), C)
    kA = iadd(tsc, imul(el, imul(te, ca)))
    kB = iadd(tsc, imul(el, imul(te, cb)))
    brk = isub(iscale(iadd(imul(PA, kA), imul(PB, kB)), -0.5), imul(el, ps))
    hh = imul(GG, brk)
    if not want_d1:
        return hh, Y2
    P1A, P1B = Tb.rng("Phi1", al[0], al[1]), Tb.rng("Phi1", be[0], be[1])
    G1A, G1B = Tb.rng("Gp1", al[0], al[1]), Tb.rng("Gp1", be[0], be[1])
    Cq = (-up(ce_hi * qh / 3), up(ce_hi * qh / 3))
    GGl = imul(GG, lam)
    t1 = imul(imul(Cq, SPh), GGl)
    t2 = imul(imul(C, iadd(P1A, P1B)), GGl)
    t3 = imul(imul(C, SPh), iadd(imul(G1A, GB), imul(GA, G1B)))
    D1 = iscale(imul(SL, iadd(iadd(t1, t2), t3)), -0.5)
    return hh, Y2, D1


def bhat(Tb, lam, sig, el, scaled, nt=16):
    """band integrand b_eps(s)/lam^2 = int_0^1 [tau^2 D1 + Y2(q) + Y2(-q)] dtau on boxes (lam, sig, el ranges)"""
    tot = (np.zeros(np.broadcast(lam[0], sig[0], el[0]).shape),) * 2
    for j in range(nt):
        t0, t1 = j / nt, (j + 1) / nt
        sh = tot[0].shape
        tp = (np.full(sh, t0), np.full(sh, t1))
        tm = (np.full(sh, -t1), np.full(sh, -t0))
        ts = (np.full(sh, -t1), np.full(sh, t1))
        _, y2p = hi_eval(Tb, lam, sig, tp, el, scaled)
        _, y2m = hi_eval(Tb, lam, sig, tm, el, scaled)
        _, _, d1 = hi_eval(Tb, lam, sig, ts, el, scaled, want_d1=True)
        part = iadd(imul((np.full(sh, t0 * t0), np.full(sh, t1 * t1)), d1), iadd(y2p, y2m))
        tot = iadd(tot, iscale(part, 1.0 / nt))
    return tot


def _rsum(terms):
    """rigorous upper bound of the float sum of terms along the last axis (exactly 0 if all terms are 0)"""
    n = terms.shape[-1]
    return terms.sum(-1) + 1.01 * (n + 2) * 2.0 ** -53 * np.abs(terms).sum(-1)


def _boxsum(val_hi, area, inside, partial):
    """upper bound of int over region of f: sum_inside sup f |box| + sum_partial max(sup f, 0) |box|"""
    upz = lambda x: np.where(x == 0, 0.0, up(x))
    t = np.where(inside, upz(val_hi * area), 0.0) + np.where(partial, upz(np.maximum(val_hi, 0.0) * area), 0.0)
    return _rsum(t)


def _cells(a, b, n):
    e = np.linspace(a, b, n + 1)
    return e[:-1], e[1:]


def _rng(lo, hi, shape=None):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    if shape is not None:
        lo, hi = np.broadcast_to(lo, shape).copy(), np.broadcast_to(hi, shape).copy()
    return lo, hi


def band_bound(b, h, lo_a, lo_b, hi_a, hi_b, sign):
    """upper bound of sign * int_{L}^{U} b over cells of width h (b: (lo, hi) arrays over cells along the last axis,
    cell c = [c h, (c+1) h]); L in [lo_a, lo_b], U in [hi_a, hi_b] (arrays broadcast to b's leading shape)"""
    n = b[0].shape[-1]
    c0 = np.arange(n) * h
    c1 = c0 + h
    v = (-b[0] if sign < 0 else b[1])
    lo_a, lo_b, hi_a, hi_b = (np.asarray(z)[..., None] for z in (lo_a, lo_b, hi_a, hi_b))
    inside = (c0 >= lo_b) & (c1 <= hi_a)
    partial = ~inside & (c1 > lo_a) & (c0 < hi_b)
    upz = lambda x: np.where(x == 0, 0.0, up(x))
    return _rsum(np.where(inside, upz(v * h), 0.0) + np.where(partial, upz(np.maximum(v, 0.0) * h), 0.0))


def high_strip(Tb, E, nbE=8, u_v=0.15, nrho=8, ntau=16, nsig=800):
    """strip chart (lam = 1), eps in [0, E]: forms (i) Gamma(x), x in [u_v, pi/2]; (ii) G(0, y), y in [u_v, pi/2];
    narrow windows with s0 in [u_v, pi/2] (swap symmetry covers the other half). Returns failing cell lists."""
    ea, eb = _cells(0.0, E, nbE)
    hs = math.pi / nsig
    ncut = nsig // 2 + 2
    # band integrand b_eps on (eps-block, s-cell)
    sg = _cells(0.0, ncut * hs, ncut)
    sh = (nbE, ncut)
    B = bhat(Tb, _rng(1.0, 1.0, sh), _rng(sg[0][None, :], sg[1][None, :], sh), _rng(ea[:, None], eb[:, None], sh),
             False)
    # x (= y = s0) cells
    i0, i1 = int(math.floor(u_v / HC)), 200
    xa = np.arange(i0, i1) * HC
    xb = xa + HC
    nx = len(xa)
    ra, rb = _cells(-1.0, 1.0, nrho)
    ta, tb = _cells(-1.0, 1.0, ntau)
    shp = (nbE, nx, nrho, ntau)
    E4 = _rng(ea[:, None, None, None], eb[:, None, None, None], shp)
    Xs4 = _rng(xa[None, :, None, None], xb[None, :, None, None], shp)
    R4 = _rng(ra[None, None, :, None], rb[None, None, :, None], shp)
    T4 = _rng(ta[None, None, None, :], tb[None, None, None, :], shp)
    S4 = iadd(Xs4, iscale(imul(E4, R4), 0.5))
    hh, _ = hi_eval(Tb, _rng(1.0, 1.0, shp), S4, T4, E4, False)
    area = (2.0 / nrho) * (2.0 / ntau)
    flat = lambda z: z.reshape(nbE, nx, nrho * ntau)
    rl, rh, tl, th = (z.reshape(nbE, nx, -1) for z in (R4[0], R4[1], T4[0], T4[1]))
    out = {}
    # form (i): -int_{eps/2}^{x - eps/2} b - (1/2) int int_{rho < -tau} h
    ins, par = (rh + th <= 0), (rl + tl < 0) & ~(rh + th <= 0)
    tri = 0.5 * _boxsum(flat(-hh[0]), area, ins, par)
    bnd = band_bound((B[0][:, None, :], B[1][:, None, :]), hs, ea[:, None] / 2, eb[:, None] / 2,
                     xa[None, :] - eb[:, None] / 2, xb[None, :] - ea[:, None] / 2, -1)
    out["i"] = up(tri + bnd)
    # form (ii): +int_{eps/2}^{y - eps/2} b + (1/2) int int_{rho <= tau} h
    ins, par = (rh <= tl), (rl <= th) & ~(rh <= tl)
    tri = 0.5 * _boxsum(flat(hh[1]), area, ins, par)
    bnd = band_bound((B[0][:, None, :], B[1][:, None, :]), hs, ea[:, None] / 2, eb[:, None] / 2,
                     xa[None, :] - eb[:, None] / 2, xb[None, :] - ea[:, None] / 2, +1)
    out["ii"] = up(tri + bnd)
    # narrow windows: (1/2) int int_{T_eta} h(s0 + eps rho/2, tau), rho in [-2, 2]
    ra2, rb2 = _cells(-2.0, 2.0, 2 * nrho)
    shp2 = (nbE, nx, 2 * nrho, ntau)
    E4 = _rng(ea[:, None, None, None], eb[:, None, None, None], shp2)
    Xs4 = _rng(xa[None, :, None, None], xb[None, :, None, None], shp2)
    R4 = _rng(ra2[None, None, :, None], rb2[None, None, :, None], shp2)
    T4 = _rng(ta[None, None, None, :], tb[None, None, None, :], shp2)
    hh2, _ = hi_eval(Tb, _rng(1.0, 1.0, shp2), iadd(Xs4, iscale(imul(E4, R4), 0.5)), T4, E4, False)
    hv = hh2[1].reshape(nbE, nx, -1)
    rl, rh, tl, th = (z.reshape(nbE, nx, -1) for z in (R4[0], R4[1], T4[0], T4[1]))
    amin = np.where((rl <= 0) & (rh >= 0), 0.0, np.minimum(np.abs(rl), np.abs(rh)))
    amax = np.maximum(np.abs(rl), np.abs(rh))
    nar = np.full((nbE, nx), -np.inf)
    for na_, nb_ in zip(*_cells(-1.0, 1.0, 32)):
        ins = (tl >= nb_) & (amax <= tl - nb_)
        par = ~ins & (th >= na_) & (amin <= th - na_)
        nar = np.maximum(nar, 0.5 * _boxsum(hv, area, ins, par))
    out["narrow"] = nar
    out["x"] = (xa, xb)
    return out


def high_middle(Tb, u_v=0.015, nl=32, nr=16, nsig=64, nrho=8, ntau=16):
    """middle chart: lam = x, y or s0 in [0, u_v], r = eps/lam in [0, 1] (narrow: [0, 2/3]); quantities divided by
    eps^2 lam^3 (positive), all cells must give <= 0"""
    la, lb = _cells(0.0, u_v, nl)
    rA, rB = _cells(0.0, 1.0, nr)
    out = {}
    # band b-hat on (lam, r, sigma) with sigma in [0, 1]
    sa, sb = _cells(0.0, 1.0, nsig)
    shp = (nl, nr, nsig)
    L3 = _rng(la[:, None, None], lb[:, None, None], shp)
    R3 = _rng(rA[None, :, None], rB[None, :, None], shp)
    S3 = _rng(sa[None, None, :], sb[None, None, :], shp)
    B = bhat(Tb, L3, S3, R3, True)
    # triangle h-hat on (lam, r, rho, tau): sigma = 1 + r rho/2
    ra, rb = _cells(-1.0, 1.0, nrho)
    ta, tb = _cells(-1.0, 1.0, ntau)
    shp = (nl, nr, nrho, ntau)
    L4 = _rng(la[:, None, None, None], lb[:, None, None, None], shp)
    R4 = _rng(rA[None, :, None, None], rB[None, :, None, None], shp)
    P4 = _rng(ra[None, None, :, None], rb[None, None, :, None], shp)
    T4 = _rng(ta[None, None, None, :], tb[None, None, None, :], shp)
    hh, _ = hi_eval(Tb, L4, iadd(_rng(1.0, 1.0, shp), iscale(imul(R4, P4), 0.5)), T4, R4, True)
    area = (2.0 / nrho) * (2.0 / ntau)
    flat = lambda z: z.reshape(nl, nr, -1)
    pl, ph, tl, th = (flat(z) for z in (P4[0], P4[1], T4[0], T4[1]))
    ins, par = (ph + th <= 0), (pl + tl < 0) & ~(ph + th <= 0)
    tri = 0.5 * _boxsum(flat(-hh[0]), area, ins, par)
    bnd = band_bound((B[0], B[1]), 1.0 / nsig, rA[None, :] / 2 + 0 * la[:, None], rB[None, :] / 2 + 0 * la[:, None],
                     1 - rB[None, :] / 2 + 0 * la[:, None], 1 - rA[None, :] / 2 + 0 * la[:, None], -1)
    out["i"] = up(tri + bnd)
    ins, par = (ph <= tl), (pl <= th) & ~(ph <= tl)
    tri = 0.5 * _boxsum(flat(hh[1]), area, ins, par)
    bnd = band_bound((B[0], B[1]), 1.0 / nsig, rA[None, :] / 2 + 0 * la[:, None], rB[None, :] / 2 + 0 * la[:, None],
                     1 - rB[None, :] / 2 + 0 * la[:, None], 1 - rA[None, :] / 2 + 0 * la[:, None], +1)
    out["ii"] = up(tri + bnd)
    # narrow: r in [0, 2/3], rho in [-2, 2]
    rA2, rB2 = _cells(0.0, 2.0 / 3.0, nr)
    ra2, rb2 = _cells(-2.0, 2.0, 2 * nrho)
    shp = (nl, nr, 2 * nrho, ntau)
    L4 = _rng(la[:, None, None, None], lb[:, None, None, None], shp)
    R4 = _rng(rA2[None, :, None, None], rB2[None, :, None, None], shp)
    P4 = _rng(ra2[None, None, :, None], rb2[None, None, :, None], shp)
    T4 = _rng(ta[None, None, None, :], tb[None, None, None, :], shp)
    hh2, _ = hi_eval(Tb, L4, iadd(_rng(1.0, 1.0, shp), iscale(imul(R4, P4), 0.5)), T4, R4, True)
    hv = flat(hh2[1])
    pl, ph, tl, th = (flat(z) for z in (P4[0], P4[1], T4[0], T4[1]))
    amin = np.where((pl <= 0) & (ph >= 0), 0.0, np.minimum(np.abs(pl), np.abs(ph)))
    amax = np.maximum(np.abs(pl), np.abs(ph))
    nar = np.full((nl, nr), -np.inf)
    for na_, nb_ in zip(*_cells(-1.0, 1.0, 32)):
        ins = (tl >= nb_) & (amax <= tl - nb_)
        par = ~ins & (th >= na_) & (amin <= th - na_)
        nar = np.maximum(nar, 0.5 * _boxsum(hv, area, ins, par))
    out["narrow"] = nar
    return out


def _edges(*segs):
    """concatenated uniform segments [(a, b, n), ...]"""
    return np.unique(np.concatenate([np.linspace(a, b, n + 1) for a, b, n in segs]))


def high_vertex(Tb, E, nbE=32, nX=96, nS=40, emin=0.0, Xmax=3.0, S0max=2.5, fine=1):
    """vertex chart: lam = eps in [emin, E], sigma = s/eps in [1/2, 5/2]; quantities divided by eps^5.
    Grid refined near the corners (sigma, tau) = (1/2, -1) [y = e] and (1/2, 1) [y = -x]."""
    ea, eb = _cells(emin, E, nbE)
    se = _edges((0.5, 0.625, 64), (0.625, 1.0, 48), (1.0, Xmax + 0.5, int(32 * fine * (Xmax - 0.5))))
    te = _edges((-1.0, -0.875, 32), (-0.875, 0.875, 56 * fine), (0.875, 1.0, 32))
    sa, sb, ta, tb = se[:-1], se[1:], te[:-1], te[1:]
    ns_, nt_ = len(sa), len(ta)
    shp = (nbE, ns_, nt_)
    E3 = _rng(ea[:, None, None], eb[:, None, None], shp)
    hh, _ = hi_eval(Tb, E3, _rng(sa[None, :, None], sb[None, :, None], shp), _rng(ta[None, None, :], tb[None, None, :], shp),
                    _rng(1.0, 1.0, shp), True)
    area = ((sb - sa)[:, None] * (tb - ta)[None, :]).reshape(1, -1)
    sl, sh_, tl, th = (np.broadcast_to(z, (ns_, nt_)).reshape(1, -1) for z in
                       (sa[:, None], sb[:, None], ta[None, :], tb[None, :]))
    hlo, hhi = hh[0].reshape(nbE, -1), hh[1].reshape(nbE, -1)
    out = {"i": [], "ii": [], "narrow": []}
    Xa, Xb = _cells(0.0, Xmax, nX)
    for x0, x1 in zip(Xa, Xb):
        # form (i): -int int_{sigma >= 1/2, sigma <= X - tau/2} h ; form (ii): + int int_{sigma <= Y + tau/2} h
        ins = (sh_ + th / 2 <= x0)
        par = ~ins & (sl + tl / 2 < x1)
        out["i"].append(_boxsum(-hlo, area, ins, par))
        ins = (sh_ <= x0 + tl / 2)
        par = ~ins & (sl <= x1 + th / 2)
        out["ii"].append(_boxsum(hhi, area, ins, par))
    for s0a, s0b in zip(*_cells(0.0, S0max, nS)):
        for na_, nb_ in zip(*_cells(-1.0, 1.0, 32)):
            # X = S0 + eta/2 in [Xl, Xh], Y = S0 - eta/2 in [Yl, Yh]
            Xl, Xh, Yl, Yh = s0a + na_ / 2, s0b + nb_ / 2, s0a - nb_ / 2, s0b - na_ / 2
            ins = (sl - Xh + tl / 2 >= 0) & (Yl + tl / 2 - sh_ >= 0)
            par = ~ins & (sh_ - Xl + th / 2 >= 0) & (Yh + th / 2 - sl >= 0)
            out["narrow"].append(_boxsum(hhi, area, ins, par))
    return {k: np.array(v) for k, v in out.items()}


# ---------------------------------------------------------------------------------------------------------------------
# HIGH END, strip regime via middle-range node values: jets (value + first/second derivatives in (s, q)) for the interpolation
# bounds |F_uu|, |F_eps| of F = Gamma/eps^2 (crude ranges suffice: they multiply h_u^2/8 and h_eps/2)
# ---------------------------------------------------------------------------------------------------------------------
class Jet:
    """[f, f_s, f_q, f_ss, f_sq, f_qq] as float intervals"""

    def __init__(self, c):
        self.c = c

    def __add__(self, o):
        return Jet([iadd(x, y) for x, y in zip(self.c, o.c)])

    def __mul__(self, o):
        f, fs, fq, fss, fsq, fqq = self.c
        g, gs, gq, gss, gsq, gqq = o.c
        m = imul
        return Jet([m(f, g), iadd(m(fs, g), m(f, gs)), iadd(m(fq, g), m(f, gq)),
                    iadd(iadd(m(fss, g), iscale(m(fs, gs), 2.0)), m(f, gss)),
                    iadd(iadd(m(fsq, g), m(fs, gq)), iadd(m(fq, gs), m(f, gsq))),
                    iadd(iadd(m(fqq, g), iscale(m(fq, gq), 2.0)), m(f, gqq))])

    def scale(self, c):
        return Jet([iscale(x, c) for x in self.c])


def _z(shape):
    return (np.zeros(shape), np.zeros(shape))


def _neg(x):
    return (-x[1], -x[0])


def jet_al(F0, F1, F2):                       # function of al = s + q
    return Jet([F0, F1, F1, F2, F2, F2])


def jet_be(F0, F1, F2):                       # function of be = pi - s + q
    return Jet([F0, _neg(F1), F1, F2, _neg(F2), F2])


def jet_const(c, shape):
    Z = _z(shape)
    return Jet([c, Z, Z, Z, Z, Z])


def hi_jets(Tb, s, tau, eps):
    """jets of Y1, Y2 (h = tau Y1 + eps Y2) on boxes; s, tau, eps interval arrays (strip chart, lam = 1)"""
    q = iscale(imul(eps, tau), 0.5)
    al = iadd(s, q)
    bp = isub(s, q)
    al = (np.clip(al[0], 0, math.pi), np.clip(al[1], 0, math.pi))
    bp = (np.clip(bp[0], 0, math.pi), np.clip(bp[1], 0, math.pi))
    be = (math.pi - bp[1], math.pi - bp[0])
    sh = s[0].shape
    Z = _z(sh)
    r = lambda nm, x: Tb.rng(nm, x[0], x[1])
    GA = jet_al(r("Gp0", al), r("Gp1", al), r("Gp2", al))
    GB = jet_be(r("Gp0", be), r("Gp1", be), r("Gp2", be))
    PA = jet_al(r("Phi0", al), r("Phi1", al), r("Phi2", al))
    PB = jet_be(r("Phi0", be), r("Phi1", be), r("Phi2", be))
    ca0, sa0 = _cos_rng(al), _sin_rng(al)
    cb0, sb0 = _cos_rng(be), _sin_rng(be)
    CA = jet_al(ca0, _neg(sa0), _neg(ca0))
    CB = jet_be(cb0, _neg(sb0), _neg(cb0))
    sn, cs = _sin_rng(s), _cos_rng(s)
    SN = Jet([sn, cs, Z, _neg(sn), Z, Z])
    eh = up(np.maximum(np.abs(eps[0]), np.abs(eps[1])))
    qh = up(np.maximum(np.abs(q[0]), np.abs(q[1])))
    ce_hi = np.where(eh > 0, up((1.0 / ((np.sin(eh / 2) / np.maximum(eh / 2, 1e-300)) * np.cos(eh / 2))) * (1 + 1e-13)),
                     1.0)
    C0 = imul((dn(1 - qh * qh / 6), np.ones(sh)), (np.ones(sh), ce_hi))
    C1 = (-up(ce_hi * qh / 3), up(ce_hi * qh / 3))          # c_eps sinc'(q), |sinc'(q)| <= |q|/3
    C2 = (-up(ce_hi / 3), up(ce_hi / 3))                    # |sinc''| <= 1/3
    CJ = Jet([C0, Z, C1, Z, Z, C2])
    te = (np.full(sh, 0.5), up(0.5 + eh * eh / 24 * 1.01))
    ps = Tb.psi(eh)
    GG = GA * GB
    Y1 = (SN * CJ * (PA + PB) * GG).scale(-0.5)
    inner = (PA * CA + PB * CB) * jet_const(te, sh)
    Y2 = ((inner.scale(0.5) + jet_const(ps, sh)) * GG).scale(-1.0)
    # explicit eps-derivative of Y2: -[(1/2) te' (PA ca + PB cb) + psi'] GG, |te'| <= eps/10, |psi'| <= eps M3pi/3
    ex2 = up(up(eh / 10 * 0.5 * imag_(iadd(imul(PA.c[0], ca0), imul(PB.c[0], cb0)))) + up(eh * Tb.M3pi / 3)) \
        * imag_(GG.c[0])
    return Y1, Y2, up(ex2 * (1 + 1e-12)), eh


def high_jet_tables(Tb, E, ns, hs, nbE=8, nt=8):
    """per (eps-block, s-cell): sup |h_s|, |h_ss|, |h_eps| (tau in [-1, 1]); |b|, |b_s|, |b_eps|"""
    ea, eb = _cells(0.0, E, nbE)
    sa = np.arange(ns) * hs
    out = {k: np.zeros((nbE, ns)) for k in ("hs", "hss", "he", "b", "bs", "be")}
    M = lambda x: imag_(x)
    dt = 1.0 / nt
    for j in range(nt):
        t0, t1 = j / nt, (j + 1) / nt
        shp = (nbE, ns)
        S = _rng(sa[None, :], sa[None, :] + hs, shp)
        Eb = _rng(ea[:, None], eb[:, None], shp)
        jp = hi_jets(Tb, S, _rng(t0, t1, shp), Eb)
        jm = hi_jets(Tb, S, _rng(-t1, -t0, shp), Eb)
        js = hi_jets(Tb, S, _rng(-t1, t1, shp), Eb)
        for (Y1, Y2, ex2, eh) in (jp, jm):
            hs_ = up(t1 * M(Y1.c[1]) + eh * M(Y2.c[1]))
            hss = up(t1 * M(Y1.c[3]) + eh * M(Y2.c[3]))
            he = up(t1 * (t1 / 2 * M(Y1.c[2]) + eh / 3 * 1.01 * M(Y1.c[0])) + M(Y2.c[0])
                    + eh * (t1 / 2 * M(Y2.c[2]) + ex2))
            out["hs"] = np.maximum(out["hs"], hs_)
            out["hss"] = np.maximum(out["hss"], hss)
            out["he"] = np.maximum(out["he"], he)
        Y1s = js[0]
        (Y1p, Y2p, exp_, eh), (Y1m, Y2m, exm, _) = jp, jm
        # b = int_0^1 [tau^2 D1 + Y2(q) + Y2(-q)], D1 in hull Y1_q (|q'| <= q); b_eps: |d_q D1| <= sup|Y1_qq|/2
        out["b"] += up(dt * (t1 * t1 * M(Y1s.c[2]) + M(Y2p.c[0]) + M(Y2m.c[0])))
        out["bs"] += up(dt * (t1 * t1 * M(Y1s.c[4]) + M(Y2p.c[1]) + M(Y2m.c[1])))
        out["be"] += up(dt * (t1 * t1 * (t1 / 4 * M(Y1s.c[5]) + eh / 3 * 1.01 * M(Y1s.c[2]))
                              + t1 / 2 * (M(Y2p.c[2]) + M(Y2m.c[2])) + exp_ + exm))
    for k in out:
        out[k] = up(out[k] * (1 + 1e-10))
    return out, ea, eb


def high_nodes_certify(k, T=None, u_a=0.015, skip=1.0):
    """Gamma(u) <= 0 for u in [u_a, pi - u_a], eps in (0, E] with min(u, pi - u) >= eps (cell-wise): middle-range node values at
    theta = m pi/N, u = i pi/N (r = 1) + interpolation in u + Lipschitz in eps (jets). Cells with min(u, pi-u) < eps
    belong to the vertex chart (u <= 3 eps there)."""
    a = MID.rung_a(k)
    mR = middle_coverage()[k][1]
    J = N - mR + 2                                   # eps nodes j pi/N, j = 1..J (two cells beyond the middle-range script's theta_R)
    hn = math.pi / N
    E = J * hn
    Tb = HighTables(a, 0.16)
    ns = N // 2 + 4 * (J + 2)
    tabs, ea, eb = high_jet_tables(Tb, E * (1 + 1e-12), ns, hn)
    T = T or MID.build_tables(a, N)
    F = np.zeros((N + 1, J + 1))
    for j in range(1, J + 1):
        G, _ = MID.node_G(T, N - j, 1)
        e2 = a2f((arb(j) * PI / N) ** 2)
        F[:, j] = MID.idiv_pos((G[0][:, 0], G[1][:, 0]), I(np.full(N + 1, e2[0]), np.full(N + 1, e2[1])))[1]
    cumbe = np.concatenate([np.zeros((len(ea), 1)), np.cumsum(tabs["be"] * hn, 1)], 1)    # int_0^{s_c} |b_eps|
    fails, ncell = [], 0
    rat = []
    worst = 0.0
    nb = len(ea)
    for i in range(N):
        u0, u1 = i * hn, (i + 1) * hn
        if u0 < u_a - 1e-12 or u1 > math.pi - u_a + 1e-12:
            continue
        x0 = u0 if u1 <= math.pi / 2 + 1e-12 else math.pi - u1      # form (i) / (ii) via the swap symmetry (window [0, pi - u])
        for j in range(0, J):
            e_hi = (j + 1) * hn
            if x0 < skip * e_hi - 1e-12:             # vertex chart (u <= (2 skip + 1) eps)
                continue
            blk = min(int(e_hi / (E / nb) - 1e-9), nb - 1)
            ctr = int(math.floor(x0 / hn + 1e-9))
            w = int(math.ceil(e_hi / 2 / hn)) + 1
            lo, hi = max(ctr - w, 0), min(ctr + w + 2, ns)
            Fuu = up(tabs["bs"][blk, lo:hi].max() + tabs["hss"][blk, lo:hi].max())
            Fe = up(cumbe[blk, min(ctr + 2, ns)] + 0.5 * tabs["b"][blk, :w + 1].max() + 0.5 * tabs["b"][blk, lo:hi].max()
                    + 0.5 * tabs["hs"][blk, lo:hi].max() + tabs["he"][blk, lo:hi].max())
            cols = [1] if j == 0 else [j, j + 1]
            corner = max(F[i, cols].max(), F[i + 1, cols].max())
            lip = hn if j == 0 else hn / 2
            bnd = up(corner + hn * hn / 8 * Fuu + lip * Fe)
            ncell += 1
            worst = max(worst, (bnd - corner) / max(-corner, 1e-300))
            if bnd > 0:
                fails.append((i, j))
                rat.append(x0 / e_hi)
    fu = sorted({f[0] for f in fails})
    return {"fail_ratio_max": float(max(rat)) if rat else None, "fail_x0_max": float(max(
        min(f[0], N - 1 - f[0]) for f in fails) * hn) if fails else None, "rung": k, "J": J, "E": E, "ncells": ncell, "nfail": len(fails), "fail": fails[:10],
            "err_over_corner": worst}


def high_narrow_strip(Tb, E, s_a=0.015, nbE=16, nrho=32, ntau=32):
    """narrow windows, s0 in [s_a, pi/2], eps in [0, min(E, s0/1.5)] (strip chart, T_eta form); returns per s0-cell
    the largest upper bound over eta-cells and eps-blocks"""
    hs = math.pi / 1600
    i0 = int(math.floor(s_a / hs))
    xa = np.arange(i0, 800) * hs
    xb = xa + hs
    nx = len(xa)
    emax = np.minimum(E, xa / 1.5)
    fr_a, fr_b = _cells(0.0, 1.0, nbE)
    ra2, rb2 = _cells(-2.0, 2.0, nrho)
    ta, tb = _cells(-1.0, 1.0, ntau)
    area = (4.0 / nrho) * (2.0 / ntau)
    worst = np.full(nx, -np.inf)
    for ch in range(0, nx, 100):
        sl_ = slice(ch, min(ch + 100, nx))
        n_ = sl_.stop - sl_.start
        shp2 = (nbE, n_, nrho, ntau)
        E4 = _rng(fr_a[:, None, None, None] * emax[None, sl_, None, None],
                  up(fr_b[:, None, None, None] * emax[None, sl_, None, None]), shp2)
        Xs4 = _rng(xa[None, sl_, None, None], xb[None, sl_, None, None], shp2)
        R4 = _rng(ra2[None, None, :, None], rb2[None, None, :, None], shp2)
        T4 = _rng(ta[None, None, None, :], tb[None, None, None, :], shp2)
        hh2, _ = hi_eval(Tb, _rng(1.0, 1.0, shp2), iadd(Xs4, iscale(imul(E4, R4), 0.5)), T4, E4, False)
        hv = hh2[1].reshape(nbE, n_, -1)
        rl, rh, tl, th = (z.reshape(nbE, n_, -1) for z in (R4[0], R4[1], T4[0], T4[1]))
        amin = np.where((rl <= 0) & (rh >= 0), 0.0, np.minimum(np.abs(rl), np.abs(rh)))
        amax = np.maximum(np.abs(rl), np.abs(rh))
        for na_, nb_ in zip(*_cells(-1.0, 1.0, 32)):
            ins = (tl >= nb_) & (amax <= tl - nb_)
            par = ~ins & (th >= na_) & (amin <= th - na_)
            worst[sl_] = np.maximum(worst[sl_], (0.5 * _boxsum(hv, area, ins, par)).max(0))
    return worst, xa


def high_certify(k, skip=1.0):
    """theta in [theta_R - 2h, pi) on rung k: vertex chart (u <= 3 eps; narrow s0 <= 2.5 eps), middle chart (u, s0 <= u_a,
    eps <= u), node chart (Gamma for u in [u_a, pi - u_a]), narrow strip (s0 in [u_a, pi/2], eps <= s0/1.5);
    swap symmetry for u > pi/2 and s0 > pi/2. u_a = largest candidate on which the middle chart closes."""
    a = MID.rung_a(k)
    J = N - middle_coverage()[k][1] + 2
    E = J * math.pi / N
    Tb = HighTables(a, 0.16)
    rec = {"rung": k, "a": float(a.mid()), "end": "high", "eps_hi": E, "theta_lo": math.pi - E}
    Xmax = 2 * skip + 1
    vx = high_vertex(Tb, E * (1 + 1e-12), Xmax=Xmax, nX=int(32 * Xmax), fine=1 if skip == 1.0 else 3)
    rec["vertex_Xmax"] = Xmax
    rec["vertex_fail"] = {f: int((vx[f] > 0).sum()) for f in vx}
    u_a = None
    for cand in (0.06, 0.045, 0.03, 0.02, 0.015, 0.01):
        md = high_middle(Tb, u_v=cand)
        if all((md[f] <= 0).all() for f in md):
            u_a = cand
            break
    rec["u_a"] = u_a
    if u_a is None:
        rec.update(status="fail", reason="middle chart")
        return rec
    nd = high_nodes_certify(k, u_a=u_a, skip=skip)
    rec["nodes"] = {kk: nd[kk] for kk in ("ncells", "nfail", "err_over_corner", "fail_ratio_max", "fail_x0_max")}
    w, xa = high_narrow_strip(Tb, E * (1 + 1e-12), s_a=u_a)
    rec["narrow_fail"] = int((w > 0).sum())
    rec["narrow_fail_s0"] = [float(xa[w > 0].min()), float(xa[w > 0].max())] if (w > 0).any() else None
    ok = not any(rec["vertex_fail"].values()) and nd["nfail"] == 0 and rec["narrow_fail"] == 0
    rec["status"] = "ok" if ok else "fail"
    return rec


def _mp_funcs(am, mp):
    Gm = lambda t_, z: mp.fsum((z + 2 * mp.pi * q) * mp.e ** (-(z + 2 * mp.pi * q) ** 2 / t_) for q in range(-5, 6))
    phm = lambda t_, z: -mp.diff(lambda w: mp.log(Gm(t_, w)) - mp.log(mp.sin(w)), z)
    return Gm, phm


def kill_checks():
    import mpmath as mp
    spw = ilu.spec_from_file_location("BM", os.path.join(HERE, "bond_move_certificate.py"))
    BM = ilu.module_from_spec(spw)
    spw.loader.exec_module(BM)
    out = []
    rng = np.random.default_rng(1729)
    cov = middle_coverage()
    # K1a: node enclosures (both ends, small theta / eps, diagonal, narrow windows) vs the independent 30-digit (alpha, beta) quadrature
    pts = [(48, 4, 3, 5, 0), (0, 4, 8, 60, 0), (20, 4, 5, 40, 40), (-14, 4, 10, 200, 0),
           (48, 4, 1597, 75, 0), (0, 4, 1590, 200, 0), (20, 1, 1597, 800, 801), (-14, 1, 1595, 400, 1198)]
    for k, r, m, i, j in pts:
        a = MID.rung_a(k)
        T = MID.build_tables(a, N)
        G, _ = MID.node_G(T, m, r)
        mp.mp.dps = 30
        am = mp.mpf(a.mid().str(50, radius=False))
        th, u, v = mp.pi * m / N, mp.pi * i * r / N, mp.pi * j * r / N
        ratio = BM.G_mp(am, th, u, v, dps=30)
        mp.mp.dps = 30
        Gm, phm = _mp_funcs(am, mp)
        Gref = ratio * phm(2 * am, th) * mp.sqrt(mp.pi / 32) * am ** 1.5 * Gm(2 * am, th)
        ok = G[0][i, j] <= Gref <= G[1][i, j]
        out.append(f"K1 rung {k} theta={float(th):.5f} u={float(u):.5f} v={float(v):.5f}: [{G[0][i, j]:.12e}, "
                   f"{G[1][i, j]:.12e}] ref {mp.nstr(Gref, 15)} contained={ok}")
        assert ok, out[-1]
    # K1b: rescaled box enclosures contain direct 30-digit values of g f0/theta (low) and g f0 (high, strip and vertex)
    mp.mp.dps = 30
    for k in (48, -14):
        a = MID.rung_a(k)
        am = mp.mpf(a.mid().str(50, radius=False))
        Gm, phm = _mp_funcs(am, mp)

        def gf0(al, be, th):
            cE = (mp.cos(be) - mp.cos(th) * mp.cos(al)) / (mp.sin(th) * mp.sin(al))
            cX = (mp.cos(al) - mp.cos(th) * mp.cos(be)) / (mp.sin(th) * mp.sin(be))
            return (phm(am, al) * cE / 2 + phm(am, be) * cX / 2 - phm(2 * am, th)) * Gm(am, al) * Gm(am, be)
        M = cov[k][0] + 2
        Theta = M * math.pi / N
        B = low_boxes(a, Theta * (1 + 1e-12), nb=M)
        Tb = HighTables(a, 0.16)
        for _ in range(4):
            i, jt, b = int(rng.integers(20, 300)), int(rng.integers(0, NTAU)), int(rng.integers(0, M))
            sv = mp.mpf((i + rng.uniform()) * HC)
            tv = mp.mpf((jt + rng.uniform()) / NTAU)
            thv = mp.mpf((b + rng.uniform()) * Theta / M)
            Hv = gf0(sv + thv * tv / 2, sv - thv * tv / 2, thv) / thv
            ok = B["H"][0][i, jt, b] <= Hv <= B["H"][1][i, jt, b]
            out.append(f"K1b low rung {k} s={float(sv):.4f} tau={float(tv):.3f} th={float(thv):.4f}: H={mp.nstr(Hv, 10)} "
                       f"in [{B['H'][0][i, jt, b]:.6e}, {B['H'][1][i, jt, b]:.6e}] {ok}")
            assert ok, out[-1]
            sv, tv, ev = rng.uniform(0.2, 1.5), rng.uniform(-1, 1), rng.uniform(0.001, 0.05)
            w = 1e-9
            hh, _ = hi_eval(Tb, _rng(1.0, 1.0, (1,)), _rng(sv - w, sv + w, (1,)), _rng(tv - w, tv + w, (1,)),
                            _rng(ev - w, ev + w, (1,)), False)
            sv, tv, ev = (mp.mpf(z) for z in (sv, tv, ev))
            hv = gf0(sv + ev * tv / 2, mp.pi - sv + ev * tv / 2, mp.pi - ev)
            ok = hh[0][0] <= hv <= hh[1][0]
            sg, ev2 = rng.uniform(0.55, 3.0), rng.uniform(0.002, 0.05)
            tv2 = rng.uniform(-1, 1) * min(1.0, 2 * (sg - 0.5) / 1.0)
            hh2, _ = hi_eval(Tb, _rng(ev2 - w, ev2 + w, (1,)), _rng(sg - w, sg + w, (1,)), _rng(tv2 - w, tv2 + w, (1,)),
                             _rng(1.0, 1.0, (1,)), True)
            sg, ev2, tv2 = (mp.mpf(z) for z in (sg, ev2, tv2))
            hv2 = gf0(ev2 * (sg + tv2 / 2), mp.pi - ev2 * (sg - tv2 / 2), mp.pi - ev2) / ev2 ** 3
            ok2 = hh2[0][0] <= hv2 <= hh2[1][0]
            out.append(f"K1b high rung {k}: strip h={mp.nstr(hv, 10)} in [{hh[0][0]:.6e}, {hh[1][0]:.6e}] {ok}; "
                       f"vertex h/eps^3={mp.nstr(hv2, 10)} in [{hh2[0][0]:.6e}, {hh2[1][0]:.6e}] {ok2}")
            assert ok and ok2, out[-1]
    # K2 low: false strengthened target Gamma + c phi_2a min(M_Q, M - M_Q) <= 0 on the worst rung
    k = 48
    M = cov[k][0] + 2
    res = {}
    for c in (0.03, 0.005):
        r_ = low_certify(k, M, extra=c)
        res[c] = r_["nfail"]
    out.append(f"K2 low rung 48: false target c=0.03 -> {res[0.03]} failing u-cells (REJECTED={res[0.03] > 0}); "
               f"c=0.005 -> {res[0.005]} failing (resolution)")
    assert res[0.03] > 0
    # K2 high: false target Gamma/eps^2 + c E(u)/6 <= 0 (true ratio -Gamma/(eps^2 E/6) ~ 1.0-1.1): c = 1.3 must be
    # certified false at some node, c = 0.5 must hold at all sampled nodes
    k = -14
    a = MID.rung_a(k)
    am = mp.mpf(a.mid().str(50, radius=False))
    Gm, phm = _mp_funcs(am, mp)
    T = MID.build_tables(a, N)
    viol = {1.3: 0, 0.5: 0}
    for m in (N - 1, N - 10, N - 25):
        G, _ = MID.node_G(T, m, 4)
        e2 = ((N - m) * math.pi / N) ** 2
        for i in range(25, 376, 25):
            u = mp.pi * 4 * i / N
            Ev = (phm(am, u) + phm(am, mp.pi - u)) * Gm(am, u) * Gm(am, mp.pi - u) / 6
            for c in viol:
                lo = G[0][i, 0] / e2 * (1 - 1e-12) + c * float(Ev) * (1 - 1e-12)
                hi = G[1][i, 0] / e2 * (1 + 1e-12) + c * float(Ev) * (1 + 1e-12)
                viol[c] += int(lo > 0) if c == 1.3 else int(hi > 0)
    out.append(f"K2 high rung -14: false target c=1.3 certified violated at {viol[1.3]} of 45 nodes (REJECTED); "
               f"c=0.5 violated at {viol[0.5]} (resolution)")
    assert viol[1.3] > 0 and viol[0.5] == 0
    # K3: overlap with the middle-range script's certified middle range, re-certified by the middle-range script's own code
    for k in (48, 0, -14):
        mL, mR = cov[k]
        T = MID.build_tables(MID.rung_a(k), N)
        okL, _ = MID.certify_cells(T, list(range(mL, mL + 2)), 4)
        okR, _ = MID.certify_cells(T, list(range(mR - 2, mR)), 4)
        out.append(f"K3 rung {k}: middle-range code re-certifies theta-cells [{mL}, {mL + 2}] and [{mR - 2}, {mR}] (pi/N): {okL and okR}; "
                   f"low end reaches {mL + 2}, high end starts at {mR - 2}")
        assert okL and okR
    return out


# =====================================================================================================================
# drivers
# =====================================================================================================================
def _low_job(k):
    path = os.path.join(DATA, f"low_{k:+03d}.json")
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time()
    M = middle_coverage()[k][0] + 2                    # two theta-cells beyond the middle-range script's theta_L (overlap)
    rec = low_certify(k, M)
    rec["sec"] = round(time.time() - t0, 1)
    json.dump(rec, open(path, "w"))
    return rec


def _high_job(k):
    path = os.path.join(DATA, f"high_{k:+03d}.json")
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time()
    rec = high_certify(k)
    if rec["status"] != "ok":                      # second attempt: wider vertex chart (u <= 5 eps)
        rec2 = high_certify(k, skip=2.0)
        rec2["first_attempt"] = {kk: rec.get(kk) for kk in ("u_a", "nodes", "narrow_fail")}
        rec = rec2
    rec["sec"] = round(time.time() - t0, 1)
    json.dump(rec, open(path, "w"), default=float)
    return rec


def run_pool(job, procs):
    from multiprocessing import Pool
    order = sorted(MID.RUNGS, reverse=True)
    with Pool(procs) as pool:
        for rec in pool.imap_unordered(job, order):
            print(json.dumps({k: rec[k] for k in ("rung", "end", "status", "nfail") if k in rec}), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "kill"
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    if mode == "low":
        run_pool(_low_job, procs)
    if mode == "high":
        run_pool(_high_job, procs)
    if mode == "log":
        with open(LOG, "w") as f:
            for end in ("low", "high"):
                for k in MID.RUNGS:
                    path = os.path.join(DATA, f"{end}_{k:+03d}.json")
                    if os.path.exists(path):
                        f.write(json.dumps(json.load(open(path)), default=float) + "\n")
        print("log written", LOG)
    if mode == "verify":
        T0 = time.time()
        recs = [json.loads(l) for l in open(LOG)]
        low = {r["rung"]: r for r in recs if r["end"] == "low"}
        high = {r["rung"]: r for r in recs if r["end"] == "high"}
        cov = middle_coverage()
        assert sorted(low) == sorted(MID.RUNGS) and all(r["status"] == "ok" for r in low.values())
        assert all(low[k]["M"] == cov[k][0] + 2 for k in low)          # overlap with the middle-range script's theta_L
        print("low end: 63/63 rungs ok, theta in (0, (m_L + 2) pi/N]")
        print("high end: ok on rungs", sorted(k for k, r in high.items() if r["status"] == "ok"))
        rng = np.random.default_rng(29)
        for k in rng.choice(MID.RUNGS, 2, replace=False):
            r = low_certify(int(k), low[int(k)]["M"])
            assert r["status"] == "ok" and r["ninterp"] == low[int(k)]["ninterp"], r
            print(f"re-certified from scratch: low end of rung {k}: ok")
        assert sorted(high) == sorted(MID.RUNGS)
        assert all(high[k]["status"] == "ok" for k in range(-14, 38))
        assert all(high[k]["status"] != "ok" for k in range(38, 49))     # these 11 rungs: quadrant_lemma_high_end.py
        k = int(rng.choice(range(-14, 38)))
        r = high_certify(k, skip=2.0 if "first_attempt" in high[k] else 1.0)
        assert r["status"] == "ok" and r["nodes"]["nfail"] == 0, r
        print(f"re-certified from scratch: high end of rung {k}: ok")
        print(f"verify: all re-checks pass ({time.time() - T0:.0f} s)")
    if mode == "kill":
        with open(os.path.join(DATA, "kill.out"), "w") as f:
            for line in kill_checks():
                print(line, flush=True)
                f.write(line + "\n")
        print("all kill checks pass")
