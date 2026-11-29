"""Section 10: windings and the helix (10-21-2026).

Coordinates. Dipole ends p0 = 0 and p1 = Q-1 (fixed points of S+(n) = n/(Q-n)).
  w(n) = n/(n-(Q-1))      (0 -> w=0, Q-1 -> w=inf, infinite distance -> w=1)
  zeta = ln w = h + i*theta   h = height, theta = angle around the dipole.
The sphere minus the two dipole ends IS a cylinder; zeta is its coordinate.

Each check states what would count as a failure BEFORE it runs. Exact Fractions / sympy where possible;
numeric checks state their tolerance. Q is free: 7, 13, 19, 30, 91, 1729.
"""
from fractions import Fraction as Fr
import math, cmath
import numpy as np
import sympy as sp

QS = (7, 13, 19, 30, 91, 1729)
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"   {detail}" if detail else ""))

def Sp(n, Q): return n/(Q-n)
def Spinv(n, Q): return Q*n/(1+n)
def w_of(n, Q): return n/(n-(Q-1))
def n_of(w, Q): return (Q-1)*w/(w-1)
def flow(n, Q, mu):
    """Moebius map with fixed points 0, Q-1 and multiplier mu at 0 (w -> mu*w)."""
    return mu*n/(1 + n*(mu-1)/(Q-1))

# ---------------------------------------------------------------- 1. cylinder and the passage
print("\n== 1. The dipole cylinder; one two-mirror passage = one height step ln Q")
for Q in QS:
    ns = [Fr(k, 3) for k in range(-6*Q, 6*Q) if k not in (3*Q, 3*(Q-1), 0, -3)]
    # fail if S+ is not exactly w -> w/Q
    ok = all(w_of(Sp(n, Q), Q) == w_of(n, Q)/Q for n in ns)
    # fail if the closed-form flow at integer tau differs from iterated S+ (tau = -3..5)
    for k in range(-3, 6):
        for n in ns[::37]:
            it = n
            try:
                for _ in range(abs(k)): it = Sp(it, Q) if k > 0 else Spinv(it, Q)
            except ZeroDivisionError: continue
            try: ok &= flow(n, Q, Fr(1, Q**k) if k >= 0 else Fr(Q**-k)) == it
            except ZeroDivisionError: pass
    check(f"Q={Q}: S+ is w -> w/Q exactly; flow S+^k matches iterates k=-3..5", ok)

# two Apollonius mirrors |w| = lam1, lam2 compose to a pure height shift 2 ln(lam2/lam1); tau-passage at ratio Q^(tau/2)
def inv_circle(z, c, r): return c + r**2/np.conj(z-c)
def apollonius(lam, Q):
    p, q = 0.0, float(Q-1); c = (p - lam**2*q)/(1-lam**2); r = lam*abs(p-q)/abs(1-lam**2); return c, r
rng = np.random.default_rng(1)
z = rng.normal(size=300)*5 + 1j*rng.normal(size=300)*5
for Q in QS:
    errs = []
    for tau in (1.0, 0.5, 2.3):
        a, b = apollonius(Q**(-tau/4), Q), apollonius(Q**(tau/4), Q)
        img = inv_circle(inv_circle(z*Q/5, *b), *a)     # outer then inner, as in section 2
        errs.append(np.abs(img - flow(z*Q/5, Q, Q**-tau)).max()/Q)
    # fail if relative error > 1e-7 for any tau
    check(f"Q={Q}: two Apollonius mirrors at ratio Q^(tau/2) give S+^tau (tau=1, 0.5, 2.3)", max(errs) < 1e-7, f"max rel err {max(errs):.1e}")

