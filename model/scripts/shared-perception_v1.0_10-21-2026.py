"""Section 11: SHARED PERCEPTION (two and three perceivers). Checks every claim in
model/sections/section-11-shared-perception_v1.0_10-21-2026.md. Light only. Q is free.

Perceiver i: location a_i (complex), facing u_i (|u|=1), horizon Q_i.
Two-mirror map in a common coordinate: M_i(z) = a_i + u_i * S((z-a_i)/u_i), S(n) = n/(Q_i - n).
Fixed points p_i = a_i (multiplier 1/Q_i) and q_i = a_i + (Q_i-1) u_i (multiplier Q_i).
Perception time chart of perceiver i (sections 6-7): tau_i = t + |x-a_i|^2/(c Q_i).
"""
import numpy as np, sympy as sp
from scipy.optimize import brentq, fsolve
rng = np.random.default_rng(1729)
FAIL = []
def check(name, ok):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    if not ok: FAIL.append(name)

def mat(a, u, Q):                      # 2x2 matrix of M_i
    C = np.array([[u, a], [0, 1]], complex)
    return C @ np.array([[1, 0], [-1, Q]], complex) @ np.linalg.inv(C)
def mob(m, z): return (m[0, 0]*z + m[0, 1])/(m[1, 0]*z + m[1, 1])
def sigma(m): return np.trace(m)**2/np.linalg.det(m)
def chi(p1, q1, p2, q2): return (p2-p1)*(q2-q1)/((q1-p1)*(q2-p2))
def sig_formula(Q1, Q2, x): return (Q1+Q2+(Q1-1)*(Q2-1)*x)**2/(Q1*Q2)
def klass(s, tol=1e-9):
    if abs(s.imag) > tol*max(1, abs(s)) or s.real < -tol: return "loxodromic"
    s = s.real
    return "parabolic" if abs(s-4) < tol*4 else ("elliptic" if s < 4 else "hyperbolic")

print("=== 1. TWO PERCEIVERS: compose A with B^-1 ===")
# 1a exact symbolic: sigma depends only on Q1, Q2 and the cross-ratio chi of the four dipole ends
Q1, Q2, b, u = sp.symbols('Q1 Q2 b u')
S = lambda Q: sp.Matrix([[1, 0], [-1, Q]]); C = sp.Matrix([[u, b], [0, 1]])
MA, MB = S(Q1), C*S(Q2)*C.inv()
sg = lambda X: X.trace()**2/X.det()
X = MA*MB.inv()
p1, q1, p2, q2 = 0, Q1-1, b, b+(Q2-1)*u
chi_s = (p2-p1)*(q2-q1)/((q1-p1)*(q2-p2))
check("sigma(A B^-1) = [Q1+Q2+(Q1-1)(Q2-1)chi]^2/(Q1 Q2)  (exact, any b, u, Q1, Q2)",
      sp.simplify(sg(X) - (Q1+Q2+(Q1-1)*(Q2-1)*chi_s)**2/(Q1*Q2)) == 0)
check("B A^-1 = (A B^-1)^-1 and A^-1 B is conjugate: all four orderings share sigma (exact)",
      sp.simplify(sg(MB*MA.inv()) - sg(X)) == 0 and sp.simplify(sg(MA.inv()*MB) - sg(X)) == 0)
# 1b the matrices are the maps; fixed points and multipliers
ok = True
for _ in range(50):
    a, uu, Q = complex(*rng.normal(size=2)*20), np.exp(1j*rng.uniform(0, 2*np.pi)), rng.uniform(3, 200)
    z = complex(*rng.normal(size=2)*30); n = (z-a)/uu
    m = mat(a, uu, Q); q = a+(Q-1)*uu
    ok &= abs(mob(m, z) - (a+uu*n/(Q-n))) < 1e-8*abs(z)+1e-8 and abs(mob(m, a)-a) < 1e-9 and abs(mob(m, q)-q) < 1e-6*abs(q)
    h = 1e-6; ok &= abs((mob(m, a+h)-a)/h - 1/Q) < 1e-4 and abs((mob(m, q+h)-q)/h - Q) < 1e-3*Q
