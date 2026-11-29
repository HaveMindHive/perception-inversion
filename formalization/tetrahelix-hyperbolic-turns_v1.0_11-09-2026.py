#!/usr/bin/env python3
"""
Tetrahelix + hyperbolic turns (v1.0, 11-09-2026).
tUrUq: "i think hyperbolic turns in a tetrahelical representation like my shadow helix."

Assert-based self-check. Run:  /opt/miniconda3/bin/python3 tetrahelix-hyperbolic-turns_v1.0_11-09-2026.py
Parts:
  A  flat tetrahelix (Boerdijk-Coxeter), exact screw parameters, never periodic, 131.81 vs 135
  B  Mobius inventory: which of the PIF maps are circular / hyperbolic / screw
  C  the tetrahelix in all three curvatures (spherical, flat, hyperbolic): one law for the screw
  D  strands, fold axes r7 r13 r19, and the mod-4 shadow test
  E  what survives of the lens spaces L(1729,12), L(9,2) under a hyperbolic turn
Every number printed here is quoted in tetrahelix-hyperbolic-turns_v1.0_11-09-2026.md.
"""
import math, cmath
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
DEG = 180 / math.pi
out = {}

def say(*a):
    print(*a)

# ---------------------------------------------------------------- A. flat tetrahelix
say("=== A. flat tetrahelix (Boerdijk-Coxeter), edge 1 ===")
# vertex n = (r cos n*th, r sin n*th, n*h), cos th = -2/3, r^2 = 27/100, h^2 = 1/10
cos1 = Fr(-2, 3)
cosk = {1: cos1, 2: 2 * cos1**2 - 1, 3: 4 * cos1**3 - 3 * cos1}       # Chebyshev, exact
r2, h2 = Fr(27, 100), Fr(1, 10)
for k in (1, 2, 3):
    d2 = 2 * r2 * (1 - cosk[k]) + k * k * h2
    assert d2 == 1, (k, d2)                       # every edge n -> n+1, n+2, n+3 has length 1 exactly
d4 = 2 * r2 * (1 - (2 * cosk[2]**2 - 1)) + 16 * h2
assert d4 > 1                                       # n -> n+4 is not an edge (it is the born vertex)
th = math.acos(-2 / 3)
h = 1 / math.sqrt(10)
r = 3 * math.sqrt(3) / 10
pitch = 2 * math.pi * h / th                       # rise per full turn of the screw
say(f"twist per cell th = arccos(-2/3) = {th*DEG:.10f} deg; rise h = 1/sqrt10 = {h:.10f}; radius r = 3sqrt3/10 = {r:.10f}")
say(f"cos2th = {cosk[2]}, cos3th = {cosk[3]}; all edges n->n+1,n+2,n+3 = 1 exactly; pitch per full turn = {pitch:.10f}")
# born vertex: v_{n+4} is the mirror of v_n in the face (n+1,n+2,n+3)
v = lambda n: np.array([r * math.cos(n * th), r * math.sin(n * th), n * h])
for n in range(5):
    a, b, c = v(n + 1), v(n + 2), v(n + 3)
    nrm = np.cross(b - a, c - a); nrm /= np.linalg.norm(nrm)
    refl = v(n) - 2 * np.dot(v(n) - a, nrm) * nrm
    assert np.allclose(refl, v(n + 4), atol=1e-13)
say("born vertex v(n+4) = mirror image of v(n) in the face (n+1,n+2,n+3): checked n=0..4")

# never periodic: e^{i th} = (-2 + i sqrt5)/3 is a root of 3x^2 + 4x + 3 (not monic) -> not an algebraic integer -> not a root of unity
x = sp.symbols('x')
mp_ = sp.minimal_polynomial((sp.Integer(-2) + sp.I * sp.sqrt(5)) / 3, x)
assert sp.Poly(mp_, x).all_coeffs() == [3, 4, 3]
say("min poly of e^{i th}: 3x^2+4x+3 (leading 3) -> not a root of unity -> the screw never closes [exact]")

# three edge families: (n,n+k) for k=1,2,3 form k helices each; per-strand twist k*th, minimal representative
fam = {}
for k in (1, 2, 3):
    tw = (k * th * DEG + 180) % 360 - 180
    fam[k] = (tw, tw / k)
    say(f"family k={k}: {k} strand(s), twist per strand step {tw:+.6f} deg, per vertex {tw/k:+.6f} deg")
