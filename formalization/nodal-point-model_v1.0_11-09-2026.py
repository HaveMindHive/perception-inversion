"""Nodal-point model: each observer's own line to the event (v1.0, 11-09-2026).

His correction, verbatim (11-09-2026):
"and i think we have something wrong here. the mirror couldnt be perfectly center. if two observers observe an event,
their distance to the observed cannot be the same except in theory. so it will never be the mirror is the center, each
space is defined both to and past the mirror point or mutual anodal point on the line - so each space is percieved
differently by focal point distance, and in the case of two people looking at each other that focal point is themselves
really, so no mirror, direct line of faster perception and a shared, synced by physicality, "now". so there are a few
expanse and compressions going on here and from the focal points. is that how we see this here or are we more narrow?"

PRE-REGISTERED TESTS (fixed in this header before the first run; each is an assert, dead = assert fails):
 N1 [own chart] Observer i at n = 0, event X at n = d_i on i's own line. Two readings of Q (q-duality A2):
    radius reading  Q = d_i, origin on the mirror: F_i = n/(2 d_i - n). Event at F = 1 (nodal = mirror point).
       "to" side 0 <= n < d_i fills F in [0, 1); "past" side d_i < n < 2 d_i fills F in (1, inf); n -> 2d_i - n is
       F -> 1/F (reflection through the event). Omega = 1/(1+F) = 1/2 at the event for EVERY d_i.
    diameter reading Q = d_i: G_i = n/(d_i - n). Event at G = inf (event = hole); past side G < -1.
    Same line: F = G/(2 + G).
 N2 [chart change] (a) collinear, X between A and B: u_B = -(d_A/d_B) u_A; with the facing flip F -> 1/F the change is
    a Moebius map with trace^2/det = (d_A+d_B)^2/(d_A d_B) >= 4, = 4 only if d_A = d_B (then identity: the old
    F_B = 1/F_A). Fixed points F = 1 (the event) and F = -1 (the far point). The AB midpoint has F_A = 1 iff d_A = d_B.
    (b) collinear, X beyond both: u_B = +(d_A/d_B) u_A, hyperbolic, same trace^2/det.
    (c) plane: T(z) = X + k (z - X), k = (B - X)/(A - X). T(A) = B, T(X) = X, only fixed points X and infinity.
    trace^2/det = (1+k)^2/k; Im = (|k| - 1/|k|) sin(arg k): elliptic (real in [0,4]) iff |k| = 1 iff d_A = d_B;
    hyperbolic iff k real > 0, k != 1; screw otherwise. AB midpoint fixed iff k = -1 (old balanced centre mirror).
 N3 [count] The configuration up to the unit is the one complex number k: |k| = d_B/d_A, arg k = angle AXB,
    D^2 = d_A^2 + d_B^2 - 2 d_A d_B cos(arg k). 3 lines x (to, past) = 6 zones, 3 lengths, 2 ratios after the unit.
 N4 [measure zero] (a) random float configurations: fraction with |d_A - d_B| < eps scales ~ eps; exact equality 0.
    (b) fold line A = 0, B = Q, events at whole n: an equidistant n exists iff Q even (Q = 7, 1729: none).
    (c) N x N whole-number event grid, A = (0,0), B = (b,0): odd b gives 0 equidistant events; even b gives N of N^2.
 N5 [mutual gaze] IO_A = B, IP_A = A, IO_B = A, IP_B = B: IP_A = IO_B, IO_A = IP_B; |IP-IO|^2 equal identically
    (exact Fractions); lags both D/c. Radius reading: A's mirror point (F_A = 1) is B itself. Diameter reading:
    Omega_A + Omega_B = 1 on the segment (Thales, Prop 4.4) and A's chart = the pair-pencil chart (hole = B).
    Any relay point Y: |AY| + |YB| >= D, equality only on the segment. Third event: |d_A - d_B| <= D, equality only
    collinear outside the segment; desync != 0 off the bisector.
 N6 [restate] (a) 10-21 lag d(Q-d)/(cQ) with d_A + d_B = Q = L_A L_B/(L_A + L_B); L_A - L_B = (2d - Q)/c.
    (b) F_AB(X) = (d_A/d_B)^2 = 1/|k|^2. (c) focus at the event, one common Q: Omega_P(A)/Omega_P(B) =
    (Q^2 - d_A^2)/(Q^2 - d_B^2), equal iff d_A = d_B; own diameters 2 d_i: both 3/4. (d) own radii d_i, shared hole
    at X: Omega_i = 1 at each observer always; one common radius r needs d_A = d_B = r (Thm 6.4 condition).
    (e) common unit, radius reading: Omega_B/Omega_A at the event = 1/F_AB(X) (pair pencil Thm 7.2 gives F_AB(X)).
    (f) moon [cited distances]: horizon/zenith distance ratio ~ 1.017, zenith closer; desync between two Earth
    observers <= 2 R_earth / c. (g) P3 1e: with the focus ON the event, 2/(1+cos phi) = 1 at every elevation.
"""
import random
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 40
ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)
    print('PASS', name)


