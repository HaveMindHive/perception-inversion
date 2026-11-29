"""Section 18: PIF RECONCILIATION, PARADOX CATALOG, SINGLE-OBSERVER HANDLE.
Checks every number in model/sections/section-18-pif-reconciliation-and-paradoxes_v1.0_10-21-2026.md.
Light only. Q is free (7, 30, 1729 used; physical metres in part 3). No polarity assigned.

Model (sections 6, 11, 13; leg-average reading):
  perceiver at 0, horizon Q, instrument distance d, instrument age t_i = d/c
  perceived age  A(d)  = d(Q-d)/(cQ)          (inbound leg time in the perceiver's chart)
  outbound leg         = d(Q+d)/(cQ)
  bowl gauge     T     = t + d^2/(cQ)
  fold value     S     = d/(Q-d)              (section 9 circle: phi = 2 arctan S)
Charts built here:
  instrument  : d                 (t_i = d/c)
  outbound    : D = Q S-(d) = Qd/(Q+d)   (Abdelkader's image, section 1)
  inbound     : P = Q S+(d) = Qd/(Q-d)   (fold image; inbound light rides S+, section 6 postulate)
  fold time   : tau_P = P/c
"""
import numpy as np, sympy as sp
from fractions import Fraction as F
rng = np.random.default_rng(1729)
FAIL = []
def check(name, ok):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    if not ok: FAIL.append(name)

d, Q, c, x, r = sp.symbols('d Q c x r', real=True)
A   = d*(Q-d)/(c*Q)
Dout = Q*d/(Q+d)
Pin  = Q*d/(Q-d)
ti   = d/c
tauP = Pin/c
QS = [7, 30, 1729]

# ---------------------------------------------------------------- 1a
print("=== 1a. Two infinities: PIF's gluing vs the model's gluing ===")
check("outbound (Abdelkader) and inbound (fold) images are exact inverses: Q S+(Q S-(d)) = d",
      sp.simplify(Pin.subs(d, Dout) - d) == 0)
# instrument infinity
check("instrument infinity d -> +inf lands at D = Q- (outbound chart)",
      sp.limit(Dout.subs(Q, 30), d, sp.oo) == 30)
check("instrument infinity d -> -inf lands at D = Q+ : both ends of the instrument line meet at ONE finite point D=Q",
      sp.limit(Dout.subs(Q, 30), d, -sp.oo) == 30 and
      float(Dout.subs({Q: 30, d: 1e6})) < 30 < float(Dout.subs({Q: 30, d: -1e6})))
check("instrument infinity lands at P = -Q (S = -1) in the inbound chart, from both ends",
      sp.limit(Pin.subs(Q, 30), d, sp.oo) == -30 and sp.limit(Pin.subs(Q, 30), d, -sp.oo) == -30)
check("instrument time at instrument infinity: t_i -> +inf / -inf (opposite signs: PIF i+ / i- type gluing)",
      sp.limit(ti.subs(c, 1), d, sp.oo) == sp.oo and sp.limit(ti.subs(c, 1), d, -sp.oo) == -sp.oo)
check("perceived age at instrument infinity: -inf from BOTH sides (one-signed, not a PIF gluing in perception)",
      sp.limit(A.subs({Q: 30, c: 1}), d, sp.oo) == -sp.oo and sp.limit(A.subs({Q: 30, c: 1}), d, -sp.oo) == -sp.oo)
# the singularity d = Q
lp = sp.limit(tauP.subs({Q: 30, c: 1}), d, 30, '-'); lm = sp.limit(tauP.subs({Q: 30, c: 1}), d, 30, '+')
check("fold time tau_P at d = Q: +inf from inside, -inf from outside (opposite signs: PIF-type gluing in perception)",
      lp == sp.oo and lm == -sp.oo)
check("perceived age at d = Q: 0+ inside, 0- outside (opposite-signed approach through 0)",
      A.subs({Q: 30, c: 1, d: F(2999, 100)}) > 0 > A.subs({Q: 30, c: 1, d: F(3001, 100)}))
check("instrument time at d = Q is finite (Q/c) and smooth: the singularity is an ordinary point instrumentally",
      sp.diff(ti, d) == 1/c)
check("the singularity d = Q sits at D = Q/2 in the outbound (Abdelkader) chart (the mirror-plane position)",
      sp.simplify(Dout.subs(d, Q) - Q/2) == 0)
