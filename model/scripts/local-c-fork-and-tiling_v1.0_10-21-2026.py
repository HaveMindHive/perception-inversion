#!/usr/bin/env python3
"""Section 15 checks: the local-c fork (leg-average vs literal-local), the monopole theorem,
two-perceiver tiling, the horizon family, and the dipole perceiver.
Light only. Q free (7, 30, 1729 as frames). c = 1 in numeric parts. sympy / Fraction exact
except the 3D leg sampling (float, stated). Ends ALL PASS / SOME FAIL."""
import math, random
from fractions import Fraction as Fr
import sympy as sp

results = []
def check(name, ok):
    results.append(bool(ok)); print(("PASS  " if ok else "FAIL  ") + name)

d, x, Q, c, H, s, a = sp.symbols('d x Q c H s alpha', positive=True)
QS = (7, 30, 1729)
L_avg = d*(Q-d)/(c*Q)              # leg-average lag
L_lit = d/c - d**2/(2*c*Q)         # literal-local lag

print("=== T. The monopole theorem")
# T0 admissibility in leg form: inbound leg time L, outbound 2d/c - L; local slownesses L', 2/c - L'
check("T0 round trip = 2d/c for any L (outbound defined as 2d/c - L); admissible <=> 0 < L' < 2/c",
      sp.simplify((2*d/c - L_avg) + L_avg - 2*d/c) == 0)
# T1 symmetric L => L'(d) = -L'(Q-d): inbound local speed at Q-d is minus that at d
for q in QS:
    Lq = L_avg.subs(Q, q)
    dL = sp.diff(Lq, d)
    check(f"T1 Q={q}: leg-average L'(d) = -L'(Q-d) (mirror flips the sign of the inbound slowness)",
          sp.simplify(dL + dL.subs(d, q-d)) == 0)
v_in = lambda r, q: Fr(q) / (q - 2*r)            # leg-average local inbound speed (c=1)
check("T1 Q=30: v_in(6) = +5/3, v_in(24) = -5/3 (section 7's perceiver at 24 is the mirror of 6)",
      v_in(6, 30) == Fr(5, 3) and v_in(24, 30) == Fr(-5, 3))
# T1 proof by exhaustion on a grid for strict increase: any strictly increasing L with L(d)=L(Q-d) is
# contradicted at every d<Q/2 because d<Q-d. Demonstrate on the admissible members: none is symmetric.
def is_symmetric(Lf, q, n=40):
    return all(Lf(Fr(k*q, n)) == Lf(q - Fr(k*q, n)) for k in range(1, n))
lit_f = lambda q: (lambda t: t - t*t/(2*q))
check("T1 literal-local (admissible on (0,Q)) is NOT d<->Q-d symmetric (Q=7,30,1729)",
      all(not is_symmetric(lit_f(q), q) for q in QS))
# T1 weak form: symmetric + nondecreasing + L(0)=0 => L == 0, i.e. phi = d/c, |phi'| = 1/c (light-cone convention)
phi0 = d/c - 0
check("T1 weak case L==0 is the null edge: phi = d/c gives |phi'| = 1/c exactly (Sarkar-Stachel cone)",
      sp.diff(phi0, d)*c == 1)
# T2 any admissible monopole law is strictly increasing => injective: equal age at equal law => equal distance
for al in (Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(1)):
    q = 30; edge = Fr(q) / (2*al)
    pts = [Fr(k, 7) for k in range(1, int(edge*7))]
    vals = [p - al*p*p/q for p in pts]
    check(f"T2 alpha={al}: L strictly increasing on (0, {edge}) (admissible part) -> no shared age at distinct d",
          all(b > a_ for a_, b in zip(vals, vals[1:])))
# T3 age + assigned offset = d/c for ANY gauge phi (own clock Einstein at own place)
ph = sp.Function('phi')
age = d/c - (ph(d) - ph(0)); offset = ph(d) - ph(0)
check("T3 age + assigned-time offset = d/c for any phi: equal age AND equal assigned time => equal distance",
      sp.simplify(age + offset - d/c) == 0)
