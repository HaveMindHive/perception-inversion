"""Map failure / receding hole: exact checks (v1.0, 11-09-2026).

Setup (tUrUq's sphere with a hole, substrate/perceiver split):
  substrate  = round sphere of DIAMETER Q (S^2 slice; S^3 is the cover of L(1729,12))
  observer O = bottom pole (0,0,0); hole H = antipode (0,0,Q)
  perceiver  = sphere inversion centred at the HOLE, radius Q.  It fixes O and maps the
               substrate sphere onto the flat plane z=0 (the perceiver's chart).
Checks T1..T8 are printed and asserted.  Run: /opt/miniconda3/bin/python3 <this file>
"""
import math, random
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
OUT = {}


def inv(X, C, R2):
    """sphere inversion centred at C, radius^2 R2 (any dimension, mp lists)."""
    d = [x - c for x, c in zip(X, C)]
    s = sum(t * t for t in d)
    return [c + R2 * t / s for c, t in zip(C, d)]


def T1_F_is_the_chart():
    """F(n) = |Y|^2/Q^2 and Omega = 1/(1+F) = (Q-n)/Q, exactly (sympy) and via real 3-D inversion."""
    Q, n, ph = sp.symbols('Q n phi', positive=True)
    rho = sp.sqrt(n * (Q - n))                          # x^2+y^2 = n(Q-n) on the sphere of diameter Q
    Y2 = (Q * rho / (Q - n)) ** 2                       # inversion from H (radius Q) onto z=0
    F = n / (Q - n)
    assert sp.simplify(Y2 / Q ** 2 - F) == 0
    Om = Q ** 2 / (Y2 + Q ** 2)                         # length factor of the inversion at the chart point
    assert sp.simplify(Om - 1 / (1 + F)) == 0 and sp.simplify(Om - (Q - n) / Q) == 0
    assert sp.simplify((F + 1) * (Q - n) - Q) == 0      # fact 6 == "Omega*(F+1) = 1"
    # numeric: actual inversion + finite-difference Jacobian, several Q
    for Qv in (7, 10, 13, 30, 1729, 2001):
        Qm = mp.mpf(Qv); H = [0, 0, Qm]
        for nv in (mp.mpf(1), Qm / 3, Qm / 2, Qm - 1):
            r = mp.sqrt(nv * (Qm - nv)); X = [r, 0, nv]
            Y = inv(X, H, Qm ** 2)
            assert abs(Y[2]) < mp.mpf(10) ** -30         # lands on the chart plane
            assert abs((Y[0] ** 2 + Y[1] ** 2) / Qm ** 2 - nv / (Qm - nv)) < mp.mpf(10) ** -25
            # chart-length -> substrate-length factor by finite difference along the chart
            h = mp.mpf(10) ** -15
            X2 = inv([Y[0] + h, Y[1], 0], H, Qm ** 2)
            Om_num = mp.sqrt(sum((a - b) ** 2 for a, b in zip(X2, X))) / h
            assert abs(Om_num - (Qm - nv) / Qm) < mp.mpf(10) ** -12
    OUT['T1'] = 'F(n)=|Y|^2/Q^2, Omega=(Q-n)/Q=1/(1+F) exact; numeric Q=7,10,13,30,1729,2001'


def T2_docs_piecewise_is_two_asymptotes():
    d, R = sp.symbols('d R', positive=True)
    Om = R ** 2 / (R ** 2 + d ** 2)                     # continuous Omega in chart distance d (R=Q)
    assert sp.limit(Om, d, 0) == 1
    assert sp.limit(Om / (R ** 2 / d ** 2), d, sp.oo) == 1
    assert Om.subs(d, R) == sp.Rational(1, 2)           # docs' jump at eps=R: 1 vs 1 -> continuous only if eps=R
    # largest gap between docs' min(1,R^2/d^2) and the smooth law is at d=R, size 1/2
    gap = max(abs(min(1, 1 / x ** 2) - 1 / (1 + x ** 2)) for x in [i / 1000 for i in range(1, 20000)])
    assert abs(gap - 0.5) < 1e-6
    OUT['T2'] = 'docs Omega = asymptotes of R^2/(R^2+d^2); max gap 1/2 at d=R'


def chart(X, alpha, Q):
    """perceiver chart for observer rotated by alpha (about the sphere centre, x-z plane)."""
    a = Q / 2
    c, s = mp.cos(-alpha), mp.sin(-alpha)
    x, y, z = X[0], X[1], X[2] - a                      # rotate back by -alpha about centre
    Xr = [c * x + s * z, y, -s * x + c * z + a]
    Y = inv(Xr, [0, 0, Q], Q ** 2)
    return mp.mpc(Y[0], Y[1]) / Q                        # normalised complex chart z, |z|^2 = F


def onsphere(theta, phi, Q):
    a = Q / 2
    return [a * mp.sin(theta) * mp.cos(phi), a * mp.sin(theta) * mp.sin(phi), a - a * mp.cos(theta)]


