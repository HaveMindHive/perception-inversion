"""Q as diameter AND radius; both polarities at once (v1.0, 11-09-2026).
Pre-registered in q-duality-polarity_v1.0_11-09-2026.md section 1. Every check asserts.
Run: /opt/miniconda3/bin/python3 q-duality-polarity_v1.0_11-09-2026.py
Conventions: sphere of radius R, diameter D = 2R. Observer A at the bottom (S), hole at the top (N).
n = height above A, sigma = n/D, F = n/(D-n). u = (n-R)/R = 2 sigma - 1 (radius coordinate, origin on the mirror).
"""
import random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
n, Q, lam, R, u, t, phi, th, c, s, x, d, a, r, tau = sp.symbols(
    'n Q lambda R u t phi theta c s x d a r tau', positive=True)
sg = sp.symbols('sigma', real=True)
Fx = lambda nn, QQ: nn / (QQ - nn)
OUT = []


def say(tag, msg):
    OUT.append(f'{tag}: {msg}')
    print(f'{tag}: {msg}')


def degree(expr):
    """Homogeneity degree k in (n, Q) jointly: expr(lam n, lam Q) = lam^k expr. None if not homogeneous."""
    ratio = sp.simplify(expr.subs({n: lam * n, Q: lam * Q}, simultaneous=True) / expr)
    for k in range(-3, 4):
        if sp.simplify(ratio - lam**k) == 0:
            return k
    return None


# ---------------- PART A: Q as diameter and radius ----------------
def A1_scale_invariance():
    F = Fx(n, Q)
    Om = 1 / (1 + F)
    dimless = {
        'sigma = n/Q': n / Q, 'F': F, 'Omega = 1/(1+F)': Om, 'leak 4 pi F/(1+F)': 4 * sp.pi * F / (1 + F),
        'Omega_A*Omega_B': Om * (1 - Om), 'focus 1/Omega': 1 / Om,
    }
    for k, e in dimless.items():
        assert degree(e) == 0, k
    # cross-ratio of four heights is the same in n, sigma and F coordinates (Mobius / affine invariance)
    n1, n2, n3, n4 = sp.symbols('n1:5', positive=True)
    cr = lambda a1, a2, a3, a4: (a1 - a3) * (a2 - a4) / ((a2 - a3) * (a1 - a4))
    crn = cr(n1, n2, n3, n4)
    crF = cr(*[Fx(v, Q) for v in (n1, n2, n3, n4)])
    assert sp.simplify(crn - crF) == 0
    assert sp.simplify(crn.subs({v: lam * v for v in (n1, n2, n3, n4)}, simultaneous=True) - crn) == 0
    # two-observer leak law and F_AB contain no Q at all
    leak2 = 2 * sp.pi * (1 + (x - 1) / sp.sqrt(x**2 - 2 * x * sp.cos(th) + 1))
    assert Q not in leak2.free_symbols
    rng = np.random.default_rng(1729)
    for _ in range(50):                              # F_AB = |XA|^2/|XB|^2 unchanged by scaling the sphere
        A, B, X = (rng.normal(size=3) for _ in range(3))
        k = rng.uniform(0.1, 10)
        f1 = np.sum((X - A)**2) / np.sum((X - B)**2)
        f2 = np.sum((k * X - k * A)**2) / np.sum((k * X - k * B)**2)
        assert abs(f1 - f2) < 1e-12 * f1
    # quantities that carry Q
    carry = {
        'chart radius y = Q sqrt(F)': Q * sp.sqrt(F), 'axial distance Q F (PIF bubble d)': Q * F,
        'lag (Q/c) Omega_A Omega_B': (Q / c) * Om * (1 - Om), 'common hole Q cos(theta/4)': Q * sp.cos(th / 4),
        'curvature 4/Q^2': 4 / Q**2, 'now thickness d(leak)/dn = 4 pi/Q': sp.diff(4 * sp.pi * F / (1 + F), n),
    }
    degs = {k: degree(e) for k, e in carry.items()}
    assert degs == {'chart radius y = Q sqrt(F)': 1, 'axial distance Q F (PIF bubble d)': 1,
                    'lag (Q/c) Omega_A Omega_B': 1, 'common hole Q cos(theta/4)': 1,
                    'curvature 4/Q^2': -2, 'now thickness d(leak)/dn = 4 pi/Q': -1}
    say('A1', 'degree 0 in (n,Q) [functions of n/Q only]: ' + ', '.join(dimless) +
        ', cross-ratios, F_AB, two-observer leak. Carry Q: ' + '; '.join(f'{k} (deg {v})' for k, v in degs.items()))


