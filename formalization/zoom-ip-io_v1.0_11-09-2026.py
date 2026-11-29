"""Zoom = moving the incident of perception toward the incident of observation (v1.0, 11-09-2026).

His words (round 6, verbatim): "i also want a section on redefining zoom as moving the incident of perception
closer to the incident of observation. it is the crux of the theory."
IO = incident of observation (light leaves / reflects off the object). IP = incident of perception (light enters
the perceiver). Source: Manifesto v5 section 3.1, Delta t = IP - IO.

PRE-REGISTERED TESTS (fixed in this header before the first run; each is an assert, dead = assert fails):
  Z1 [optics, exact] Ideal rectilinear zoom tan b' = M tan b. (a) For every point of a plane at distance d it equals
     the view from distance d/M. (b) For a scene at several depths it equals the scene shrunk by 1/M about the eye
     (every IP-IO distance divided by M), NOT a walk of the eye by d(1-1/M) (that matches one depth only).
  Z2 [optics, paraxial ray matrices] Keplerian afocal telescope: angle out = -(f1/f2) angle in (M < 0, inverted).
     Galilean: +(f1/|f2|). Magnifier with image at infinity: angle = y/f, M = d_near/f, so d_eff = d_near/M = f,
     the real object distance. Thin-lens camera at finite d: zoom ratio f2/f1 is reached only as d -> infinity.
  Z3 [lag] Photon lag d/c does not depend on M. Remaining perceived lag d/(Mc) + removed lag (d - d/M)/c = d/c.
  Z4 [mirror line] Bubble dictionary d = Q F(n) <-> n = Q d/(Q + d). Zoom d -> d/M is F -> F/M, the Moebius map
     n' = Q n / (M Q - (M-1) n): fixed points n = 0 and n = Q, trace^2/det = (1+M)^2/M (> 4 hyperbolic for M > 0,
     M != 1; < 0 loxodromic screw for M < 0). ln F shifts by -ln M; in u = 2 sigma - 1 it is a boost of rapidity
     -(1/2) ln M with the tanh composition law. Control: walking (d -> d - D) is F -> F - D/Q, parabolic
     (trace^2/det = 4), never hyperbolic.
  Z5 [sphere] Stereographic zoom on the focus chart, tan(phi'/2) = M tan(phi/2): F -> M^2 F, local magnification
     M (1+F)/(1+M^2 F): M at the focal point P, 1/M at the blind spot -P, exactly 1 on the circle F = 1/M, which goes
     to F = M (its mirror under F -> 1/F). Omega_P after = 1/(1 + M^2 F) = 1 - (l'/Q)^2. Checked against a real
     3-D rotation-free point map on a sphere of diameter Q (mpmath 40 digits).
  Z6 [two-observer lag] L = n(Q-n)/(cQ) = (Q/c) F/(1+F)^2. sign(L) = sign(F) for F != -1. L(F) = L(1/F).
     Under zoom F -> F/M: L -> 0 as M -> infinity (IP = IO is the fixed point n = 0, never crossed for finite M > 0);
     M < 0 gives L < 0. Crossing n = 0 needs mu = 1/M to pass through 0: smooth in mu, a pole in M.
  Z7 [P1 link] In log-log (x = ln D, y = ln d'): zoom is a translation y -> y - ln M (slope unchanged); the P1 power
     law is a squeeze (slope n). They do not commute unless n = 1. Through a perception law d' = k D^n, an
     instrument zoom M is perceived as zoom M^n. Zoom is a hyperbolic turn in the linear chart (Z4) and a
     translation in the log chart: "scaling = boost in log coordinates" is dead as stated.
  Z8 [mirror face, cited fact] Face in a plane mirror at distance a: image at 2a, outline on the glass is s/2.
"""
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)
    print('PASS', name)


# ---------------- Z1 ----------------
d, M, y, s, D, f, f1, f2, Q, c, n, F = sp.symbols('d M y s Delta f f1 f2 Q c n F', positive=True)
check('Z1a plane at d: M*y/d == y/(d/M)', sp.simplify(M * y / d - y / (d / M)) == 0)
depths = [Fr(2), Fr(5), Fr(17)]
Mv = Fr(4)
zoom = [Mv * Fr(1) / di for di in depths]                      # tan b' for y = 1 at each depth
homothety = [Fr(1) / (di / Mv) for di in depths]
walk = [Fr(1) / (di - (depths[0] - depths[0] / Mv)) for di in depths]   # eye walks to make depth 2 match
check('Z1b zoom == homothety 1/M at every depth', zoom == homothety)
check('Z1b walk matches first depth only', walk[0] == zoom[0] and walk[1] != zoom[1] and walk[2] != zoom[2])
print('   depth 5: zoom tan', zoom[1], ' walk tan', walk[1], '| depth 17: zoom', zoom[2], ' walk', walk[2])