# no single chart can put both at infinity
a_, b_, c_, e_ = sp.symbols('a b cc e')
mob = (a_*x + b_)/(c_*x + e_)
poles = sp.solve(sp.Eq(c_*x + e_, 0), x)
check("any Moebius chart has exactly one pole: no single chart puts BOTH d=Q and d=inf at infinity",
      len(poles) == 1)
# Penrose-type angles and the map between them
for q in QS:
    ok = True
    for dv in [F(1, 3), F(q, 2), F(3*q, 2), F(7*q)]:
        xi = dv/q                         # tan(Theta_I/2), instrument angle with scale Q
        S = dv/(q-dv)                     # tan(phi/2), model angle
        ok &= (S == xi/(1-xi))
    check(f"Q={q}: model circle angle = PSL(2,R) image of instrument angle, tan(phi/2) = x/(1-x), x = tan(Theta_I/2) = d/Q", ok)
M = sp.Matrix([[1, 0], [-1, 1]])
check("that map is matrix [[1,0],[-1,1]], det 1: instrument glued point x=inf -> S=-1; model glued point S=inf <- x=1 (d=Q)",
      M.det() == 1 and sp.limit(x/(1-x), x, sp.oo) == -1 and sp.solve(1-x, x) == [1])
check("identity: perceived age * fold time = (instrument time)^2, i.e. t_i = sqrt(A * tau_P)  (PIF R form, by construction)",
      sp.simplify(A*tauP - ti**2) == 0)
check("hence A and tau_P are mirror images about t_i in log space: A = t_i (Q-d)/Q, tau_P = t_i Q/(Q-d)",
      sp.simplify(A - ti*(Q-d)/Q) == 0 and sp.simplify(tauP - ti*Q/(Q-d)) == 0)

# ---------------------------------------------------------------- 1b
print("\n=== 1b. C7 'farther = more past' in each reality ===")
check("instrument reality: age d/c strictly increasing for all d (C7 distance flavour exact)", sp.diff(ti, d) == 1/c)
dA = sp.diff(A, d)
check("perception reality: dA/dd = (Q-2d)/(cQ), sign flips at Q/2 (turnover)", sp.simplify(dA - (Q-2*d)/(c*Q)) == 0)
for q in QS:
    vals = [A.subs({Q: q, c: 1, d: F(k*q, 8)}) for k in range(9)]
    check(f"Q={q}: A rises on [0,Q/2], falls on [Q/2,Q], A(Q/2) = Q/4c = {F(q,4)}",
          all(vals[i] < vals[i+1] for i in range(4)) and all(vals[i] > vals[i+1] for i in range(4, 8)) and vals[4] == F(q, 4))
# no monotone relabeling of distance removes the turnover
AP = sp.simplify(A.subs(d, Q*x/(Q+x)))      # A in terms of P = x
AD = sp.simplify(A.subs(d, Q*x/(Q-x)))      # A in terms of D = x
check("A as a function of fold distance P still turns over (at P = Q, i.e. d = Q/2)",
      sp.solve(sp.diff(AP, x), x) == [Q])
check("A as a function of Abdelkader distance D still turns over (at D = Q/3, i.e. d = Q/2)",
      sp.solve(sp.diff(AD, x), x) == [Q/3] and sp.simplify(Dout.subs(d, Q/2) - Q/3) == 0)
check("fold time tau_P IS monotone in d (dtau_P/dd = Q^2/(c(Q-d)^2) > 0 off the pole): C7 holds in tau_P, wrapping once at Q",
      sp.simplify(sp.diff(tauP, d) - Q**2/(c*(Q-d)**2)) == 0)
# intrinsic-size axis via relational Q
check("intrinsic-size axis: dA/dQ = d^2/(cQ^2) > 0 at every d (including past Q): larger Q -> more past",
      sp.simplify(sp.diff(A, Q) - d**2/(c*Q**2)) == 0)
k, rl, ro = sp.symbols('kappa r_l r_o', positive=True)
Arel = A.subs(Q, k*sp.sqrt(rl*ro))
check("with Q = kappa sqrt(r_locus r_object): dA/dr_object > 0 for every d != 0 (C7 size flavour, exact in perception)",
      sp.simplify(sp.diff(Arel, ro) - d**2/(2*c*k*sp.sqrt(rl)*ro**sp.Rational(3, 2))) == 0)
check("r_object -> infinity: perceived age -> d/c, the instrument age (the instrument value is the large-object limit)",
      sp.limit(Arel.subs({d: 5, c: 1, k: 1, rl: 1}), ro, sp.oo) == 5)