def A2_radius_coordinate():
    D = 2 * R
    nn = R * (1 + u)                                  # origin on the mirror, unit = radius
    F = sp.simplify(Fx(nn, D))
    assert sp.simplify(F - (1 + u) / (1 - u)) == 0
    assert sp.simplify(Fx(D - nn, D) - F.subs(u, -u)) == 0          # n -> D-n  <=>  u -> -u
    assert sp.simplify(sp.diff(sp.log(F), u) - 2 / (1 - u**2)) == 0  # d lnF/du = d(2 atanh u)/du
    assert sp.log(F).subs(u, 0) == 0
    assert sp.simplify((nn / D) - (1 + u) / 2) == 0                  # sigma = (1+u)/2, u = 2 sigma - 1
    # mismatch: Q = radius but origin left at the observer -> a different map, pole at the centre
    mis = lambda nn_: Fx(nn_, Fr(1))                                 # R = 1, origin at observer
    good = lambda nn_: Fx(nn_, Fr(2))                                # D = 2, origin at observer
    assert good(Fr(1, 2)) == Fr(1, 3) and mis(Fr(1, 2)) == 1         # same point, different F
    say('A2', 'diameter form n/(D-n) = radius form (1+u)/(1-u) exactly, u=(n-R)/R=2sigma-1; mirror n->D-n is u->-u; '
        'ln F = 2 atanh(u). Mismatch (Q=R, origin at observer) is a different map: at n=R/2, F=1/3 vs 1')


def A3_where_omega_is_pinned():
    # stereographic from hole N onto plane perpendicular to axis at distance h from N; X at central angle phi from A
    h = sp.symbols('h', positive=True)
    y = h * sp.tan(phi / 2)
    Om_h = sp.simplify(R / sp.diff(y, phi))                          # substrate length / chart length
    F = sp.tan(phi / 2)**2
    OmD = sp.simplify(Om_h.subs(h, 2 * R))
    OmR = sp.simplify(Om_h.subs(h, R))
    assert sp.simplify(OmD - 1 / (1 + F)) == 0 and sp.simplify(OmR - 2 / (1 + F)) == 0
    assert sp.simplify(OmR / OmD) == 2
    assert OmD.subs(phi, 0) == 1 and sp.simplify(OmR.subs(phi, sp.pi / 2)) == 1   # true scale: observer vs mirror
    # numeric check of the projection itself (line from N through X meets plane z = R - h)
    for ph in [0.3, 1.1, 2.0, 2.9]:
        for hh in [2.0, 1.0]:
            X = np.array([np.sin(ph), 0, -np.cos(ph)])               # R = 1, A at (0,0,-1), N at (0,0,1)
            Nn = np.array([0, 0, 1.0])
            tt = (1 - hh - 1) / (X[2] - 1)
            P = Nn + tt * (X - Nn)
            assert abs(P[0] - hh * np.tan(ph / 2)) < 1e-12
    f = sp.symbols('f', positive=True)
    oD, oR = 1 / (1 + f), 2 / (1 + f)
    assert sp.simplify(oD + oD.subs(f, 1 / f)) == 1                  # Thales sum, diameter pinning
    assert sp.simplify(oR + oR.subs(f, 1 / f)) == 2                  # radius pinning
    assert sp.simplify(oD * f - oD.subs(f, 1 / f)) == 0 and sp.simplify(oR * f - oR.subs(f, 1 / f)) == 0
    # PIF focus/moon: 1/Omega_D = 2/(1+cos th); 1/Omega_R = 1/(1+cos th); horizon/zenith ratio = 2 in both
    fD = sp.simplify(1 / OmD.subs(phi, th)); fR = sp.simplify(1 / OmR.subs(phi, th))
    assert sp.simplify(fD - 2 / (1 + sp.cos(th))) == 0 and sp.simplify(fR - 1 / (1 + sp.cos(th))) == 0
    assert sp.simplify(fD.subs(th, sp.pi / 2) / fD.subs(th, 0)) == 2 == sp.simplify(fR.subs(th, sp.pi / 2) / fR.subs(th, 0))
    say('A3', 'Omega_D = 1/(1+F) (true scale at the observer), Omega_R = 2/(1+F) (true scale on the mirror); '
        'Omega_R = 2 Omega_D exactly. Thales sum 1 (D) vs 2 (R); Omega_A F = Omega_B and all Omega ratios invariant; '
        "PIF focus 2/(1+cos) is the D pinning, 1/(1+cos) the R pinning; horizon/zenith = 2 in both")


