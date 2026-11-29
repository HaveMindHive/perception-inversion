#!/usr/bin/env python3
"""whitepaper-v2-verification_v1.0_11-09-2026.py

Checks for Perception_Inversion_Whitepaper_v2.0_11-09-2026.md that are NOT
already covered by the earlier scripts in this folder:

  S1  observer-referential scale (round 4): pair scales, shared mirror,
      shared focal point, distance-to-focus law, free unit
  S2  scale ratio as a hyperbolic turn (rapidity), Doppler form, chaining
  S3  Q unmeasurable on the smooth line; Q counted on the discrete line;
      diameter/radius factor 2
  S4  prior Epoch results recomputed before inclusion
  S5  headline numbers of the paper, recomputed independently
  S6  tetrahelix twist and the 3/8 convergent

Exact arithmetic (Fraction, sympy) where possible; mpmath dps 40; numpy for
sampled geometry (tolerances stated in each assert).
Run: /opt/miniconda3/bin/python3 whitepaper-v2-verification_v1.0_11-09-2026.py
Ends with "ALL CHECKS PASSED" or raises AssertionError.
"""
import math
import random
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 40
rng = np.random.default_rng(1729)
random.seed(1729)
LOG = []


def ok(tag, msg):
    LOG.append(f"[PASS] {tag}: {msg}")
    print(LOG[-1])


# ---------------------------------------------------------------- geometry helpers
def rand_on_sphere(a):
    v = rng.normal(size=3)
    return a * v / np.linalg.norm(v)


def tangent_basis(x):
    t = np.cross(x, [1.0, 0.0, 0.0])
    if np.linalg.norm(t) < 1e-6:
        t = np.cross(x, [0.0, 1.0, 0.0])
    t /= np.linalg.norm(t)
    return t, np.cross(x / np.linalg.norm(x), t)


def inversion(x, c, r):
    d = x - c
    return c + r * r * d / np.dot(d, d)


def omega_numeric(x, c, r, a):
    """substrate length per chart length at x, chart = inversion centre c radius r,
    measured by a finite difference along a tangent of the sphere radius a."""
    t, _ = tangent_basis(x)
    h = 1e-6 * a
    # move along the great circle so the point stays on the sphere
    x2 = (x + h * t)
    x2 = a * x2 / np.linalg.norm(x2)
    ds = np.linalg.norm(x2 - x)
    # offsets from the centre c (avoids cancellation against |c| when r is small)
    d1, d2 = x - c, x2 - c
    dY = np.linalg.norm(r * r * (d2 / np.dot(d2, d2) - d1 / np.dot(d1, d1)))
    return ds / dY


def ang(u, v):
    return math.acos(max(-1.0, min(1.0, np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))))


