"""Section 13: adversarial audit of sections 1-9 + Abdelkader's origin-sphere rho built into the local-c model.
Each check asserts the AUDIT FINDING (a PASS means the finding is confirmed, including findings that a claim
does not close). Exact (sympy / Fraction) wherever possible. Run: python3 audit-and-origin-sphere_v1.0_10-21-2026.py
"""
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

results = []
def check(name, ok):
    results.append(bool(ok)); print(f"{'PASS' if ok else 'FAIL'}  {name}")

Q, d, r, n, c, rho, a, s, z, zb = sp.symbols('Q d r n c rho a s z zb', positive=True)
Splus = lambda x, q=Q: x/(q-x)
Sminus = lambda x, q=Q: x/(x+q)
QS = (7, 13, 19, 30, 91, 1729, 2001)

print("=== A. AUDIT, sections 1-9")
# ---- section 1
R_out = a + d                                   # outside point, perceiver on sphere radius a
check("S1 observer map a-a^2/(a+d) = a d/(a+d) = Q*S-(d) at a=Q",
      sp.simplify(a - a**2/R_out - a*d/(a+d)) == 0 and sp.simplify((Q*d/(Q+d)) - Q*Sminus(d)) == 0)
check("S1 rR=a^2 is an involution (rho=0)", sp.simplify(a**2/(a**2/R_out) - R_out) == 0)

# ---- section 2
check("S2 S+(n) = -S-(-n)", sp.simplify(Splus(n) + Sminus(-n)) == 0)
dS = sp.diff(Splus(n), n)
check("S2 fixed points 0, Q-1; multipliers 1/Q, Q (derived by diff, not hard-coded)",
      set(sp.solve(sp.Eq(Splus(sp.Symbol('m')), sp.Symbol('m')), sp.Symbol('m'))) == {0, Q-1}
      and sp.simplify(dS.subs(n, 0) - 1/Q) == 0 and sp.simplify(dS.subs(n, Q-1) - Q) == 0)
# two inversions, cross-ratio coordinate g = (z-0)/(z-(Q-1)); Apollonius inversion of ratio lam: g -> lam^2/conj(g)
g = lambda w: w/(w-(Q-1))
check("S2 g(S+(z)) = g(z)/Q exactly (hyperbolic, multiplier 1/Q at 0)", sp.simplify(g(Splus(z)) - g(z)/Q) == 0)
# compose: first lam1, then lam2 (real g suffices for the scalar; conj only flips twice)
L1, L2 = sp.symbols('L1 L2', positive=True)
comp = L2**2 / (L1**2 / z)                     # g -> L1^2/g -> L2^2/(L1^2/g) (conj twice = identity)
check("S2 two inversions compose to g -> (L2/L1)^2 g: need L1/L2 = sqrt(Q) with L1 applied FIRST",
      sp.simplify(comp - (L2/L1)**2*z) == 0)

# exact complex-Fraction test of the actual circles (no float tolerance)
def cmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def cinv_circle(zz, cen, r2):                  # cen + r2/conj(z-cen)
    u = (zz[0]-cen, zz[1]); den = u[0]**2+u[1]**2
    return (cen + r2*u[0]/den, r2*u[1]/den)     # 1/conj(u) = u/|u|^2
def circle(l2, q):                              # Apollonius circle |z-0| = lam|z-q|, given lam^2 (rational)
    cen = (0 - l2*q)/(1-l2); r2 = l2*q*q/(1-l2)**2; return cen, r2
def Sp_c(zz, q):                               # z/(q-z) in complex Fractions
    den = ((q-zz[0])**2 + zz[1]**2); num = cmul(zz, (q-zz[0], zz[1]))
    return (num[0]/den, num[1]/den)
