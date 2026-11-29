"""Two-observer model: exact checks W1..W9 (v1.0, 11-09-2026).

Substrate: round sphere of diameter Q, centre O = (0,0,a), a = Q/2.  Observers A, B at ARBITRARY points.
Pair pencil (two-mirror construction): A and B are the limit points of the Apollonian family |XA|/|XB| = k.
  A's chart  = inversion centred at B, radius D = |AB|  (B is A's hole, A is B's hole)
  F_AB(X)    = |XA|^2/|XB|^2   (the mirror ratio), mirror = k = 1 member (perpendicular bisector)
Run: /opt/miniconda3/bin/python3 <this file>   (all asserts must pass)
"""
import math, random
import numpy as np
import sympy as sp
import mpmath as mp
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')  # spurious macOS Accelerate BLAS warnings; values asserted below

mp.mp.dps = 40
EPS = mp.mpf(10) ** -25
OUT = {}


# ---------- helpers (mp, 3-vectors as lists) ----------
def sub(u, v): return [x - y for x, y in zip(u, v)]
def add(u, v): return [x + y for x, y in zip(u, v)]
def mul(c, u): return [c * x for x in u]
def dot(u, v): return sum(x * y for x, y in zip(u, v))
def nrm(u): return mp.sqrt(dot(u, u))
def unit(u): return mul(1 / nrm(u), u)
def cross(u, v): return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def inv(X, C, R2):
    d = sub(X, C); return add(C, mul(R2 / dot(d, d), d))


def perp_basis(n):
    n = unit(n); t = [1, 0, 0] if abs(n[0]) < mp.mpf('0.9') else [0, 1, 0]
    e1 = unit(cross(n, t)); return e1, cross(n, e1)


def sphere(Q):
    a = mp.mpf(Q) / 2; return [0, 0, a], a


def rand_unit(rng):
    v = [mp.mpf(rng.gauss(0, 1)) for _ in range(3)]; return unit(v)


def onS(O, a, u): return add(O, mul(a, u))


def F_AB(X, A, B): return dot(sub(X, A), sub(X, A)) / dot(sub(X, B), sub(X, B))


def chart_scale(X, C, R2):
    """substrate length per chart length at X for the chart = inversion centred at C (C on the sphere)."""
    Y = inv(X, C, R2); e1, _ = perp_basis(sub(C, sphere_O))   # chart plane is perpendicular to OC
    h = mp.mpf(10) ** -18
    return nrm(sub(inv(add(Y, mul(h, e1)), C, R2), X)) / h


def apollonian(A, B, k):
    """inversion in the Apollonian sphere |XA| = k|XB| (k != 1); returns a map X -> X'."""
    k2 = mp.mpf(k) ** 2
    C = mul(1 / (1 - k2), sub(A, mul(k2, B)))
    R2 = k2 * dot(sub(A, B), sub(A, B)) / (1 - k2) ** 2
    return lambda X: inv(X, C, R2)


def mirror(A, B):
    n = unit(sub(B, A)); M = mul(mp.mpf(1) / 2, add(A, B))
    return lambda X: sub(X, mul(2 * dot(sub(X, M), n), n))


sphere_O = None