n, d, dA, dB, x, c, Q, lam, al = sp.symbols('n d d_A d_B x c Q lambda alpha', positive=True)
Fs = sp.symbols('F')

# ---------------- N1 own chart ----------------
FR = n / (2 * d - n)
G = n / (d - n)
check('N1 radius reading: event at F = 1', sp.simplify(FR.subs(n, d) - 1) == 0)
check('N1 radius reading: F(2d - n) F(n) = 1 (to <-> past through the event)',
      sp.simplify(FR.subs(n, 2 * d - n) * FR - 1) == 0)
check('N1 radius reading: F strictly increasing', sp.simplify(sp.diff(FR, n) - 2 * d / (2 * d - n) ** 2) == 0)
check('N1 radius reading: Omega = 1/2 at the event for every d', sp.simplify((1 / (1 + FR)).subs(n, d)) == sp.Rational(1, 2))
check('N1 diameter reading: event is the pole (hole)', sp.limit(G, n, d, '-') == sp.oo)
check('N1 diameter reading: past side G + 1 = d/(d - n) < 0', sp.simplify(G + 1 - d / (d - n)) == 0)
check('N1 same line: F = G/(2 + G)', sp.simplify(FR - G / (2 + G)) == 0)
for dv in (Fr(3), Fr(7), Fr(1729, 10)):
    to_side = [Fr(i, 50) * dv for i in range(50)]
    past_side = [dv + Fr(i, 50) * dv for i in range(1, 50)]
    f = lambda nn: nn / (2 * dv - nn)
    assert all(0 <= f(t) < 1 for t in to_side) and all(f(p) > 1 for p in past_side)
check('N1 to side in [0,1), past side in (1,inf), exact, d = 3, 7, 172.9', True)

# ---------------- N2 chart change ----------------
# (a) X between: A at 0 facing +, B at D = dA + dB facing -, X at dA.
uA = (x - dA) / dA
uB = ((dA + dB - x) - dB) / dB
check('N2a u_B = -(d_A/d_B) u_A', sp.simplify(uB + dA / dB * uA) == 0)
FA = x / (2 * dA - x)
FB = (dA + dB - x) / (2 * dB - (dA + dB - x))
xs = sp.solve(sp.Eq(Fs, FA), x)[0]
T = sp.simplify(1 / FB.subs(x, xs))   # facing flip K: F -> 1/F
M = sp.Matrix([[dA + dB, dB - dA], [dB - dA, dA + dB]])
check('N2a 1/F_B = Moebius [[dA+dB, dB-dA],[dB-dA, dA+dB]] of F_A',
      sp.simplify(T - (M[0, 0] * Fs + M[0, 1]) / (M[1, 0] * Fs + M[1, 1])) == 0)
tr2det = sp.simplify(M.trace() ** 2 / M.det())
check('N2a trace^2/det = (dA+dB)^2/(dA dB)', sp.simplify(tr2det - (dA + dB) ** 2 / (dA * dB)) == 0)
check('N2a trace^2/det - 4 = (dA-dB)^2/(dA dB) >= 0', sp.simplify(tr2det - 4 - (dA - dB) ** 2 / (dA * dB)) == 0)
check('N2a fixed points F = 1 (event) and F = -1 (far point)',
      sp.simplify(T.subs(Fs, 1) - 1) == 0 and sp.simplify(T.subs(Fs, -1) + 1) == 0)
check('N2a d_A = d_B: change is identity, i.e. F_B = 1/F_A (old centre mirror)',
      sp.simplify(T.subs(dB, dA) - Fs) == 0)