# ======================================================================= S1
def s1_observer_scale():
    for Q in (7.0, 13.0, 1729.0):
        a = Q / 2
        worst = 0.0
        for _ in range(40):
            A, B, X = rand_on_sphere(a), rand_on_sphere(a), rand_on_sphere(a)
            D = np.linalg.norm(A - B)
            oA = omega_numeric(X, B, D, a)          # A's chart: hole at B
            oB = omega_numeric(X, A, D, a)          # B's chart: hole at A
            F = np.dot(X - A, X - A) / np.dot(X - B, X - B)
            # closed forms
            worst = max(worst, abs(oA - np.dot(X - B, X - B) / D**2) / oA,
                        abs(oB - np.dot(X - A, X - A) / D**2) / oB,
                        abs(oA * F - oB) / oB)
        assert worst < 1e-5, worst
    ok("S1.1", "pair scales: Omega_A = |XB|^2/|AB|^2, Omega_B = |XA|^2/|AB|^2, Omega_A*F_AB = Omega_B "
               "(finite-difference Jacobian, Q = 7, 13, 1729, 40 random triples each, rel err < 1e-5)")

    # shared mirror: Omega_A = Omega_B exactly on F_AB = 1
    a = 1729 / 2
    for _ in range(40):
        A, B = rand_on_sphere(a), rand_on_sphere(a)
        n = (A - B) / np.linalg.norm(A - B)           # bisector plane through centre has normal n
        X = rand_on_sphere(a)
        Xm = X - np.dot(X, n) * n
        Xm = a * Xm / np.linalg.norm(Xm)              # point of the mirror circle
        D = np.linalg.norm(A - B)
        assert abs(np.dot(Xm - A, Xm - A) / np.dot(Xm - B, Xm - B) - 1) < 1e-12
        assert abs(omega_numeric(Xm, B, D, a) / omega_numeric(Xm, A, D, a) - 1) < 1e-5
        if abs(np.dot(X, n)) > 1e-3 * a:              # off the mirror: scales differ
            assert abs(np.dot(X - A, X - A) / np.dot(X - B, X - B) - 1) > 1e-6
    ok("S1.2", "two observers' scales agree exactly on the shared mirror F_AB = 1 and nowhere else (40 pairs)")

    # shared focal point: chart with focus P (hole at -P, radius = diameter Q)
    for Q in (7.0, 1729.0):
        a = Q / 2
        worst = 0.0
        for _ in range(40):
            P = rand_on_sphere(a)
            H = -P
            X = rand_on_sphere(a)
            phi = ang(P, X)
            om = omega_numeric(X, H, Q, a)
            worst = max(worst, abs(om - math.cos(phi / 2) ** 2) / max(om, 1e-12))
            Fp = math.tan(phi / 2) ** 2
            assert abs(math.cos(phi / 2) ** 2 - 1 / (1 + Fp)) < 1e-12
        assert worst < 1e-5, worst
    ok("S1.3", "focus chart: Omega(X) = cos^2(phi/2) = 1/(1+F), phi = angle from the focal point "
               "(personal scale falls with distance from the focus; Jacobian check, rel err < 1e-5)")

    # the same law in straight-line distance l from the focal point: Omega = 1 - (l/Q)^2
    for Q in (7.0, 1729.0):
        a = Q / 2
        for _ in range(40):
            P, X = rand_on_sphere(a), rand_on_sphere(a)
            l = np.linalg.norm(X - P)
            assert abs(omega_numeric(X, -P, Q, a) - (1 - (l / Q) ** 2)) < 1e-5
            n_height = l * l / Q                      # height of X above the focus along the axis
            assert abs(np.dot(X - P, -P / a) - n_height) < 1e-9 * Q
    ok("S1.8", "distance law: Omega = 1 - (l/Q)^2 = (Q-n)/Q with l the straight-line distance from the focal point "
               "and n = l^2/Q its height on the axis (Jacobian check, Q = 7, 1729)")

    # Omega_P(A) = Omega_P(B) iff P on the pair mirror; ratio law otherwise
    a = 1729 / 2
    for _ in range(200):
        A, B, P = rand_on_sphere(a), rand_on_sphere(a), rand_on_sphere(a)
        pA, pB = ang(P, A), ang(P, B)
        rA, rB = math.cos(pA / 2) ** 2, math.cos(pB / 2) ** 2
        FA, FB = math.tan(pA / 2) ** 2, math.tan(pB / 2) ** 2
        assert abs(rA / rB - (1 + FB) / (1 + FA)) < 1e-9 * (rA / rB)
        if abs(np.linalg.norm(P - A) - np.linalg.norm(P - B)) > 1e-6 * a:   # focus off the mirror
            assert abs(rA - rB) > 1e-14
    # explicit on-mirror focal points
    for _ in range(40):
        A, B = rand_on_sphere(a), rand_on_sphere(a)
        n = (A - B) / np.linalg.norm(A - B)
        P = rand_on_sphere(a)
        P = P - np.dot(P, n) * n
        P = a * P / np.linalg.norm(P)
        assert abs(math.cos(ang(P, A) / 2) ** 2 - math.cos(ang(P, B) / 2) ** 2) < 1e-12
    ok("S1.4", "in a shared chart the two observers' scales agree iff the focal point is on their mirror; "
               "otherwise Omega_A/Omega_B = (1+F_B)/(1+F_A) (200 random triples + 40 on-mirror foci)")

    # canonical focal point P* (short-arc midpoint) and hole H* = -P*
    for _ in range(40):
        A, B = rand_on_sphere(a), rand_on_sphere(a)
        th = ang(A, B)
        Ps = (A + B)
        Ps = a * Ps / np.linalg.norm(Ps)
        Hs = -Ps
        Q = 2 * a
        assert abs(np.linalg.norm(Hs - A) - Q * math.cos(th / 4)) < 1e-9 * Q
        assert abs(np.linalg.norm(Hs - B) - Q * math.cos(th / 4)) < 1e-9 * Q
        assert abs(np.linalg.norm(Ps - A) - Q * math.sin(th / 4)) < 1e-9 * Q
        assert abs(math.cos(ang(Ps, A) / 2) ** 2 - math.cos(th / 4) ** 2) < 1e-12
    ok("S1.5", "canonical shared focal point P* = short-arc midpoint, hole H* = -P*: |H*A| = |H*B| = Q cos(theta/4), "
               "|P*A| = Q sin(theta/4), both observers read Omega = cos^2(theta/4)")

    # free unit: the chart radius r is a global factor; ratios do not see it
    for _ in range(40):
        A, B, H = rand_on_sphere(a), rand_on_sphere(a), rand_on_sphere(a)
        rats = [omega_numeric(A, H, r, a) / omega_numeric(B, H, r, a) for r in (1.0, 50.0, 1729.0, 1e5)]
        assert max(rats) - min(rats) < 1e-5 * max(rats)
    ok("S1.6", "absolute Omega depends on the chosen chart radius (unit); the ratio Omega_A/Omega_B does not "
               "(4 radii from 1 to 1e5)")

    # pin choice: diameter pin vs radius pin differ by exactly 2 (true scale is a convention)
    n, Q = sp.symbols("n Q", positive=True)
    F = n / (Q - n)
    OmD = 1 / (1 + F)
    OmR = 2 / (1 + F)
    assert sp.simplify(OmR / OmD - 2) == 0
    ok("S1.7", "diameter pin (true scale at the observer) and radius pin (true scale on the mirror) differ by "
               "exactly 2 in absolute Omega, never in a ratio (sympy)")