check("M_i(z) = a + u S((z-a)/u): fixed points a (mult 1/Q) and a+(Q-1)u (mult Q), 50 random perceivers", ok)
# 1c numeric: formula vs direct composition for random planar pairs; loxodromic iff ends not concyclic
ok, nlox = True, 0
for _ in range(2000):
    QA, QB = rng.uniform(2, 300, 2); aB = complex(*rng.normal(size=2)*QA); uB = np.exp(1j*rng.uniform(0, 2*np.pi))
    s_dir = sigma(mat(0, 1, QA) @ np.linalg.inv(mat(aB, uB, QB)))
    x = chi(0, QA-1, aB, aB+(QB-1)*uB)
    ok &= abs(s_dir - sig_formula(QA, QB, x)) < 1e-7*abs(s_dir)
    nlox += klass(s_dir) == "loxodromic"
check(f"2000 random planar pairs: formula matches direct composition", ok)
check(f"generic planar placement (four ends not on one circle/line) is loxodromic: {nlox}/2000", nlox == 2000)
# 1d nu = 1 - 2 chi is the hyperbolic-geometry relation of the two dipole axes (half-plane picture, real ends)
def axes_relation(p1, q1, p2, q2):     # send p1->0, q1->inf; B's ends land at r1, r2
    f = lambda z: (z-p1)/(z-q1)
    r1, r2 = sorted([f(p2), f(q2)])
    if r1 > 0 or r2 < 0:  # same sign: disjoint axes, cosh(dist) = |r1+r2|/|r2-r1|
        return "disjoint", abs(r1+r2)/abs(r2-r1)
    return "crossing", (r1+r2)/(r2-r1)   # cos(angle)
ok = True
for _ in range(2000):
    e = rng.normal(size=4)*30
    if min(abs(e[i]-e[j]) for i in range(4) for j in range(i)) < 0.5: continue
    kind, val = axes_relation(*e); nu = 1-2*chi(*e)
    ok &= (kind == "disjoint" and abs(abs(nu)-val) < 1e-7*val) or (kind == "crossing" and abs(abs(nu)-abs(val)) < 1e-7)
check("nu = 1-2chi: |nu| = cosh(distance) between disjoint dipole axes, = |cos(angle)| for crossing axes", ok)
# 1e classification bands (real chi): elliptic iff nu in (nu_lo, nu_hi); nu_lo >= 1 (= 1 iff Q1 = Q2)
def bands(QA, QB):
    L = (QA-1)*(QB-1); r = np.sqrt(QA*QB)
    return ((r-1)**2+(np.sqrt(QA)-np.sqrt(QB))**2)/L, ((r+1)**2+(np.sqrt(QA)+np.sqrt(QB))**2)/L, (QA+1)*(QB+1)/L
ok = True
for QA, QB in [(30, 30), (30, 7), (1729, 1729), (13, 19), (2, 91)]:
    lo, hi, inv = bands(QA, QB)
    nus = np.linspace(-5, 5, 20001)
    s = np.array([sig_formula(QA, QB, (1-n)/2) for n in nus])
    ell = nus[s < 4 - 1e-12]
    ok &= abs(ell.min()-lo) < 1e-3 and abs(ell.max()-hi) < 1e-3 and abs(sig_formula(QA, QB, (1-inv)/2)) < 1e-12
    ok &= lo >= 1 - 1e-12 and (abs(lo-1) < 1e-12) == (QA == QB)
    print(f"   Q1={QA:5} Q2={QB:5}: elliptic band nu in ({lo:.4f}, {hi:.4f}); half-turn (sigma=0) at nu={inv:.4f}")
check("elliptic only for disjoint axes (nu>1) in a band; parabolic at its edges; half-turn at nu=(Q1+1)(Q2+1)/((Q1-1)(Q2-1))", ok)