mid = FA.subs(x, (dA + dB) / 2)
check('N2a AB midpoint has F_A = 1 iff d_A = d_B', sp.solve(sp.Eq(mid, 1), dB) == [dA])
# (b) X beyond both: A at 0, B at b, X at dA, dB = dA - b, both face +.
b = dA - dB
uB2 = ((x - b) - dB) / dB
check('N2b u_B = +(d_A/d_B) u_A', sp.simplify(uB2 - dA / dB * uA) == 0)
FB2 = (x - b) / (2 * dB - (x - b))
T2 = sp.simplify(FB2.subs(x, xs))
num, den = sp.fraction(sp.together(T2))
pa, pb = sp.Poly(num, Fs).all_coeffs(), sp.Poly(den, Fs).all_coeffs()
M2 = sp.Matrix([pa, pb])
check('N2b same-side change is hyperbolic: trace^2/det = (dA+dB)^2/(dA dB)',
      sp.simplify(M2.trace() ** 2 / M2.det() - (dA + dB) ** 2 / (dA * dB)) == 0)
# (c) plane
k = lam * sp.exp(sp.I * al)
t2 = sp.expand((1 + k) ** 2 / k)
check('N2c Im(trace^2/det) = (|k| - 1/|k|) sin(arg k)',
      sp.simplify(sp.im(sp.expand_complex(t2)) - (lam - 1 / lam) * sp.sin(al)) == 0)
check('N2c |k| = 1: trace^2/det = 2 + 2 cos(arg k) in [0,4] (elliptic, pure turn)',
      sp.simplify(sp.expand_complex(t2.subs(lam, 1)) - (2 + 2 * sp.cos(al))) == 0)
random.seed(1729)


def cplx():
    return mp.mpc(mp.mpf(random.uniform(-10, 10)), mp.mpf(random.uniform(-10, 10)))


def classify(kk):
    v = (1 + kk) ** 2 / kk
    if abs(mp.im(v)) > mp.mpf(10) ** -30:
        return 'screw'
    v = mp.re(v)
    return 'elliptic' if 0 <= v < 4 else ('hyperbolic' if v > 4 else ('parabolic' if v == 4 else 'screw'))


worst = 0
for _ in range(500):
    A, B, X = cplx(), cplx(), cplx()
    kk = (B - X) / (A - X)
    Tz = lambda z: X + kk * (z - X)
    worst = max(worst, abs(Tz(A) - B), abs(Tz(X) - X))
    mpt = (A + B) / 2
    assert abs(Tz(mpt) - mpt) > mp.mpf(10) ** -20      # generic: midpoint is NOT fixed
    assert abs(abs(kk) - abs(B - X) / abs(A - X)) < mp.mpf(10) ** -30
    assert classify(kk) == 'screw'                     # generic configuration
check('N2c T(A) = B, T(X) = X, midpoint never fixed, generic class = screw (500 random, 40 digits)',
      worst < mp.mpf(10) ** -30)
Xc = cplx()
Ac = Xc + 3 * mp.expj(0.7)
check('N2c X on bisector (d_A = d_B, B = rotation of A about X): elliptic',
      classify((Xc + 3 * mp.expj(2.1) - Xc) / (Ac - Xc)) == 'elliptic')
check('N2c X midpoint: k = -1, trace^2/det = 0, midpoint fixed (old centre mirror = half-turn)',
      classify(mp.mpc(-1)) == 'elliptic' and (1 + mp.mpc(-1)) ** 2 / mp.mpc(-1) == 0)
check('N2c collinear same side, d_A != d_B: hyperbolic', classify(mp.mpc(mp.mpf(2) / 5)) == 'hyperbolic')

# ---------------- N3 count ----------------
worst = 0
for _ in range(200):
    A, B, X = cplx(), cplx(), cplx()
    kk = (B - X) / (A - X)
    da, db, D = abs(A - X), abs(B - X), abs(A - B)
    worst = max(worst, abs(D ** 2 - (da ** 2 + db ** 2 - 2 * da * db * mp.cos(mp.arg(kk)))))
    # unit change (scale everything by s) leaves k unchanged
    s = mp.mpf(random.uniform(0.1, 50))
    assert abs((s * B - s * X) / (s * A - s * X) - kk) < mp.mpf(10) ** -30
check('N3 k = (|k| = d_B/d_A, arg k = angle AXB) fixes the triangle up to the unit (law of cosines)',
      worst < mp.mpf(10) ** -25)
print('   lines: A-X, B-X, A-B; zones per line: to, past -> 6 zones; lengths 3 (d_A, d_B, D); ratios after unit: 2')