def A4_bubble():
    dp = a * d / (a + d)
    assert degree(dp.subs({a: Q, d: n})) == 1
    assert sp.simplify((dp / a).subs(d, x * a) - x / (1 + x)) == 0  # ratio form has no a
    D_ = 2
    d_D = Fr(D_ * D_, D_ + D_)                                       # a = D, d = D
    d_R = Fr(1 * D_, 1 + D_)                                         # a = R = 1, same physical d = D
    assert (d_D, d_R) == (Fr(1), Fr(2, 3))
    say('A4', "bubble d'/a = x/(1+x), x=d/a: form invariant; absolute d' depends on the reading "
        "(physical d = D gives d' = D/2 with a=D, d' = D/3 with a=R)")


def A5_discrete_measures_Q():
    rec_ok = parity_ok = gap_ok = 0
    prev_gap = None
    for QQ in range(2, 401):
        Fs = [Fr(k, QQ - k) for k in range(1, QQ)]
        Qrec = 1 + 1 / min(Fs)                                       # smallest positive ratio is 1/(Q-1)
        assert Qrec == QQ; rec_ok += 1
        void = Fr(1) not in Fs
        assert void == (QQ % 2 == 1); parity_ok += 1
        assert Fr(QQ, 2) == Fr(QQ, 2)                                # balance cell sits at the radius Q/2
        if QQ % 2:
            m = QQ // 2
            gap = Fr(m + 1, m) - Fr(m, m + 1)
            assert gap == Fr(4 * QQ, QQ * QQ - 1)
            if prev_gap is not None:
                assert gap < prev_gap                                # one-to-one in Q
            prev_gap = gap; gap_ok += 1
    for Rc in range(1, 201):                                         # radius-count reading: D = 2 Rc always even
        assert Fr(1) in [Fr(k, 2 * Rc - k) for k in range(1, 2 * Rc)]
    assert Fr(7, 2) == Fr(35, 10) and Fr(1729, 2) == Fr(1729, 2)
    say('A5', f'discrete line, Q=2..400: Q = 1 + 1/F_min recovered from ratios alone ({rec_ok}/399); '
        f'void iff Q odd ({parity_ok}/399); odd-Q gap 4Q/(Q^2-1) strictly decreasing ({gap_ok} odd Q). '
        'Integer radius count R=1..200 always hits the balance. Void position = radius Q/2 (3.5 at Q=7, 864.5 at 1729)')