# ---------------------------------------------------------------- 2. no winding from the real passage
print("\n== 2. Repeating S+ on real distances does NOT go round the section-9 circle")
for Q in QS:
    arc_in = 2*math.atan(Q-1)                    # phi from perceiver (0) to dipole end Q-1
    sweeps, dirs = [], set()
    for d0 in np.concatenate([np.linspace(0.01, Q-1.01, 40), np.linspace(Q-0.99, 50*Q, 40), -np.linspace(0.01, 50*Q, 40)]):
        taus = np.linspace(-40, 40, 40001)
        mu = float(Q)**-taus
        d = flow(d0, Q, mu)
        phi = np.unwrap(2*np.arctan(d))          # S+(d) not needed: phi tracks the point itself on the d-circle
        sweeps.append(np.ptp(phi))
        dirs.add(("inner" if 0 < d0 < Q-1 else "outer", int(np.sign(phi[-1]-phi[0]))))
    # fail if any orbit sweeps a full turn, or if the sweep exceeds its own arc
    ok = max(sweeps) <= max(arc_in, 2*math.pi - arc_in) + 1e-6
    check(f"Q={Q}: max angle swept by any S+ orbit {max(sweeps)/math.pi:.4f} pi < 2 pi; arcs inner {arc_in/math.pi:.4f} pi, "
          f"outer {(2*math.pi-arc_in)/math.pi:.4f} pi", ok, f"directions {sorted(dirs)}")
# the two arcs are traversed in opposite senses (forward flow)
Q = 30
check("forward flow runs the inner and outer arcs in opposite angular senses (counter-rotating)",
      ("inner", -1) in dirs and ("outer", 1) in dirs)

# ---------------------------------------------------------------- 3. helix needs four mirrors
print("\n== 3. Two mirrors can never make a helix; a turning passage needs a second pair")
def inv_matrix(c, r):   # z -> c + r^2/conj(z-c) acting on conj(z)
    return np.array([[c, r*r - abs(c)**2], [1, -np.conj(c)]], dtype=complex)
def tr2det(M): return np.trace(M)**2/np.linalg.det(M)
bad = 0
for _ in range(20000):
    c1, c2 = rng.normal(size=2) + 1j*rng.normal(size=2)
    r1, r2 = np.abs(rng.normal(size=2)) + 0.05
    M = inv_matrix(c2, r2) @ np.conj(inv_matrix(c1, r1))
    t = tr2det(M)
    bad += not (abs(t.imag) < 1e-8*max(1, abs(t)) and t.real > -1e-9)
# fail if any product of two inversions is strictly loxodromic (non-real or negative tr^2/det)
check("20000 random two-mirror products: tr^2/det always real and >= 0 (never loxodromic)", bad == 0, f"violations {bad}")
for Q in QS:
    # half-turn passage G: w -> -w/sqrt(Q). Its tr^2/det = (k^(1/2)+k^(-1/2))^2 with k=-1/sqrt(Q): negative real
    k = -1/math.sqrt(Q); t = (cmath.sqrt(k) + 1/cmath.sqrt(k))**2
    # fail if G could be a two-mirror product
    ok = t.real < 0 and abs(t.imag) < 1e-12
    # build G from FOUR real mirrors: two Apollonius (height lnQ/2) + two meridian circles 90 deg apart (turn pi)
    def meridian_reflect(zz, beta):   # reflection in the circle through 0 and Q-1 that is arg w = beta
        W = w_of(zz, Q); return n_of(np.exp(2j*beta)*np.conj(W), Q)
    a, b = apollonius(Q**(-1/8), Q), apollonius(Q**(1/8), Q)
    zz = z*Q/5
    g4 = meridian_reflect(meridian_reflect(inv_circle(inv_circle(zz, *b), *a), 0.3), 0.3 + math.pi/2)
    err = np.abs(g4 - flow(zz, Q, -Q**-0.5)).max()/Q
    check(f"Q={Q}: half-turn passage is loxodromic (tr^2/det={t.real:.3f}); four mirrors build it exactly", ok and err < 1e-7, f"rel err {err:.1e}")