assert fam[2][0] < 0 < fam[3][0] and fam[1][0] > 0   # 2-family counter-rotates to the 1- and 3-families

# continued fraction of th/(2pi): near-closures
fr = mp.mpf(mp.acos(mp.mpf(-2) / 3)) / (2 * mp.pi)
cfs, xx = [], fr
for _ in range(10):
    a0 = int(mp.floor(xx)); cfs.append(a0); xx = 1 / (xx - a0)
convs = []
p0, q0, p1, q1 = 1, 0, cfs[0], 1
convs.append((p1, q1))
for a0 in cfs[1:]:
    p0, q0, p1, q1 = p1, q1, a0 * p1 + p0, a0 * q1 + q0
    convs.append((p1, q1))
say("th/2pi =", mp.nstr(fr, 20), " continued fraction", cfs, " convergent denominators", [q for _, q in convs])
assert (11, 30) in convs and (3, 8) in convs   # 3/8 turn = 135 deg and 11/30 turn = 132 deg are convergents
assert not any(q in (7, 13, 19, 1729) for _, q in convs)

# 131.81 versus 135 / 135.18
gap135 = 135 - th * DEG
gap13518 = 135.18 - th * DEG
say(f"135 - th = {gap135:.6f} deg; 135.18 - th = {gap13518:.6f} deg; cos135 = {-1/math.sqrt(2):.6f} vs cos th = -2/3")
# his scalar fold shape family theta(n) = arccos(1/(2 sin(pi/n))) never gives 131.81 or its supplement 48.19 at integer n
n_supp = math.pi / math.asin(3 / 4)
say(f"scalar-shape family: 180-th = arccos(2/3) needs sin(pi/n)=3/4 -> n = {n_supp:.6f} (not an integer)")
assert abs(n_supp - round(n_supp)) > 0.25

# ---------------------------------------------------------------- B. Mobius inventory
say("\n=== B. which maps are circular, hyperbolic, screw ===")
Q, t, t1, t2, tau, z = sp.symbols('Q t t1 t2 tau z')
def kind(M):
    tr2 = sp.simplify(M.trace()**2 / M.det())
    return tr2
E = sp.Matrix([[1, tau], [-tau, 1]])          # re-chart z -> (z+tau)/(1-tau z)
B = sp.Matrix([[1, t], [t, 1]])               # boost z -> (z+t)/(1+tz)
PHI = sp.Matrix([[1, 0], [-1, Q]])            # fold line n -> n/(Q-n)
SM = sp.Matrix([[1, 0], [1, Q]])              # S- : m -> m/(Q+m)
MIR = sp.Matrix([[0, 1], [1, 0]])             # mirror F -> 1/F
assert sp.simplify(kind(E) - 4 / (1 + tau**2)) == 0         # in (0,4]: elliptic (circular), fixed points +-i
assert sp.simplify(kind(B) - 4 / (1 - t**2)) == 0           # > 4 for 0<|t|<1: hyperbolic, fixed points +-1
assert sp.simplify(kind(PHI) - (Q + 1)**2 / Q) == 0         # > 4 for Q >= 2: the fold line itself is hyperbolic
assert sp.simplify(kind(SM) - (Q + 1)**2 / Q) == 0
assert sp.simplify(kind(MIR)) == 0                           # elliptic half-turn, fixed points +-1
# boosts compose by tanh addition
Bc = lambda s: sp.Matrix([[1, s], [s, 1]])
prod = Bc(t1) * Bc(t2)
assert sp.simplify(prod / prod[0, 0] - Bc((t1 + t2) / (1 + t1 * t2))) == sp.zeros(2)
# conjugate the fold line to a boost: w = 1 - 2n/(Q-1) sends attracting 0 -> +1, repelling Q-1 -> -1
C = sp.Matrix([[-2, Q - 1], [0, Q - 1]])
conj = C * PHI * C.inv()
conj = sp.simplify(conj / conj[0, 0])
tQ = (Q - 1) / (Q + 1)
assert sp.simplify(conj - Bc(tQ)) == sp.zeros(2)
say("re-chart: elliptic; boost: hyperbolic; fold line n/(Q-n) = boost with t = (Q-1)/(Q+1) after w = 1-2n/(Q-1)  [sympy, all Q]")
assert sp.simplify(sp.atanh(tQ).rewrite(sp.log) - sp.log(Q) / 2) == 0 or \
       abs(float(sp.atanh(tQ.subs(Q, 7))) - math.log(7) / 2) < 1e-15