pts = [(Fr(3, 7), Fr(5, 3)), (Fr(-11, 2), Fr(1, 9)), (Fr(40), Fr(-17, 4)), (Fr(2, 5), Fr(-1))]
ok_sym, ok_rev, ok_gauge = True, True, True
for q in (4, 9, 49, 169, 361, 1764):          # square Q: Q^(+-1/4) squared is rational -> exact test of the stated pair
    rt = Fr(int(round(q**0.5)))
    outer, inner = circle(rt, Fr(q-1)), circle(1/rt, Fr(q-1))   # lam^2 = sqrt(Q) (around Q-1), 1/sqrt(Q) (around 0)
    for zz in pts:
        w = cinv_circle(cinv_circle(zz, *outer), *inner)
        ok_sym &= (w == Sp_c(zz, q))
        w2 = cinv_circle(cinv_circle(zz, *inner), *outer)          # reverse order
        inv = (lambda u: (lambda den: ((q*(u[0]*(1+u[0])+u[1]**2))/den, q*u[1]/den))((1+u[0])**2+u[1]**2))(zz)
        ok_rev &= (w2 == inv)                                       # = S+^-1(z) = Qz/(1+z)
for q in (7, 30, 1729):                         # any Q: the pair lam^2 = 4Q then 4 also works -> pair is a gauge choice
    for zz in pts:
        ok_gauge &= cinv_circle(cinv_circle(zz, *circle(Fr(4*q), Fr(q-1))), *circle(Fr(4), Fr(q-1))) == Sp_c(zz, q)
check("S2 pair Q^(+1/4) [circle round Q-1] THEN Q^(-1/4) [round 0] = S+ exactly (holomorphic, non-real z)", ok_sym)
check("S2 reverse order gives the inverse map Qz/(1+z), not S+ (order matters, doc omits it)", ok_rev)
check("S2 pair is not unique: lam^2 = 4Q then 4 also gives S+ exactly (Q^(+-1/4) = symmetric gauge lam1*lam2=1)", ok_gauge)
ok_gap = all(Splus(Fr(q+1, 2), q) - Splus(Fr(q-1, 2), q) == Fr(4*q, q*q-1) for q in QS if q % 2)
check("S2 gap 4Q/(Q^2-1) exact; the straddled point is Q/2 (S+=1), NOT the bisector (Q-1)/2 which is itself an endpoint",
      ok_gap and all(Fr(q-1, 2) + Fr(1, 2) == Fr(q, 2) for q in QS))

# ---- section 6 (average reading)
lag = d*(Q-d)/(c*Q); out = d*(Q+d)/(c*Q)
check("S6 out+in = 2d/c exactly", sp.simplify(lag + out - 2*d/c) == 0)
f = d**2/(c*Q)                                   # bowl synchrony: assigned time = t + f(d)
s_in, s_out = sp.diff(lag, d), sp.diff(out, d)
check("S6 local slowness in (Q-2r)/(cQ), out (Q+2r)/(cQ), sum 2/c",
      sp.simplify(s_in - (Q-2*d)/(c*Q)) == 0 and sp.simplify(s_in + s_out - 2/c) == 0)
check("S6 admissible synchrony (|f'|<1/c, both local one-way speeds positive) iff r < Q/2",
      sp.simplify(sp.diff(f, d) - 2*d/(c*Q)) == 0 and sp.solve(sp.Eq(2*d/(c*Q), 1/c), d) == [Q/2])
lagf = lambda x, q: Fr(x)*(q-Fr(x))/q
check("S6 local inbound speed for Q/2<r<Q is NEGATIVE (e.g. Q=30, r=24: -5/3 c), not instant",
      Fr(30)/(30-2*24) == Fr(-5, 3))
eq_age = all(lagf(x, 30) == lagf(30-x, 30) for x in range(31))
emit = lambda x, q: Fr(x) - lagf(x, q)          # assigned emission clock time (event at t=0)
check("S6 lag(d)=lag(Q-d) exact, BUT assigned emission times d^2/Q vs (Q-d)^2/Q differ (14,16 @Q30: 98/15 vs 128/15)",
      eq_age and emit(14, 30) == Fr(196, 30) and emit(16, 30) == Fr(256, 30))
lag_sw = d*(Q+d)/(c*Q)
check("S6 swapped postulate: lag > d/c and lag(d) != lag(Q-d)",
      sp.simplify(lag_sw - d/c - d**2/(c*Q)) == 0 and sp.simplify(lag_sw - lag_sw.subs(d, Q-d)) != 0)