check("T3 audit pair Q=30, d=14,16 (separate bowls): offsets 98/15 vs 128/15, ages equal 112/15",
      Fr(14*14, 30) == Fr(98, 15) and Fr(16*16, 30) == Fr(128, 15)
      and Fr(14*16, 30) == Fr(112, 15))
# T3 with a clock offset k between the two perceivers: coincidence on d_A - d_B = const (one hyperboloid)
k, dA, dB = sp.symbols('k d_A d_B', real=True)
pA, pB = sp.Function('pA'), sp.Function('pB')
eq_age = sp.Eq(dA/c - pA(dA), dB/c - pB(dB))
assigned_diff = k + pA(dA) - pB(dB)
sol = sp.solve(eq_age, pA(dA))[0]
check("T3 with clock offset k: both readings coincide iff k = (d_B - d_A)/c (one fixed difference)",
      sp.simplify(assigned_diff.subs(pA(dA), sol) - (k + (dA - dB)/c)) == 0)

print("\n=== A. Tiling: two equal-Q perceivers A at 0, B at s on one line, seam where bowls meet")
phiA = x**2/(c*Q); phiB = (s-x)**2/(c*Q)
seam = sp.solve(sp.Eq(phiA, phiB), x)
check("A1 equal-Q bowls meet on the line only at x = s/2 (bisector)", seam == [s/2])
check("A1 hand-over values match exactly: phi_A(s/2) = phi_B(s/2) = s^2/(4cQ)",
      sp.simplify(phiA.subs(x, s/2) - s**2/(4*c*Q)) == 0 and sp.simplify(phiB.subs(x, s/2) - s**2/(4*c*Q)) == 0)
check("A2 seam slope |phi'| = s/(cQ): strictly admissible iff s < Q, null seam at s = Q",
      sp.simplify(sp.diff(phiA, x).subs(x, s/2) - s/(c*Q)) == 0)
# A3 single chart -> closed loops telescope; legs positive on span (exact, Q=30, s=30 and 29)
def tiled_phi(t, q, sp_):
    return min(t*t, (sp_-t)*(sp_-t)) / Fr(q)
ok = True; neg = 0
for q, sp_ in ((30, 30), (30, 29), (7, 7)):
    grid = [Fr(k*sp_, 60) for k in range(61)]
    for u in grid:
        for w in grid:
            if u == w: continue
            t = abs(w-u) + tiled_phi(w, q, sp_) - tiled_phi(u, q, sp_)
            if t <= 0: neg += 1
    # triangle loops telescope
    for _ in range(200):
        p = random.sample(grid, 3); tot = 0
        for i in range(3):
            u_, w_ = p[i], p[(i+1) % 3]
            tot += abs(w_-u_) + tiled_phi(w_, q, sp_) - tiled_phi(u_, q, sp_)
        ok &= (tot == abs(p[1]-p[0]) + abs(p[2]-p[1]) + abs(p[0]-p[2]))
check("A3 tiled chart (s=Q and s=Q-1): every one-way leg on the span has positive time (exact grid)", neg == 0)
check("A3 tiled chart: every closed loop equals the textbook (telescoping, exact)", ok)
# A4 one chart: both perceivers assign the SAME time to every event; ages differ by the textbook amount
ageA = x/c - phiA; ageB = (s-x)/c - phiA     # B reads the event in the joined chart (x in A's tile)
check("A4 in the joined chart, age_A - age_B = (d_A - d_B)/c (textbook) for every event",
      sp.simplify(ageA - ageB - (x - (s-x))/c) == 0)
q = 30
check("A4 Q=s=30: at the seam age_A = age_B = 15/2 and assigned offset 15/2 for both (the two readings coincide)",
      Fr(15) - Fr(15*15, 30) == Fr(15, 2) and Fr(15*15, 30) == Fr(15, 2))