for q in range(2, 401):
    tq = Fr(q - 1, q + 1)
    assert abs(math.atanh(float(tq)) - math.log(q) / 2) < 1e-12
    if q % 2:                                   # odd Q = 2m+1: t = m/(m+1) = F(m), the fraction just below the void
        m = q // 2
        assert tq == Fr(m, q - m) == Fr(m, m + 1)
    else:                                       # even Q: n = (Q-1)/2 not an integer, t is not on the line
        assert all(Fr(n, q - n) != tq for n in range(q))
say("rapidity of the fold line = artanh((Q-1)/(Q+1)) = ln(Q)/2; for odd Q the velocity is the void fraction m/(m+1): Q=7 -> 3/4, Q=1729 -> 864/865  [exact, Q=2..400]")
# mirror commutes with the boost (same axis), and boost then mirror is a screw with multiplier -Q
assert sp.simplify(MIR * B - B * MIR) == sp.zeros(2)
scr = Bc(tQ) * MIR
lam_ = sp.symbols('lam')
cp = sp.factor((scr / sp.sqrt(-scr.det())).charpoly(lam_).as_expr())
k_mult = sp.simplify(kind(scr))                 # tr^2/det = k + 2 + 1/k
assert sp.simplify(k_mult - (-Q + 2 - 1 / Q)) == 0
say("mirror F->1/F commutes with the boost; boost o mirror = screw with multiplier k = -Q (tr^2/det = -(Q-1)^2/Q < 0)")
# loxodromic: diag(e^{lam/2}, e^{-lam/2}), lam = ell + i alpha, tr^2 = 2 + 2 cosh(lam)
ell, al = sp.symbols('ell alpha', real=True)
Lx = sp.diag(sp.exp((ell + sp.I * al) / 2), sp.exp(-(ell + sp.I * al) / 2))
assert sp.simplify(sp.expand(Lx.trace()**2 - 2 - 2 * sp.cosh(ell + sp.I * al)).rewrite(sp.exp)) == 0

# ---------------------------------------------------------------- C. tetrahelix in all three curvatures
say("\n=== C. tetrahelix screw in spherical / flat / hyperbolic space ===")
def build(kappa, L, N=12):
    """Face-stacked regular tetrahedra, edge L, in S^3 (kappa=+1) or H^3 (kappa=-1), ambient linear model."""
    G = np.diag([-1., 1, 1, 1]) if kappa < 0 else np.eye(4)
    u = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
    if kappa < 0:
        R = math.acosh(math.sqrt((3 * math.cosh(L) + 1) / 4)); V = [np.r_[math.cosh(R), math.sinh(R) * w] for w in u]
    else:
        R = math.acos(math.sqrt((3 * math.cos(L) + 1) / 4)); V = [np.r_[math.cos(R), math.sin(R) * w] for w in u]
    ip = lambda a, b: a @ G @ b
    cL = math.cosh(L) if kappa < 0 else math.cos(L)
    for i in range(4):
        for j in range(i + 1, 4):
            assert abs(-ip(V[i], V[j]) * (1 if kappa < 0 else -1) - cL) < 1e-12 * max(1, cL)   # edge length L
    for _ in range(N):
        a, b, c, d = V[-4:]
        nrm = np.linalg.svd(np.array([G @ b, G @ c, G @ d]))[2][-1]
        V.append(a - 2 * ip(a, nrm) / ip(nrm, nrm) * nrm)          # born vertex = mirror of the old one
    V = np.array(V).T
    M = V[:, 1:5] @ np.linalg.inv(V[:, 0:4])                           # screw v_n -> v_{n+1}
    err = np.abs(M @ V[:, 1:N] - V[:, 2:N + 1]).max() / np.abs(V).max()
    return M, err