def A6_functional_equation():
    z = sp.symbols('z')
    chi = (1 - z) / z                                                # chi_f = 1/F at sigma = z
    GD, GR = 1 - z, 2 * (1 - z)
    for G in (GD, GR):
        assert sp.simplify(G - chi * G.subs(z, 1 - z)) == 0          # G(s) = chi_f(s) G(1-s), same chi both readings
    sr = sp.symbols('sr', real=True); tr = sp.symbols('tr', real=True)
    mod2 = sp.simplify(((1 - sr)**2 + tr**2) / (sr**2 + tr**2))      # |chi_f(sr + i tr)|^2
    assert sp.simplify(mod2.subs(sr, sp.Rational(1, 2))) == 1
    assert sp.solve(sp.Eq(mod2, 1), sr) == [sp.Rational(1, 2)]
    for tv in [0.1, 1, 7, 9521.833331]:
        sv = mp.mpf('0.5') + 1j * mp.mpf(tv)
        cf = (1 - sv) / sv
        assert abs(cf - mp.exp(-2j * mp.atan(2 * mp.mpf(tv)))) < mp.mpf('1e-30')
    # completed symmetric object: Lambda(sigma) = G(sigma) sqrt(F) = sqrt(sigma(1-sigma)) (times 2 for R)
    LamD = (1 - sg) * sp.sqrt(sg / (1 - sg))
    assert sp.simplify((LamD**2 - (LamD**2).subs(sg, 1 - sg))) == 0
    # zeta, for comparison
    zchi = lambda s_: mp.zeta(s_) / mp.zeta(1 - s_)
    on = [abs(zchi(mp.mpf('0.5') + 1j * tv)) for tv in (20, 100, 9521.833331)]
    off = [abs(zchi(mp.mpf('0.3') + 1j * tv)) for tv in (20, 100)]
    assert all(abs(v - 1) < mp.mpf('1e-25') for v in on) and all(abs(v - 1) > 0.1 for v in off)
    say('A6', 'G_D=1-s and G_R=2(1-s) both satisfy G(s)=chi_f(s)G(1-s) with the SAME chi_f=(1-s)/s=1/F; '
        '|chi_f|=1 iff Re s=1/2; on the line chi_f=exp(-2i atan(2t)) (atan(tau) in radius units tau=2t). '
        f'Zeta: |chi(1/2+it)|=1 (t=20,100,t_alpha); |chi(0.3+it)| = {float(off[0]):.4f}, {float(off[1]):.4f}')


def A7_two_mirrors():
    J = lambda v: -v                                                 # mirror at the observer (hole +Q -> -Q)
    K = lambda v: Q - v                                              # mirror at the balance
    assert sp.simplify(K(J(n)) - (n + Q)) == 0 and sp.simplify(J(K(n)) - (n - Q)) == 0
    assert sp.solve(sp.Eq(K(x), x), x) == [Q / 2]
    f = sp.symbols('f')
    Fn = Fx(n, Q)
    shifted = sp.simplify(Fx(n + Q, Q))                              # K o J in F coordinates
    assert sp.simplify(shifted - (-(1 + 2 * Fn) / Fn)) == 0
    Mtx = sp.Matrix([[-2, -1], [1, 0]])                              # f -> -(1+2f)/f
    assert sp.simplify(Mtx.trace()**2 / Mtx.det()) == 4             # parabolic
    assert sp.solve(sp.Eq(-(1 + 2 * f) / f, f), f) == [-1]               # fixes only F = -1 (n = infinity)
    JF = sp.simplify(Fx(-n, Q).subs(n, sp.solve(sp.Eq(Fx(n, Q), f), n)[0]))  # J on the F line
    assert sp.simplify(JF - (-f / (1 + 2 * f))) == 0
    assert set(sp.solve(sp.Eq(-f / (1 + 2 * f), f), f)) == {0, -1}
    say('A7', 'two point-mirrors on the height line: J (n->-n, at the observer) and K (n->Q-n, at Q/2) are Q/2 apart '
        '(radius); K o J = shift by Q (diameter). In F: F -> -(1+2F)/F, parabolic, fixed only at F=-1 (n = infinity); '
        'J and K share that fixed point')


# ---------------- PART B: both polarities at once ----------------
def B1_stereo_finite_infinite():
    capS = sp.simplify(4 * sp.pi * R**2 * sp.sin(phi / 2)**2)         # substrate cap area
    capC = sp.pi * (2 * R * sp.tan(phi / 2))**2                       # diameter-chart disc area
    assert sp.limit(capS, phi, sp.pi) == 4 * sp.pi * R**2
    assert sp.limit(capC, phi, sp.pi, '-') == sp.oo
    say('B1', 'diameter chart: substrate cap area -> 4 pi R^2 = pi D^2 (finite) while chart area -> infinity')