# ---------------- N4 measure zero ----------------
rng = np.random.default_rng(1729)
P = rng.uniform(-1, 1, size=(2_000_000, 6))
dAv = np.hypot(P[:, 0] - P[:, 4], P[:, 1] - P[:, 5])
dBv = np.hypot(P[:, 2] - P[:, 4], P[:, 3] - P[:, 5])
gap = np.abs(dAv - dBv)
fr = {e: float(np.mean(gap < e)) for e in (1e-1, 1e-2, 1e-3, 1e-4)}
print('   fraction |d_A - d_B| < eps:', {e: round(v, 7) for e, v in fr.items()})
print('   fraction / eps:', {e: round(v / e, 3) for e, v in fr.items()})
ratios = [fr[e] / e for e in (1e-2, 1e-3, 1e-4)]
check('N4a fraction ~ eps (fraction/eps steady within 10%), exact equality count 0',
      max(ratios) / min(ratios) < 1.1 and int(np.sum(gap == 0)) == 0)
for Qv in (7, 10, 13, 30, 1729, 1730):
    eq = [m for m in range(Qv + 1) if m == Qv - m]
    assert (len(eq) == 1) == (Qv % 2 == 0)
check('N4b fold line A = 0, B = Q: equidistant whole n iff Q even (7, 13, 1729 void)', True)
for bb, N in ((7, 60), (1729, 40), (10, 60), (10, 200)):
    cnt = sum(1 for i in range(-N // 2, N // 2) for j in range(N) if i * i + j * j == (i - bb) ** 2 + j * j)
    if bb % 2:
        assert cnt == 0
    else:
        assert cnt == N
    print(f'   grid N={N}, b={bb}: equidistant events {cnt} of {N * N} ({cnt / N / N:.4f})')
check('N4c whole-number grid: odd b none, even b only N of N^2 -> 0', True)

# ---------------- N5 mutual gaze ----------------
for _ in range(200):
    A = (Fr(random.randint(-999, 999), 7), Fr(random.randint(-999, 999), 13))
    B = (Fr(random.randint(-999, 999), 19), Fr(random.randint(-999, 999), 7))
    if A == B:
        continue
    IP_A, IO_A, IP_B, IO_B = A, B, B, A
    assert IP_A == IO_B and IO_A == IP_B
    sq = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    assert sq(IP_A, IO_A) == sq(IP_B, IO_B)                     # d_A = d_B identically
    X = (Fr(random.randint(-999, 999), 3), Fr(random.randint(-999, 999), 11))
    on_bis = sq(X, A) == sq(X, B)
    assert not on_bis                                              # third event: generic desync
check('N5 mutual gaze: IP_A = IO_B, IO_A = IP_B, |IP - IO| equal exactly (200 random); third events all desynced',
      True)
Dm = sp.symbols('D', positive=True)
check('N5 mutual gaze lags equal: d_A - d_B = D - D = 0 identically', sp.simplify((Dm / c) - (Dm / c)) == 0)
check('N5 radius reading: A\'s mirror point (F_A = 1) is B itself', sp.simplify((n / (2 * Dm - n)).subs(n, Dm)) == 1)
Dv = 1729
assert all(Fr(Dv - t, Dv) + Fr(Dv - (Dv - t), Dv) == 1 for t in range(Dv + 1))
check('N5 diameter reading Q = D: Omega_A + Omega_B = 1 at every whole position on the segment (Thales)', True)
uAm = (x - Dm) / Dm
uBm = ((Dm - x) - Dm) / Dm
check('N5 radius reading: chart swap u_B = -1 - u_A, the reflection through the AB midpoint (u = -1/2)',
      sp.simplify(uBm - (-1 - uAm)) == 0 and sp.simplify(uAm.subs(x, Dm / 2) + sp.Rational(1, 2)) == 0)
worst_relay = mp.inf
for _ in range(500):
    A, B, Y = cplx(), cplx(), cplx()
    worst_relay = min(worst_relay, abs(A - Y) + abs(Y - B) - abs(A - B))
    on_seg = A + mp.mpf(random.random()) * (B - A)
    assert abs(abs(A - on_seg) + abs(on_seg - B) - abs(A - B)) < mp.mpf(10) ** -30
check('N5 relay via any point Y off the segment is strictly longer than D/c (500 random)', worst_relay > 0)
worst_desync = mp.inf
for _ in range(500):
    A, B, X = cplx(), cplx(), cplx()
    worst_desync = min(worst_desync, abs(A - B) - abs(abs(A - X) - abs(B - X)))
A0, B0, X0 = mp.mpc(0), mp.mpc(3), mp.mpc(10)
check('N5 third event: |d_A - d_B| <= D (desync never exceeds the mutual-gaze lag), equality collinear outside',
      worst_desync > 0 and abs(abs(abs(A0 - X0) - abs(B0 - X0)) - abs(A0 - B0)) == 0)

# ---------------- N6 restatements ----------------
dd = sp.symbols('d', positive=True)
LA, LB = dd / c, (Q - dd) / c
check('N6a 10-21 lag d(Q-d)/(cQ) = L_A L_B/(L_A + L_B) when d_A + d_B = Q',
      sp.simplify(dd * (Q - dd) / (c * Q) - LA * LB / (LA + LB)) == 0)
check('N6a L_A - L_B = (2d - Q)/c: zero only at d = Q/2', sp.solve(sp.Eq(LA - LB, 0), dd) == [Q / 2])
worst = 0
for _ in range(200):
    A, B, X = cplx(), cplx(), cplx()
    kk = (B - X) / (A - X)
    worst = max(worst, abs(abs(X - A) ** 2 / abs(X - B) ** 2 - 1 / abs(kk) ** 2))
check('N6b F_AB(X) = (d_A/d_B)^2 = 1/|k|^2 (event on its own Apollonius level)', worst < mp.mpf(10) ** -28)
OmP = lambda l, QQ: 1 - (l / QQ) ** 2
check('N6c common Q, focus at event: ratio (Q^2 - d_A^2)/(Q^2 - d_B^2); equal iff d_A = d_B',
      sp.simplify(OmP(dA, Q) / OmP(dB, Q) - (Q ** 2 - dA ** 2) / (Q ** 2 - dB ** 2)) == 0
      and sp.solve(sp.Eq(OmP(dA, Q), OmP(dB, Q)), dB) == [dA])
check('N6c own diameters 2 d_i: Omega_P = 3/4 for every observer', sp.simplify(OmP(dA, 2 * dA)) == sp.Rational(3, 4))
r = sp.symbols('r', positive=True)
check('N6d own radii d_i, shared hole at X: Omega_i(O_i) = d_i^2/d_i^2 = 1 always',
      sp.simplify(dA ** 2 / dA ** 2) == 1)
check('N6d one common radius r: Omega_A(A) = Omega_B(B) = 1 forces d_A = d_B = r',
      sp.solve([dA ** 2 / r ** 2 - 1, dB ** 2 / r ** 2 - 1], [dA, dB], dict=True) == [{dA: r, dB: r}])
# (e) radius reading, common unit r: hole H_i = 2X - O_i, |X H_i| = d_i, Omega_i(X) = d_i^2/r^2
worst = 0
for _ in range(200):
    A, B, X = cplx(), cplx(), cplx()
    rr = mp.mpf(random.uniform(1, 20))
    HA, HB = 2 * X - A, 2 * X - B
    OmA, OmB = abs(X - HA) ** 2 / rr ** 2, abs(X - HB) ** 2 / rr ** 2
    FAB = abs(X - A) ** 2 / abs(X - B) ** 2
    worst = max(worst, abs(OmB / OmA - 1 / FAB))
check('N6e common unit: Omega_B/Omega_A at the event = 1/F_AB(X) (pair pencil Thm 7.2 has F_AB(X))',
      worst < mp.mpf(10) ** -28)
d_moon, R_e, c_km = mp.mpf(384400), mp.mpf(6371), mp.mpf(299792.458)   # [cited] mean distance, Earth radius, c
zen, hor = d_moon - R_e, mp.sqrt(d_moon ** 2 - R_e ** 2)
print(f'   moon: zenith {zen} km, horizon {mp.nstr(hor, 9)} km, ratio horizon/zenith {mp.nstr(hor / zen, 6)}; '
      f'rapidity ln {mp.nstr(mp.log(hor / zen), 5)}; max desync 2R/c = {mp.nstr(2 * R_e / c_km * 1000, 5)} ms')
check('N6f moon: horizon/zenith distance ratio in (1.016, 1.018), zenith closer (opposite sign to the illusion)',
      1.016 < hor / zen < 1.018)
e = sp.symbols('e')
check('N6g focus ON the event (phi = 0 at every elevation): size 2/(1 + cos 0) = 1, no illusion',
      sp.simplify(2 / (1 + sp.cos(0))) == 1)
al20 = 20
els = [i / 10 for i in range(0, 901)]
size = [2 / (1 + np.cos(np.radians(abs(el - (90 - al20))))) for el in els]
check('N6g focus off the event at 90 - alpha (alpha = 20): smallest moon at 70 deg (P3 1e survives)',
      els[int(np.argmin(size))] == 70.0)

print(f'\nALL {len(ok)} CHECKS PASS')