def roots_from_T(T):
    """char poly of the screw: x^4 - T x^3 - T x^2 - T x + 1 -> y = x + 1/x solves y^2 - T y - (2+T) = 0"""
    D = T * T + 4 * T + 8
    return (T + math.sqrt(D)) / 2, (T - math.sqrt(D)) / 2

T_of_c = lambda c: 2 * c / (2 * c + 1)
rows = []
for kappa, Ls in ((-1, [0.05, 0.3, 1, 2, 4, 8]), (1, [0.05, 0.3, 0.6, math.pi / 5, 1.2, math.pi / 2, math.acos(-0.25)])):
    for L in Ls:
        M, err = build(kappa, L)
        assert err < 1e-6, err
        c = math.cosh(L) if kappa < 0 else math.cos(L)
        T = np.trace(M)
        assert abs(T - T_of_c(c)) < 1e-9, (kappa, L, T, T_of_c(c))
        cpoly = np.poly(M).real
        assert np.allclose(cpoly, [1, -T, -T, -T, 1], atol=1e-8)
        y1, y2 = roots_from_T(T)
        assert abs((1 + y1) * (1 + y2) + 1) < 1e-12
        if kappa < 0:
            ellv, alv = math.acosh(y1 / 2), math.acos(y2 / 2)
            rows.append(("H3", L, c, T, alv * DEG, ellv))
        else:
            rows.append(("S3", L, c, T, math.acos(y2 / 2) * DEG, math.acos(max(-1, min(1, y1 / 2))) * DEG))
say("screw trace T = 2c/(2c+1), c = cos L (S3) or cosh L (H3); char poly x^4 - T(x^3+x^2+x) + 1; (1+y1)(1+y2) = -1  [numeric < 1e-9, all rows]")
for rw in rows:
    if rw[0] == "H3":
        say(f"  H3 L={rw[1]:.4f} cosh L={rw[2]:.5f} T={rw[3]:.6f}  twist alpha={rw[4]:.6f} deg  translation ell={rw[5]:.6f}")
    else:
        say(f"  S3 L={rw[1]:.4f} cos L={rw[2]:+.5f} T={rw[3]:+.6f}  twist={rw[4]:.6f} deg  second turn={rw[5]:.6f} deg")
# flat limit: c=1, T=2/3 -> y = 2 (pure translation) and y = -4/3 = 2cos th
y1, y2 = roots_from_T(2 / 3)
assert abs(y1 - 2) < 1e-14 and abs(y2 + 4 / 3) < 1e-14
say("flat limit c=1: T=2/3, y=2 (translation) and 2cos th = -4/3; i.e. (1+2)(1+2cos th) = -1 gives cos th = -2/3")
# flat limit of H3 translation per step: ell/L -> 1/sqrt(10) = h
M, _ = build(-1, 1e-3); ellsmall = math.acosh(roots_from_T(np.trace(M))[0] / 2)
assert abs(ellsmall / 1e-3 - 1 / math.sqrt(10)) < 1e-4
# ideal hyperbolic tetrahelix, exact on the Riemann sphere: vertices 0, 1, w=e^{i pi/3}, inf
w = sp.Rational(1, 2) + sp.I * sp.sqrt(3) / 2                 # e^{i pi/3}
wb = sp.Rational(1, 2) - sp.I * sp.sqrt(3) / 2
g = sp.Matrix([[w - 2, 1], [-wb, 1]])     # g(0)=1, g(1)=w, g(w)=inf
mob = lambda M, zz: (M[0, 0] * zz + M[0, 1]) / (M[1, 0] * zz + M[1, 1])
assert sp.simplify(sp.expand_complex(mob(g, 0) - 1)) == 0 and sp.simplify(sp.expand_complex(mob(g, 1) - w)) == 0
assert sp.expand(g[1, 0] * w + g[1, 1]) == 0
v4 = sp.Rational(3, 2) + sp.I * sp.sqrt(3) / 2              # mirror of 0 in the line through 1 and w
assert sp.simplify(sp.expand_complex(g[0, 0] / g[1, 0] - v4)) == 0              # g(inf) = born vertex: g is the tetrahelix screw
ideal_tr2 = sp.simplify(sp.expand_complex(g.trace()**2 / g.det()))
assert sp.simplify(ideal_tr2 - w) == 0
say("ideal tetrahelix (vertices on the sphere at infinity): screw tr^2/det = e^{i pi/3} exactly = the ideal tetrahedron's own shape")
s13 = sp.sqrt(13)
coshl, cosa = (1 + s13) / 4, (1 - s13) / 4                    # T=1: y^2 - y - 3 = 0, y = (1 +- sqrt13)/2
assert sp.simplify(coshl * cosa + sp.Rational(3, 4)) == 0
assert sp.simplify((coshl**2 - 1) * (1 - cosa**2) - sp.Rational(3, 16)) == 0
assert sp.simplify(sp.expand_complex(2 + 2 * (coshl * cosa + sp.I * sp.sqrt((coshl**2 - 1) * (1 - cosa**2))) - w)) == 0
al_id, ell_id = math.acos(float(cosa)) * DEG, math.acosh(float(coshl))
lam_id = complex(ell_id, math.radians(al_id))
k_id = cmath.exp(lam_id)
say(f"ideal: cosh ell = (1+sqrt13)/4, cos alpha = (1-sqrt13)/4 -> alpha = {al_id:.6f} deg, ell = {ell_id:.6f}; multiplier k = e^(ell+i alpha) = {k_id.real:.6f}{k_id.imag:+.6f}i, |k| = {abs(k_id):.6f}")
M, _ = build(-1, 12)
assert abs(np.trace(M) - T_of_c(math.cosh(12))) < 1e-6 and abs(np.trace(M) - 1) < 1e-4   # approaches the ideal T = 1
# sqrt13 is the discriminant T^2+4T+8 at T=1; generic geometry, not chosen. Flat: 100/9, 16-cell: 8, 5-cell: 5
assert Fr(2, 3)**2 + 4 * Fr(2, 3) + 8 == Fr(100, 9)
# fold-line form of the trace law: F(T) = T/(1-T) = 2c
for c in (0.3, 1.0, 2.5, 7.0):
    T = T_of_c(c); assert abs(T / (1 - T) - 2 * c) < 1e-12