# 1f collinear configurations as functions of separation (all on one line, real chi)
print("   collinear, equal Q: back-to-back with location gap x (B at -x facing -):")
ok = True
for Q in (7, 30, 1729):
    xs = np.linspace(0, 6, 6001)[1:]
    cls = [klass(sigma(mat(0, 1, Q) @ np.linalg.inv(mat(-x, -1, Q)))) for x in xs]
    xe = xs[np.array(cls) == "elliptic"]
    ok &= abs(xe.min()) < 2e-3 and abs(xe.max()-2) < 2e-3
    trn = lambda m: (np.trace(m)/np.sqrt(np.linalg.det(m))).real      # normalized trace; half-turn where it is 0
    x0 = brentq(lambda x: trn(mat(0, 1, Q) @ np.linalg.inv(mat(-x, -1, Q))), 1e-6, 1.999)
    print(f"     Q={Q:5}: elliptic for 0 < x < {xe.max():.3f}, parabolic at x=2, half-turn at x={x0:.4f}, hyperbolic beyond")
check("equal Q back-to-back: elliptic iff 0 < x < 2 (two steps), independent of Q", ok)
ok, ok2, ok3 = True, True, True
for Q in (7, 30):
    ok &= klass(sigma(mat(0, 1, Q) @ np.linalg.inv(mat(0, 1j, Q)))) == "parabolic"      # same place, turned 90 deg
    ok &= np.allclose(mat(0, 1, Q) @ np.linalg.inv(mat(0, 1, Q)), np.eye(2))            # same dipole
    ok2 &= all(klass(sigma(mat(0, 1, Q) @ np.linalg.inv(mat(s, 1, Q)))) == "hyperbolic" for s in np.linspace(0.1, 5*Q, 300))
    ok2 &= all(klass(sigma(mat(0, 1, Q) @ np.linalg.inv(mat(s, -1, Q)))) == "hyperbolic" for s in np.linspace(0.1, 2*Q-2.01, 300))
    # facing each other with the far (Q-1) ends crossed past each other by a gap y: same law as back-to-back
    for y, want in [(0.5, "elliptic"), (1.9, "elliptic"), (2.5, "hyperbolic"), (10, "hyperbolic")]:
        ok3 &= klass(sigma(mat(0, 1, Q) @ np.linalg.inv(mat(2*Q-2+y, -1, Q)))) == want
ok &= klass(sigma(mat(0, 1, 30) @ np.linalg.inv(mat(0, 1j, 7)))) == "hyperbolic"
check("same place equal Q: parabolic if facing differs, identity if same; unequal Q same place: hyperbolic", ok)
check("equal Q in tandem (same facing, any gap) and facing each other with overlapping dipoles: always hyperbolic", ok2)
check("equal Q facing each other, far ends passed by gap y: elliptic iff 0 < y < 2 (mirror image of back-to-back)", ok3)
# nested tandem, unequal Q: Q1=30, Q2=7, B ahead by s, inside A's dipole
QA, QB = 30, 7; ss = np.linspace(0.001, 30, 30000)
cl = np.array([klass(sigma(mat(0, 1, QA) @ np.linalg.inv(mat(s, 1, QB)))) for s in ss])
edges = ss[1:][cl[1:] != cl[:-1]]
pred = np.sort(np.concatenate([np.roots([1, -(QA-QB), (np.sqrt(QA)-np.sqrt(QB))**2]), np.roots([1, -(QA-QB), (np.sqrt(QA)+np.sqrt(QB))**2])]).real)
check(f"Q1=30,Q2=7 tandem: type changes at s={np.round(edges,3)} = roots of s(23-s)=(sqrt30 -/+ sqrt7)^2 {np.round(pred,3)}",
      len(edges) == 4 and np.allclose(edges, pred, atol=2e-3))