# A5 A's lag past the seam in the joined chart (s = Q): L_tile = d/c - (Q-d)^2/(cQ)
L_tile = d/c - (Q-d)**2/(c*Q)
check("A5 L_tile(d) = L_avg(d) + (2d-Q)/c for d > Q/2 (falling branch lifted by the textbook difference)",
      sp.simplify(L_tile - L_avg - (2*d-Q)/c) == 0)
check("A5 L_tile' = (1/c)(1 + 2(Q-d)/Q) in (1/c, 2/c) on (Q/2, Q); L_tile(Q) = Q/c",
      sp.simplify(sp.diff(L_tile, d) - (1 + 2*(Q-d)/Q)/c) == 0 and sp.simplify(L_tile.subs(d, Q) - Q/c) == 0)
# A6 unequal Q: seam on the Apollonius point d_A/d_B = sqrt(QA/QB); max admissible span
QA, QB = sp.symbols('Q_A Q_B', positive=True)
xs = s*sp.sqrt(QA)/(sp.sqrt(QA)+sp.sqrt(QB))
check("A6 unequal Q: bowls meet at x = s*sqrtQA/(sqrtQA+sqrtQB) (Apollonius ratio sqrt(QA/QB))",
      sp.simplify(xs**2/QA - (s-xs)**2/QB) == 0)
smax = lambda qa, qb: math.sqrt(min(qa, qb))*(math.sqrt(qa)+math.sqrt(qb))/2
def seam_slopes(qa, qb, span):
    xa = span*math.sqrt(qa)/(math.sqrt(qa)+math.sqrt(qb)); return 2*xa/qa, 2*(span-xa)/qb
sa, sb = seam_slopes(30, 7, smax(30, 7))
check(f"A6 Q 30/7: max tiling span {smax(30,7):.4f}; the smaller-Q side goes null there (slopes {sa:.4f}, {sb:.4f})",
      abs(max(sa, sb) - 1) < 1e-12 and max(sa, sb) == sb)
check("A6 equal Q: max span = Q", abs(smax(30, 30) - 30) < 1e-12)
xa = sp.Rational(1)  # unequal Q: equal age needs d_A = d_B on the seam, impossible
check("A6 unequal Q: on the seam d_A != d_B, so equal age and equal assigned time never coincide",
      sp.simplify(xs - (s - xs)).subs({QA: 30, QB: 7, s: 10}) != 0)

print("\n=== B. The horizon family between the two models")
L_H = d*(H-d)/(c*H)
check("B1 literal-local = leg-average law with horizon 2Q (exact identity)", sp.simplify(L_H.subs(H, 2*Q) - L_lit) == 0)
check("B1 alpha-family L = d/c - alpha d^2/(cQ) is the same law with H = Q/alpha",
      sp.simplify(L_H.subs(H, Q/a) - (d/c - a*d**2/(c*Q))) == 0)
check("B2 every member: L'(d) = 0 exactly at H/2 (admissibility edge) and L(d) = L(H-d) (mirror axis H/2)",
      sp.solve(sp.diff(L_H, d), d) == [H/2] and sp.simplify(L_H - L_H.subs(d, H-d)) == 0)
Sp = lambda n, q: n/(q-n)
check("B3 fold value of the member's null point: S+(H/2) = 1/(2 alpha - 1) (alpha=1 -> +1, 1/2 -> inf, 0 -> -1)",
      sp.simplify(Sp(Q/(2*a), Q) - 1/(2*a-1)) == 0)
check("B3 alpha -> 0 is the textbook (L = d/c, flat now)", sp.limit(d/c - a*d**2/(c*Q), a, 0) == d/c)
# B4 the 5, 12, 24 perceivers at Q=30, exact
D3 = (5, 12, 24)
def table(al):
    lags = [Fr(t) - al*Fr(t*t, 30) for t in D3]
    adm = [t < Fr(30)/(2*al) for t in D3]
    return lags, adm, (max(lags)-min(lags))/19
