"""P2 (gaze loop) proof + data check. 11-09-2026.
Run: /opt/miniconda3/bin/python3 p2-proof-and-data_v1.0_11-09-2026.py

PRE-REGISTERED (written before any literature search, copied verbatim from the scratch pre-registration):
  Prediction (sphere reading): head-fixed gaze traced once around a closed circle of angular radius theta about a start
  direction returns with the eye/scene frame turned about the start direction by 2*pi*(1-cos theta) (21.71 deg at 20 deg).
  KILL (eye torsion): published 3D eye-position data for closed circular/loop gaze paths show net torsion after one loop
    below 25% of 2*pi*(1-cos theta) (< 5.4 deg at 20 deg), or torsion that does not accumulate loop over loop.
  KILL (perception): published perceived-orientation data after a loop show no tilt >= 25% of the prediction.
  ALIVE: net torsion or perceived tilt >= 50% of prediction, scaling with 2*pi*(1-cos theta). 25-50%: inconclusive.
  Hyperbolic reading (round 3): magnitude 2*pi*(cosh r - 1), opposite sense. Same thresholds on |torsion|.
"""
from mpmath import mp, mpf, cos, sin, tan, atan, acos, cosh, pi, sqrt, degrees, radians, matrix, eye, quad, norm
import sympy as sp

mp.dps = 40
OUT = {}