def W1_pair_chart():
    global sphere_O
    rng = random.Random(11)
    for Q in (7, 13, 1729, 2001):
        O, a = sphere(Q); sphere_O = O
        for _ in range(6):
            A, B = onS(O, a, rand_unit(rng)), onS(O, a, rand_unit(rng))
            D2 = dot(sub(A, B), sub(A, B))
            for _ in range(5):
                X = onS(O, a, rand_unit(rng)); Y = inv(X, B, D2)
                assert abs(dot(sub(Y, A), sub(Y, A)) / D2 - F_AB(X, A, B)) < EPS
                assert abs(chart_scale(X, B, D2) - dot(sub(X, B), sub(X, B)) / D2) < mp.mpf(10) ** -15
            assert nrm(sub(inv(A, B, D2), A)) < EPS            # observer fixed by own chart
        # antipodal reduction = round 1
        A, B = [0, 0, 0], [0, 0, mp.mpf(Q)]
        for n in (mp.mpf(1), mp.mpf(Q) / 3, mp.mpf(Q) / 2, mp.mpf(Q) - 1):
            X = [mp.sqrt(n * (Q - n)), 0, n]
            assert abs(F_AB(X, A, B) - n / (Q - n)) < EPS
            assert abs(chart_scale(X, B, mp.mpf(Q) ** 2) - (Q - n) / Q) < mp.mpf(10) ** -15
    OUT['W1'] = 'pair chart (inversion at B, radius |AB|): (|Y-A|/|AB|)^2 = F_AB, Omega_A = |XB|^2/|AB|^2; antipodal -> n/(Q-n), (Q-n)/Q'


def W2_swap():
    rng = random.Random(12); Q = 1729; O, a = sphere(Q)
    for _ in range(5):
        A, B = onS(O, a, rand_unit(rng)), onS(O, a, rand_unit(rng))
        for k in (mp.mpf('0.37'), mp.mpf(3), mp.mpf(Q) ** mp.mpf('0.25')):
            T = apollonian(A, B, k)
            assert nrm(sub(T(A), B)) < mp.mpf(10) ** -20 * Q and nrm(sub(T(B), A)) < mp.mpf(10) ** -20 * Q
            for _ in range(4):
                X = onS(O, a, rand_unit(rng)); Xp = T(X)
                assert abs(nrm(sub(Xp, O)) - a) < mp.mpf(10) ** -20 * Q          # substrate preserved
                assert abs(F_AB(Xp, A, B) * F_AB(X, A, B) - k ** 4) < mp.mpf(10) ** -20 * k ** 4
        Mr = mirror(A, B)
        X = onS(O, a, rand_unit(rng))
        assert abs(F_AB(Mr(X), A, B) * F_AB(X, A, B) - 1) < EPS and nrm(sub(Mr(A), B)) < EPS
    OUT['W2'] = 'every Apollonian inversion preserves the substrate, swaps A<->B, F -> k^4/F; mirror (k=1): F -> 1/F'


def W3_two_mirrors_flow():
    rng = random.Random(13)
    for Q in (7, 30, 1729):
        O, a = sphere(Q)
        A, B = onS(O, a, rand_unit(rng)), onS(O, a, rand_unit(rng))
        k1, k2 = mp.mpf(Q) ** mp.mpf('0.25'), mp.mpf(Q) ** mp.mpf('-0.25')
        T1, T2 = apollonian(A, B, k1), apollonian(A, B, k2)
        T = lambda X: T2(T1(X))
        assert nrm(sub(T(A), A)) < mp.mpf(10) ** -20 * Q and nrm(sub(T(B), B)) < mp.mpf(10) ** -20 * Q
        for P, mult in ((A, mp.mpf(1) / Q), (B, mp.mpf(Q))):
            e1, e2 = perp_basis(sub(P, O)); h = mp.mpf(10) ** -15 * Q
            for e in (e1, e2):
                d = sub(T(add(P, mul(h, e))), P)
                assert abs(nrm(d) / h - mult) < mp.mpf(10) ** -10 * mult      # multiplier
                assert abs(dot(unit(d), e) - 1) < mp.mpf(10) ** -10            # no rotation: hyperbolic
        for _ in range(5):                                                     # F -> F/Q^2, nothing else fixed
            X = onS(O, a, rand_unit(rng))
            assert abs(F_AB(T(X), A, B) - F_AB(X, A, B) / Q ** 2) < mp.mpf(10) ** -20 * F_AB(X, A, B)
            assert nrm(sub(T(X), X)) > mp.mpf(10) ** -6
    OUT['W3'] = ('two Apollonian mirrors k = Q^(1/4) then Q^(-1/4): hyperbolic flow fixing A (mult 1/Q) and B (mult Q), '
                 'no rotation; acts on the mirror ratio as F -> F/Q^2 (F is the SQUARE of the Mobius coordinate)')