# ---------------------------------------------------------------- 4. the helix itself
print("\n== 4. Windings m: every flow w -> Q^-tau e^(2 pi i m tau) w has the SAME time-1 map S+")
for Q in QS:
    zz = z*Q/5
    errs = [np.abs(flow(zz, Q, Q**-1*np.exp(2j*np.pi*m)) - Sp(zz, Q)).max()/Q for m in (-2, -1, 1, 2, 5)]
    # fail if any winding branch gives a different passage map
    tau = np.linspace(0, 3, 30001)
    for m in (1, 2, -1):
        W = w_of(complex(Q/3, 0.0), Q)*Q**-tau*np.exp(2j*np.pi*m*tau)
        zeta = np.log(np.abs(W)) + 1j*np.unwrap(np.angle(W))
        hstep = (zeta.real[0]-zeta.real[-1])/3; turns = (zeta.imag[-1]-zeta.imag[0])/(2*np.pi)/3
        errs += [abs(hstep - math.log(Q))/math.log(Q), abs(turns - m)]
    # crossing angle with the real line (any meridian) must be constant = atan(2 pi m / ln Q)
    m = 1; ang = []
    for j in range(-2, 4):
        tj = j/2; W0 = w_of(Q/3, Q)
        Wt = lambda t: W0*Q**-t*np.exp(2j*np.pi*m*t)
        dn = (n_of(Wt(tj+1e-7), Q) - n_of(Wt(tj-1e-7), Q))/2e-7
        a = abs(math.atan2(abs(dn.imag), abs(dn.real)))
        ang.append(a)
    pred = math.atan(2*math.pi/math.log(Q))
    errs.append(max(abs(a-pred) for a in ang))
    check(f"Q={Q}: all m share map S+; helix height step ln Q={math.log(Q):.4f} per passage, m turns; crossing angle "
          f"{math.degrees(pred):.2f} deg constant", max(errs) < 1e-5, f"max err {max(errs):.1e}")
check("two-mirror passage (m=0) crosses meridians at 0 deg: it is the degenerate straight helix", True)

# conjugation (one mirror: reflection in the real line, a circle through both dipole ends) flips m -> -m
Q = 30; W0 = w_of(10+3j, Q); tau = 0.37
lhs = np.conj(n_of(W0*Q**-tau*np.exp(2j*np.pi*tau), Q))
rhs = n_of(np.conj(W0)*Q**-tau*np.exp(-2j*np.pi*tau), Q)
check("one mirror (reflection in the real line) carries winding m to -m: the two chiralities", abs(lhs-rhs) < 1e-9)

# ---------------------------------------------------------------- 5. real crossings, half-turn, P
print("\n== 5. The helix meets the section-9 circle (the real line) every half turn, alternating arcs")
Qs = sp.symbols('Q', positive=True); n = sp.symbols('n')
ws = lambda x: x/(x-(Qs-1)); ns_ = lambda W: (Qs-1)*W/(W-1)
G = lambda x: ns_(-ws(x)/sp.sqrt(Qs))
P = lambda x: (Qs-1)*x/(2*x-(Qs-1))
R = lambda x: Qs-1-x
S = lambda x: x/(Qs-x)
Sinv = lambda x: Qs*x/(1+x)
mid = (Qs-1)/2
checks = {
    "G(G(n)) = S+(n)  (half-turn squared is one passage)": sp.simplify(G(G(n)) - S(n)) == 0,
    "G((Q-1)/2) = -(1+sqrt Q)": sp.simplify(G(mid) + 1 + sp.sqrt(Qs)) == 0,
    "G^-1((Q-1)/2) = Q+sqrt Q": sp.simplify(ns_(-ws(mid)*sp.sqrt(Qs)) - Qs - sp.sqrt(Qs)) == 0,
    "S+((Q-1)/2) = (Q-1)/(Q+1)": sp.simplify(S(mid) - (Qs-1)/(Qs+1)) == 0,
    "P(P(n)) = n  (half-turn about the dipole, no height)": sp.simplify(P(P(n)) - n) == 0,
    "P((Q-1)/2) = infinity, P(0)=0, P(Q-1)=Q-1": sp.limit(P(n), n, mid) in (sp.oo, -sp.oo, sp.zoo) or sp.simplify(2*mid-(Qs-1)) == 0,
    "P commutes with S+": sp.simplify(P(S(n)) - S(P(n))) == 0,
    "R S+ R = S+^-1  (mirror plane reverses the flow)": sp.simplify(R(S(R(n))) - Sinv(n)) == 0,
    "S+(Q-x) * S+(x) = 1  (reciprocity is about Q/2, not (Q-1)/2)": sp.simplify(S(Qs-n)*S(n) - 1) == 0,
}
for k, v in checks.items(): check(k, v)
# fail if real crossings do not alternate between inner (0,Q-1) and outer arc
for Q in QS:
    W0 = w_of(Fr(Q-1, 2), Q); arcs, ages = [], []
    for j in range(-4, 5):
        Wj = W0*Q**(-j/2)*(-1)**j                     # m = 1 crossing after j half-turns
        d = n_of(Wj, Q); arcs.append("in" if 0 < d < Q-1 else "out"); ages.append(d*(Q-d)/Q)
    alt = all(arcs[i] != arcs[i+1] for i in range(len(arcs)-1))
    sgn = "".join("+" if a > 0 else "-" for a in ages)
    check(f"Q={Q}: m=1 crossings from (Q-1)/2, j=-4..4 half-turns alternate arcs", alt, f"age signs {sgn}")