def rot(axis, ang):
    n = sqrt(sum(c * c for c in axis)); k = [c / n for c in axis]
    K = matrix([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return eye(3) + sin(ang) * K + (1 - cos(ang)) * K * K


def minimal(u, v):  # the v6 re-chart: turn u to v about u x v (no twist about the line of sight)
    cr = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
    s = sqrt(sum(c * c for c in cr))
    return eye(3) if s == 0 else rot(cr, acos(max(min(sum(a*b for a, b in zip(u, v)), 1), -1)))


def gaze(rho, phi):  # direction at eccentricity rho, meridian phi, primary = +z
    return [sin(rho) * cos(phi), sin(rho) * sin(phi), cos(rho)]


def twist_about(M, axis):  # signed rotation angle of M about a unit axis it fixes
    a = matrix(axis); assert norm(M * a - a) < mpf(10) ** -20
    t = [1, 0, 0] if abs(axis[0]) < 0.9 else [0, 1, 0]
    e1 = matrix([t[i] - sum(t[j]*axis[j] for j in range(3)) * axis[i] for i in range(3)]); e1 /= norm(e1)
    e2 = matrix([axis[1]*e1[2]-axis[2]*e1[1], axis[2]*e1[0]-axis[0]*e1[2], axis[0]*e1[1]-axis[1]*e1[0]])
    m = M * e1
    return mp.atan2(sum(m[i]*e2[i] for i in range(3)), sum(m[i]*e1[i] for i in range(3)))


# ---------- 1. the number itself: five spellings of one value ----------
th = radians(20)
P2 = degrees(2 * pi * (1 - cos(th)))
for Q in (7, 13, 1729, mpf('2001.5')):
    l = Q * sin(th / 2)                      # chord distance from focus on a sphere of diameter Q
    n = l * l / Q                            # height (Theorem 7.4)
    F = n / (Q - n); Om = (Q - n) / Q
    for v in (4*pi*sin(th/2)**2, 4*pi*(l/Q)**2, 4*pi*(1-Om), 4*pi*F/(1+F), 4*pi*n/Q):
        assert abs(degrees(v) - P2) < mpf(10) ** -30
OUT['1'] = 'P2 = 360(1-cos20) = %.6f deg; = 4pi sin^2(th/2) = 4pi(l/Q)^2 = 4pi(1-Omega_P) = 4piF/(1+F), Q-free' % P2
assert abs(P2 - mpf('21.71065651707298')) < mpf(10) ** -13

# ---------- 2. the model's chain of minimal re-charts around a circle = enclosed solid angle (parallel transport) ----------
rows = []
for deg_ in (5, 10, 20, 40, 80):
    r = radians(deg_); N = 1500
    M = eye(3)
    pts = [gaze(r, 2 * pi * k / N) for k in range(N + 1)]   # CCW seen from outside (+z)
    for k in range(N):
        M = minimal(pts[k], pts[k + 1]) * M
    tw = twist_about(M, pts[0])
    exact = 2 * pi * (1 - cos(r))
    d = (tw - exact + pi) % (2 * pi) - pi                      # compare mod 2pi (a twist is an angle)
    assert abs(d) < mpf(10) ** -5, (deg_, tw, exact)  # discretization error O(1/N)
    rows.append((deg_, round(float(degrees(exact + d)), 4), round(float(degrees(exact)), 4)))
OUT['2'] = 'minimal re-chart chain, CCW circle, net twist (deg) vs 2pi(1-cos r): ' + str(rows) + \
           ' ; sign + = same sense as the loop'

# ---------- 3. Listing's law: orientation is a function of gaze alone -> zero net torsion on ANY closed loop ----------
p = [0, 0, 1]
def listing(g): return minimal(p, g)
for deg_ in (5, 20, 40):
    r = radians(deg_)
    M_end = listing(gaze(r, 2 * pi)); M_start = listing(gaze(r, 0))
    assert norm(M_end - M_start) < mpf(10) ** -30
OUT['3'] = 'Listing: closed loop returns orientation exactly (0 net torsion, any size). Model chain != Listing.'

# ---------- 4. Listing "false torsion" (vs Fick gimbal) at a tertiary position = solid angle of a right triangle ----------
for a_deg, e_deg in ((10, 10), (14, 14), (20, 15), (30, 30)):
    a, e = radians(a_deg), radians(e_deg)
    R_fick = rot([0, 1, 0], a)                               # horizontal turn about the head vertical (here y)
    g1 = list(R_fick * matrix(p))
    R_fick = rot(list(R_fick * matrix([1, 0, 0])), -e) * R_fick   # vertical turn about the eye's own horizontal axis
    g = list(R_fick * matrix(p))
    R_list = listing(g)
    psi = twist_about(R_list.T * R_fick, p)                  # Fick minus Listing, about primary
    E = 2 * atan(tan(a / 2) * tan(e / 2))                    # spherical excess of the right triangle (p, g1, g)
    assert abs(abs(psi) - E) < mpf(10) ** -25, (a_deg, e_deg, psi, E)
OUT['4'] = 'false torsion (Fick vs Listing) = 2 atan(tan(a/2)tan(e/2)) = enclosed solid angle of triangle; ' \
           '(14,14) deg -> %.3f deg' % float(degrees(2 * atan(tan(radians(7)) ** 2)))

# ---------- 5. the mirror line IS Listing's coordinate: F = |Rodrigues vector|^2, Omega_P = q0^2 ----------
n, Q, rho = sp.symbols('n Q rho', positive=True)
F_ = n / (Q - n)
sub = {n: Q * sp.sin(rho / 2) ** 2}
assert sp.simplify(F_.subs(sub) - sp.tan(rho / 2) ** 2) == 0               # |r|^2, r = tan(rho/2)*axis
assert sp.simplify(((Q - n) / Q).subs(sub) - sp.cos(rho / 2) ** 2) == 0    # q0^2 of the Listing quaternion
OUT['5'] = 'exact: with n/Q = sin^2(rho/2): F(n) = tan^2(rho/2) = |Listing rotation vector|^2, Omega_P = cos^2(rho/2) = q0^2'

# ---------- 6. hyperbolic reading (round 3): same loop read with r = 20 deg as rapidity ----------
r = radians(20)
H = degrees(2 * pi * (cosh(r) - 1))
OUT['6'] = 'hyperbolic: 2pi(cosh r - 1) = %.4f deg, opposite sense; |sphere - hyp| = %.4f deg' % (H, H - P2)

# ---------- 7. DATA ----------
# Ferman, Collewijn & Van den Berg (1987), thesis Ferman (Erasmus, repub.eur.nl/pub/40248), Table 4: mean torsion (deg)
# at 4 tertiary positions on a 20 deg circle about primary, CW vs CCW pursuit, 4 conditions. Text: CCW - CW pooled =
# 1.79 +/- 0.61 deg; "reproducibility of torsion ... from cycle to cycle was very good" (no accumulation).
ferman = {  # condition: (CCW column, CW column), positions nasal-up, temp-up, temp-down, nasal-down
    '16/s':    ((-1.5030, 6.2878, 0.3073, 3.4388), (-2.7989, 4.2961, -1.5604, 1.3077)),
    '8/s':     ((-0.9332, 6.0384, 0.0041, 3.2271), (-2.5857, 3.9939, -2.2263, 0.7006)),
    '16/s+bg': ((-1.3337, 6.2503, 0.8591, 3.7847), (-1.9189, 4.8718, -1.6937, 1.9079)),
    '8/s+bg':  ((-1.6266, 5.8829, -0.1323, 3.7121), (-2.0277, 4.0266, -2.2118, 1.5881)),
}
diffs = [c - w for ccw, cw in ferman.values() for c, w in zip(ccw, cw)]
assert all(d > 0 for d in diffs)                     # thesis: CCW always more positive
mean = sum(diffs) / len(diffs); sd = (sum((d - mean) ** 2 for d in diffs) / (len(diffs) - 1)) ** 0.5
assert abs(mean - 1.79) < 0.02 and abs(sd - 0.61) < 0.05, (mean, sd)   # our OCR transcription matches their pooled stat
pred_split = 2 * float(P2)                            # CCW-CW split the model predicts after ONE loop (grows per loop)
frac = mean / pred_split
assert frac < 0.25                                    # pre-registered KILL threshold
OUT['7a'] = 'Ferman 20deg circle: CCW-CW = %.3f +/- %.3f deg (n=16) vs model %.2f deg after 1 loop -> %.1f%% ; ' \
            'no loop-over-loop growth reported -> KILL (eye)' % (mean, sd, pred_split, 100 * frac)

# Hess & Thomassen 2014 PLoS One 9:e95234: elliptic pursuit, semi-axes 20 x {15,10,5} deg about straight ahead;
# torsion amplitude 0.6 +/- 0.85 (hor), 0.8 +/- 0.7 deg (vert); torsional velocity ~ +/-1 deg/s.
def ellipse_solid_angle(A, B):  # check: A = B reduces to the circle law
    A, B = radians(A), radians(B)
    # point (A cos t, B sin t) in angular coordinates about straight ahead: eccentricity rho(t), polar angle psi(t),
    # d psi/dt = AB/rho^2; enclosed solid angle = integral (1 - cos rho) d psi
    def integrand(t):
        r2 = (A * cos(t)) ** 2 + (B * sin(t)) ** 2
        return (1 - cos(sqrt(r2))) * A * B / r2
    return quad(integrand, [0, pi / 2, pi, 3 * pi / 2, 2 * pi])
assert abs(ellipse_solid_angle(20, 20) - 2 * pi * (1 - cos(radians(20)))) < mpf(10) ** -25
he = []
for b in (15, 10, 5):
    pred = float(degrees(ellipse_solid_angle(20, b)))
    he.append((b, round(pred, 2), round(0.8 / pred * 100, 1)))
    assert 0.8 / pred < 0.25
OUT['7b'] = 'Hess&Thomassen ellipses 20x(b): (b, model deg/loop, measured 0.8 deg as %%) = %s -> KILL (eye)' % he

if __name__ == '__main__':
    for k, v in OUT.items():
        print(k, '|', v)
    print('ALL ASSERTS PASSED')