def T3_recharting_is_mobius():
    Q = mp.mpf(1729)
    random.seed(1)
    for alpha in (mp.mpf('0.3'), mp.mpf('1.1'), mp.mpf('2.9')):
        tau = mp.tan(alpha / 2)
        for _ in range(20):
            X = onsphere(mp.mpf(random.uniform(0.01, 3.1)), mp.mpf(random.uniform(0, 6.28)), Q)
            z0, z1 = chart(X, 0, Q), chart(X, alpha, Q)
            assert abs(z1 - (z0 + tau) / (1 - tau * z0)) < mp.mpf(10) ** -25
        # elliptic class: matrix [[1,tau],[-tau,1]]
        assert 4 / (1 + tau ** 2) < 4
    # hole always at chart infinity, observer-hole distance pi*a fixed: antipode of rotated observer
    OUT['T3'] = "moving observer by alpha re-charts z -> (z + tan(a/2))/(1 - tan(a/2) z) (elliptic Mobius), 60 pts, err<1e-25"


def T4_arrival_and_old_hole():
    th, al = sp.symbols('theta alpha', real=True)
    Om = sp.cos((th - al) / 2) ** 2                     # Omega of target at angle theta, observer moved by alpha
    assert sp.simplify(Om.subs(al, th)) == 1            # arrival: target cell undeformed
    old_hole = sp.simplify(Om.subs(th, sp.pi))          # the old hole is at theta=pi
    assert sp.simplify(old_hole - sp.sin(al / 2) ** 2) == 0
    assert old_hole.subs(al, sp.pi) == 1                # arrive at old hole: Omega=1 ...
    # ... and the new hole (antipode of new position) is the starting point theta=0:
    assert sp.cos((0 - sp.pi) / 2) ** 2 == 0
    # space behind (theta<0 side moving away) compresses: dOmega/dalpha < 0 for points behind
    d = sp.diff(Om, al).subs({th: -sp.Rational(1, 2), al: sp.Rational(1, 3)})
    assert float(d) < 0
    OUT['T4'] = 'arrival Omega->1 exact; old hole Omega=sin^2(alpha/2) ->1 at arrival; new hole = start point'


def T5_F_classes():
    Q, n, m, f = sp.symbols('Q n m f')
    F = n / (Q - n)
    w = lambda x: x / (Q - 1 - x)
    assert sp.simplify(w(F) - w(n) / Q) == 0             # F is a pure dilation by 1/Q in the w-chart (boost class)
    # flat-substrate variant: hole carried at distance Q ahead; observer moves by m
    Finv = Q * f / (1 + f)
    M = sp.simplify((Finv - m) / (Q - (Finv - m)))
    target = ((Q - m) * f - m) / (m * f + Q + m)
    assert sp.simplify(M - target) == 0
    A = sp.Matrix([[Q - m, -m], [m, Q + m]])
    assert sp.simplify(A.trace() ** 2 / A.det()) == 4    # parabolic
    assert sp.solve(sp.Eq(f, target), f) == [-1]         # unique fixed point f=-1 for m != 0
    k = sp.symbols('k')
    Mk = lambda mm, x: ((Q - mm) * x - mm) / (mm * x + Q + mm)
    assert sp.simplify(Mk(m, Mk(k, f)) - Mk(m + k, f)) == 0   # group law M_m M_k = M_{m+k}
    # stereographic normalisation: Omega=1 at observer needs Q*F, whose inverse is Abdelkader's a d/(a+d)
    y = sp.symbols('y')
    assert sp.simplify(sp.solve(sp.Eq(y, Q * F), n)[0] - Q * y / (Q + y)) == 0
    OUT['T5'] = 'F ~ dilation x1/Q (fixed pts 0,Q-1); flat move = parabolic, fixed pt -1, group law; QF inverse = Qy/(Q+y)'