# literal LOCAL reading of the postulate: local speed = log-slope at each point (not as a leg average)
li = sp.integrate((Q-r)/(c*Q), (r, 0, d)); lo = sp.integrate((Q+r)/(c*Q), (r, 0, d))
check("S6 literal-local reading also closes: lag d/c - d^2/(2cQ), round trip 2d/c, admissible all the way to Q",
      sp.simplify(li + lo - 2*d/c) == 0 and sp.simplify(li - (d/c - d**2/(2*c*Q))) == 0
      and sp.solve(sp.Eq(sp.diff(d**2/(2*c*Q), d), 1/c), d) == [Q])

# ---- section 7
D = [5, 12, 24]; Lm = [lagf(x, 30) for x in D]
check("S7 lags 25/6, 36/5, 24/5; spread ratio 91/570 = 16%",
      Lm == [Fr(25, 6), Fr(36, 5), Fr(24, 5)] and (max(Lm)-min(Lm))/19 == Fr(91, 570))
check("S7 B: assigned times 5/6, 24/5, 96/5 (= d^2/Q)", [Fr(x*x, 30) for x in D] == [Fr(5, 6), Fr(24, 5), Fr(96, 5)])

# ---- section 8
q = Fr(30)
check("S8 naive |Q-d| round trip at 2Q = 240 vs 120", 60*(q+60)/q + 60*abs(q-60)/q == 240)
R1 = lambda x: (lambda u: u*(q-u)/q)(Fr(x) % q)
check("S8 R1: 0 at kQ, (Q-1)/Q at kQ-1, max Q/4", R1(60) == 0 and R1(59) == Fr(29, 30) and R1(45) == Fr(15, 2))
def R2(x):
    w = Fr(x) % (2*q-1)
    if w <= q: return w*(q-w)/q
    m = 2*q-1-w; return m*m/(q+m)
eps = Fr(1, 10**6)
jump = R2(q+eps) - R2(q)
outb = lambda x: 2*Fr(x) - R2(x)                 # outbound time = round trip - inbound
check("S8 R2 mirror formula = n - Q*S-(n) (textbook minus Abdelkader image), not the log-slope rule",
      sp.simplify(n**2/(Q+n) - (n - Q*Sminus(n))) == 0)
check(f"S8 R2 jumps at w=Q by ~(Q-1)^2/(2Q-1) = {float(Fr(29**2, 59)):.3f}; outbound time DROPS there (negative speed)",
      abs(jump - Fr(29**2, 59)) < Fr(1, 1000) and outb(q+eps) < outb(q-eps))

# ---- section 9
phi_age = (Q/(2*c))*(2*s/(1+s**2))/(1+2*s/(1+s**2))   # sin(phi) = 2S/(1+S^2), S = d/(Q-d)
check("S9 circle age == d(Q-d)/(cQ) for ALL d != Q (circle adds nothing to the age; past Q it is the polynomial)",
      sp.simplify(phi_age.subs(s, d/(Q-d)) - d*(Q-d)/(c*Q)) == 0)
check("S9 -7.2, -60, -600 at 1.2Q, 2Q, 5Q (Q=30)", [lagf(x, 30) for x in (36, 60, 150)] == [Fr(-36, 5), -60, -600])
check("S9 past Q the inbound time is negative: violates 0 <= L that section 8's own script asserts",
      lagf(36, 30) < 0)
check("S9 age -> -infinity toward the infinity point (S -> -1), not bounded",
      sp.limit(d*(Q-d)/(c*Q), d, sp.oo) == -sp.oo)
check("S9 fold kQ-1 exact S = -(kQ-1)/((k-1)Q-1); -k/(k-1) is only the large-Q limit",
      sp.simplify(Splus(2*Q-1) + (2*Q-1)/(Q-1)) == 0 and Splus(Fr(59), 30) != Fr(-2))