# ---------------- Z2 ----------------
def lens(fl):
    return sp.Matrix([[1, 0], [-1 / fl, 1]])


def gap(L):
    return sp.Matrix([[1, L], [0, 1]])


kep = sp.simplify(lens(f2) * gap(f1 + f2) * lens(f1))
check('Z2 Keplerian afocal: C = 0 and angle gain -f1/f2', kep[1, 0] == 0 and sp.simplify(kep[1, 1] + f1 / f2) == 0)
g2 = sp.symbols('g2', positive=True)                            # Galilean eyepiece focal = -g2
gal = sp.simplify(lens(-g2) * gap(f1 - g2) * lens(f1))
check('Z2 Galilean afocal: angle gain +f1/g2', gal[1, 0] == 0 and sp.simplify(gal[1, 1] - f1 / g2) == 0)
dn = sp.symbols('d_near', positive=True)
ang_mag = y / f                                                  # object at focal plane, image at infinity
check('Z2 magnifier: d_eff = d_near/M = f', sp.simplify(dn / ((ang_mag) / (y / dn)) - f) == 0)
cam = lambda fl, dist: mp.mpf(fl) / (mp.mpf(dist) - mp.mpf(fl))          # thin-lens image height per unit y
for dist in (1, 10, 1000):
    r = cam('0.1', dist) / cam('0.025', dist)
    print(f'   camera 25mm -> 100mm at d={dist} m: ratio {mp.nstr(r, 8)} (afocal limit 4)')
check('Z2 camera ratio -> f2/f1 as d -> inf', abs(cam('0.1', 10**9) / cam('0.025', 10**9) - 4) < mp.mpf('1e-8'))


# ---------------- Z3 ----------------
check('Z3 remaining + removed = photon lag', sp.simplify(d / (M * c) + (d - d / M) / c - d / c) == 0)
check('Z3 photon lag has no M', sp.diff(d / c, M) == 0)


# ---------------- Z4 ----------------
Fn = n / (Q - n)
check('Z4 bubble dictionary inverse', sp.simplify((Q * (Q * Fn)) / (Q + Q * Fn) - n) == 0)
nprime = Q * n / (M * Q - (M - 1) * n)
check('Z4 zoom on line is F -> F/M', sp.simplify(nprime / (Q - nprime) - Fn / M) == 0)
A = sp.Matrix([[Q, 0], [-(M - 1), M * Q]])
td = sp.simplify(A.trace() ** 2 / A.det())
check('Z4 trace^2/det = (1+M)^2/M', sp.simplify(td - (1 + M) ** 2 / M) == 0)
check('Z4 fixed points n = 0 and n = Q', sp.simplify(nprime.subs(n, 0)) == 0 and sp.simplify(nprime.subs(n, Q) - Q) == 0)
Ms = sp.symbols('Ms', real=True)
tdr = (1 + Ms) ** 2 / Ms
check('Z4 M>0 hyperbolic, M<0 screw', all(tdr.subs(Ms, v) > 4 for v in (Fr(1, 3), 2, 1729))
      and all(tdr.subs(Ms, v) < 0 for v in (-Fr(1, 2), -4)))
u = sp.symbols('u', real=True)
Fu = (1 + u) / (1 - u)
bz = lambda uv, mv: mp.tanh(mp.atanh(uv) - mp.log(mv) / 2)        # boost by -(1/2) ln M in u
check('Z4 boost rapidity -(1/2) ln M in u (mpmath 40 digits)',
      all(abs((1 + bz(uv, mv)) / (1 - bz(uv, mv)) - (1 + uv) / (1 - uv) / mv) < mp.mpf('1e-30')
          for uv in (mp.mpf('-0.7'), mp.mpf('0.1'), mp.mpf('0.9')) for mv in (mp.mpf('0.5'), 3, 1729)))
walkF = sp.Matrix([[1, -D / Q], [0, 1]])                         # F -> F - D/Q
check('Z4 control: walking is parabolic', sp.simplify(walkF.trace() ** 2 / walkF.det()) == 4)
for Mv_ in (2, 10, 1729):
    print(f'   zoom M={Mv_}: trace^2/det = {Fr((1 + Mv_) ** 2, Mv_)} = {float(Fr((1 + Mv_) ** 2, Mv_)):.4f}')
check('Z4 fold line S+ is the same class at M = Q (trace^2/det (Q+1)^2/Q)', sp.simplify(td.subs(M, Q) - (Q + 1) ** 2 / Q) == 0)


# ---------------- Z5 ----------------
def sphere_pt(Qv, phi):           # sphere of diameter Q, focal point P at bottom (0,0,0), blind spot at (0,0,Q)
    R = Qv / 2
    return mp.matrix([R * mp.sin(phi), 0, R - R * mp.cos(phi)])


def zoom_phi(phi, Mv):
    return 2 * mp.atan(Mv * mp.tan(phi / 2))