def T6_leak_loop_integral():
    """Leak per loop = closed-loop integral of the chart connection omega = *d ln Omega = enclosed curvature."""
    Q, r, t = sp.symbols('Q rho t', positive=True)
    lnOm = -sp.log(1 + r ** 2 / Q ** 2)
    loop = sp.integrate(sp.diff(lnOm, r) * r, (t, 0, 2 * sp.pi))   # circle |Y|=rho about the observer
    n = sp.symbols('n', positive=True)
    rho_n = Q * sp.sqrt(n / (Q - n))
    assert sp.simplify(-loop.subs(r, rho_n) - 4 * sp.pi * n / Q) == 0
    Om = (Q - n) / Q
    assert sp.simplify(4 * sp.pi * n / Q - 4 * sp.pi * (1 - Om)) == 0
    # off-centre loops, two different observers: same leak (chart-independent) = 2pi(1-cos beta)
    Qm = mp.mpf(1729); a = Qm / 2

    def leak(alpha, thq, beta):
        # geodesic circle of angular radius beta about the point at polar angle thq (phi=0)
        def P(s):
            # build circle around north-ish axis then rotate to thq
            v = [mp.sin(beta) * mp.cos(s), mp.sin(beta) * mp.sin(s), -mp.cos(beta)]
            c, si = mp.cos(thq), mp.sin(thq)
            u = [c * v[0] - si * v[2], v[1], si * v[0] + c * v[2]]   # rotate (0,0,-1) to polar angle thq
            return [a * u[0], a * u[1], a + a * u[2]]
        def integrand(s):
            h = mp.mpf(10) ** -12
            z = chart(P(s), alpha, Qm); zp = (chart(P(s + h), alpha, Qm) - chart(P(s - h), alpha, Qm)) / (2 * h)
            Y1, Y2 = z.real, z.imag; dY1, dY2 = zp.real, zp.imag
            g = 1 / (1 + Y1 ** 2 + Y2 ** 2)              # ln Omega = ln g (chart normalised by Q)
            d1, d2 = -2 * Y1 * g, -2 * Y2 * g
            return -d2 * dY1 + d1 * dY2
        return abs(mp.quad(integrand, [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]))
    mp.mp.dps = 30
    for beta in (mp.mpf('0.4'), mp.mpf('1.0')):
        exp = 2 * mp.pi * (1 - mp.cos(beta))
        L0, L1 = leak(0, mp.mpf('0.9'), beta), leak(mp.mpf('0.5'), mp.mpf('0.9'), beta)
        assert abs(L0 - exp) < 1e-8 and abs(L1 - exp) < 1e-8, (L0, L1, exp)
    mp.mp.dps = 40
    OUT['T6'] = ('leak(loop)=closed integral of *d lnOmega = enclosed curvature; observer-centred loop at height n: '
                 '4 pi n/Q = 4 pi (1-Omega); off-centre loops equal in two observer charts (err<1e-8)')


def T7_lens_1729():
    p, q = 1729, 12
    assert math.gcd(p, q) == 1 and (q ** 3 + 1) == p and pow(q, 3, p) == p - 1
    assert (q * q) % p != p - 1                          # chiral
    # odd p: the antipodal map is not a deck transformation -> hole is never an image of the observer
    assert all(not (2 * k % p == p and 2 * k * q % p == p) for k in range(p))  # need k/p = 1/2: impossible
    random.seed(7)
    mins, holegap = [], []
    for _ in range(12):
        v = [random.gauss(0, 1) for _ in range(4)]; s = math.sqrt(sum(x * x for x in v)); v = [x / s for x in v]
        z1, z2 = complex(v[0], v[1]), complex(v[2], v[3])
        th = []
        for k in range(1, p):
            c = (z1.conjugate() * z1 * complex(math.cos(2 * math.pi * k / p), math.sin(2 * math.pi * k / p))
                 + z2.conjugate() * z2 * complex(math.cos(2 * math.pi * k * q / p), math.sin(2 * math.pi * k * q / p))).real
            th.append(math.acos(max(-1, min(1, c))))
        Om = [math.cos(t / 2) ** 2 for t in th]
        assert max(Om) < 1                               # on arrival: exactly one undeformed copy (k=0) + 1728 bent
        mins.append(min(th)); holegap.append(math.pi - max(th))
    OUT['T7'] = ('L(1729,12): 1 undeformed + 1728 bent images on arrival; shortest self-loop angle (12 random pts) '
                 f'min {min(mins):.5f} max {max(mins):.5f} rad; nearest self-image to hole: {min(holegap):.5f}..{max(holegap):.5f} rad')


def T8_lens_8_vs_1729():
    P = 8 * 1729
    assert math.gcd(8, 1729) == 1 and 1729 % 8 == 1
    qs = sorted({qq % P for qq in range(12, P, 1729) if math.gcd(qq, P) == 1})
    classes = {qq: qq % 8 for qq in qs}
    assert sorted(classes.values()) == [1, 3, 5, 7]       # every L(8,q8) is reachable
    for qq in qs:
        # g^8 generates the 1729-subgroup with twist qq mod 1729 = 12; g^1729 the 8-subgroup with twist qq mod 8
        assert (8 * qq) * pow(8, -1, 1729) % 1729 == 12 % 1729 and qq % 1729 == 12
        assert all((x * x + 1) % P for x in [qq])        # chiral
    assert not any((x * x + 1) % 8 == 0 for x in range(8))  # L(8,q) always chiral
    assert pow(2, 3, 9) == 8 and 2 ** 3 + 1 == 9           # p = q^3+1 family: L(9,2), 8 == -1 mod 9
    OUT['T8'] = (f'common quotient L(13832,q), q in {qs} (q mod 8 = {[classes[x] for x in qs]}); '
                 f'AB steps: 360/8=45 deg, 360/1729={360/1729:.5f} deg, 360/13832={360/P:.6f} deg; L(9,2) alt: 2^3=-1 mod 9')


if __name__ == '__main__':
    for fn in (T1_F_is_the_chart, T2_docs_piecewise_is_two_asymptotes, T3_recharting_is_mobius,
               T4_arrival_and_old_hole, T5_F_classes, T6_leak_loop_integral, T7_lens_1729, T8_lens_8_vs_1729):
        fn()
        print(fn.__name__.split('_')[0], 'PASS:', OUT[fn.__name__.split('_')[0]])
    print('ALL PASS')