def W4_line():
    Q, x, k = sp.symbols('Q x k', positive=True)
    L = Q - 1
    u = lambda t: t / (t - L)                     # pair chart: dipole 0 -> 0, Q-1 -> infinity
    uinv = lambda v: L * v / (v - 1)
    assert sp.simplify(uinv(u(x)) - x) == 0
    refl = lambda t, kk: uinv(kk ** 2 / u(t))     # 1-D Apollonian inversion (|t|/|t-L| = kk is fixed)
    comp = refl(refl(x, Q ** sp.Rational(1, 4)), Q ** sp.Rational(-1, 4))
    assert sp.simplify(comp - x / (Q - x)) == 0   # = S+ exactly
    assert sp.simplify(refl(x, 1) - (L - x)) == 0  # mirror k=1: x -> Q-1-x, fixed point (Q-1)/2
    assert sp.solve(sp.Eq(refl(x, 1), x), x) == [(Q - 1) / 2]
    # the 1-D mirror is the octal / fold reflection x -> Q-1-x (Q=8: x -> 7-x)
    m1 = sp.simplify(refl(x, 1))
    assert [int(m1.subs({Q: 8, x: i})) for i in range(8)] == [7 - i for i in range(8)]
    OUT['W4'] = '1-D: dipole 0, Q-1; two point-pair mirrors Q^(1/4), Q^(-1/4) compose to S+(x) = x/(Q-x) exactly; mirror x -> Q-1-x at (Q-1)/2'


def W5_chart_inversions_compose_order3():
    rng = random.Random(14); Q = 1729; O, a = sphere(Q)
    for antipodal in (False, True):
        A = onS(O, a, rand_unit(rng)); B = add(O, sub(O, A)) if antipodal else onS(O, a, rand_unit(rng))
        D2 = dot(sub(A, B), sub(A, B))
        T = lambda X: inv(inv(X, B, D2), A, D2)
        for _ in range(4):
            X = [mp.mpf(rng.uniform(-2, 2)) * Q for _ in range(3)]
            assert nrm(sub(T(T(T(X))), X)) < mp.mpf(10) ** -18 * Q
            assert nrm(sub(T(X), X)) > mp.mpf(10) ** -3
    OUT['W5'] = "the two observers' CHART inversions (centres A, B, radius |AB|) compose to an elliptic order-3 map (120 deg), never the S+ flow"


def W6_C2_degenerate():
    # A at bottom, B = antipode. Half-turns about x-axis and about y-axis both carry A to B; their fixed points differ.
    A = [0, 0, -1]
    Rx = lambda v: [v[0], -v[1], -v[2]]; Ry = lambda v: [-v[0], v[1], -v[2]]
    assert Rx(A) == [0, 0, 1] and Ry(A) == [0, 0, 1]
    assert Rx([1, 0, 0]) == [1, 0, 0] and Ry([0, 1, 0]) == [0, 1, 0] and Rx([0, 1, 0]) != [0, 1, 0]
    OUT['W6'] = 'C2 (fixed points of composed round-1 charts) has no unique answer at the antipodal case; and it is elliptic (e^{+-i alpha}), not 1/Q, Q'