check("r_object -> 0: perceived age -> -infinity ('ahead'; smaller sits on the negative side)",
      sp.limit(Arel.subs({d: 5, c: 1, k: 1, rl: 1}), ro, 0, '+') == -sp.oo)
# cross-reality order disagreement example
q = 30
check("Q=30, sources at 10 and 25 (sum 35 > Q): instrument says 25 is older (25 vs 10); perception says 10 is older (20/3 vs 25/6)",
      A.subs({Q: q, c: 1, d: 10}) == F(20, 3) and A.subs({Q: q, c: 1, d: 25}) == F(25, 6))

# ---------------------------------------------------------------- 1c
print("\n=== 1c. Q set by the (perceiver, object) pair ===")
check("round trip with ONE pair Q on both legs: d(Q+d)/(cQ) + d(Q-d)/(cQ) = 2d/c for any Q (so for any f)",
      sp.simplify(d*(Q+d)/(c*Q) + A - 2*d/c) == 0)
Q1, Q2 = sp.symbols('Q1 Q2', positive=True)
check("legs with different Q break closure by d^2(1/Q2 - 1/Q1)/c (section 13 B6), so f must be symmetric per pair",
      sp.simplify(d*(Q2+d)/(c*Q2) + d*(Q1-d)/(c*Q1) - 2*d/c - d**2*(1/Q2 - 1/Q1)/c) == 0)
# random networks: object-dependent phi, every closed loop textbook
ok_loop = True; ok_neg_found = False
for _ in range(2000):
    n = rng.integers(3, 7); pos = rng.uniform(-60, 60, (n, 3)); size = rng.uniform(0.01, 100, n)
    perc = rng.uniform(-60, 60, 3); kap, rP = rng.uniform(1, 50), rng.uniform(0.1, 10)
    phi = [np.sum((pos[i]-perc)**2)/(kap*np.sqrt(rP*size[i])) for i in range(n)]   # c = 1
    order = list(rng.permutation(n)) ; order.append(order[0])
    tot = sum(np.linalg.norm(pos[order[i+1]]-pos[order[i]]) + phi[order[i+1]] - phi[order[i]] for i in range(n))
    txt = sum(np.linalg.norm(pos[order[i+1]]-pos[order[i]]) for i in range(n))
    ok_loop &= abs(tot - txt) < 1e-9*max(1, txt)
check("2000 random 3D networks, Q per (perceiver, object): every closed loop = textbook in the perceiver's chart", ok_loop)
# mutual symmetry
ok_mut = True; ok_break = True
for _ in range(2000):
    s, ra, rb, kap = rng.uniform(0.1, 50), rng.uniform(.01, 100), rng.uniform(.01, 100), rng.uniform(1, 50)
    QAB = kap*np.sqrt(ra*rb); QBA = kap*np.sqrt(rb*ra)
    ok_mut &= abs(s*(QAB-s)/QAB - s*(QBA-s)/QBA) < 1e-12*max(1, s)
    kb = kap*rng.uniform(1.1, 3)
    ok_break &= abs(s*(kap*np.sqrt(ra*rb)-s)/(kap*np.sqrt(ra*rb)) - s*(kb*np.sqrt(ra*rb)-s)/(kb*np.sqrt(ra*rb))) > 1e-9
check("relational Q: two perceivers ALWAYS see each other at the same age (lag_A(B) = lag_B(A)), any sizes", ok_mut)
check("...but only if kappa is universal: per-perceiver kappa_A != kappa_B brings the asymmetry back", ok_break)
check("section 11 asymmetry reproduced under per-perceiver Q: s=10, Q 30 vs 60 -> 20/3 vs 25/3",
      A.subs({Q: 30, c: 1, d: 10}) == F(20, 3) and A.subs({Q: 60, c: 1, d: 10}) == F(25, 3))
ra_, rb_, rE = sp.symbols('r_A r_B r_E', positive=True)
check("shared-now ellipsoid d_A + d_B = Q needs Q_A(E) = Q_B(E): ratio sqrt(r_A/r_B), independent of the object E",
      sp.simplify(k*sp.sqrt(ra_*rE)/(k*sp.sqrt(rb_*rE)) - sp.sqrt(ra_/rb_)) == 0)
check("equal-size perceivers share the ellipsoid for every object; its major axis kappa sqrt(r_A r_E) grows as sqrt(r_E)",
      sp.simplify((k*sp.sqrt(ra_*rE) - k*sp.sqrt(rb_*rE)).subs(rb_, ra_)) == 0 and
      sp.simplify((k*sp.sqrt(ra_*4*rE))/(k*sp.sqrt(ra_*rE)) - 2) == 0)