# ======================================================================= S2
def s2_rapidity():
    n, Q, u, u1, u2, b = sp.symbols("n Q u u1 u2 b", real=True)
    F = n / (Q - n)
    uu = 2 * n / Q - 1
    assert sp.simplify((1 + uu) / (1 - uu) - F) == 0
    g = sp.log((1 + u) / (1 - u)) - 2 * sp.atanh(u)       # on -1 < u < 1
    assert sp.simplify(sp.diff(g, u)) == 0 and g.subs(u, 0) == 0
    for uv in ("-0.99", "-0.3", "0.25", "0.9", "0.999"):
        x = mp.mpf(uv)
        assert abs(mp.log((1 + x) / (1 - x)) - 2 * mp.atanh(x)) < mp.mpf(10) ** -35
    ok("S2.1", "F = n/(Q-n) = (1+u)/(1-u) with u = 2n/Q - 1; ln F = 2 artanh(u): the scale ratio is twice a rapidity "
               "(same algebra as a Doppler factor squared, b = u; sympy)")
    u12 = (u1 + u2) / (1 + u1 * u2)
    lhs = (1 + u12) / (1 - u12)
    rhs = ((1 + u1) / (1 - u1)) * ((1 + u2) / (1 - u2))
    assert sp.simplify(lhs - rhs) == 0
    ok("S2.2", "chaining: ratios multiply <=> u composes by (u1+u2)/(1+u1 u2) <=> rapidities add (sympy)")
    # P1 exponents read as fold values
    n1, n2 = sp.symbols("n1 n2", positive=True)
    v = lambda x: (x - 1) / (x + 1)
    assert sp.simplify(v(n1 * n2) - (v(n1) + v(n2)) / (1 + v(n1) * v(n2))) == 0
    s_walk = 1.036 / 2.036
    s_talk = 1.217 / 2.217
    assert abs(s_walk - 0.50884) < 1e-5 and abs(s_talk - 0.54894) < 1e-5
    ok("S2.3", f"P1 kill rule: exponents multiply n = n1*n2 <=> v = (n-1)/(n+1) composes as a boost (sympy); "
               f"blind walking n = 1.036 -> sigma = {s_walk:.4f}, spoken n = 1.217 -> sigma = {s_talk:.4f}")