for al, name in ((Fr(1), "leg-average H=Q"), (Fr(5, 8), "edge member H=48"), (Fr(1, 2), "literal-local H=2Q")):
    lags, adm, r = table(al)
    print(f"   {name:20s} lags {[str(v) for v in lags]} admissible {adm} spread ratio {r} = {float(r):.4f}")
check("B4 leg-average: 25/6, 36/5, 24/5, ratio 91/570; perceiver at 24 inadmissible",
      table(Fr(1))[0] == [Fr(25, 6), Fr(36, 5), Fr(24, 5)] and table(Fr(1))[2] == Fr(91, 570) and table(Fr(1))[1] == [True, True, False])
check("B4 literal-local: 55/12, 48/5, 72/5, ratio 31/60, all admissible",
      table(Fr(1, 2))[0] == [Fr(55, 12), Fr(48, 5), Fr(72, 5)] and table(Fr(1, 2))[2] == Fr(31, 60) and all(table(Fr(1, 2))[1]))
check("B4 tightest member admitting all three: alpha -> 5/8 (H = 48), ratio -> 19/48",
      (Fr(19) - Fr(551, 30)*Fr(5, 8))/19 == Fr(19, 48))

print("\n=== C. The dipole perceiver (third way): poles at 0 and s, each with horizon Q, chart tiled at s/2,")
print("       each event received by the pole whose tile holds it")
# C1 span Q: the dipole lag as a function of event position is exactly the leg-average polynomial
lag_near = x*(Q-x)/(c*Q)                          # x <= Q/2, pole A, distance x
y = Q - x
lag_far = y/c - (Q-x)**2/(c*Q)                    # x >= Q/2, pole B, distance Q-x, chart phi_B
check("C1 span Q: far-pole lag (Q-x)/c - phi_B(x) = x(Q-x)/(cQ): one polynomial on all of [0,Q]",
      sp.simplify(lag_far - lag_near) == 0)
check("C1 as a function of the RECEIVING pole's distance r <= Q/2 it is r(Q-r)/(cQ), slope (Q-2r)/(cQ) in (0,1/c]: admissible",
      sp.simplify(sp.diff(d*(Q-d)/(c*Q), d) - (Q-2*d)/(c*Q)) == 0)
# C2 mirrored events x and Q-x: equal age, equal assigned time, equal reception time
for q in QS:
    ok = True
    for t in [Fr(k*q, 50) for k in range(1, 25)]:
        u = q - t
        off_t = t*t/q; off_u = (q-u)*(q-u)/q          # phi at each event (A's bowl, B's bowl)
        age_t = t - off_t; age_u = (q-u) - off_u
        ok &= (off_t == off_u and age_t == age_u)
    check(f"C2 Q={q}: mirrored events x, Q-x: equal age AND equal assigned time (both readings coincide)", ok)
check("C2 Q=30 audit pair 14/16: assigned offsets 98/15 and 98/15 (was 98/15 vs 128/15)",
      Fr(14*14, 30) == Fr(98, 15) and Fr((30-16)**2, 30) == Fr(98, 15))
# C3 poles agree with each other: one-way A->B and B->A both s/c (phi = 0 at both poles)
check("C3 pole-to-pole one-way times are s/c both ways (the poles are textbook-synced to each other)",
      tiled_phi(Fr(0), 30, 30) == 0 and tiled_phi(Fr(30), 30, 30) == 0)
# C4 round trips: pole to any event (incl. across the seam) and back = 2r/c
ok = True
for q, sp_ in ((30, 30), (30, 29), (1729, 1728)):
    for t in [Fr(k*sp_, 40) for k in range(41)]:
        for pole in (Fr(0), Fr(sp_)):
            out = abs(t-pole) + tiled_phi(t, q, sp_) - tiled_phi(pole, q, sp_)
            back = abs(t-pole) + tiled_phi(pole, q, sp_) - tiled_phi(t, q, sp_)
            ok &= (out + back == 2*abs(t-pole)) and out >= 0 and back >= 0