# coincident events
QA, QB = F(30), F(300)
check("coincident-event split: perceiver Q0=30 at r_l=1, objects r=1 and r=100 at the same point d=10: "
      "assigned emission offsets 10/3 vs 1/3, differ by 3",
      F(100)/QA == F(10, 3) and F(100)/QB == F(1, 3) and F(100)/QA - F(100)/QB == 3)

# ---------------------------------------------------------------- 2
print("\n=== 2. Paradox catalog (arithmetic) ===")
Af = lambda q, dd: F(dd)*(q-F(dd))/q
# P1 sub-leg backward
leg = lambda q, r1, r2: (F(r2)-F(r1))*(q-F(r1)-F(r2))/q      # inbound sub-leg r2 -> r1
check("P1 sub-leg 24 -> 20 at Q=30 is assigned -28/15 (light placed arriving before it left); negative iff r1+r2 > Q",
      leg(30, 20, 24) == F(-28, 15) and leg(30, 5, 24) > 0 and leg(30, 6, 24) == 0)
check("P1 local inbound speed cQ/(Q-2r) = -5/3 c at r = 24 (section 13)", F(30)/(30-48) == F(-5, 3))
# P2 whole leg past Q
check("P2 past Q: A(2Q) = -2Q/c (-60 at Q=30), A(1.2Q) = -7.2", Af(30, 60) == -60 and Af(30, 36) == F(-36, 5))
# P3 scatter: effect judged before cause, one perceiver, no instruments
check("P3 lamp at 24, wall it lights at 20 (collinear), Q=30: both arrive together; ages 24/5 (lamp) vs 20/3 (wall): "
      "the lit wall is placed 28/15 BEFORE the lamp fired", Af(30, 24) == F(24, 5) and Af(30, 20) == F(20, 3)
      and Af(30, 20) - Af(30, 24) == F(28, 15))
check("P3 in general: wall placed earlier than lamp iff d_wall + d_lamp > Q (same ellipsoid rule)",
      all((Af(30, w) - Af(30, l) > 0) == (w + l > 30) for l in range(1, 30) for w in range(1, l)))
# P4 equal age, different assigned time
check("P4 Q=30, perceivers at 14 and 16: equal age 112/15, assigned emission offsets 98/15 vs 128/15",
      Af(30, 14) == Af(30, 16) == F(112, 15) and F(196, 30) == F(98, 15) and F(256, 30) == F(128, 15))
# P5 one ray two speeds
sQA, sQB, ss = sp.symbols('Q_A Q_B s', positive=True)
check("P5 one ray A->B: A's chart s(Q_A+s)/(cQ_A), B's chart s(Q_B-s)/(cQ_B); difference s^2(1/Q_A+1/Q_B)/c > 0 always",
      sp.simplify(ss*(sQA+ss)/(c*sQA) - ss*(sQB-ss)/(c*sQB) - ss**2*(1/sQA+1/sQB)/c) == 0)
# P6 non-transitive chained synchrony
check("P6 chained sync A(0)->B(10)->C(20), Q=30: 10/3 + 10/3 = 20/3 vs direct 40/3; defect 2*s_AB*s_BC/(cQ) = 20/3",
      F(100, 30)+F(100, 30) == F(20, 3) and F(400, 30) == F(40, 3) and F(40, 3)-F(20, 3) == F(2*10*10, 30))
ok_tr = True
for _ in range(500):
    q = rng.uniform(3, 300); ev = rng.uniform(0, 2*q, 3)          # three perceivers' distances to one event
    ag = [e*(q-e)/q for e in ev]
    if abs(ag[0]-ag[1]) < 1e-12 and abs(ag[1]-ag[2]) < 1e-12: ok_tr &= abs(ag[0]-ag[2]) < 1e-12
    # force a shared pair via the ellipsoid and check transitivity explicitly
    e0 = rng.uniform(0, q); e1 = q - e0; e2 = e0
    a0, a1, a2 = (e*(q-e)/q for e in (e0, e1, e2)); ok_tr &= abs(a0-a1) < 1e-9 and abs(a1-a2) < 1e-9 and abs(a0-a2) < 1e-9
check("P6 equal age for one event is transitive (A shares with B via d+d'=Q, B with C, then A with C)", ok_tr)
# P7 mutual asymmetry (per-perceiver Q) -> dissolved by relational Q (checked in 1c)
check("P7 mutual asymmetry s^2(Q_A-Q_B)/(cQ_AQ_B): 10^2*30/(30*60) = 5/3 = 25/3 - 20/3",
      F(100*30, 30*60) == F(25, 3) - F(20, 3))