# ---- script audits
# verify-geocosmos (16): its expression is `abs(tan - ...) if False else abs((rr*rr)/(a*a) - (rr/a)**2)`;
# feed it a deliberately WRONG 'tan' and it still returns 0 -> the check cannot fail
rr16 = np.linspace(100.0, 6371.0, 5); a16 = 6371.0; tan_wrong = rr16*7
val16 = abs(tan_wrong - rr16**2/a16**2*1).max() if False else abs((rr16*rr16)/(a16*a16) - (rr16/a16)**2).max()
check("SCRIPT verify-geocosmos (16) check is a tautology (returns ~0 even for a wrong factor)", val16 < 1e-15)
# local-c-derivation: its integration test stops at 0.4Q; repeat it at 0.8Q: still matches (integral is fine),
# but the local inbound slowness it integrates is negative on (Q/2, 0.8Q] -- never flagged
qq = 30.0; rg = np.linspace(0, 0.8*qq, 200001); slow = (qq-2*rg)/qq
check("SCRIPT local-c-derivation: past Q/2 the integrated slowness is negative (min %.3f), never tested" % slow.min(),
      abs(np.trapezoid(slow, rg) - 0.8*qq*(qq-0.8*qq)/qq) < 1e-9*qq and slow.min() < 0)
# three-point-timing: np.where(D < Q/2, cQ/(Q-2D), inf) prints inf for d=24; the formula gives -5/3
D3 = np.array([5.0, 12.0, 24.0]); shown = np.where(D3 < 15, 30/(30-2*D3), np.inf)
check("SCRIPT three-point-timing masks the d=24 source-end speed as inf; true value -5/3 c",
      np.isinf(shown[2]) and abs(30/(30-48) + 5/3) < 1e-12)
check("SCRIPT past-Q R2 max is sampled (14.217); true sup (Q-1)^2/(2Q-1) = 841/59 = 14.254",
      Fr(29**2, 59) > Fr(14217, 1000))

print("\n=== B. ORIGIN-SPHERE rho in the local-c model")
# B1 observer form of eq.4: perceiver on sphere a, outside point R = a+d -> r = rho + a(a-rho)/R
r_img = rho + a*(a-rho)/(a+d)
check("B1 eq.4 observer distance a - r = (a-rho) d/(a+d) = (1-rho/a) * a S-_a(d): a pure scale",
      sp.simplify(a - r_img - (a-rho)*d/(a+d)) == 0)
check("B1 image of infinity (horizon) moves from a to a-rho", sp.limit(a - r_img, d, sp.oo) == a - rho)
Rv = sp.Integer(2)*a
twice = rho + a*(a-rho)/(rho + a*(a-rho)/Rv)
check("B2 rho-map is NOT an involution (section 1's 'apply twice = identity' is rho=0 only)",
      sp.simplify(twice - Rv) != 0 and sp.simplify((twice - Rv).subs(rho, 0)) == 0)
# B3 one mirror still leaves light travel time unchanged: radial factor is the exact pullback
Rs = sp.symbols('R', positive=True)
rr = rho + a*(a-rho)/Rs
f_rad = (rr-rho)**2/(a*(a-rho)); f_tan = rr*(rr-rho)/(a*(a-rho))
check("B3 radial eq.16 factor = |dr/dR| and tangential = r/R (both pullbacks)",
      sp.simplify(f_rad + sp.diff(rr, Rs)) == 0 and sp.simplify(f_tan - rr/Rs) == 0)
A_, P_ = 1.0, 0.2                                # oblique straight ray in C, timed in G with anisotropic factors
t = np.linspace(0, 1, 400001); X = np.stack([3+5*t, -4+9*t], 1); Rn = np.linalg.norm(X, axis=1); th = np.unwrap(np.arctan2(X[:, 1], X[:, 0]))
rn = P_ + A_*(A_-P_)/Rn; fr = (rn-P_)**2/(A_*(A_-P_)); ft = rn*(rn-P_)/(A_*(A_-P_))
rm, frm, ftm = (rn[1:]+rn[:-1])/2, (fr[1:]+fr[:-1])/2, (ft[1:]+ft[:-1])/2
tG = np.sum(np.sqrt((np.diff(rn)/frm)**2 + (rm*np.diff(th)/ftm)**2))
check(f"B3 oblique ray: time in G {tG:.6f} = time in C {np.hypot(5, 9):.6f} (rho>0, anisotropy and all)",
      abs(tG - np.hypot(5, 9)) < 1e-6)