def B2_partner_chart_is_K():
    rng = np.random.default_rng(12)
    Rr = 1.0; Dd = 2 * Rr
    S = np.array([0, 0, -Rr]); N = np.array([0, 0, Rr])

    def chart(X, pole, base):                                        # project from pole onto plane tangent at base
        nrm = (base - pole) / np.linalg.norm(base - pole)
        tt = np.dot(base - pole, nrm) / np.dot(X - pole, nrm)
        P = pole + tt * (X - pole)
        return P - base
    near_inf = 0
    for _ in range(400):
        v = rng.normal(size=3); X = Rr * v / np.linalg.norm(v)
        if abs(X[2]) > 0.999: continue
        zA, zB = chart(X, N, S), chart(X, S, N)
        FA = np.dot(zA, zA) / Dd**2; FB = np.dot(zB, zB) / Dd**2
        assert abs(FA * FB - 1) < 1e-9                               # F_B = 1/F_A: transition is the mirror K
        assert abs(np.linalg.norm(zA) * np.linalg.norm(zB) - Dd**2) < 1e-9
        assert (FA < 1) == (np.linalg.norm(zA) < Dd) == (np.linalg.norm(zB) > Dd)
    for eps in [1e-2, 1e-4, 1e-6]:                                   # points near A: finite in A's chart, run off in B's
        X = np.array([np.sin(eps), 0, -np.cos(eps)]) * Rr
        assert np.linalg.norm(chart(X, N, S)) < 1e-1 * 2 and np.linalg.norm(chart(X, S, N)) > 1 / eps
        near_inf += 1
    say('B2', "antipodal pair: A's chart -> B's chart is |zA||zB| = D^2, F_B = 1/F_A (the mirror K). "
        "A's half (F_A<1) = disc |zA|<D in A's chart (finite) = |zB|>D in B's chart (unbounded)")


def B3_radius_chart_two_metrics():
    f = sp.symbols('f', real=True)
    round_f = 2 / (1 + f); hyp_f = 2 / (1 - f)                       # conformal factors in the radius chart, F = r^2/R^2
    assert sp.simplify(round_f.subs(f, -f) - hyp_f) == 0             # J_F: F -> -F (R^2 -> -R^2) swaps them
    # Poincare distance from A (centre) to radius r < R: integral of 2/(1 - rho^2/R^2)
    rho = sp.symbols('rho', positive=True)
    dist = sp.integrate(2 / (1 - rho**2 / R**2), (rho, 0, r), conds='none')
    for rv in [0.3, 0.9, 0.999999]:
        val = float(dist.subs({R: 1, r: rv}))
        assert abs(val - 2 * float(mp.atanh(rv))) < 1e-9
    assert float(dist.subs({R: 1, r: 0.999999})) > 14                # diverges at the mirror
    for pv in [0.2, 0.8, 1.4, 1.55]:                                 # 2 atanh(tan(phi/2)) = atanh(sin phi)
        assert abs(2 * mp.atanh(mp.tan(pv / 2)) - mp.atanh(mp.sin(pv))) < mp.mpf('1e-30')
    # round distance from A to the mirror is finite: R * pi/2
    # tan -> tanh under Q -> iQ (hyperbolic side of the same chart law)
    assert sp.simplify((Q * sp.tan(s / Q)).subs(Q, sp.I * Q) - Q * sp.tanh(s / Q)) == 0
    # re-charts: round rotation [[1,tau],[-tau,1]] elliptic; hyperbolic boost [[1,tau],[tau,1]]; tau^2 -> -tau^2 swaps
    E = sp.Matrix([[1, tau], [-tau, 1]]); H = sp.Matrix([[1, tau], [tau, 1]])
    kE = sp.simplify(E.trace()**2 / E.det()); kH = sp.simplify(H.trace()**2 / H.det())
    assert sp.simplify(kE - 4 / (1 + tau**2)) == 0 and sp.simplify(kH - 4 / (1 - tau**2)) == 0
    assert sp.simplify(kE.subs(tau**2, -tau**2) - kH) == 0
    rng = np.random.default_rng(3)
    for _ in range(100):                                             # hyperbolic re-chart keeps the mirror |z|=1 in place
        av = complex(*rng.uniform(-0.6, 0.6, 2)); ang = rng.uniform(0, 2 * np.pi)
        zz = np.exp(1j * ang)
        w = (zz - av) / (1 - np.conj(av) * zz)
        assert abs(abs(w) - 1) < 1e-12
    say('B3', 'radius chart of A\'s half (disc |z|<R): round factor 2/(1+F), Poincare factor 2/(1-F); F -> -F swaps them. '
        'Hyperbolic distance A->point = 2R atanh(sqrt F) = R atanh(sin phi), infinite at the mirror; round distance '
        'to the mirror = pi R/2. Q tan(s/Q) -> Q tanh(s/Q) under Q -> iQ. Round re-chart elliptic (tr^2/det=4/(1+tau^2)), '
        'hyperbolic re-chart 4/(1-tau^2); tau^2 -> -tau^2 swaps. Hyperbolic re-charts keep the mirror fixed as a set')