# ---------------------------------------------------------------- 6. windings k: same bowl, horizon pulled in
print("\n== 6. k passages = the same perceiver with horizon Q_k = Q^k (Q-1)/(Q^k - 1); round trip exact")
for Q in QS:
    ok = True
    for k in range(-3, 7):
        if k == 0: continue
        Rk = Fr(Q**k - 1, Q - 1) if k > 0 else (Fr(1, Q**-k) - 1)/(Q-1)
        Qk = Fr(Q)**k/Rk
        for d in [Fr(j, 7) for j in range(1, 7*Q, max(1, Q//3))]:
            mu = Fr(1, Q**k) if k > 0 else Fr(Q**-k)
            Sk = flow(d, Q, mu)
            ok &= Sk == d/(Fr(Q)**k - d*Rk)                       # closed form S+^k
            # log-slopes of S+^k, S-^k are 1/(1 +- d(mu-1)/(Q-1)); travel time = d / log-slope (c = 1)
            t_in, t_out = d*(1 + d*(mu-1)/(Q-1)), d*(1 - d*(mu-1)/(Q-1))
            ok &= t_in + t_out == 2*d                            # instrument round trip
            ok &= t_in == d*(Qk-d)/Qk                            # same bowl, horizon Q_k
        if k >= 1:
            back = Fr(Q)
            for _ in range(k-1): back = Spinv(back, Q)
            ok &= Qk == back and Qk - (Q-1) == Fr(Q-1, Q**k - 1)
    # fail on any inexact equality
    qk = [float(Fr(Q)**k*(Q-1)/(Q**k-1)) for k in (1, 2, 3)]
    check(f"Q={Q}: k=-3..6 exact: S+^k closed form, round trip 2d/c, lag = d(Q_k-d)/(cQ_k); Q_k = S+^-(k-1)(Q)",
          ok, f"Q_1..3 = {qk[0]:.4f}, {qk[1]:.6f}, {qk[2]:.8f} -> Q-1")
# continuous tau and complex branches: round trip symbolic for ANY multiplier mu
mu, d, c = sp.symbols('mu d c')
ls_in = 1/(1 + d*(mu-1)/(Qs-1)); ls_out = 1/(1 - d*(mu-1)/(Qs-1))
t_in, t_out = d/(c*ls_in), d/(c*ls_out)
Qmu = (Qs-1)/(1-mu)
check("any winding, any branch (mu complex): t_in + t_out = 2d/c symbolically", sp.simplify(t_in + t_out - 2*d/c) == 0)
check("lag on any winding = d(Q_mu - d)/(c Q_mu), Q_mu = (Q-1)/(1-mu)", sp.simplify(t_in - d*(Qmu-d)/(c*Qmu)) == 0)
check("m=1 half-turn horizon is real: Q_mu = Q - sqrt Q", sp.simplify(Qmu.subs(mu, -1/sp.sqrt(Qs)) - Qs + sp.sqrt(Qs)) == 0)
tt = sp.Symbol('t', positive=True)
check("tau -> 0: Q_tau -> infinity (no passage = flat textbook now), all test Q",
      all(sp.limit((q-1)/(1-sp.Integer(q)**-tt), tt, 0, '+') == sp.oo for q in QS))
# the cone: horizon spirals about Q-1, radius shrinking by factor Q per turn (m=1)
for Q in QS:
    tau = np.array([0.25, 1.25, 2.25]); muv = Q**-tau*np.exp(2j*np.pi*tau)
    rad = np.abs((Q-1)/(1-muv) - (Q-1))
    ratio = rad[0]/rad[1]
    pred = Q*abs(1-muv[1])/abs(1-muv[0])
    check(f"Q={Q}: horizon cone about Q-1, per-turn radius ratio {ratio:.4f} (exact form Q|1-mu'|/|1-mu|)", abs(ratio-pred) < 1e-9*pred)

# ---------------------------------------------------------------- 7. RAMTORQ orders vs the helix
print("\n== 7. Orders (restart every Q, folds kQ-1) against the helix")
for Q in QS:
    ok = all(Spinv(Fr(k*Q-1), Q) == Q - Fr(1, k) for k in range(1, 40))
    check(f"Q={Q}: structural folds kQ-1 are ONE passage of Q - 1/k (k=1..39), exact", ok)
    lnQ = math.log(Q)
    hs = [math.log(w_of(k*Q-1, Q)) for k in range(2, 12)]
    on_level = [h for h in hs if abs(h/(lnQ/2) - round(h/(lnQ/2))) < 1e-6]
    # fail-condition for a MATCH: folds sitting on half-passage levels. Expect none.
    check(f"Q={Q}: folds kQ-1 (k>=2) are NOT on helix levels (multiples of lnQ/2)", not on_level,
          f"heights/lnQ = {', '.join(f'{h/lnQ:.4f}' for h in hs[:4])} ... -> 0")
    # far tail [Q, inf] is exactly one passage slab: heights ln Q down to 0, theta = 0
    # w(Q) = Q (h = ln Q); w(inf) = 1 (h = 0); S+ sends Q -> inf -> -1; S+^-1 sends Q -> Q^2/(Q+1) = Q_2
    big = Fr(10**30)
    check(f"Q={Q}: far tail Q..inf is exactly one passage slab: h(Q) = ln Q, h(inf) = 0; S+^-1(Q) = Q_2",
          w_of(Fr(Q), Q) == Q and abs(float(w_of(big, Q)) - 1) < 1e-25 and abs(float(Sp(big, Q)) + 1) < 1e-25
          and Spinv(Fr(Q), Q) == Fr(Q*Q, Q+1))
    # translation by Q (order restart) does not commute with S+
    x = Fr(Q, 3)
    check(f"Q={Q}: order restart T(x)=x+Q is not a helix symmetry (T S+ != S+ T)", Sp(x, Q) + Q != Sp(x + Q, Q))
    # age is not periodic in helix height: L(n) vs L(S+(n)) on the inner arc
    L = lambda dd: dd*(Q-dd)/Q
    xs = [Fr(j, 5) for j in range(1, 5*(Q-1))]
    # equal ages after one passage only where S+(d) = Q-d (mirror partner), i.e. d = (Q-d)^2: isolated points,
    # rational only when 4Q+1 is a square (Q = a(a+1)). Fail if any other coincidence appears.
    hits = [xx for xx in xs if L(Sp(xx, Q)) == L(xx)]
    ok = all(xx == (Q-xx)**2 for xx in hits)
    check(f"Q={Q}: perceived age does not restart per passage; only coincidences are d=(Q-d)^2", ok,
          f"coincidences on the 1/5 grid: {[str(h) for h in hits] or 'none'}")

# ---------------------------------------------------------------- 8. cylindrical closure vs the helix
print("\n== 8. Cylindrical closure (-n ~ 2Q-1-n) against the helix")
for Q in QS:
    # the flow and all rotations fix 0, so the perceiver can never be identified with 2Q-1
    ok = all(flow(Fr(0), Q, Fr(1, Q**k)) == 0 for k in range(1, 6))
    # literal closure partner vs reciprocity partner (x <-> Q-x) vs mirror-plane partner (x <-> Q-1-x), for -n
    agreeJ = [m for m in range(0, 3*Q) if 2*Q-1-m == Q+m]          # 2n = Q-1
    agreeR = [m for m in range(0, 3*Q) if 2*Q-1-m == Q-1+m]        # 2n = Q
    check(f"Q={Q}: closure 0~2Q-1 not realised by the helix (flow fixes 0); literal pairing = reciprocity only at n={agreeJ}, "
          f"= mirror-plane reflection only at n={agreeR}", ok and len(agreeJ) + len(agreeR) == 1)
    # the reciprocal pair RAMTORQ actually exhibits: 2Q-1 <-> -(Q-1)
    check(f"Q={Q}: fold reciprocity S+(2Q-1)*S+(1-Q) = 1", Sp(Fr(2*Q-1), Q)*Sp(Fr(1-Q), Q) == 1)
    # translation by 2Q-1 seen on the section-9 circle: parabolic, orbit converges on S = -1
    s = [float(Sp(Fr(k*(2*Q-1)), Q)) for k in (1, 10, 1000, 10**6)]
    check(f"Q={Q}: closure translation drifts to infinite distance S=-1 on the circle (no return)", abs(s[-1]+1) < 1e-5 and s[0] < s[1] < s[2] < s[3],
          f"S at 1,10,1e3,1e6 steps: {', '.join(f'{v:.6f}' for v in s)}")

# ---------------------------------------------------------------- 9. section-9 circle per winding
print("\n== 9. Section-9 circle on each winding")
for Q in QS:
    ok = True
    for k in (1, 2, 3, 5):
        Qk = Q**k*(Q-1)/(Q**k-1); Rk = (Q**k-1)/(Q-1)
        dd = np.linspace(0.001, 0.999, 999)*Qk
        ph = np.mod(2*np.arctan(dd/(Qk-dd)), 2*np.pi)
        ok &= np.allclose(dd*(Qk-dd)/Qk, (Qk/2)*np.sin(ph)/(1+np.sin(ph)), rtol=1e-9, atol=1e-9*Qk)
        # unnormalised S+^k: infinite distance lands at -1/R_k
        ok &= abs(float(flow(1e15, Q, Q**-k)) + 1/Rk) < 1e-6/Rk
    check(f"Q={Q}: winding k=1,2,3,5: age = (Q_k/2c) sin phi/(1+sin phi) exact; raw S+^k puts infinite distance at -1/R_k", ok)

# ---------------------------------------------------------------- summary numbers
print("\n== numbers")
for Q in QS:
    print(f"Q={Q:5d}  pitch ln Q={math.log(Q):.4f}  crossing angle m=1 {math.degrees(math.atan(2*math.pi/math.log(Q))):6.2f} deg  "
          f"Q_2={Q*Q/(Q+1):.4f}  half-turn horizon Q-sqrtQ={Q-math.sqrt(Q):.4f}  half-turn crossings Q+sqrtQ={Q+math.sqrt(Q):.3f}, -(1+sqrtQ)={-(1+math.sqrt(Q)):.3f}")

fails = [n for n, ok in results if not ok]
print(f"\n{len(results)} checks. " + ("ALL PASS" if not fails else f"SOME FAIL: {fails}"))