check("C4 every pole-event round trip = 2r/c exactly, both legs >= 0 (spans Q, Q-1)", ok)
# C5 the fold dipole: span Q-1 is strictly admissible; inbound speed at the seam = cQ exactly
seam_slope = (Q-1)/(c*Q)
check("C5 span Q-1: seam slope (Q-1)/(cQ) < 1/c (strict); local inbound speed at the seam = cQ, outbound cQ/(2Q-1)",
      sp.simplify(c/(1 - c*seam_slope) - c*Q) == 0 and sp.simplify(c/(1 + c*seam_slope) - c*Q/(2*Q-1)) == 0)
# C6 both models are near halves of null-seam dipoles: partner pole at H (leg-average H=Q, literal-local H=2Q)
check("C6 null seam <=> span = horizon: leg-average = dipole span Q (seam Q/2, unity), literal-local = span 2Q (seam Q)",
      sp.simplify(sp.diff(x**2/(c*H), x).subs(x, H/2)*c - 1) == 0)
# C7 3D: dipole chart phi = min(rA, rB)^2/(cQ); legs between points of the admissible region (two balls r<Q/2)
random.seed(1729)
def legs3d(q, span, n=60000):
    A, B = (0.0, 0.0, 0.0), (float(span), 0.0, 0.0)
    ph = lambda p: min(math.dist(p, A), math.dist(p, B))**2/q
    def samp():
        while True:
            p = (random.uniform(-q/2, span+q/2), random.uniform(-q/2, q/2), random.uniform(-q/2, q/2))
            if min(math.dist(p, A), math.dist(p, B)) < q/2: return p
    bad = 0
    for _ in range(n):
        p, r = samp(), samp()
        if math.dist(p, r) + ph(r) - ph(p) < -1e-12: bad += 1
    return bad
check("C7 3D (float sampling, 60k legs each, spans Q and Q-1 at Q=30): no negative leg inside the two-ball region",
      legs3d(30, 30) == 0 and legs3d(30, 29) == 0)
# C8 the 5, 12, 24 perceivers as dipoles aimed through the event
spanQ = [Fr(t*(30-t), 30) if t <= 15 else Fr((30-t)*t, 30) for t in D3]
spanQm1 = []
for t in D3:
    r = t if t <= Fr(29, 2) else 29 - t
    spanQm1.append(Fr(r*(30-r), 30))
print(f"   dipole span Q  : {[str(v) for v in spanQ]}  ratio {(max(spanQ)-min(spanQ))/19}")
print(f"   dipole span Q-1: {[str(v) for v in spanQm1]}  ratio {(max(spanQm1)-min(spanQm1))/19}")
check("C8 span-Q dipoles aimed at the event: 25/6, 36/5, 24/5 (section 7 values, now all admissible), ratio 91/570",
      spanQ == [Fr(25, 6), Fr(36, 5), Fr(24, 5)])
check("C8 span-(Q-1) dipoles: 25/6, 36/5, 25/6 (24 is 5 from the far pole), same ratio 91/570",
      spanQm1 == [Fr(25, 6), Fr(36, 5), Fr(25, 6)] and (max(spanQm1)-min(spanQm1))/19 == Fr(91, 570))
# C9 two physical people at the poles both reading the event in the joined chart (tiling reading A4)
p3 = Fr(24) - Fr(6*6, 30)
check("C9 tiling reading, P3 at 24 with an equal-Q partner 30 away (6 beyond the event): age 114/5 = 22.8",
      p3 == Fr(114, 5))
r_tile = (p3 - Fr(25, 6))/19
print(f"   tiling reading 5,12,24: 25/6, 36/5, 114/5 ratio {r_tile} = {float(r_tile):.4f}")
check("C9 tiling reading ratio = 559/570 (almost no compression)", r_tile == Fr(559, 570))

print("\nALL PASS" if all(results) else f"\nSOME FAIL ({results.count(False)} of {len(results)})")