# P8 horizon seen as now
check("P8 horizon is 'now': A(Q) = 0 while instrument age is Q/c (30 at Q=30)", Af(30, 30) == 0)
# P9 bounded past
check("P9 bounded past: max over [0,Q] of A is Q/4c (exact at Q/2); at 3e10 units instrument age 3e10, perception <= Q/4c",
      all(Af(q, dd) <= F(q, 4) for q in QS for dd in range(0, q+1)))
# P10 non-monotone order (cross-reality, from 1b) already checked.
# P11 coincident events (relational Q only) checked in 1c.
# Within one perceiver's chart (per-perceiver Q, point events) nothing is contradictory: T single-valued, durations add.
ok_add = True
for _ in range(1000):
    pts = rng.uniform(-80, 80, (4, 3)); q = rng.uniform(3, 300)
    T = lambda p, t: t + np.sum(p**2)/q
    ts = np.cumsum(np.r_[0, [np.linalg.norm(pts[i+1]-pts[i]) for i in range(3)]])
    legs = [T(pts[i+1], ts[i+1]) - T(pts[i], ts[i]) for i in range(3)]
    ok_add &= abs(sum(legs) - (T(pts[3], ts[3]) - T(pts[0], ts[0]))) < 1e-9
check("inside ONE perceiver's chart (per-perceiver Q): durations along any light path add exactly (no internal contradiction)",
      ok_add)

# ---------------------------------------------------------------- 3
print("\n=== 3. Single unaided observer: any handle? ===")
C = 299792458.0
tauJ = 0.020           # visual temporal-order threshold, order 20 ms (raw literature value, flagged, not re-verified)
te = sp.symbols('t_e')
check("arrival reading: arrival = emission + inbound time in the bowl chart = (t_e + d^2/(cQ)) + A = t_e + d/c, Q drops out",
      sp.simplify(te + d**2/(c*Q) + A - (te + d/c)) == 0)
check("bridge reading (experienced time = assigned emission time): departure from light-time-corrected textbook = d^2/(cQ)",
      sp.simplify((ti - A) - d**2/(c*Q)) == 0)
okb = all(dd**2/(C*qq) < dd/(2*C) for qq in rng.uniform(1, 1e9, 2000) for dd in [rng.uniform(0, qq/2)])
check("within the admissible chart (d < Q/2) that departure is < d/(2c): at 100 km < 0.167 ms, ~120x under 20 ms, for EVERY Q",
      okb and 1e5/(2*C) < 1.67e-4 and tauJ/(1e5/(2*C)) > 110)
check("hence nothing in the admissible chart is noticeable unless d > 2c*tau_J = 1.2e7 m (12,000 km)",
      abs(2*C*tauJ - 1.199e7) < 1e4)
check("two flashes arriving together at d1 < d2: model judged gap A(d2)-A(d1) = (d2-d1)(Q-d1-d2)/(cQ); order flips iff d1+d2 > Q",
      sp.simplify(A.subs(d, x) - A.subs(d, r) - (x-r)*(Q-r-x)/(c*Q)) == 0)
# Moon, bridge reading
dM = 3.844e8
Qlo = dM**2/(dM + C*tauJ); Qhi = dM**2/(dM - C*tauJ)
check(f"Moon flash 'seen now' (|A| < 20 ms) under the bridge reading forces Q in ({Qlo:.4e}, {Qhi:.4e}) m, i.e. within ~1.6% of d_Moon",
      abs(Qlo/dM - 1) < 0.0157 and abs(Qhi/dM - 1) < 0.0159)
check("textbook light-time-corrected reading gives the Moon flash 1.282 s ago: everyday 'seen now' rejects it equally",
      abs(dM/C - 1.2822) < 1e-3)
for D_, need in [(1e4, 16.6), (1e5, 1640.)]:
    Qmin = D_**2/(D_ + C*tauJ)
    check(f"terrestrial flash at {D_/1e3:.0f} km 'seen now' under bridge reading needs Q > {Qmin:.1f} m", abs(Qmin - need) / need < 0.01)
check("A = 0 at every distance (the 'seen now' report) is reached by the model only with Q_pair = d for each object",
      sp.simplify(A.subs(Q, d)) == 0)

print("\nALL PASS" if not FAIL else f"\nSOME FAIL: {FAIL}")