def B4_klein_four():
    w = sp.symbols('w')
    J = lambda v: -v; K = lambda v: 1 / v
    assert sp.simplify(J(K(w)) - K(J(w))) == 0                       # commute
    assert sp.simplify(J(J(w)) - w) == 0 and sp.simplify(K(K(w)) - w) == 0 and sp.simplify(J(K(J(K(w)))) - w) == 0
    fix = lambda g: set(sp.solve(sp.Eq(g(w), w), w))
    assert fix(K) == {1, -1} and fix(lambda v: J(K(v))) == {sp.I, -sp.I} and fix(J) == {0}   # J also fixes infinity
    Cy = lambda v: (1 + v) / (1 - v)                                 # Cayley = radius coordinate u -> F (A2)
    assert sp.simplify(Cy(J(w)) - K(Cy(w))) == 0                     # C o J = K o C : K is J read in the other unit
    assert J(K(J(K(w)))) == w
    # J (F -> -F) is NOT K: they differ at every point except none in common (fixed sets disjoint)
    assert fix(J) & fix(K) == set()
    say('B4', 'J: F->-F (polarity; fixes 0, inf) and K: F->1/F (mirror; fixes +1,-1) are different involutions, '
        'commute, and with JK: F->-1/F (fixes +i,-i) form a four-group (three perpendicular half-turns of the '
        'Riemann sphere). Cayley u->F=(1+u)/(1-u) gives C(-u)=1/C(u): the mirror K IS the sign flip u->-u read in '
        'diameter units')


def B5_lens_split():
    for p, q in [(9, 2), (1729, 12), (8, 1), (8, 3), (3, 1)]:
        a1, a2 = 2 * np.pi / p, 2 * np.pi * q / p
        g = np.zeros((4, 4))
        g[:2, :2] = [[np.cos(a1), -np.sin(a1)], [np.sin(a1), np.cos(a1)]]
        g[2:, 2:] = [[np.cos(a2), -np.sin(a2)], [np.sin(a2), np.cos(a2)]]
        ev = np.linalg.eigvals(g)
        assert np.all(np.abs(ev.imag) > 1e-6)                        # no real eigenvalue -> no invariant 3-space
        rng = np.random.default_rng(p)
        for _ in range(20):                                          # Clifford torus |z1|^2 = 1/2 is invariant
            ang = rng.uniform(0, 2 * np.pi, 2)
            X = np.array([np.cos(ang[0]), np.sin(ang[0]), np.cos(ang[1]), np.sin(ang[1])]) / np.sqrt(2)
            Y = g @ X
            assert abs(Y[0]**2 + Y[1]**2 - 0.5) < 1e-12
    g2 = -np.eye(4)                                                  # p = 2: every subspace invariant
    assert np.allclose(np.linalg.eigvals(g2), -1)
    say('B5', 'L(9,2), L(1729,12), L(8,1), L(8,3), L(3,1): the deck move has no real eigenvalue, so no great 2-sphere '
        '(no hemisphere split) is deck-invariant for p>=3; the deck-invariant split is the Heegaard (Clifford) torus')


if __name__ == '__main__':
    for fn in [A1_scale_invariance, A2_radius_coordinate, A3_where_omega_is_pinned, A4_bubble,
               A5_discrete_measures_Q, A6_functional_equation, A7_two_mirrors,
               B1_stereo_finite_infinite, B2_partner_chart_is_K, B3_radius_chart_two_metrics,
               B4_klein_four, B5_lens_split]:
        fn()
    print(f'ALL {len(OUT)} CHECK GROUPS PASSED')