def W7_common_hole():
    rng = random.Random(15); Q = 1729; O, a = sphere(Q)
    global sphere_O; sphere_O = O
    A, B = onS(O, a, rand_unit(rng)), onS(O, a, rand_unit(rng))
    Ah, Bh = unit(sub(A, O)), unit(sub(B, O))
    m = unit(add(Ah, Bh)); n = unit(cross(Ah, Bh))
    for t in (0, mp.mpf('0.7'), mp.mpf(2), mp.pi):            # points of the mirror great circle
        H = onS(O, a, add(mul(mp.cos(t), m), mul(mp.sin(t), n)))
        r2 = dot(sub(H, A), sub(H, A))
        assert abs(r2 - dot(sub(H, B), sub(H, B))) < EPS * Q * Q
        assert abs(chart_scale(A, H, r2) - 1) < mp.mpf(10) ** -12 and abs(chart_scale(B, H, r2) - 1) < mp.mpf(10) ** -12
    H = onS(O, a, rand_unit(rng)); r2 = dot(sub(H, A), sub(H, A))   # off the mirror: B's scale != 1
    assert abs(chart_scale(B, H, r2) - dot(sub(H, B), sub(H, B)) / r2) < mp.mpf(10) ** -12
    assert abs(dot(sub(H, B), sub(H, B)) / r2 - 1) > mp.mpf(10) ** -3
    th = sp.symbols('theta', positive=True); aa = sp.symbols('a', positive=True)
    dist2 = 2 * aa ** 2 * (1 + sp.cos(th / 2))                   # |H*A|^2, H* = far midpoint, angle(A,-m) = pi - theta/2
    assert sp.simplify(dist2 - (2 * aa * sp.cos(th / 4)) ** 2) == 0
    assert sp.limit(2 * aa * sp.cos(th / 4), th, 0) == 2 * aa and sp.simplify(2 * aa * sp.cos(sp.pi / 4) - sp.sqrt(2) * aa) == 0
    OUT['W7'] = ('one inversion chart with Omega=1 at BOTH observers <=> centre H on the mirror F_AB=1; '
                 'far common hole |H*A| = Q cos(theta/4): -> Q at theta=0 (round 1 = coincident limit), Q/sqrt2 at theta=pi')


def W8_scales():
    rng = random.Random(16); Q = 1729; O, a = sphere(Q)
    global sphere_O; sphere_O = O
    A, B = onS(O, a, rand_unit(rng)), onS(O, a, rand_unit(rng)); D2 = dot(sub(A, B), sub(A, B))
    worst = 0
    for _ in range(6):
        X = onS(O, a, rand_unit(rng))
        OmA, OmB = chart_scale(X, B, D2), chart_scale(X, A, D2)
        assert abs(OmA * F_AB(X, A, B) - OmB) < mp.mpf(10) ** -12
        worst = max(worst, abs(OmA + OmB - 1))
    assert worst > mp.mpf('0.01')                                # Thales sum fails off-antipodal
    Qs, d, c = sp.symbols('Q d c', positive=True)
    OmA, OmB = (Qs - d) / Qs, d / Qs                             # antipodal, event at height d
    assert sp.simplify(OmA + OmB - 1) == 0
    assert sp.simplify(d * (Qs - d) / (c * Qs) - (Qs / c) * OmA * OmB) == 0
    OUT['W8'] = (f'Omega_A * F_AB = Omega_B always; Omega_A + Omega_B = 1 only antipodal (off-antipodal |sum-1| up to {float(worst):.3f}); '
                 '10-21 lag d(Q-d)/(cQ) = (Q/c) Omega_A Omega_B, symmetric in A,B')


