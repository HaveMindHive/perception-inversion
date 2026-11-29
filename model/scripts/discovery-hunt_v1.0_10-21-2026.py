#!/usr/bin/env python3
"""Section 19 discovery hunt: checks for every claim in
model/sections/section-19-discovery-hunt_v1.0_10-21-2026.md

Exact (sympy / Fraction) wherever possible; float checks state their tolerance.
Q is free (1729 is one frame). Light only. No polarity assigned.
Ends with ALL PASS or SOME FAIL.
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
import sympy as sp

N_PASS = 0
FAILS = []


def check(name, cond):
    global N_PASS
    if cond:
        N_PASS += 1
    else:
        FAILS.append(name)
        print("FAIL:", name)


def factor_primes(q):
    return sorted(sp.factorint(q).keys())


def vp(x, p):
    """p-adic valuation of a nonzero Fraction."""
    x = Fr(x)
    assert x != 0
    a, b, v = x.numerator, x.denominator, 0
    while a % p == 0:
        a //= p; v += 1
    while b % p == 0:
        b //= p; v -= 1
    return v


def Sp(n, Q):  # S+ (diverging / fold side)
    return Fr(n) / (Q - n)


QS = [4, 7, 12, 13, 19, 30, 91, 1729]

n, Q, x, z, r, d = sp.symbols('n Q x z r d', real=True)
Sps = lambda m: m / (Q - m)
Sms = lambda m: m / (Q + m)
Spi = lambda m: Q * m / (1 + m)      # inverse of S+
Smi = lambda m: Q * m / (1 - m)      # inverse of S-

# =====================================================================
print("D1. Adelic counterflow: the fold axes run the flow the other way")
# =====================================================================
# 1a exact identity: S+(n) - (Q-1) = Q (n - (Q-1)) / (Q - n)
check("1a identity", sp.simplify(Sps(n) - (Q - 1) - Q * (n - (Q - 1)) / (Q - n)) == 0)
# 1b conjugacy: v = 1/n - 1/(Q-1) gives S+ : v -> Q v (exact, every place)
v = 1 / n - 1 / (Q - 1)
check("1b v -> Qv", sp.simplify((1 / Sps(n) - 1 / (Q - 1)) - Q * v) == 0)

# 1c product formula: at each dipole end the multiplier has adelic norm 1
for q in QS:
    prod = Fr(q)
    for p in factor_primes(q):
        prod *= Fr(1, p ** vp(q, p))      # |Q|_p
    check(f"1c product formula Q={q}", prod == 1)
# fold axes of 1729: |1729|_p = 1/p for p = 7, 13, 19 (the author's signal strengths)
check("1c signal strengths", [Fr(1, p ** vp(1729, p)) for p in (7, 13, 19)] == [Fr(1, 7), Fr(1, 13), Fr(1, 19)])

# 1d valuation law for p not dividing n: v_p(S+^k(n) - (Q-1)) = k e + v_p(n - (Q-1))
cnt = 0
for q in QS:
    for p in factor_primes(q):
        e = vp(q, p)
        for n0 in range(1, 120):
            if n0 % p == 0 or n0 == q - 1:
                continue
            m = Fr(n0)
            base = vp(m - (q - 1), p)
            ok = True
            for k in range(1, 6):
                m = Sp(m, q)
                if vp(m - (q - 1), p) != k * e + base:
                    ok = False
            check(f"1d Q={q} p={p} n={n0}", ok)
            cnt += 1
print(f"   valuation law checked on {cnt} (Q,p,n) orbits, k=1..5")

# 1e real place: every orbit (n != Q-1) goes to the perceiver 0, rate 1/Q
for q in (7, 30, 1729):
    for n0 in (1, 5, q // 2, q - 2, 3 * q):
        m = Fr(n0); vs = Fr(1, n0) - Fr(1, q - 1)
        for k in range(1, 8):
            m = Sp(m, q)
        check(f"1e v_k = Q^k v Q={q} n={n0}", Fr(1) / m - Fr(1, q - 1) == q ** 7 * vs)
        check(f"1e real -> 0 Q={q} n={n0}", abs(float(m)) < abs(n0) * 2.0 / q ** 6)

# 1f section 12 modular shadow is precision-1 of this: for p | Q, p not | n, S+(n) == Q-1 (mod p)
for q in (7, 13, 19, 30, 1729):
    for p in factor_primes(q):
        for r0 in range(1, 3 * p):
            if r0 % p == 0 or (q - r0) == 0:
                continue
            s = Sp(r0, q)
            check(f"1f shadow Q={q} p={p} r={r0}", (s.numerator * pow(s.denominator, -1, p) - (q - 1)) % p == 0)

# 1g zero-residue delay: v_p(n) = a >= 1  =>  n_k stays a zero residue at p while k e < a,
#    and n_k == Q-1 (mod p) once k e > a.   (squarefree Q: delay = a passages)
delays = {}
for q in (7, 30, 1729, 12):
    for p in factor_primes(q):
        e = vp(q, p)
        for a in (1, 2, 3):
            for mult in (1, 2, 4, 5, 8, 11):
                if mult % p == 0:
                    continue
                n0 = p ** a * mult
                if n0 in (q, q - 1):
                    continue
                m = Fr(n0); ok = True
                for k in range(1, 7):
                    if m == q:
                        break
                    m = Sp(m, q)
                    if m == 0:
                        break
                    val = vp(m, p)
                    if k * e < a and not val > 0:
                        ok = False
                    if k * e > a and not vp(m - (q - 1), p) >= 1:
                        ok = False
                check(f"1g delay Q={q} p={p} n={n0}", ok)
                delays[(q, p, a)] = Fr(a, e)
print("   zero-residue delay (passages) for Q=1729:",
      {k[1:]: str(vv) for k, vv in delays.items() if k[0] == 1729 and k[2] <= 2})

# 1h translations 2Z[1/Q] are dense on the real line but a lattice over R x prod Q_p
for q in (7, 30, 1729):
    ps = factor_primes(q)
    check(f"1h dense Q={q}", Fr(2, q ** 10) < Fr(1, 10 ** 8))
    bad = 0
    for k in range(0, 3):
        for a in range(-q ** k, q ** k + 1):
            xx = Fr(2 * a, q ** k)
            if xx == 0 or abs(xx) >= 1:
                continue
            if all(vp(xx, p) >= 0 for p in ps):   # integral at every fold axis
                bad += 1
    check(f"1h lattice Q={q}", bad == 0)

# =====================================================================
print("D2. The equal-Q elliptic band is exactly 2 wide because of the universal step 2")
# =====================================================================
# Universal element: S+ o S-^-1 (n) = n/(1-2n), no Q
P = sp.simplify(Sps(Smi(n)))
check("2a S+ S-^-1 = n/(1-2n)", sp.simplify(P - n / (1 - 2 * n)) == 0)
check("2a Q-free", Q not in P.free_symbols)
check("2a translation by -2 in 1/n", sp.simplify(1 / P - (1 / n - 2)) == 0)
# The other order has its pole on the mirror plane Q/2, and its ratio is the local inbound speed factor
P2 = sp.simplify(Smi(Sps(n)))
check("2b S-^-1 S+ = Qn/(Q-2n)", sp.simplify(P2 - Q * n / (Q - 2 * n)) == 0)
check("2b P2/n = Q/(Q-2r) local inbound factor", sp.simplify(P2 / n - Q / (Q - 2 * n)) == 0)
# Back-to-back equal-Q perceivers with gap x: A = S+, B(z) = -x + S-(z+x)
comp = sp.together(Sps(Smi(z + x) - x))
num, den = sp.fraction(comp)
pn, pd = sp.Poly(sp.expand(num), z), sp.Poly(sp.expand(den), z)
a_, b_ = pn.coeff_monomial(z), pn.coeff_monomial(1)
c_, d_ = pd.coeff_monomial(z), pd.coeff_monomial(1)
sigma = sp.factor((a_ + d_) ** 2 / (a_ * d_ - b_ * c_))
target = x * (x - 2) * (2 * Q + x) * (2 * Q + x - 2) / Q ** 2
check("2c sigma-4 factorization", sp.simplify(sigma - 4 - target) == 0)
# elliptic (0 <= sigma < 4) exactly for 0 < x < 2, at any Q > 1
for q in (2, 7, 30, 1729, 10 ** 6):
    for xv in [Fr(k, 10) for k in range(-5, 41)]:
        s = sigma.subs({Q: q, x: sp.Rational(xv.numerator, xv.denominator)})
        check(f"2c band Q={q} x={xv}", (0 <= s < 4) == (0 < xv < 2))
# large-Q limit: normalized trace -> -(2 - 2x), the trace of [[1,0],[-2,1]] [[1,x],[0,1]]
tr_norm = sp.simplify((a_ + d_) / sp.sqrt(a_ * d_ - b_ * c_))
lim = sp.limit(-2 + x * (x + 2 * Q - 2) / Q, Q, sp.oo)
check("2d trace form", sp.simplify(sp.sqrt(sigma) ** 2 - (-2 + x * (x + 2 * Q - 2) / Q) ** 2) == 0)
M = sp.Matrix([[1, 0], [-2, 1]]) * sp.Matrix([[1, x], [0, 1]])
check("2d limit = parabolic(2) x translation(x)", sp.simplify(lim + M.trace()) == 0)

# =====================================================================
print("D3. The two sides generate the Baumslag-Solitar group BS(1,Q)")
# =====================================================================
# In u = 1/n: S+ : u -> Qu - 1, S- : u -> Qu + 1 (affine)
check("3a S+ affine in 1/n", sp.simplify(1 / Sps(n) - (Q / n - 1)) == 0)
check("3a S- affine in 1/n", sp.simplify(1 / Sms(n) - (Q / n + 1)) == 0)
# t = S+ (u->Qu-1), a = translation u->u+2 (= (S+ S-^-1)^-1).  t a t^-1 = a^Q
U = sp.symbols('U')
t = lambda w: Q * w - 1
ti = lambda w: (w + 1) / Q
aa = lambda w: w + 2
check("3b BS relation t a t^-1 = a^Q", sp.simplify(t(aa(ti(U))) - (U + 2 * Q)) == 0)
# commutator [S+, S-] is translation by 2(Q-1) in 1/n, parabolic at the perceiver
cm = sp.simplify(Sps(Sms(Spi(Smi(n)))))
check("3c commutator", sp.simplify(1 / cm - (1 / n + 2 * Q - 2)) == 0)
# J(n) = -n swaps the sides: J S- J = S+
check("3d J S- J = S+", sp.simplify(-Sms(-n) - Sps(n)) == 0)
# R(n) = Q-1-n reverses the flow: R S+ R = S+^-1
check("3e R S+ R = S+^-1", sp.simplify((Q - 1 - Sps(Q - 1 - n)) - Spi(n)) == 0)
# adding R makes the group non-elementary: S- fixes {0, 1-Q}, R S- R fixes {Q-1, 2Q-2}, disjoint
for q in (7, 30, 1729):
    f1 = {0, 1 - q}; f2 = {q - 1 - y for y in f1}
    check(f"3f disjoint fixed pairs Q={q}", f1.isdisjoint(f2))
    for y in f2:
        yy = q - 1 - y
        check(f"3f R S- R fixes {y}", Fr(q - 1) - Fr(yy) / (q + yy) == y)
# reflections J (about 0), K (about Q/2), R (about (Q-1)/2): JK, JR, KR translate by Q, Q-1, 1
check("3g JK", sp.simplify(-(Q - n) - (n - Q)) == 0)
check("3g KR", sp.simplify((Q - (Q - 1 - n)) - (n + 1)) == 0)

# =====================================================================
print("D4. Curvature of the now: locally a hyperbolic plane of radius Q/2")
# =====================================================================
rr, th, ph, Qp = sp.symbols('r theta phi Q', positive=True)


def ricci_scalar(g, coords):
    dim = len(coords); gi = g.inv()
    Gam = [[[sum(gi[a, s] * (sp.diff(g[s, b], coords[c]) + sp.diff(g[s, c], coords[b])
                             - sp.diff(g[b, c], coords[s])) for s in range(dim)) / 2
             for c in range(dim)] for b in range(dim)] for a in range(dim)]
    Ric = sp.zeros(dim)
    for b in range(dim):
        for c in range(dim):
            Ric[b, c] = sum(sp.diff(Gam[a][b][c], coords[a]) - sp.diff(Gam[a][b][a], coords[c])
                            + sum(Gam[a][a][e] * Gam[e][b][c] - Gam[a][c][e] * Gam[e][b][a]
                                  for e in range(dim)) for a in range(dim))
    return sp.simplify(sum(gi[b, c] * Ric[b, c] for b in range(dim) for c in range(dim)))


f = rr ** 2 / Qp                       # bowl phi = r^2/(cQ), c = 1
A = 1 - sp.diff(f, rr) ** 2            # induced radial factor in Minkowski
g2 = sp.diag(A, rr ** 2)
R2 = ricci_scalar(g2, [rr, th])
K2 = sp.simplify(R2 / 2)
check("4a K(r) = -4/(Q^2 (1-4r^2/Q^2)^2)", sp.simplify(K2 + 4 / (Qp ** 2 * A ** 2)) == 0)
check("4a K(0) = -4/Q^2", sp.simplify(K2.subs(rr, 0) + 4 / Qp ** 2) == 0)
# total curvature inside r0 = -2 pi (gamma - 1), gamma = (1-(2 r0/Q)^2)^(-1/2)
r0 = sp.symbols('r0', positive=True)
tot = sp.integrate(K2 * sp.sqrt(A) * rr * 2 * sp.pi, (rr, 0, r0), conds='none')
gam = 1 / sp.sqrt(1 - (2 * r0 / Qp) ** 2)
for q in (7, 30, 1729):
    for frac in (Fr(1, 10), Fr(1, 4), Fr(2, 5), Fr(49, 100)):
        rv = sp.Rational(frac.numerator, frac.denominator) * q
        lhs = float(tot.subs({Qp: q, r0: rv}))
        rhs = float((-2 * sp.pi * (gam - 1)).subs({Qp: q, r0: rv}))
        check(f"4b total curvature Q={q} r0={frac}Q", abs(lhs - rhs) < 1e-9 * max(1, abs(rhs)))
# 3D now: scalar curvature at the perceiver = -24/Q^2 = 6 K
g3 = sp.diag(A, rr ** 2, rr ** 2 * sp.sin(th) ** 2)
R3 = ricci_scalar(g3, [rr, th, ph])
check("4c 3D scalar curvature at 0", sp.simplify(sp.limit(R3, rr, 0) + 24 / Qp ** 2) == 0)
# literal-local bowl phi = r^2/(2cQ): K(0) = -1/Q^2. Both satisfy K(0)*(null radius)^2 = -1
fL = rr ** 2 / (2 * Qp); AL = 1 - sp.diff(fL, rr) ** 2
KL = sp.simplify(ricci_scalar(sp.diag(AL, rr ** 2), [rr, th]) / 2)
check("4d literal K(0) = -1/Q^2", sp.simplify(KL.subs(rr, 0) + 1 / Qp ** 2) == 0)
check("4d K0 * rnull^2 = -1 (both)", sp.simplify(K2.subs(rr, 0) * (Qp / 2) ** 2 + 1) == 0
      and sp.simplify(KL.subs(rr, 0) * Qp ** 2 + 1) == 0)
# common origin of the two 4s: S+'(Q/2) = 4/Q and K(0) = -(2/Q)^2 both come from the unity point at Q/2
check("4e S+'(Q/2) = 4/Q", sp.simplify(sp.diff(Sps(n), n).subs(n, Q / 2) - 4 / Q) == 0)

# Constant-curvature completion: the hyperboloid of proper time Q/2 about F = (t = Q/2, r = 0)
fH = sp.sqrt(Qp ** 2 / 4 + rr ** 2) - Qp / 2
AH = 1 - sp.diff(fH, rr) ** 2
KH = sp.simplify(ricci_scalar(sp.diag(AH, rr ** 2), [rr, th]) / 2)
check("4f hyperboloid K = -4/Q^2 everywhere", sp.simplify(KH + 4 / Qp ** 2) == 0)
ser = sp.series(fH - f, rr, 0, 6).removeO()
check("4f agrees with the bowl to O(r^4)", sp.simplify(ser + rr ** 4 / Qp ** 3) == 0)
# its age L_H = d - phi_H: monotone, admissible (0 <= L' <= 2), bounded by Q/2, no d<->Q-d symmetry
LH = rr - fH
check("4g L_H(0)=0", sp.simplify(LH.subs(rr, 0)) == 0)
check("4g L_H -> Q/2", sp.limit(LH, rr, sp.oo) == Qp / 2)
dLH = sp.diff(LH, rr)
for q in (7, 30, 1729):
    vals = [float(dLH.subs({Qp: q, rr: q * k / 20})) for k in range(0, 400)]
    check(f"4g admissible Q={q}", all(0 <= w <= 2 for w in vals))
    check(f"4g symmetry broken Q={q}",
          abs(float(LH.subs({Qp: q, rr: q / 5})) - float(LH.subs({Qp: q, rr: 4 * q / 5}))) > 1e-3)
# round trip 2d by construction (gauge): out = d + phi, in = d - phi
check("4h round trip", sp.simplify((rr + fH) + (rr - fH) - 2 * rr) == 0)

# =====================================================================
print("D5. RAMTORQ six views: which pairs are reciprocal; age is the inside/outside invariant")
# =====================================================================
rev = lambda k: int(str(abs(k))[::-1])


def views(nn, q, sign):
    # sign=+1: definition 1.3 denominators n+Q; sign=-1: revised first-order denominators Q-n
    m = rev(nn)
    b = nn + q if sign > 0 else q - nn
    bm = m + q if sign > 0 else q - m
    return [Fr(nn, b), Fr(m, b), Fr(m, bm), Fr(b, nn), Fr(bm, m), Fr(rev(b), m)]


for sign, rng in ((+1, range(10, 1000)), (-1, range(1, 10))):  # Q-n first order: single digits only
    q = 10
    tot_ok = {"14": 0, "35": 0, "25": 0, "36": 0}; total = 0
    for nn in rng:
        if nn == q:
            continue
        try:
            V = views(nn, q, sign)
        except ZeroDivisionError:
            continue
        total += 1
        tot_ok["14"] += V[0] * V[3] == 1
        tot_ok["35"] += V[2] * V[4] == 1
        tot_ok["25"] += V[1] * V[4] == 1
        tot_ok["36"] += V[2] * V[5] == 1
    lab = "n+Q" if sign > 0 else "Q-n"
    print(f"   denominators {lab}, n in {rng.start}..{rng.stop - 1}: products = 1 for "
          f"V1V4 {tot_ok['14']}/{total}, V3V5 {tot_ok['35']}/{total}, V2V5 {tot_ok['25']}/{total}, V3V6 {tot_ok['36']}/{total}")
    check(f"5a V1V4 always ({lab})", tot_ok["14"] == total)
    check(f"5a V3V5 always ({lab})", tot_ok["35"] == total)
    if sign > 0:
        check("5a V2V5 not general", tot_ok["25"] < total)
        check("5a V3V6 not general", tot_ok["36"] < total)
# V3*V6 = 1 exactly when reversal commutes with adding Q: rev(n+Q) = rev(n) + Q
for nn in range(10, 1000):
    V = views(nn, 10, +1)
    check(f"5a V3V6 rule n={nn}", (V[2] * V[5] == 1) == (rev(nn + 10) == rev(nn) + 10))
# V2*V5 = 1 exactly at palindromes
for nn in range(10, 1000):
    V = views(nn, 10, +1)
    check(f"5a V2V5 rule n={nn}", (V[1] * V[4] == 1) == (rev(nn) == nn))
V = views(12, 10, +1)
check("5a example n=12: V2*V5 = 31/22", V[1] * V[4] == Fr(31, 22))
# digit reversal is not continuous/conformal: neighbours 10, 11, 12 -> 1, 11, 21
check("5b reversal breaks order", [rev(k) for k in (9, 10, 11, 12)] == [9, 1, 11, 21])
# inside/outside = reciprocity K: 1/S+(n) = S+(Q-n); the age is invariant under S -> 1/S
check("5c 1/S+(n) = S+(Q-n)", sp.simplify(1 / Sps(n) - Sps(Q - n)) == 0)
S = sp.symbols('S', positive=True)
age_S = Q * S / (1 + S) ** 2
check("5c age(d) = Q S/(1+S)^2", sp.simplify(age_S.subs(S, Sps(d)) - d * (Q - d) / Q) == 0)
check("5c age invariant S->1/S", sp.simplify(age_S.subs(S, 1 / S) - age_S) == 0)

# =====================================================================
print("D6. Fertility on the two sides of the mirror line, and the odd-Q now")
# =====================================================================
isprime = sp.isprime


def dp_minus(q, lim=5000):  # RAMTORQ def 5.1, converging/outbound S- side: n and n+Q prime
    return [k for k in range(1, lim) if isprime(k) and isprime(k + q)]


def dp_plus(q):            # fold/inbound S+ side: n and Q-n prime (unordered pairs)
    return [k for k in range(1, q // 2 + 1) if isprime(k) and isprime(q - k)]


fold_set = [7, 13, 19, 91, 133, 247, 1729]
for q in fold_set:
    check(f"6a S- side sterile Q={q}", dp_minus(q) == [])
    check(f"6a Q = 1 mod 6, Q+2 = 0 mod 3, Q={q}", q % 6 == 1 and (q + 2) % 3 == 0)
plus = {q: dp_plus(q) for q in fold_set}
print("   S+ side prime pairs {n, Q-n}:", {q: [(k, q - k) for k in v] for q, v in plus.items()})
check("6b S+ side: 7,13,19,91,133 fertile (one pair)", all(plus[q] == [2] for q in (7, 13, 19, 91, 133)))
check("6b S+ side: 247, 1729 sterile", plus[247] == [] and plus[1729] == [])
# odd Q: at most one S+ pair, and it is {2, Q-2}
for q in range(3, 400, 2):
    check(f"6c odd Q={q} S+ pairs subset of [2]", dp_plus(q) in ([], [2]))
# even Q: S+ pairs = shared-now prime pairs = Goldbach partitions (all >= 1 here)
for q in (4, 12, 30, 60, 1730):
    check(f"6c even Q={q} has shared-now prime pairs", len(dp_plus(q)) >= 1)
print("   even Q shared-now prime pairs:", {q: len(dp_plus(q)) for q in (30, 60, 1728, 1730)})
# odd-Q now: the two straddlers are a shared-now pair; the fold gap has zero age width
for q in (7, 13, 19, 91, 1729, 2001):
    lag = lambda dd: Fr(dd * (q - dd), q)
    lo, hi = (q - 1) // 2, (q + 1) // 2
    check(f"6d straddlers same age Q={q}", lag(lo) == lag(hi))
    check(f"6d deficit 1/(4Q) Q={q}", Fr(q, 4) - lag(lo) == Fr(1, 4 * q))
    check(f"6d fold gap 4Q/(Q^2-1) Q={q}", Sp(hi, q) - Sp(lo, q) == Fr(4 * q, q * q - 1))

# =====================================================================
print("D7. Self-perception")
# =====================================================================
# mirror self R A R = A^-1  =>  A o (R A R)^-1 = A^2, rate Q^2
A2 = sp.simplify(Sps(Sps(n)))
RARinv = Q - 1 - Spi(Q - 1 - n)          # (R A R)^-1 = R A^-1 R
check("7a (RAR)^-1 = A", sp.simplify(RARinv - Sps(n)) == 0)
check("7a A o (RAR)^-1 = S+^2", sp.simplify(Sps(RARinv) - A2) == 0)
check("7a S+^2 multiplier at 0 is 1/Q^2", sp.simplify(sp.diff(A2, n).subs(n, 0) - 1 / Q ** 2) == 0)
# point-reflected self J A J = S-  =>  A o (JAJ)^-1 = n/(1-2n), Q-free (D2)
# perceived distance of perceived distance: x -> x(1-x), x = d/Q (logistic at r=1)
xs = sp.symbols('xs')
check("7b c*lag/Q = x(1-x)", sp.simplify((d * (Q - d) / Q) / Q - (d / Q) * (1 - d / Q)) == 0)
check("7b 2-to-1 fold = shared now", sp.simplify((xs * (1 - xs)) - ((1 - xs) * xs)) == 0)
for x0 in (Fr(1, 3), Fr(1, 2), Fr(9, 10)):
    xv = float(x0)
    for k in range(1, 200001):
        xv = xv * (1 - xv)
    check(f"7c k*x_k -> 1 (x0={x0})", abs(200000 * xv - 1) < 1e-3)
# only self-consistent point (perceived at its own distance) is the perceiver itself
sol = sp.solve(sp.Eq(d * (Q - d) / Q, d), d)
check("7d only fixed point d=0", sol == [0])

print()
print(f"{N_PASS} checks passed, {len(FAILS)} failed")
print("ALL PASS" if not FAILS else "SOME FAIL")