# 1g THE SHARED MIRROR: for non-crossing collinear dipoles there is one circle that is a mirror of BOTH perceivers.
# Then A = I_a I_M, B = I_b I_M, so A B^-1 = I_a I_b: type = how the two remaining mirrors sit.
def inv_c(z, c, r): return c + r*r/np.conj(z-c)
def apol(p, q, lam):    # Apollonius circle |z-p|/|z-q| = lam (real p, q)
    return (p-lam**2*q)/(1-lam**2), lam*abs(p-q)/abs(1-lam**2)
def shared_mirror_type(QA, pA, uA, QB, pB, uB):
    qA, qB = pA+(QA-1)*uA, pB+(QB-1)*uB
    cM = (pA*qA - pB*qB)/(pA+qA-pB-qB); r2 = (pA-cM)*(qA-cM)
    if r2 <= 0: return None
    rM = np.sqrt(r2); zM = cM + rM*1j
    la = abs(zM-pA)/abs(zM-qA)/np.sqrt(QA); lb = abs(zM-pB)/abs(zM-qB)/np.sqrt(QB)
    (ca, ra), (cb, rb) = apol(pA, qA, la), apol(pB, qB, lb)
    z = rng.normal(size=50)*QA + 1j*rng.normal(size=50)*QA
    mA, mB = mat(pA, uA, QA), mat(pB, uB, QB)
    good = np.allclose(inv_c(inv_c(z, cM, rM), ca, ra), mob(mA, z), rtol=1e-6, atol=1e-6) and \
           np.allclose(inv_c(inv_c(z, cM, rM), cb, rb), mob(mB, z), rtol=1e-6, atol=1e-6)
    d = abs(ca-cb)
    rel = "overlap" if abs(ra-rb) < d < ra+rb else ("touch" if min(abs(d-ra-rb), abs(d-abs(ra-rb))) < 1e-9*(ra+rb) else "apart")
    return good, rel, klass(sigma(mA @ np.linalg.inv(mB)))
ok, tally = True, {}
for _ in range(3000):
    QA, QB = rng.choice([7, 13, 19, 30, 91, 1729]), rng.choice([7, 13, 19, 30, 91, 1729])
    pB = rng.normal()*QA; uB = rng.choice([1, -1])
    r = shared_mirror_type(QA, 0.0, 1, QB, pB, uB)
    if r is None: continue
    good, rel, k = r
    ok &= good and {"overlap": "elliptic", "apart": "hyperbolic", "touch": "parabolic"}[rel] == k
    tally[rel] = tally.get(rel, 0)+1
check(f"shared mirror exists for every non-crossing collinear pair; A = I_a I_M, B = I_b I_M verified as maps; "
      f"remaining mirrors overlap->elliptic, apart->hyperbolic {tally}", ok)
QA = QB = 30
r2 = shared_mirror_type(QA, 0.0, 1, QB, -2.0, -1)
check(f"equal Q back-to-back at the x=2 boundary: remaining mirrors touch -> parabolic ({r2[1]}, {r2[2]})",
      r2[1] == "touch" and r2[2] == "parabolic")
# the original mirrors (lam = Q^-1/4, Q^+1/4) are one slide of the pair: any pair lam, lam*sqrt(Q) gives the same map
ok = True
for Q in (7, 30, 1729):
    z = rng.normal(size=40)*Q + 1j*rng.normal(size=40)*Q
    for t in (0.05, 0.3, Q**-0.25, 1.7):
        c1, r1 = apol(0.0, Q-1.0, t); c2, r2_ = apol(0.0, Q-1.0, t/np.sqrt(Q))
        ok &= np.allclose(inv_c(inv_c(z, c1, r1), c2, r2_), z/(Q-z), rtol=1e-6, atol=1e-6)
check("a perceiver's two mirrors slide along their own flow: any pair with ratio sqrt(Q) gives the same S+", ok)

print("\n=== 2. SHARED NOW: equal lag and equal assigned time ===")
c = 1.0
lag = lambda d, Q: d*(Q-d)/(c*Q)
d1, d2, QQ = sp.symbols('d1 d2 Q', positive=True)
check("equal Q: lag_A - lag_B = (d_A-d_B)(1-(d_A+d_B)/Q)/c  -> bisector  U  ellipsoid d_A+d_B = Q (exact)",
      sp.expand(lag(d1, QQ)-lag(d2, QQ) - (d1-d2)*(1-(d1+d2)/QQ)/c) == 0)