# B4 log-slope (the model's postulate) kills constant factors -> speeds, lag, bowl unchanged
Dm = (a-rho)*d/(a+d); Dp = (a-rho)*d/(a-d)
ls = lambda F: sp.simplify(d*sp.diff(F, d)/F)
check("B4 log-slopes with rho: a/(a+d), a/(a-d) -- rho drops out; lag, bowl, round trip identical",
      sp.simplify(ls(Dm) - a/(a+d)) == 0 and sp.simplify(ls(Dp) - a/(a-d)) == 0)
# B5 Abdelkader's own speed rule (metric factor) as one-way speeds does NOT close, even at rho=0
tin, tout = d/sp.diff(Dp, d)*(a-rho)/a, d/sp.diff(Dm, d)*(a-rho)/a
check("B5 eq.16 metric factors as one-way speeds: round trip 2d(a^2+d^2)/a^2 != 2d (log-slope is what closes)",
      sp.simplify(tin + tout - 2*d*(a**2+d**2)/a**2) == 0)
# B6 closure forces ONE horizon for both mirrors
Q1, Q2 = sp.symbols('Q1 Q2', positive=True)
err = sp.simplify(d*(Q1-d)/(c*Q1) + d*(Q2+d)/(c*Q2) - 2*d/c)
check("B6 different horizons per side: round-trip error d^2(1/Q2-1/Q1)/c, zero iff Q1=Q2",
      sp.simplify(err - d**2*(1/Q2 - 1/Q1)/c) == 0)
# B7 fold inversion form (F+1)(Q-n)=Q with rho: (F+1-rho)(Q-n) = sqrt(Q)(sqrt(Q)-rho)
sq = sp.sqrt(Q)
Frho = rho - 1 + sq*(sq-rho)/(Q-n)
check("B7 fold form re-zeroed at the perceiver = (1-rho/sqrt(Q)) S+(n); far end -1 -> -(1-rho/sqrt(Q))",
      sp.simplify(Frho - Frho.subs(n, 0) - (1-rho/sq)*Splus(n)) == 0
      and sp.simplify(sp.limit((Frho - Frho.subs(n, 0)), n, sp.oo) + (1-rho/sq)) == 0)
# B8 natural rho candidates (k = 1 - rho/a scales the fold values)
k = sp.symbols('k', positive=True)
gapk = k*(Splus((Q+1)/2) - Splus((Q-1)/2))
check("B8 Q*gap = 4 EXACTLY at finite odd Q iff rho/a = 1/Q^2 (a=Q: rho = 1/Q = Delta/4)",
      [sp.simplify(x - (Q**2-1)/Q**2) for x in sp.solve(sp.Eq(Q*gapk, 4), k)] == [0])
check("B8 unity k*S+(n)=1 lands on lattice point (Q+1)/2 iff rho/a = 2/(Q+1)",
      sp.solve(sp.Eq(k*Splus((Q+1)/2), 1), k) == [(Q-1)/(Q+1)])
check("B8 rho moves the unity point to Q/(2-rho/a) but NOT the inbound-instant plane Q/2 (they split)",
      sp.solve(sp.Eq((1-rho/a)*Splus(n), 1), n) == [Q/(2-rho/a)] or
      sp.simplify(sp.solve(sp.Eq((1-rho/a)*Splus(n), 1), n)[0] - a*Q/(2*a-rho)) == 0)
for q in (7, 13, 19, 1729):
    kk = Fr(q*q-1, q*q)
    print(f"   Q={q:5d}: rho/a=1/Q^2 -> Q*gap = {q*kk*(Splus(Fr(q+1, 2), q)-Splus(Fr(q-1, 2), q))}, "
          f"infinity point -> {-kk}")
print("\nALL PASS" if all(results) else "\nSOME FAIL")