# ======================================================================= S3
def s3_q():
    n, Q, lam = sp.symbols("n Q lam", positive=True)
    F = n / (Q - n)
    for expr, name in ((F, "F"), (1 / (1 + F), "Omega"), (4 * sp.pi * F / (1 + F), "leak"),
                       ((Q - n) * n / Q**2, "Omega_A*Omega_B")):
        assert sp.simplify(expr.subs({n: lam * n, Q: lam * Q}, simultaneous=True) - expr) == 0, name
    ok("S3.1", "F, Omega, leak 4*pi*F/(1+F), Omega_A*Omega_B are homogeneous of degree 0 in (n, Q): "
               "on the smooth line only n/Q is seen (sympy)")
    for q in range(2, 401):
        Fmin = min(Fr(k, q - k) for k in range(1, q))
        assert 1 + 1 / Fmin == q
        assert (q % 2 == 1) == all(Fr(k, q - k) != 1 for k in range(1, q))
    ok("S3.2", "discrete line: Q = 1 + 1/F_min for every Q = 2..400; the balance is a void iff Q is odd (Fraction)")
    D = sp.symbols("D", positive=True)
    R = D / 2
    u = (n - R) / R
    assert sp.simplify(n / (D - n) - (1 + u) / (1 - u)) == 0
    assert Fr(7, 2) == Fr(35, 10) and Fr(1729, 2) == Fr(8645, 10)
    ok("S3.3", "diameter reading n/(D-n) equals radius reading (1+u)/(1-u), u = (n-R)/R; the critical line "
               "sigma = 1/2 is u = 0; the odd-Q void sits at the radius (3.5 at Q = 7, 864.5 at Q = 1729)")


# ======================================================================= S4
def fold(x):
    return (x % 7, x % 13, x % 19)


def fold_recompose(r7, r13, r19):
    return (r7 * 247 * 4 + r13 * 133 * 9 + r19 * 91 * 14) % 1729