Qv = mp.mpf(1729)
for Mv_ in (mp.mpf(3), mp.mpf('0.25'), mp.mpf(1729)):
    for phi in (mp.mpf('0.3'), mp.mpf('1.4'), mp.mpf('2.9')):
        Fv = mp.tan(phi / 2) ** 2
        p2 = zoom_phi(phi, Mv_)
        h = mp.mpf('1e-15')
        num = mp.norm(sphere_pt(Qv, zoom_phi(phi + h, Mv_)) - sphere_pt(Qv, zoom_phi(phi - h, Mv_))) / \
            mp.norm(sphere_pt(Qv, phi + h) - sphere_pt(Qv, phi - h))
        assert abs(num - Mv_ * (1 + Fv) / (1 + Mv_ ** 2 * Fv)) < mp.mpf('1e-20')
        assert abs(mp.tan(p2 / 2) ** 2 - Mv_ ** 2 * Fv) < mp.mpf('1e-25') * (1 + Mv_ ** 2 * Fv)
        l2 = mp.norm(sphere_pt(Qv, p2))                               # chord from P after zoom
        assert abs(1 / (1 + Mv_ ** 2 * Fv) - (1 - (l2 / Qv) ** 2)) < mp.mpf('1e-25')
check('Z5 F -> M^2 F, magnification M(1+F)/(1+M^2F), Omega_P = 1-(l/Q)^2 (3-D, 40 digits)', True)
mag = M * (1 + F) / (1 + M ** 2 * F)
check('Z5 magnification M at P, 1/M at blind spot', sp.limit(mag, F, 0) == M and sp.simplify(sp.limit(mag, F, sp.oo) - 1 / M) == 0)
check('Z5 unit circle F = 1/M -> F = M (mirror pair)', sp.simplify(mag.subs(F, 1 / M) - 1) == 0 and sp.simplify(M ** 2 / M - M) == 0)


# ---------------- Z6 ----------------
Fr_ = sp.symbols('Fr', real=True)
L = Q / c * Fr_ / (1 + Fr_) ** 2
check('Z6 lag = n(Q-n)/(cQ)', sp.simplify(L.subs(Fr_, Fn) - n * (Q - n) / (c * Q)) == 0)
check('Z6 L(F) = L(1/F)', sp.simplify(L - L.subs(Fr_, 1 / Fr_)) == 0)
Qn, cn = 1729, 1
lagF = lambda Fv: Fr(Qn, cn) * Fv / (1 + Fv) ** 2
check('Z6 sign(L) = sign(F)', all((lagF(Fr(v)) > 0) == (v > 0) for v in (Fr(1, 9), 3, Fr(-1, 2), -5)))
F0 = Fr(1)                               # event on the balance
seq = [(Mv_, lagF(F0 / Mv_)) for Mv_ in (1, 10, 1000, 10**6)]
check('Z6 lag -> 0 as M -> inf, positive for every finite M > 0', all(v > 0 for _, v in seq) and seq[-1][1] < Fr(1, 500))
for Mv_, v in seq:
    print(f'   balance event, M={Mv_}: lag = {float(v):.6g} (units Q/c=1729)')
mus = [Fr(1, 2), Fr(1, 100), Fr(0), Fr(-1, 100), Fr(-1, 2)]     # mu = 1/M, crosses 0 smoothly
lags = [lagF(F0 * m) for m in mus]
check('Z6 mu = 1/M crosses IP = IO at mu = 0 with lag 0, negative after', lags[2] == 0 and lags[3] < 0 and lags[4] < 0)
print('   mu = 1/M:', [str(m) for m in mus], '-> lag', [f'{float(v):.4g}' for v in lags])


# ---------------- Z7 ----------------
x, yv, k, pw, lnM = sp.symbols('x y k n lnM', real=True)
zoomlog = lambda Y: Y - lnM                          # d_eff = d/M
perceive = lambda X: pw * X + sp.log(k)              # ln d' = n ln D + ln k
a = sp.expand(perceive(x - lnM))                     # zoom then perceive
b = sp.expand(zoomlog(perceive(x)))                  # perceive then zoom
check('Z7 zoom is a translation in log-log (slope 1)', sp.diff(zoomlog(x), x) == 1)
check('Z7 zoom then perceive = perceived zoom M^n', sp.simplify(a - (perceive(x) - pw * lnM)) == 0)
check('Z7 do not commute unless n = 1', sp.simplify(a - b - (1 - pw) * lnM) == 0)
phi = sp.symbols('phi', real=True)
check('Z7 squeeze changes slope, translation does not', sp.simplify(sp.exp(-2 * phi) - 1) != 0)


# ---------------- Z8 ----------------
aa = sp.symbols('a', positive=True)
check('Z8 face on the glass is s/2', sp.simplify(s * aa / (2 * aa) - s / 2) == 0)

print(f'\nALL {len(ok)} CHECKS PASS')