# unequal Q: zero set of F = lag_A - lag_B has no crossing points (grad F = 0 needs d_A=Q_A/2, d_B=Q_B/2, F=0 -> Q_A=Q_B)
QA_, QB_ = sp.symbols('QA QB', positive=True)
check("unequal Q: the bisector and ellipse reconnect (singular point needs Q_A/4 = Q_B/4)",
      sp.solve(sp.Eq(lag(QA_/2, QA_), lag(QB_/2, QB_)), QA_) == [QB_])
# equal assigned event time: tau_A = tau_B  <=>  d_A^2/Q_A = d_B^2/Q_B (Apollonius sphere, ratio sqrt(Q_A/Q_B));
# bowls at different clock times: d_A^2/Q_A - d_B^2/Q_B = k -> concentric spheres about (Q_B a - Q_A b)/(Q_B - Q_A)
ok = True
for QA, QB, a, bb in [(30, 60, np.zeros(3), np.array([10., 0, 0])), (7, 1729, np.array([1., 2, 3]), np.array([-4., 0, 5]))]:
    cen = (QB*a - QA*bb)/(QB-QA)
    for k in (-3., 0., 2.5):
        # radius from expanding the quadratic; sample points on that sphere and test
        A2 = 1/QA - 1/QB; const = a@a/QA - bb@bb/QB
        R2 = cen@cen - (const - k)/A2
        if R2 <= 0: continue
        v = rng.normal(size=(200, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; x = cen + np.sqrt(R2)*v
        val = np.sum((x-a)**2, 1)/QA - np.sum((x-bb)**2, 1)/QB
        ok &= np.allclose(val, k)
    x = cen + np.sqrt(cen@cen - const/A2)*v
    ok &= np.allclose(np.linalg.norm(x-a, axis=1)/np.linalg.norm(x-bb, axis=1), np.sqrt(QA/QB))
check("bowls coincide (same clock time) on the Apollonius sphere d_A/d_B = sqrt(Q_A/Q_B); "
      "at offset clock times on concentric spheres about (Q_B a - Q_A b)/(Q_B - Q_A)", ok)
# mutual perception: A sees B with lag s(Q_A-s)/(cQ_A), B sees A with s(Q_B-s)/(cQ_B): equal iff Q_A = Q_B
s_ = 10.0
print(f"   mutual lag at s=10: Q_A=30 sees B {lag(s_,30):.3f}, Q_B=60 sees A {lag(s_,60):.3f}; textbook 10 both ways")
ss_ = sp.symbols('s', positive=True)
check("mutual lags: lag_A - lag_B = s^2 (Q_A-Q_B)/(c Q_A Q_B), zero iff Q_A = Q_B (exact)",
      sp.simplify(lag(ss_, QA_) - lag(ss_, QB_) - ss_**2*(QA_-QB_)/(c*QA_*QB_)) == 0)
# triple shared-now points, equal Q, in the plane: all three lags equal
P = np.array([[0., 0], [12, 0], [3, 9]]); Q = 30.
G = lambda x: [lag(np.hypot(*(x-P[0])), Q)-lag(np.hypot(*(x-P[1])), Q), lag(np.hypot(*(x-P[1])), Q)-lag(np.hypot(*(x-P[2])), Q)]
roots = []
for x0 in np.array(np.meshgrid(np.linspace(-40, 50, 46), np.linspace(-40, 50, 46))).reshape(2, -1).T:
    r, info, ier, _ = fsolve(G, x0, full_output=True)
    if ier == 1 and np.abs(G(r)).max() < 1e-9 and not any(np.hypot(*(r-q)) < 1e-5 for q in roots): roots.append(r)
ds = [np.round([np.hypot(*(r-p)) for p in P], 2) for r in roots]
print(f"   three perceivers at {P.tolist()} (Q=30): {len(roots)} points in the plane where all three lags agree")
for r, d in zip(roots, ds): print(f"     x={np.round(r,2)}  distances {d}  lag {lag(d[0],Q):.3f}")
check("triple shared-now points exist beyond the circumcentre (textbook has only the circumcentre)", len(roots) > 1)

print("\n=== 3. THREE PERCEIVERS: compression of lag disagreement over random configurations ===")
D = np.array([5., 12, 24])
check("anchor: section 7 (5,12,24 at Q=30) compresses to 16%", round(np.ptp(lag(D, 30))/np.ptp(D), 2) == 0.16)
def study(N, Qgen, dgen):
    out = []
    for _ in range(N):
        Qs = Qgen(); d = dgen(Qs)
        out.append((np.ptp(lag(d, Qs))/np.ptp(d), Qs, d))
    return out
def report(name, res):
    r = np.array([x[0] for x in res])
    print(f"   {name}: median {np.median(r):.3f}, 10/90% {np.percentile(r,10):.3f}/{np.percentile(r,90):.3f}, "
          f"max {r.max():.3g}, NOT compressed (ratio>=1): {np.mean(r>=1):.1%}")
    return r
N = 20000
r1 = report("S1 equal Q=30, d uniform in (0,Q)", study(N, lambda: np.full(3, 30.), lambda Q: rng.uniform(0, Q)))
check("S1: equal Q and all d<Q always compresses (lag is 1-Lipschitz on [0,Q]: |1-2d/Q| < 1)", r1.max() < 1)
res2 = study(N, lambda: 30*np.exp(rng.uniform(np.log(1/3), np.log(3), 3)), lambda Q: rng.uniform(0, Q))
r2 = report("S2 Q_i log-uniform in [10,90], d_i uniform in (0,Q_i)", res2)
spreadQ = np.array([np.ptp(np.log(x[1])) for x in res2]); spreadd = np.array([np.ptp(x[2])/np.mean(x[1]) for x in res2])
for lo, hi in [(0, .1), (.1, .3), (.3, .6), (.6, 3)]:
    m = (spreadd >= lo) & (spreadd < hi)
    print(f"      textbook spread/mean Q in [{lo},{hi}): {np.mean(r2[m]>=1):6.1%} not compressed (n={m.sum()})")
m_small = spreadd < .1; m_big = spreadd >= .6
check("S2: non-compression concentrates where distances are similar and Q's differ", np.mean(r2[m_small] >= 1) > 5*np.mean(r2[m_big] >= 1))
# S3: planar positions, event anywhere in a disc of radius 2*Q0; light past Q uses the section-9 continuation (same formula)
def gen3(Qs):
    pts = rng.uniform(-60, 60, (4, 2)); return np.hypot(*(pts[:3]-pts[3]).T)
res3 = study(N, lambda: np.full(3, 30.), gen3); r3 = report("S3 equal Q=30, planar, distances up to ~5Q", res3)
dmax = np.array([x[2].max() for x in res3])
check("S3: with equal Q, every non-compressed case has someone past Q (slope |1-2d/Q| > 1 only for d > Q)",
      np.all(dmax[r3 >= 1] > 30))
# assigned event time: textbook-reconstructing perceivers agree exactly; the model's bowls do not
res = res2[:2000]
tb = [0.0 for _ in res]; md = [np.ptp(x[2]**2/(c*x[1])) for x in res]
print(f"   assigned event time spread: textbook 0 always; model median {np.median(md):.3f} (S2 configs)")
check("assigned event time disagreement is ZERO in the textbook and nonzero in the model (honest counter-metric)",
      max(tb) == 0 and min(md) > 0)

print("\n=== 4. INSTRUMENTS: every closed loop and every local clock stays textbook ===")
# perceiver k's chart: tau_k(x,t) = t + phi_k(x), phi_k = |x-a_k|^2/(cQ_k). A light leg x->y takes |y-x|/c + phi(y)-phi(x).
ok_loop, ok_rad, neg, ok_neg = True, True, 0, True
for _ in range(2000):
    n = rng.integers(3, 7); pos = rng.uniform(-50, 50, (n, 3)); Qs = rng.uniform(3, 300, n)
    loop = list(range(n)) + [0]; tb = sum(np.linalg.norm(pos[loop[i+1]]-pos[loop[i]]) for i in range(n))/c
    for k in range(n):
        phi = lambda x: np.sum((x-pos[k])**2)/(c*Qs[k])
        legs = [np.linalg.norm(pos[loop[i+1]]-pos[loop[i]])/c + phi(pos[loop[i+1]]) - phi(pos[loop[i]]) for i in range(n)]
        ok_loop &= abs(sum(legs) - tb) < 1e-9*tb
        neg += sum(l < 0 for l in legs)
        for i, l in enumerate(legs):   # negative leg needs d(start)+d(end) > Q_k: outside the equal-lag ellipsoid
            if l < 0: ok_neg &= np.linalg.norm(pos[loop[i]]-pos[k]) + np.linalg.norm(pos[loop[i+1]]-pos[k]) > Qs[k]
    # radial legs reproduce section 6: in = d(Q-d)/(cQ), out = d(Q+d)/(cQ)
    d = np.linalg.norm(pos[1]-pos[0]); phi0 = lambda x: np.sum((x-pos[0])**2)/(c*Qs[0])
    ok_rad &= np.isclose(d/c + phi0(pos[0]) - phi0(pos[1]), lag(d, Qs[0])) and np.isclose(d/c + phi0(pos[1]) - phi0(pos[0]), d*(Qs[0]+d)/(c*Qs[0]))
check("2000 random networks (3-6 perceivers, 3D, random Q), every perceiver's chart: every closed signal loop = textbook", ok_loop)
check("radial legs in the chart reproduce section 6 (inbound d(Q-d)/cQ, outbound d(Q+d)/cQ)", ok_rad)
# pulses: source at x emits at t0 and t0+T; received at y. In any chart the received spacing is T (frequency unchanged),
# and an echo A->B->A read on A's own clock is 2s/c in every chart.
ok_f, ok_cyc = True, True
for _ in range(500):
    x, y, a = rng.uniform(-80, 80, (3, 3)); Q, T, t0 = rng.uniform(3, 300), rng.uniform(.1, 5), rng.uniform(-9, 9)
    phi = lambda z: np.sum((z-a)**2)/(c*Q); L = np.linalg.norm(y-x)/c
    ok_f &= np.isclose((t0+T+L+phi(y)) - (t0+L+phi(y)), T) and np.isclose((t0+T+phi(x)) - (t0+phi(x)), T)
    s = np.linalg.norm(y-x); ok_f &= np.isclose((s/c + phi(y)-phi(x)) + (s/c + phi(x)-phi(y)), 2*s/c)
    A3 = rng.uniform(-50, 50, (3, 3)); Q3 = rng.uniform(3, 300, 3); ev = rng.uniform(-80, 80, 3)
    tau = [np.sum((ev-A3[k])**2)/(c*Q3[k]) for k in range(3)]
    ok_cyc &= abs((tau[0]-tau[1]) + (tau[1]-tau[2]) + (tau[2]-tau[0])) < 1e-12
check("charts differ by a static potential: received pulse spacing (frequency), local clock rate, echo time unchanged", ok_f)
check("chart differences close around any three perceivers: (tau_A-tau_B)+(tau_B-tau_C)+(tau_C-tau_A)=0", ok_cyc)
print(f"   note: {neg} legs (of all legs x charts) are assigned NEGATIVE perceived duration in that perceiver's chart.")
check("a leg is negative only if its two ends' distances from the perceiver sum past Q (outside the d1+d2=Q ellipsoid); "
      "no closed loop is ever negative", neg > 0 and ok_neg and ok_loop)

print("\nALL PASS" if not FAIL else f"\nSOME FAIL: {FAIL}")