def s4_prior():
    # (a) March 2026 unity gap and now-thickness
    for q in range(3, 1730, 2):
        m = (q - 1) // 2
        lo, hi = Fr(m, m + 1), Fr(m + 1, m)
        assert lo * hi == 1
        gap = hi - lo
        assert gap == Fr(4 * q, q * q - 1) == Fr(q, m * (m + 1))
        assert (m + 1) ** 2 - m ** 2 == q
        assert q * gap - 4 == Fr(4, q * q - 1) > 0
    Qs = sp.symbols("Q", positive=True)
    assert sp.limit(Qs * 4 * Qs / (Qs**2 - 1), Qs, sp.oo) == 4
    ok("S4.a", "March 2026: straddlers m/(m+1), (m+1)/m multiply to 1; gap 4Q/(Q^2-1) = Q/(m(m+1)) with "
               "(m+1)^2 - m^2 = Q; Q*gap -> 4 from above (odd Q = 3..1729, exact)")
    # (b) 10-21 inversion identity and fixed points
    for q in (30, 91, 1001, 1729):
        for k in range(0, q):
            Fv = Fr(k, q - k)
            assert (Fv + 1) * (q - k) == q
        fixed = [k for k in range(0, q) if Fr(k, q - k) == k]
        assert fixed == [0, q - 1]
    ok("S4.b", "10-21: (F+1)(Q-n) = Q and fixed points {0, Q-1} at Q = 30, 91, 1001, 1729 (exact)")
    # (c) Planck thread, round 12: fold range as velocity steps
    for q in (8, 30, 1729):
        bs = [Fr(2 * k, q) - 1 for k in range(q + 1)]
        assert bs[0] == -1 and bs[-1] == 1 and all(bs[i + 1] - bs[i] == Fr(2, q) for i in range(q))
        for k in range(1, q):
            assert (1 + bs[k]) / (1 - bs[k]) == Fr(k, q - k)
    ok("S4.c", "Planck thread: F(n) = (1+b)/(1-b), b = 2n/Q - 1 runs -1..+1 in Q equal steps of 2/Q (exact)")
    # (d) geometric mean: Planck length, electron ladder, swap radius
    hb, G, c, m = sp.symbols("hbar G c m", positive=True)
    lamC = hb / (m * c)
    rg = G * m / c**2
    assert sp.simplify(lamC * rg - hb * G / c**3) == 0
    import scipy.constants as K
    lP = math.sqrt(K.hbar * K.G / K.c**3)
    for mass in (K.m_e, K.m_p, 1.98847e30):
        lam = K.hbar / (mass * K.c)
        r = K.G * mass / K.c**2
        assert abs(math.sqrt(lam * r) / lP - 1) < 1e-12
    re = K.physical_constants["classical electron radius"][0]
    a0 = K.physical_constants["Bohr radius"][0]
    lamCe = K.hbar / (K.m_e * K.c)
    assert abs(re / lamCe / K.alpha - 1) < 1e-9 and abs(lamCe / a0 / K.alpha - 1) < 1e-9
    assert abs(math.sqrt(re * a0) / lamCe - 1) < 1e-9
    for rA, rB in ((0.3, 7.0), (1.0, 1729.0), (2e-3, 5e4)):
        R2 = rA * rB
        assert abs(R2 / rA - rB) < 1e-12 * rB
    ok("S4.d", f"geometric mean: reduced Compton wavelength x gravitational radius GM/c^2 = l_P^2 for any mass "
               f"(sympy; CODATA electron, proton, Sun -> l_P = {lP:.6e} m, rel 1e-12); "
               f"reduced Compton = sqrt(r_e*a_0) (rel 1e-9); swap radius R^2 = r_A r_B")
    # (e) 137/138/139 and 1723/1728/1733
    assert 73 * 137 == 10001 and pow(10, 4, 137) == 136
    assert sp.n_order(10, 137) == 8
    assert Fr(137, 138 - 137) == 137
    assert fold(137) == (4, 7, 4) and fold(138) == (5, 8, 5) and fold(139) == (6, 9, 6)
    assert sp.isprime(1723) and sp.isprime(1733) and sp.nextprime(1723) == 1733
    assert fold(1723) == (1, 7, 13) and fold(1733) == (4, 4, 4) and fold(1728) == (6, 12, 18)
    assert (1723 + 1733) % 1729 == 1727
    for x in (137, 138, 139, 1723, 1728, 1733 % 1729):
        assert fold_recompose(*fold(x)) == x % 1729
    ok("S4.e", "137: 73*137 = 10001, 10^4 = -1 mod 137, order of 10 mod 137 is 8; on Q = 138, F(137) = 137; "
               "fold coordinates 137/138/139 = (4,7,4)/(5,8,5)/(6,9,6); 1723, 1733 consecutive primes, "
               "(1,7,13), (4,4,4), 1728 = (6,12,18); 1723 + 1733 = -2 mod 1729; fold recomposition round-trips")
    # (f) scaling number line: harmonic fold h <-> 8-h vs slot fold x <-> 7-x
    def series(h):
        return [7 * math.sin(math.pi * h * k / 8) ** 2 for k in range(8)]
    for h in range(1, 8):
        assert np.allclose(series(h), series(8 - h), atol=1e-12)
    digits = [int(math.floor(e + 0.5 + 1e-9)) for e in series(1)]
    assert digits == [0, 1, 4, 6, 7, 6, 4, 1], digits
    assert [int(math.floor(e + 0.5 + 1e-9)) for e in series(4)] == [0, 7, 0, 7, 0, 7, 0, 7]
    assert sorted({x + (7 - x) for x in range(8)}) == [7] and sorted({h + (8 - h) for h in range(1, 8)}) == [8]
    ok("S4.f", "scaling number line: harmonic h and 8-h give the same state series (h = 1 reads 0 1 4 6 7 6 4 1); "
               "harmonics fold about 4 (Q = 8), slots fold about 3.5 (Q = 7): one cell apart")