# ---------- W9 leak, numpy float64 with analytic derivatives ----------
def _loop_integral(F, theta, centre, R2, Q=1729.0, N=20000):
    a = Q / 2; O = np.array([0, 0, a])
    Ah = np.array([0, 0, -1.0]); Bh = np.array([np.sin(theta), 0, -np.cos(theta)])
    A, B = O + a * Ah, O + a * Bh
    Nv = F * Bh - Ah; nh = Nv / np.linalg.norm(Nv); cb = (F - 1) / np.linalg.norm(Nv); sb = math.sqrt(1 - cb * cb)
    t = np.array([0, 1.0, 0]) if abs(nh[1]) < 0.9 else np.array([1.0, 0, 0])
    e1 = np.cross(nh, t); e1 /= np.linalg.norm(e1); e2 = np.cross(nh, e1)
    s = np.linspace(0, 2 * np.pi, N, endpoint=False)
    X = O + a * (cb * nh + sb * (np.outer(np.cos(s), e1) + np.outer(np.sin(s), e2)))
    dX = a * sb * (np.outer(-np.sin(s), e1) + np.outer(np.cos(s), e2))
    assert np.allclose(np.sum((X - A) ** 2, 1) / np.sum((X - B) ** 2, 1), F, rtol=1e-9)
    C = {'A': B, 'B': A}[centre] if isinstance(centre, str) else centre                     # A's chart is centred at B and vice versa
    R2 = np.sum((A - B) ** 2) if R2 is None else R2
    V = X - C; V2 = np.sum(V * V, 1)[:, None]
    Y = C + R2 * V / V2
    dY = R2 * (dX / V2 - 2 * V * np.sum(V * dX, 1)[:, None] / V2 ** 2)
    ch = (C - O) / a                                              # chart plane normal; right-handed frame (f1,f2,ch)
    f1 = np.cross(ch, [0.3, 0.5, 0.8]); f1 /= np.linalg.norm(f1); f2 = np.cross(ch, f1)
    W = Y - C; W2 = np.sum(W * W, 1)                             # ln Omega = ln R2 - ln|Y-C|^2
    g1, g2 = -2 * (W @ f1) / W2, -2 * (W @ f2) / W2
    integrand = -g2 * (dY @ f1) + g1 * (dY @ f2)
    return integrand.mean() * 2 * np.pi, A, B


def leak_formula(F, th): return 2 * np.pi * (1 + (F - 1) / math.sqrt(F * F - 2 * F * math.cos(th) + 1))


def W9_leak():
    worst = 0
    for th in (0.4, 1.3, 2.2, 3.0, math.pi):
        for F in (0.05, 0.4, 1.0, 2.5, 30.0):
            IA, A, B = _loop_integral(F, th, 'A', None)
            IB, _, _ = _loop_integral(F, th, 'B', None)
            L = leak_formula(F, th)
            assert abs(abs(IA) - L) < 1e-8, (th, F, IA, L)
            assert abs(abs(IA) + abs(IB) - 4 * np.pi) < 1e-8
            r = (IA - IB) / (4 * np.pi); assert abs(r - round(r)) < 1e-8          # same holonomy mod 4 pi
            # shared-hole chart (centre on the mirror) gives the same holonomy too
            a = 1729 / 2; O = np.array([0, 0, a]); Ah = (A - O) / a; Bh = (B - O) / a
            nn = np.cross(Ah, Bh) if th < math.pi else np.array([0, 1.0, 0])
            H = O + a * nn / np.linalg.norm(nn)
            if F != 1.0:                                        # the mirror loop runs through H itself: skip
                IH, _, _ = _loop_integral(F, th, H, np.sum((H - A) ** 2))
                r = (IA - IH) / (4 * np.pi); assert abs(r - round(r)) < 1e-8
            worst = max(worst, abs(abs(IA) - L))
            if F == 1.0: assert abs(abs(IA) - 2 * np.pi) < 1e-8
        if th == math.pi:
            for F in (0.05, 0.4, 2.5):
                assert abs(leak_formula(F, th) - 4 * np.pi * F / (1 + F)) < 1e-12
    OUT['W9'] = (f'leak_A(F,theta) = 2pi[1+(F-1)/sqrt(F^2-2F cos(theta)+1)] (loop integral, worst err {worst:.1e}); '
                 'leak_A + leak_B = 4pi; same holonomy mod 4pi in A-, B- and shared-hole charts; mirror F=1: 2pi for all theta; theta=pi: 4piF/(1+F)')


if __name__ == '__main__':
    for fn in (W1_pair_chart, W2_swap, W3_two_mirrors_flow, W4_line, W5_chart_inversions_compose_order3,
               W6_C2_degenerate, W7_common_hole, W8_scales, W9_leak):
        fn(); key = fn.__name__.split('_')[0]; print(key, 'PASS:', OUT[key])
    print('ALL PASS')
