"""PIF <-> v6 bridges: exact checks BR1..BR7 (v1.0, 11-09-2026).
Pre-registered in pif-integration_v1.0_11-09-2026.md section 1. Every check asserts.
Run: /opt/miniconda3/bin/python3 pif-bridges_v1.0_11-09-2026.py
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
Q, n, m, d, a, h, r, th, e, y, s = sp.symbols('Q n m d a h r theta e y s', positive=True)
F = lambda nn, QQ=Q: nn / (QQ - nn)
OUT = {}


def BR1_focus_and_moon_are_omega():
    Om = (Q - n) / Q
    assert sp.simplify(Om - 1 / (1 + F(n))) == 0
    nth = Q * sp.sin(th / 2) ** 2                     # height on sphere of diameter Q at central angle theta
    assert sp.simplify(sp.trigsimp(1 / Om.subs(n, nth) - 2 / (1 + sp.cos(th)))) == 0
    ne = Q * (1 - sp.sin(e)) / 2                      # theta = 90deg - e
    assert sp.simplify(nth.subs(th, sp.pi / 2 - e) - ne) == 0
    assert sp.simplify(1 / Om.subs(n, ne) - 2 / (1 + sp.sin(e))) == 0
    assert ne.subs(e, 0) == Q / 2 and sp.simplify(F(ne.subs(e, 0))) == 1          # horizon = balance
    assert ne.subs(e, sp.pi / 2) == 0                                                # zenith = observer
    assert sp.simplify(ne.subs(e, -sp.pi / 2) - Q) == 0                              # nadir = hole
    OUT['BR1'] = '1/Omega = 1+F = 2/(1+cos th) = 2/(1+sin e); horizon n=Q/2 (F=1), zenith n=0, nadir = hole'


def BR2_moon_family_is_one_plus_F():
    sig = r / (1 + r) * (1 - sp.sin(e))
    assert sp.simplify(1 / (1 - sig) - (1 + r) / (1 + r * sp.sin(e))) == 0
    assert sp.simplify((sig / (1 - sig)).subs(e, 0) - r) == 0                       # F at horizon = r = a/h
    M = ((a + h) / (a * sp.sin(e) + h)).subs(a, r * h)
    assert sp.simplify(M - (1 + r) / (1 + r * sp.sin(e))) == 0
    OUT['BR2'] = 'M(e)=(a+h)/(a sin e+h) = 1+F, sigma=(r/(1+r))(1-sin e), F_horizon = a/h'


def BR3_bubble_is_inverse_axial_F():
    nb = a * d / (a + d)                              # PIF perceived depth
    assert sp.simplify(a * F(nb, a) - d) == 0         # Q = a recovers physical distance: D = Q F(n)
    assert sp.simplify(a**2 * F(nb, a**2) - d) != 0   # Q = a^2 does not
    # axial slice of v6: inversion centred at hole H (distance Q from O), radius Q.
    # Point on axis between O and H at height n: |HP| = Q-n -> image at Q^2/(Q-n) from H, i.e. Q*F(n) beyond O.
    assert sp.simplify(Q**2 / (Q - n) - Q - Q * F(n)) == 0
    OUT['BR3'] = "PIF d'=a d/(a+d) inverts v6 axial chart D=Q F(n) exactly with Q=a (a length); Q=a^2 fails"


def stereo(X):                                        # project from (0,0,-1) onto tangent plane at focus (0,0,1)
    return mp.mpc(2 * X[0] / (1 + X[2]), 2 * X[1] / (1 + X[2])) / 2   # |z| = tan(theta/2)


def BR4_focus_shift_is_v6_rechart():
    random.seed(1729)
    done = 0
    for _ in range(200):
        al = mp.mpf(random.uniform(-2.5, 2.5))
        u, v = mp.mpf(random.uniform(-1, 1)), mp.mpf(random.uniform(0, 2 * mp.pi))
        X = [mp.sqrt(1 - u * u) * mp.cos(v), mp.sqrt(1 - u * u) * mp.sin(v), u]
        if X[2] < mp.mpf(-0.95):
            continue
        # move focus by al about the y-axis: new focus R(al)N; new chart of X = chart of R(-al)X
        c, sn = mp.cos(al), mp.sin(al)
        Xr = [c * X[0] - sn * X[2], X[1], sn * X[0] + c * X[2]]
        if Xr[2] < mp.mpf(-0.95):
            continue
        z, zn = stereo(X), stereo(Xr)
        t = mp.tan(al / 2)
        assert abs(zn - (z - t) / (1 + t * z)) < mp.mpf(10) ** -25
        done += 1
    assert done >= 60, done
    # fixated target goes to scale 1: target at angle al from old focus -> z' = 0, scale 1+|z'|^2 = 1
    al = mp.mpf('0.7'); T = [mp.sin(al), 0, mp.cos(al)]
    zt = stereo(T); t = mp.tan(al / 2)
    assert abs((zt - t) / (1 + t * zt)) < mp.mpf(10) ** -30
    OUT['BR4'] = ("focus shift by alpha = v6 re-chart z->(z-tau)/(1+tau z), tau=tan(alpha/2) (sign = direction); %d pts < 1e-25; fixated target -> scale 1") % done


def BR5_reading_A_conformal_B_not():
    X = sp.Matrix(sp.symbols('x1 x2 x3', real=True))
    rr2 = (X.T * X)[0]
    img = a**2 * X / rr2                              # inversion about bubble centre C=0
    J = img.jacobian(X)
    assert sp.simplify(J.T * J - (a**4 / rr2**2) * sp.eye(3)) == sp.zeros(3)   # A: conformal
    # B: along normal, radial scale d(d')/dd vs tangential d'/d
    dp = a * d / (a + d)
    ratio = sp.simplify(sp.diff(dp, d) / (dp / d))
    assert sp.simplify(ratio - a / (a + d)) == 0 and ratio != 1
    OUT['BR5'] = 'Reading A (image) conformal; Reading B radial/tangential = a/(a+d) != 1 (not conformal)'


def curvature(Om):                                    # K of metric Om(y)^2 |dy|^2, radial
    L = sp.log(Om)
    return sp.simplify(-(sp.diff(L, y, 2) + sp.diff(L, y) / y) / Om**2)


def BR6_curvature_sign_is_side_of_line():
    Osph, Ohyp = 1 / (1 + y**2 / Q**2), 1 / (1 - y**2 / Q**2)
    assert sp.simplify(curvature(Osph) - 4 / Q**2) == 0
    assert sp.simplify(curvature(Ohyp) + 4 / Q**2) == 0
    Fy, Gy = y**2 / Q**2, y**2 / Q**2
    Ksph_tot = sp.integrate(4 / Q**2 * Osph**2 * 2 * sp.pi * y, (y, 0, y))
    Khyp_tot = sp.integrate(-4 / Q**2 * Ohyp**2 * 2 * sp.pi * y, (y, 0, y), conds='none')
    assert sp.simplify(Ksph_tot - 4 * sp.pi * Fy / (1 + Fy)) == 0
    assert sp.simplify(Khyp_tot + 4 * sp.pi * Gy / (1 - Gy)) == 0
    # chart radius from arc length s
    assert sp.simplify(sp.integrate(Osph, (y, 0, y)) - Q * sp.atan(y / Q)) == 0      # y = Q tan(s/Q)
    assert sp.simplify(sp.diff(sp.integrate(Ohyp, (y, 0, y), conds='none'), y) - Ohyp) == 0
    assert sp.simplify(sp.diff(Q * sp.atanh(y / Q), y) - Ohyp) == 0                  # y = Q tanh(s/Q)
    # hyperbolic = fold line read on its negative side: G = S-(m) = m/(Q+m), Omega_hyp = 1/(1+F(-m)) = (Q+m)/Q
    G = m / (Q + m)
    assert sp.simplify(1 / (1 - G) - 1 / (1 + F(-m))) == 0
    assert sp.simplify(1 / (1 - G) - (Q + m) / Q) == 0
    # geometry: sphere x^2+y^2 = n(Q-n), hole at +Q;   hyperboloid x^2+y^2 = m(Q+m), hole at -Q (other sheet vertex)
    rho = sp.sqrt(m * (Q + m))
    yh = Q * rho / (Q + m)                            # central projection from (0,0,-Q) onto z=0
    assert sp.simplify(yh**2 / Q**2 - G) == 0
    assert sp.simplify(rho**2 - ((m + Q / 2)**2 - Q**2 / 4)) == 0                     # two-sheet hyperboloid
    OUT['BR6'] = ('K=+4/Q^2 (sphere, Omega=1/(1+F), leak +4piF/(1+F), y=Q tan(s/Q)) vs K=-4/Q^2 '
                  '(hyperbolic, Omega=1/(1-G)=1/(1+F(-m)), leak -4piG/(1-G), y=Q tanh(s/Q)); hole at +Q vs -Q')


def BR7_two_observers():
    random.seed(9)
    inv = lambda X, C, R2: [c + R2 * (x - c) / sum((xx - cc)**2 for xx, cc in zip(X, C)) for x, c in zip(X, C)]
    dist = lambda U, V: mp.sqrt(sum((u - v)**2 for u, v in zip(U, V)))
    def rnd():
        u, v = mp.mpf(random.uniform(-1, 1)), mp.mpf(random.uniform(0, 6.28))
        return [mp.sqrt(1 - u * u) * mp.cos(v), mp.sqrt(1 - u * u) * mp.sin(v), u]
    holes_differ = 0
    for _ in range(40):
        A, B = rnd(), rnd()
        tt = mp.mpf(random.choice([random.uniform(1.2, 4), random.uniform(-3, -0.2)]))
        P = [x + tt * (yy - x) for x, yy in zip(A, B)]
        pw = sum(p * p for p in P) - 1                  # power of P w.r.t. unit sphere
        assert pw > 0
        assert abs(dist(P, A) * dist(P, B) - pw) < mp.mpf(10) ** -30   # R^2 = |PA||PB| (PIF C7 geometric mean)
        Bi = inv(A, P, pw)
        assert dist(Bi, B) < mp.mpf(10) ** -30          # swaps the two observers
        X = rnd(); Xi = inv(X, P, pw)
        assert abs(sum(x * x for x in Xi) - 1) < mp.mpf(10) ** -30   # substrate sphere preserved
        As, Bs = [-x for x in A], [-x for x in B]
        if dist(inv(As, P, pw), Bs) > mp.mpf(10) ** -6:
            holes_differ += 1
        # reflection in bisector plane (P -> infinity) sends hole to hole
        nv = [x - yy for x, yy in zip(A, B)]; nn = mp.sqrt(sum(t * t for t in nv)); nv = [t / nn for t in nv]
        refl = lambda X: [x - 2 * sum(a_ * b_ for a_, b_ in zip(X, nv)) * t for x, t in zip(X, nv)]
        assert dist(refl(A), B) < mp.mpf(10) ** -30 and dist(refl(As), Bs) < mp.mpf(10) ** -30
    assert holes_differ == 40
    # antipodal observers: bisector plane fixed circle = equator = both balance circles (height Q/2)
    OUT['BR7'] = ('swap inversion: centre on line AB outside sphere, R^2=|PA||PB|=power (C7 geometric mean), '
                  'sphere preserved, 40/40; it never sends hole->hole (40/40); only the mirror (P->inf) does')


def BR8_focus_loop_holonomy():
    """closed loop of focus shifts (each the v6 minimal re-chart) returns rotated about the start focus by the
    enclosed solid angle = the v6 leak (4 pi n/Q on a sphere of diameter Q)."""
    def rot(axis, ang):
        k = [x / mp.sqrt(sum(c * c for c in axis)) for x in axis]
        K = mp.matrix([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        return mp.eye(3) + mp.sin(ang) * K + (1 - mp.cos(ang)) * K * K
    def minimal(u, v):
        cr = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
        return rot(cr, mp.acos(sum(a_*b_ for a_, b_ in zip(u, v))))
    random.seed(7)
    for _ in range(20):
        P = []
        for _k in range(3):
            g = [mp.mpf(random.gauss(0, 1)) for _j in range(3)]; nn = mp.sqrt(sum(c*c for c in g)); P.append([c/nn for c in g])
        u, v, w = P
        M = minimal(w, u) * minimal(v, w) * minimal(u, v)
        uu = mp.matrix(u)
        assert mp.norm(M * uu - uu) < mp.mpf(10) ** -30            # start focus returns
        ang = mp.acos((M[0, 0] + M[1, 1] + M[2, 2] - 1) / 2)          # net rotation about it
        trip = abs(u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0]))
        E = 2 * mp.atan2(trip, 1 + sum(a_*b_ for a_, b_ in zip(u, v)) + sum(a_*b_ for a_, b_ in zip(v, w)) + sum(a_*b_ for a_, b_ in zip(w, u)))
        assert abs(ang - E) < mp.mpf(10) ** -25 or abs(ang - (2 * mp.pi - E)) < mp.mpf(10) ** -25
    th = mp.radians(20)
    OUT['BR8'] = ('focus loop holonomy = enclosed solid angle (20/20 triangles < 1e-25); circular focus loop at 20 deg '
                  'eccentricity would leave %.2f deg' % float(mp.degrees(2 * mp.pi * (1 - mp.cos(th)))))


def BR9_lens_antipode():
    """antipodal map (z1,z2)->(-z1,-z2) is a deck move of L(p,q) iff some k has k/p = 1/2 and kq/p = 1/2 mod 1."""
    from fractions import Fraction as Fr
    def antipode_is_deck(p_, q_):
        return any(Fr(k, p_) % 1 == Fr(1, 2) and Fr(k * q_, p_) % 1 == Fr(1, 2) for k in range(p_))
    assert all(antipode_is_deck(8, q_) for q_ in (1, 3, 5, 7))
    assert not antipode_is_deck(9, 2) and not antipode_is_deck(1729, 12)
    OUT['BR9'] = ('L(8,q), all q: the hole (antipode) IS a deck image of the perceiver; L(9,2) and L(1729,12): '
                  'never (odd order)')


if __name__ == '__main__':
    for f in (BR1_focus_and_moon_are_omega, BR2_moon_family_is_one_plus_F, BR3_bubble_is_inverse_axial_F,
              BR4_focus_shift_is_v6_rechart, BR5_reading_A_conformal_B_not, BR6_curvature_sign_is_side_of_line,
              BR7_two_observers, BR8_focus_loop_holonomy, BR9_lens_antipode):
        f()
    for k, v in OUT.items():
        print(f'{k}: PASS  {v}')
    print('ALL PASS')