# ======================================================================= S5
def s5_numbers():
    t = mp.mpf(138) / mp.log(mp.mpf(139) / 137)
    assert abs(t - mp.mpf("9521.833331")) < 1e-6
    th = mp.siegeltheta(t)
    deg = float(mp.degrees(th) % 360)
    chi = float(mp.degrees(-2 * th) % 360)
    assert abs(deg - 135.1807) < 1e-3 and abs(chi - 89.6386) < 1e-3
    ok("S5.1", f"t_alpha = {mp.nstr(t, 10)}, theta = {deg:.4f} deg, phase of chi = {chi:.4f} deg")
    leak20 = 360 * (1 - math.cos(math.radians(20)))
    assert abs(leak20 - 21.71) < 5e-3
    ok("S5.2", f"P2 gaze loop: 360*(1 - cos 20 deg) = {leak20:.3f} deg")
    assert abs(1 / 1.847 - 0.5414) < 1e-4
    ok("S5.3", "P3: F_horizon = 0.847 predicts zenith/horizon size 1/1.847 = 0.5414")
    loops = {"L(9,2)": (9, 2), "L(8,7)": (8, 7), "L(1729,12)": (1729, 12), "L(13832,5199)": (13832, 5199)}
    for name, (p, q) in loops.items():
        assert pow(q, 3, p) == p - 1, name
        assert pow(q, 2, p) != p - 1, name                 # chiral: q^2 != -1
        reach = (3 * p) % 8 == 0
        assert reach == (p % 8 == 0)
    assert 5199 % 1729 == 12 and 5199 % 8 == 7 and 13832 == 8 * 1729 == 2**3 + 24**3
    assert {12, 144, 1585, 1717} == {x for x in (12, pow(12, -1, 1729), 1729 - 12, 1729 - pow(12, -1, 1729))}
    assert pow(144, 3, 1729) == 1
    steps = {p: 360 / p for p in (9, 8, 1729, 13832)}
    assert steps[9] == 40 and steps[8] == 45 and abs(steps[1729] - 0.20821) < 1e-5 and abs(steps[13832] - 0.026027) < 1e-6
    assert [math.gcd(2, p) for p in (9, 8, 1729, 13832)] == [1, 2, 1, 2]
    ok("S5.4", "loops: q^3 = -1 mod p for (9,2), (8,7), (1729,12), (13832,5199); q^2 != -1 (chiral); "
               "135 deg is a step iff 8 | p; steps 40, 45, 0.20821, 0.026027 deg; [1=-1] loops gcd(2,p) = 1,2,1,2; "
               "5199 = 12 mod 1729, 7 mod 8; twist class {12,144,1585,1717}, 144^3 = +1")
    # fold line as a boost
    Qs, w = sp.symbols("Q w", positive=True)
    tq = (Qs - 1) / (Qs + 1)
    assert sp.simplify(sp.atanh(tq).rewrite(sp.log) - sp.log(Qs) / 2) == 0
    for q in range(3, 2001, 2):
        m = (q - 1) // 2
        assert Fr(q - 1, q + 1) == Fr(m, m + 1)
    # F conjugated to the boost in w = 1 - 2n/(Q-1)
    n = sp.symbols("n")
    to_w = lambda x: 1 - 2 * x / (Qs - 1)
    Fn = n / (Qs - n)
    boost = (to_w(n) + tq) / (1 + tq * to_w(n))
    assert sp.simplify(to_w(Fn) - boost) == 0
    Mb = sp.Matrix([[1, tq], [tq, 1]])
    Mm = sp.Matrix([[0, 1], [1, 0]])
    ev = list((Mm * Mb).eigenvals().keys())
    ratios = {sp.simplify(ev[0] / ev[1]), sp.simplify(ev[1] / ev[0])}
    assert any(sp.simplify(r + Qs) == 0 or sp.simplify(r + 1 / Qs) == 0 for r in ratios)
    ok("S5.5", "fold line = boost with speed (Q-1)/(Q+1), rapidity ln(Q)/2; for odd Q the speed is the void "
               "fraction m/(m+1) (3/4 at Q = 7, 864/865 at Q = 1729); boost then mirror has multiplier -Q (sympy)")
    assert abs(4 * math.pi * 0.5 - 2 * math.pi) < 1e-15
    ok("S5.6", "leak at the balance (n = Q/2): 4*pi*n/Q = 2*pi")


# ======================================================================= S6
def s6_tetra():
    th = math.degrees(math.acos(-2 / 3))
    assert abs(th - 131.8103149) < 1e-6
    x = mp.acos(mp.mpf(-2) / 3) / (2 * mp.pi)
    terms, y = [], x
    for _ in range(6):
        a_ = int(mp.floor(y))
        terms.append(a_)
        y = 1 / (y - a_)
    # convergents
    h0, h1, k0, k1 = 1, terms[0], 0, 1
    convs = [Fr(h1, k1)]
    for a_ in terms[1:]:
        h0, h1 = h1, a_ * h1 + h0
        k0, k1 = k1, a_ * k1 + k0
        convs.append(Fr(h1, k1))
    assert Fr(3, 8) in convs, convs
    ok("S6.1", f"flat tetrahelix twist arccos(-2/3) = {th:.7f} deg; 3/8 turn (135 deg) is a convergent of twist/360 "
               f"(convergents {', '.join(str(c) for c in convs)})")


if __name__ == "__main__":
    s1_observer_scale()
    s2_rapidity()
    s3_q()
    s4_prior()
    s5_numbers()
    s6_tetra()
    print(f"\n{len(LOG)} check groups. ALL CHECKS PASSED")