say("trace law in fold-line form: T/(1-T) = 2c, i.e. T = S-(2c) at Q=1")
# twist range by curvature
tw = lambda c: math.acos(roots_from_T(T_of_c(c))[1] / 2) * DEG
assert tw(1e6) < tw(2) < tw(1) < tw(math.cos(math.pi / 5)) < tw(0) < tw(-0.25)
say(f"twist: H3 ideal {tw(1e9):.4f} < flat {tw(1):.4f} < 600-cell {tw(math.cos(math.pi/5)):.4f} < 16-cell {tw(0):.4f} < 5-cell {tw(-0.25):.4f}")
# 135 exactly <=> T = 0 <=> c = 0 <=> edge = quarter turn in S3 (16-cell)
Ts = sp.symbols('T')
sol = sp.solve(sp.Eq((-sp.sqrt(2))**2 - Ts * (-sp.sqrt(2)) - (2 + Ts), 0), Ts)
assert sol == [0]
say("twist = 135 deg exactly only at T=0, c=0: spherical, edge = quarter turn (16-cell). Hyperbolic twists all lie in (130.646, 131.810).")
# spherical closures: (1+2cos(2pi a/p))(1+2cos(2pi b/p)) = -1 with a,b prime to p -> lens space L(p, b/a)
closures = set()
for p in range(3, 2001):
    for a in range(1, p // 2 + 1):
        if math.gcd(a, p) != 1: continue
        ya = 1 + 2 * math.cos(2 * math.pi * a / p)
        yb = -1 / ya - 1
        if abs(yb) > 2: continue
        bb = math.acos(yb / 2) * p / (2 * math.pi)
        if abs(bb - round(bb)) < 1e-9 and math.gcd(round(bb), p) == 1:
            T = ya - 1 + yb
            c = T / (2 * (1 - T))
            if -1 / 3 < c <= 1:
                closures.add((p, min(a, round(bb)), max(a, round(bb)), round(c, 12)))
say("closing (circular) tetrahelices, p <= 2000, free action:", sorted(closures))
ps = sorted({cl[0] for cl in closures})
assert ps == [5, 8, 30] and 9 not in ps and 1729 not in ps
for name, L, p in (("5-cell", math.acos(-0.25), 5), ("16-cell", math.pi / 2, 8), ("600-cell", math.pi / 5, 30)):
    M, _ = build(1, L)
    assert np.abs(np.linalg.matrix_power(M, p) - np.eye(4)).max() < 1e-9
    angs = sorted({round(abs(math.degrees(cmath.phase(e))), 6) for e in np.linalg.eigvals(M)})
    say(f"  {name}: closes after {p} steps, double rotation {angs} deg")
M16, _ = build(1, math.pi / 2)
assert np.abs(np.linalg.matrix_power(M16, 4) + np.eye(4)).max() < 1e-9
say("  16-cell: four steps = minus identity, so the born vertex v(n+4) = -v(n): each vertex's antipode is born four cells later")
# lens labels: 5-cell (72,144)=(1,2)/5 -> L(5,2); 16-cell (45,135)=(1,3)/8 -> L(8,3); 600-cell (12,132)=(1,11)/30 -> L(30,11)
out["lens_labels"] = {"5-cell": "L(5,2)", "16-cell": "L(8,3)", "600-cell": "L(30,11)"}

# ---------------------------------------------------------------- D. strands, fold axes, shadow
say("\n=== D. strands, fold axes, and the mod-4 shadow ===")
# D1: strand class (n mod 3) versus fold coordinates over one full window 3*1729
cnt = {}
for n in range(3 * 1729):
    for ax in (7, 13, 19):
        cnt[(ax, n % 3, n % ax)] = cnt.get((ax, n % 3, n % ax), 0) + 1
for ax in (7, 13, 19):
    vals = {cnt[(ax, j, rr)] for j in range(3) for rr in range(ax)}
    assert vals == {1729 // ax}
say("D1 strand class n mod 3 vs fold coordinates r7 r13 r19: every pair equally often over 3*1729 vertices -> strand index carries no fold-axis information (null)")
# D2: per-vertex rates of the three families across all curvatures: k=1 forward fast, k=2 backward, k=3 forward slow
for c in (1e9, 2.0, 1.0, math.cos(math.pi / 5), 0.0, -0.25):
    a_ = tw(c)
    r1, r2_, r3 = a_, a_ - 180, a_ - 120
    assert r1 > r3 > 0 > r2_
say("D2 per-vertex turn of the families: k=1 alpha (fast, forward), k=2 alpha-180 (backward), k=3 alpha-120 (slow, forward); holds for every curvature tested")
say(f"   flat: {th*DEG:.4f}, {th*DEG-180:.4f}, {th*DEG-120:.4f};  16-cell: 135, -45, 15 (ratio 9 : -3 : 1)")
# D3: exact phase relation between strands (any helix): consecutive vertices phi_n + phi_{n+2} = 2 phi_{n+1}
# so a pair on one strand sums to twice the vertex between them on the other strand. Test his S=(A+B) mod 4 on quadrant labels.
quad = lambda deg: int(math.floor((deg % 360) / 90)) % 4
def frac(rel, step, N=200000):
    hit = 0
    for m in range(N):
        a0 = (3 * m) * step
        A, Bq, Cq = quad(a0), quad(a0 + step), quad(a0 + 2 * step)
        hit += rel(A, Bq, Cq)
    return hit / N
rels = {"C=(A+B)mod4": lambda A, Bq, Cq: Cq == (A + Bq) % 4,
        "2B=(A+C)mod4": lambda A, Bq, Cq: (2 * Bq) % 4 == (A + Cq) % 4,
        "C=(2B-A)mod4": lambda A, Bq, Cq: Cq == (2 * Bq - A) % 4,
        "C=-(A+B)mod4": lambda A, Bq, Cq: Cq == (-(A + Bq)) % 4}
res_vertex = {k: frac(f, th * DEG) for k, f in rels.items()}
say("D3 quadrant labels of consecutive vertices A=v(3m), B=v(3m+1), C=v(3m+2), flat helix, 200000 cells:")
for k, vv in res_vertex.items():
    say(f"   {k}: agreement {vv:.4f}")
assert res_vertex["C=(A+B)mod4"] < 0.5          # does not reproduce (pre-registered kill: < 1.0 exactly)
# equal-height version: the three k=3 strands sit at A, A+120, A+240 at any height (all curvatures); exact measure over A
def measure(rel):
    tot = Fr(0)
    pts = sorted({Fr(x) for x in range(0, 361, 30)})
    for lo, hi in zip(pts[:-1], pts[1:]):
        mid = float((lo + hi) / 2)
        if rel(quad(mid), quad(mid + 120), quad(mid + 240)):
            tot += hi - lo
    return tot / 360
res_height = {k: measure(f) for k, f in rels.items()}
say("D3' three k=3 strands at one height (A, A+120, A+240), exact fraction of A:")
for k, vv in res_height.items():
    say(f"   {k}: {vv}")
assert res_height["C=(A+B)mod4"] != 1
# exact mod-3 strand labels: C = -(A+B) mod 3 always (0+1+2 = 3)
assert all((-(j + (j + 1)) % 3) == (j + 2) % 3 for j in range(3))
say("D4 strand LABELS mod 3: third = -(first+second) mod 3 always (trivial: 0+1+2 = 3)")
# D5: mod-4 vertex labels: each tetrahedron holds all four labels, born vertex keeps the label of the one it mirrors
for n in range(100):
    assert sorted(i % 4 for i in range(n, n + 4)) == [0, 1, 2, 3]
lab = [(3 * m + j) % 4 for m in range(4000) for j in range(3)]
agree = sum(lab[3 * m + 2] == (lab[3 * m] + lab[3 * m + 1]) % 4 for m in range(4000)) / 4000
assert agree == 0.25
say(f"D5 vertex labels n mod 4: every cell holds 0,1,2,3 once (like A,T,G,C); shadow (A+B) mod 4 matches the third strand label {agree:.2f} of the time (chance)")
# D6: shadow helix as a helix: phase sum of two k=3 strands turns at 2(alpha-120) per vertex; is it ever a family rate?
for c in (1e9, 2.0, 1.0, math.cos(math.pi / 5), 0.0, -0.25):
    a_ = tw(c)
    srate = (2 * (a_ - 120) + 180) % 360 - 180
    for fr_ in (a_, a_ - 180, a_ - 120):
        assert abs(((srate - fr_) + 180) % 360 - 180) > 1
say("D6 phase-sum of two strands turns at 2(alpha-120) per vertex: equals a family rate only if alpha = 120 (or 60, 240); no tetrahelix has that (range 130.6..144) -> null")

# ---------------------------------------------------------------- E. lens spaces under a hyperbolic turn
say("\n=== E. lens spaces with one turn made hyperbolic ===")
for p, q in ((1729, 12), (9, 2)):
    assert pow(q, 3, p) == p - 1                                        # q^3 = -1 survives: pure arithmetic of the circular part
    ang = 2 * math.pi * q / p
    for ellv in (mp.mpf('0.01'), mp.mpf('0.5435'), mp.mpf(1)):
        k = mp.exp(mp.mpc(ellv, 2 * mp.pi * q / p))
        kp = k**p
        assert abs(mp.im(kp)) < mp.mpf(10)**-25 * abs(kp) and mp.re(kp) > 1   # after p steps: same ray, scaled by e^(p ell)
        for j in range(1, p):
            assert abs(k**j) > 1                                            # |k^j| = e^(j ell) > 1: never the identity
        assert all(pow(q, 1, p) * j % p != 0 for j in range(1, p))          # angular part has order exactly p
        tau_ = mp.mpc(2 * mp.pi * q / p, ellv) / (2 * mp.pi)                # torus (C minus 0)/<z -> kz>, modulus (alpha + i ell)/2pi
        assert mp.im(tau_) > 0
    say(f"L({p},{q}): turn by 2pi*{q}/{p} with a boost ell>0 -> angular shadow closes after {p} steps, full map never; g^{p} = pure boost e^({p} ell); q^3 = -1 mod {p} kept")
# ideal tetrahelix screw as a lens-type generator: angular part alpha_ideal/360 is not rational with small denominator
fa = mp.acos((1 - mp.sqrt(13)) / 4) / (2 * mp.pi)
say("ideal tetrahelix twist / full turn =", mp.nstr(fa, 15))
xx, cf2 = fa, []
for _ in range(8):
    a0 = int(mp.floor(xx)); cf2.append(a0); xx = 1 / (xx - a0)
say("  continued fraction", cf2)

print("\nALL CHECKS PASSED")
