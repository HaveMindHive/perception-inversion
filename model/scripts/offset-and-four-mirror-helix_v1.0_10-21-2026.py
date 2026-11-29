"""Section 17: the one-unit offset and the four-mirror helix (10-21-2026).

Notation (light only, Q free; polarity never assigned):
  S+(n) = n/(Q-n)  fold (diverging side)        S-(n) = n/(n+Q)  converging side
  G(n)  = Q n/(Q+n) = Q*S-(n)  Abdelkader's map measured from the observer (section 1)
  A(n)  = n + Q     order restart (RAMTORQ section 7)
  T(n)  = Q n/(Q^2-(Q-1)n)    corrected passage (fixed points 0 and Q)
  E     = A o S+    fold passage followed by order restart
  R_c(n) = c - n    Euclidean reflection about c/2
Every check states its failure condition in the comment above it. Exact (sympy / Fraction) wherever possible.
"""
from fractions import Fraction as Fr
import math, cmath
import numpy as np
import sympy as sp

QS = (7, 10, 13, 19, 30, 91, 1729)          # odd and even, fold primes, products, k-levels
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"   {detail}" if detail else ""))

Q, n, k, mu, d, c = sp.symbols('Q n k mu d c')
zero = lambda e: sp.simplify(sp.together(e)) == 0
Sp  = lambda x: x/(Q-x);           Spi = lambda x: Q*x/(1+x)
Sm  = lambda x: x/(x+Q)
G   = lambda x: Q*x/(Q+x);         Gi  = lambda x: Q*x/(Q-x)
D   = lambda x: x/Q;               Di  = lambda x: Q*x
A   = lambda x: x+Q;               Ai  = lambda x: x-Q
T   = lambda x: Q*x/(Q**2-(Q-1)*x); Ti = lambda x: Q**2*x/(Q+(Q-1)*x)
Sv  = lambda x: x/(Q-x)            # fold value (same formula as S+, read as a coordinate)

# Moebius matrices (exact) for projective orbits and trace tests
def M_Sp(q): return sp.Matrix([[1, 0], [-1, q]])
def M_T(q):  return sp.Matrix([[q, 0], [-(q-1), q**2]])
def M_A(q, s=None): return sp.Matrix([[1, q if s is None else s], [0, 1]])
def M_Sm(q): return sp.Matrix([[1, 0], [1, q]])
def tr2det(M): return sp.nsimplify(sp.simplify(M.trace()**2/M.det()))
def apply(M, z):      # z is a Fraction/int or 'inf'
    a, b, cc, dd = [sp.Rational(v) for v in M]
    if z == 'inf': return 'inf' if cc == 0 else a/cc
    den = cc*z + dd
    return 'inf' if den == 0 else (a*z + b)/den

# =========================================================== PART A. THE ONE-UNIT OFFSET
print("\n== A1. Inverted coordinate u = Q/n: every map is affine")
u = sp.symbols('u')
inv = lambda f: sp.simplify(Q/f(Q/u))              # map written in u
check("G is the unit step u -> u+1 (Abdelkader's mirror = one step in Q/n)", zero(inv(G) - (u+1)))
check("D (PIF dilatation n -> n/Q) is u -> Q u", zero(inv(D) - Q*u))
check("S+ is u -> Q(u-1) = D o G^-1", zero(inv(Sp) - Q*(u-1)) and zero(Sp(n) - D(Gi(n))))
check("S- is u -> Q(u+1) = D o G", zero(inv(Sm) - Q*(u+1)) and zero(Sm(n) - D(G(n))))

print("\n== A2. The corrected passage T: fixed points 0 and Q")
check("T = G o S+ (fold, then Abdelkader's mirror)", zero(T(n) - G(Sp(n))))
check("T = Q * (S- o S+) (both sides of the line, read back in position units)", zero(T(n) - Q*Sm(Sp(n))))
check("T = G o D o G^-1 (PIF dilatation seen through the Geocosmos; G sends infinity to Q)",
      zero(T(n) - G(D(Gi(n)))) and sp.limit(G(n), n, sp.oo) == Q)
phi = lambda x: Q*x/(Q-1); phii = lambda x: (Q-1)*x/Q
check("T = phi S+ phi^-1 with phi(n) = Qn/(Q-1): the offset is a change of unit, not a shift", zero(T(n) - phi(Sp(phii(n)))))
fx = sp.solve(sp.Eq(T(n), n), n)
check("fixed points of T are exactly {0, Q}", set(fx) == {0, Q}, f"{fx}")
dT = sp.diff(T(n), n)
check("multipliers: T'(0) = 1/Q, T'(Q) = Q (same pair as S+)", zero(dT.subs(n, 0) - 1/Q) and zero(dT.subs(n, Q) - Q))
fxSmSp = sp.solve(sp.Eq(Sm(Sp(n)), n), n)
check("S- o S+ alone has far end Q+1; S+ has Q-1; T sits exactly between at Q", set(fxSmSp) == {0, Q+1}, f"{fxSmSp}")
check("S(T(n)) = S(n)/Q: on the cylinder zeta = ln S, T is a pure height step ln Q", zero(Sv(T(n)) - Sv(n)/Q))

print("\n== A3. Symmetries of T land on Q/2 (exact, symbolic Q)")
R = lambda cc: (lambda x: cc - x)
check("reciprocity mirror x -> Q-x reverses T exactly: R T R = T^-1", zero(R(Q)(T(R(Q)(n))) - Ti(n)))
check("x -> Q-1-x does NOT reverse T", not zero(R(Q-1)(T(R(Q-1)(n))) - Ti(n)))
check("x -> Q-x does NOT reverse S+ (the old mismatch)", not zero(R(Q)(Sp(R(Q)(n))) - Spi(n)))
PT = lambda x: Q*x/(2*x-Q)
check("P_T(x) = Qx/(2x-Q): involution, commutes with T, fixes 0 and Q", zero(PT(PT(n)) - n) and zero(PT(T(n)) - T(PT(n)))
      and PT(sp.Integer(0)) == 0 and zero(PT(Q) - Q))
check("P_T swaps unity Q/2 and infinite distance EXACTLY at every Q (section 10 had it only as Q -> inf)",
      zero(sp.denom(sp.together(PT(n))).subs(n, Q/2)) and zero(sp.limit(PT(n), n, sp.oo) - Q/2))
check("P_T is S -> -S on fold values", zero(Sv(PT(n)) + Sv(n)))
# mirror plane: |S| = 1  <=>  Re x = Q/2 (random complex points)
rng = np.random.default_rng(17)
ok = True
for q in QS:
    y = rng.normal(size=200)*q
    z = q/2 + 1j*y
    ok &= np.allclose(np.abs(z/(q-z)), 1.0)
check("T's mirror plane |S| = 1 is the line Re x = Q/2; unity (S=1) and infinite distance (S=-1) both lie on it", ok)
# two Apollonius mirrors |S| = Q^(1/4) then Q^(-1/4) compose to T
def inv_circle(z, cc, r): return cc + r**2/np.conj(z-cc)
def apoll(lam, q):  # |x|/|x-q| = lam
    cc = (0 - lam**2*q)/(1-lam**2); r = lam*q/abs(1-lam**2); return cc, r
z0 = rng.normal(size=300)*5 + 1j*rng.normal(size=300)*5
errs = []
for q in QS:
    zz = z0*q/5
    img = inv_circle(inv_circle(zz, *apoll(q**0.25, q)), *apoll(q**-0.25, q))
    errs.append(np.abs(img - q*zz/(q**2-(q-1)*zz)).max()/q)
check("two Apollonius mirrors |S| = Q^(1/4) then Q^(-1/4) give T (all Q)", max(errs) < 1e-8, f"max rel err {max(errs):.1e}")

print("\n== A4. What the one unit IS (exact identities)")
check("R_Q o R_(Q-1) = n -> n+1: reciprocity and the S+ flow mirror differ by the counting step", zero(R(Q)(R(Q-1)(n)) - (n+1)))
I_rQ = lambda x: Q/x
check("the counting step n -> n+1 seen through the inversion of radius sqrt(Q) (rR = Q) IS the Geocosmos G",
      zero(I_rQ((I_rQ(n)) + 1) - G(n)))
I_Q = lambda x: Q**2/x
check("the order restart A (n -> n+Q) is G seen through Abdelkader's own inversion of radius Q (rR = Q^2)", zero(I_Q(G(I_Q(n))) - A(n)))
check("S+ = G^-1 o T: the fold passage is the corrected passage minus one Geocosmos step", zero(Sp(n) - Gi(T(n))))
# half-unit shift y = n + 1/2: moves the problem, cannot delete it
y = sp.symbols('y')
Spy = lambda yy: Sp(yy - sp.Rational(1, 2)) + sp.Rational(1, 2)
fy = sp.solve(sp.Eq(Spy(y), y), y)
check("half-unit shift: S+ fixed points become 1/2 and Q-1/2 (centre Q/2) ...", set(fy) == {sp.Rational(1, 2), Q - sp.Rational(1, 2)}, f"{fy}")
check("... but fold-value reciprocity moves to y <-> Q+1-y: still one unit apart (affine-invariant)",
      zero(Sv(y - sp.Rational(1, 2))*Sv((Q+1-y) - sp.Rational(1, 2)) - 1))
# pole theorem: f(d) = mu d/(1 + beta d) with far fixed point p has pole p/(1-mu)
p_ = sp.symbols('p')
f_ = mu*d/(1 + (mu-1)*d/p_)
check("pole theorem: any passage fixing 0 with far end p and multiplier mu has its pole at p/(1-mu) != p",
      zero(sp.solve(sp.Eq(1 + (mu-1)*d/p_, 0), d)[0] - p_/(1-mu)) and zero(f_.subs(d, p_) - p_))
ok = True
for q in QS:
    for kk in range(1, 7):
        m_ = Fr(1, q**kk)
        PS = Fr(q-1)/(1-m_); PT_ = Fr(q)/(1-m_)
        ok &= PS == Fr(q**kk*(q-1), q**kk-1) and PT_ == Fr(q**(kk+1), q**kk-1)
    ok &= Fr(q-1)/(1-Fr(1, q)) == q and Fr(q)/(1-Fr(1, q)) == Fr(q*q, q-1)
check("S+: end Q-1, pole Q.  T: end Q, pole Q^2/(Q-1).  k passages: poles -> Q-1 (S+) and -> Q (T); exact k=1..6", ok)
# origin sphere: passage n -> kS+(n), k = 1 - rho/a
kk_ = sp.symbols('kappa')
fk = sp.solve(sp.Eq(kk_*Sp(n), n), n)
check("origin-sphere passage n -> (1-rho/a) S+(n) has far end Q-(1-rho/a): the '1' is Abdelkader's scale factor",
      set(fk) == {0, Q - kk_}, f"{fk}")
check("its multiplier at the perceiver is (1-rho/a)/Q: removing the offset (rho = a) collapses the map to 0",
      zero(sp.diff(kk_*Sp(n), n).subs(n, 0) - kk_/Q))

print("\n== A5. RAMTORQ's own fold values live on T's cylinder")
ok = True
for q in QS:
    for m in range(-3*q, 4*q):
        if m == q: continue
        FR = Fr(abs(m), abs(q-m))                         # RAMTORQ Def 6.1: F = n/|Q-n|
        ok &= FR == abs(Fr(m, q-m))                       # = |S| = e^h on the T-cylinder
check("RAMTORQ F(n) = |n|/|Q-n| = |S(n)| = e^h exactly (height on T's cylinder; the sign is the arc)", ok)
check("RAMTORQ table at Q=10: F(11)=11, F(19)=19/9, F(20)=2, F(5)=1", [Fr(m, abs(10-m)) for m in (11, 19, 20, 5)] == [11, Fr(19, 9), 2, 1])
ok = all(abs(Fr(kk*q-1, q-(kk*q-1)))*abs(Fr(1-(kk-1)*q, q-(1-(kk-1)*q))) == 1 for q in QS for kk in range(2, 30))
check("fold reciprocal pairs kQ-1 <-> 1-(k-1)Q are h <-> -h (T's height-0 mirror), k=2..29", ok)
ok = True
for q in QS:
    prod = Fr(1)
    for kk in range(1, 25):
        prod *= abs(Fr(kk*q-1, q-(kk*q-1))); ok &= prod == kk*q-1
check("telescoping: product of F over the folds Q-1, 2Q-1, ..., kQ-1 equals kQ-1 (heights stack to ln(kQ-1))", ok)
ok = all(abs(Fr(m, m-(q-1))) != abs(Fr(m, q-m)) for q in QS for m in range(1, 3*q) if m not in (q-1, q))
check("RAMTORQ F is NOT the height on the S+ cylinder (|n/(n-(Q-1))| differs at every tested n)", ok)

print("\n== A6. Type theorem: translations can never be symmetries of a passage")
for q in QS:
    t_hyp = tr2det(M_T(q)); t_par = tr2det(M_A(q, 2*q-1))
    # fail if they could be conjugate or commute (needs same type and a shared fixed set)
    ok = t_hyp == sp.Rational((q+1)**2, q) and t_par == 4 and t_hyp != 4
    ok &= not zero(T(n).subs(Q, q) + (2*q-1) - T(n + 2*q - 1).subs(Q, q))
    check(f"Q={q}: T is hyperbolic (tr^2/det={(q+1)**2}/{q}), closure translation is parabolic (4); no coordinate change relates them", ok)

print("\n== A7. Cells of width 1: mirrors at the half-orders kQ/2")
refl_cell = lambda m, e: 2*e - (m + 1)                     # interval [m, m+1) mirrored about edge e -> left edge
ok = all(refl_cell(m, Fr(q, 2)) == q-1-m and refl_cell(m, q) == 2*q-1-m for q in QS for m in range(-3*q, 3*q))
check("cell reflection about edge Q/2 is n -> Q-1-n (S+'s flow mirror); about edge Q is n -> 2Q-1-n (closure partner)", ok)
ok = all(refl_cell(0, Fr(kk*q, 2)) == kk*q - 1 and 2*Fr(kk*q, 2) - 0 == kk*q for q in QS for kk in range(1, 40))
check("structural fold kQ-1 = the perceiver's cell 0 reflected in the mirror at kQ/2; singularity kQ = its edge 0 reflected (k=1..39)", ok)
ok = True
for q in QS:
    for m in range(-3*q, 3*q):
        neg_inner = -1 - m          # inner-edge label '-m' on the negative side = cell index -1-m
        ok &= (2*q - 1 - m) - neg_inner == 2*q            # partners differ by two orders exactly
check("closure -n ~ 2Q-1-n with the negative side labelled by its inner edge = mirrors at the two dipole edges 0 and Q (period 2Q)", ok)
ok = True
for q in QS:
    # left-edge label: -m is cell index -m = reflection of cell m-1 at edge 0 -> one cell off except on mirror edges
    off = [m for m in range(-3*q, 3*q) if (m % q) and (2*m) % q]
    ok &= all((-m) != -1 - m for m in off)
check("with left-edge labels on both sides the literal rule is one cell off (the '-1')", ok)
ok = True
for q in (7, 13, 19, 91, 1729):
    lo, hi = Fr(q-1, 2), Fr(q+1, 2)
    ok &= Sv(lo).subs(Q, q)*Sv(hi).subs(Q, q) == 1 and (Sv(hi)-Sv(lo)).subs(Q, q) == sp.Rational(4*q, q*q-1)
check("odd Q: the now is the self-mirror CELL [(Q-1)/2, (Q+1)/2]; width 1 in position, 4Q/(Q^2-1) in fold value", ok,
      "the one-unit offset and the 4/Q now are the same cell at two scales")

print("\n== A8. Closure becomes exact once the passage is paired with the order restart: E = A o S+")
E  = lambda x: A(Sp(x));   Ei = lambda x: Spi(Ai(x))
Ep = lambda x: Ai(Sm(x))   # the converging-side twin (point reflection of E)
check("point reflection n -> -n carries E to E' = A^-1 o S- (the converging side's fold + restart)", zero(-E(-n) - Ep(n)))
check("RAMTORQ closure reflection n -> 2Q-1-n REVERSES E exactly: R E R = E^-1", zero(R(2*Q-1)(E(R(2*Q-1)(n))) - Ei(n)))
check("n -> 2Q-n, Q-n, Q-1-n do NOT reverse E", all(not zero(R(cc)(E(R(cc)(n))) - Ei(n)) for cc in (2*Q, Q, Q-1)))
tau = lambda x: x + 2*Q - 1; taui = lambda x: x - 2*Q + 1
check("the identification n -> n+(2Q-1) (i.e. -n ~ 2Q-1-n) carries E' onto E^-1 exactly: "
      "converging side forward = diverging side backward", zero(tau(Ep(taui(n))) - Ei(n)))
ET = lambda x: A(T(x)); ETi = lambda x: Ti(Ai(x))
check("corrected world: n -> 2Q-n reverses A o T exactly (edge closure, period 2Q)", zero(R(2*Q)(ET(R(2*Q)(n))) - ETi(n)))
check("A = R_(2Q-1) o R_(Q-1) (restart = closure mirror after flow mirror) and R_(Q-1) o S+ is an involution",
      zero(R(2*Q-1)(R(Q-1)(n)) - A(n)) and zero(R(Q-1)(Sp(R(Q-1)(Sp(n)))) - n))
for q in QS:
    ME = M_A(q)*M_Sp(q)
    orb = [sp.Integer(0)]
    for _ in range(4): orb.append(apply(ME, orb[-1]))
    ok = orb == [0, q, 'inf', q-1, 2*q-1]
    pal = all((2*q-1-a if a != 'inf' else 'inf') == b for a, b in zip(orb, orb[::-1]))
    ok &= all(sp.Rational(1)*apply(ME, q - Fr(1, kk)) == (kk+1)*q - 1 for kk in range(1, 30))
    t = tr2det(ME)
    th = 2*math.acos(1/(2*math.sqrt(q)))
    per = any((ME**p).is_diagonal() and (ME**p)[0, 0] == (ME**p)[1, 1] for p in range(1, 61))
    check(f"Q={q}: E-orbit of the perceiver 0 -> Q -> inf -> Q-1 -> 2Q-1 (palindrome under 2Q-1-n); E(Q-1/k) = (k+1)Q-1; "
          f"E elliptic tr^2/det={t}, turn {math.degrees(th):.3f} deg, no period <= 60", ok and pal and t == sp.Rational(1, q) and not per)
check("E's fixed points are (2Q-1 +- i sqrt(4Q-1))/2: its axis stands on the closure mirror Re n = Q-1/2",
      all(zero(E(r) - r) for r in [((2*Q-1) + sp.I*sp.sqrt(4*Q-1))/2, ((2*Q-1) - sp.I*sp.sqrt(4*Q-1))/2]))
check("A o T fixed points Q +- iQ/sqrt(Q-1) (axis on the singularity); tr^2/det = 4/Q",
      all(zero(ET(r) - r) for r in [Q + sp.I*Q/sp.sqrt(Q-1), Q - sp.I*Q/sp.sqrt(Q-1)]) and zero(tr2det(M_A(Q)*M_T(Q)) - 4/Q))
per = {q: next((p for p in range(1, 61) if ((M_A(q)*M_T(q))**p).is_diagonal() and ((M_A(q)*M_T(q))**p)[0, 0] == ((M_A(q)*M_T(q))**p)[1, 1]), None)
       for q in (2, 3, 4, 7, 10, 30)}
check("A o T closes only at Q=2 (period 4) and Q=4 (period 3) among tested Q; Q=3 half-angle = arccos(1/sqrt 3) = 54.7356 deg",
      per == {2: 4, 3: None, 4: 3, 7: None, 10: None, 30: None}, f"periods {per}")

# =========================================================== PART B. FOUR-MIRROR HELIX
print("\n== B1. The turn pair supplied by the line (dipole 0, Q)")
ok = True
for q in QS:
    zz = z0*q/5
    S = zz/(q-zz)
    conjr = np.conj(zz)                                                   # the real line itself
    circ = inv_circle(zz, q/2, q/2)                                       # circle on diameter [0, Q]
    ok &= np.allclose(conjr/(q-conjr), np.conj(S)) and np.allclose(circ/(q-circ), -np.conj(S))
    ok &= np.allclose(inv_circle(np.conj(zz), q/2, q/2), q*zz/(2*zz-q))    # composite = P_T
check("real line = meridian arg S = 0; circle on diameter [0,Q] (centre = unity) = meridian arg S = pi/2; "
      "their composite is P_T (S -> -S), a half-turn", ok)
print("\n== B2. Four mirrors from the line make a helix; turn quantum pi")
ok = True
for q in QS:
    zz = z0*q/5
    h = inv_circle(inv_circle(zz, *apoll(q**0.125, q)), *apoll(q**-0.125, q))      # height ln sqrt(Q)
    H1 = inv_circle(np.conj(h), q/2, q/2)                                            # then turn pi
    S0 = zz/(q-zz); S1 = H1/(q-H1)
    ok &= np.allclose(S1, -S0/math.sqrt(q))
    H1b = H1
    h2 = inv_circle(inv_circle(H1b, *apoll(q**0.125, q)), *apoll(q**-0.125, q))
    H2 = inv_circle(np.conj(h2), q/2, q/2)
    ok &= np.allclose(H2, q*zz/(q**2-(q-1)*zz), rtol=1e-8, atol=1e-8*q)
check("H: S -> -S/sqrt(Q) built from 2 Apollonius + 2 line-supplied meridians; H o H = T exactly (m = 1)", ok)
for q in QS:
    t = cmath.sqrt(-1/math.sqrt(q)); val = ((t + 1/t)**2)
    check(f"Q={q}: H is loxodromic with real negative tr^2/det = {val.real:.4f} (a turn of pi plus a climb; never two mirrors)",
          val.real < 0 and abs(val.imag) < 1e-12)
check("with only the line-supplied turn pair, the turn per pair is pi, so m is a half-integer: m = j/2; "
      "integer m -> passage T, half-integer -> T o P_T", zero(Sv(T(PT(n))) + Sv(n)/Q))
print("\n== B3. The S- pair is not a turn pair")
for q in QS:
    t = tr2det(M_Sm(q)*M_Sp(q))
    check(f"Q={q}: S- o S+ is hyperbolic (tr^2/det = {t}), far end Q+1: four real mirrors climb but never turn",
          t == sp.Rational((q*q+1)**2, q*q) and t > 4)
print("\n== B4. Orders are not levels of the climb")
for q in QS:
    lnq = math.log(q)
    hs = [math.log(abs((kk*q-1)/(q-(kk*q-1)))) for kk in range(2, 14)] + [math.log(kk/(kk-1)) for kk in range(2, 14)]
    hit = [x for x in hs if abs(x/(lnq/2) - round(x/(lnq/2))) < 1e-9]
    check(f"Q={q}: kQ-1 and kQ (k>=2) are not on helix levels (multiples of ln Q/2); they pile up at h = 0 (infinite distance)", not hit)
print("\n== B5. Cone ratio per turn")
for q in QS:
    ok = True
    for m_ in (0.5, 1, 2, q):
        tau = 1/m_                       # one full turn
        S0 = 1e-9 + 0j                   # near the perceiver end
        St = S0*q**-tau*cmath.exp(2j*math.pi*m_*tau)
        n0, nt = q*S0/(1+S0), q*St/(1+St)
        ratio = abs(n0)/abs(nt)
        ok &= abs(ratio/(q**(1/m_)) - 1) < 1e-6
    check(f"Q={q}: per-turn radius ratio about the dipole end is Q^(1/m): m=1/2 -> {q**2}, m=1 -> {q}, m=Q -> {q**(1/q):.5f}", ok)
hh = np.linspace(-3, 3, 13)
check("sphere embedding (poles at 0 and Q): latitude radius = sech h, stationary at the now h = 0",
      np.allclose(2*np.exp(hh)/(1+np.exp(2*hh)), 1/np.cosh(hh)))

# =========================================================== PART C. ROUND TRIP ON EVERY CONSTRUCTION
print("\n== C. Round trip 2d/c (inbound on the map, outbound on its point reflection, speed = log-slope)")
def times(f, rel=False):
    f0 = f.subs(d, 0) if rel else 0
    e_in = sp.simplify(d*sp.diff(f, d)/(f - f0))
    fr = -f.subs(d, -d); fr0 = fr.subs(d, 0) if rel else 0
    e_out = sp.simplify(d*sp.diff(fr, d)/(fr - fr0))
    return sp.simplify(d/(c*e_in)), sp.simplify(d/(c*e_out))
P_ = sp.symbols('P')
fam = mu*d/(1 + (mu-1)*d/Q)                    # T family: fixed points 0, Q, any (complex) multiplier
ti, to = times(fam)
check("T family, any multiplier mu (all windings m, complex branch): round trip = 2d/c", zero(ti + to - 2*d/c))
check("lag on the T family = d(P-d)/(cP) with horizon P = Q/(1-mu) (pole); T itself: P = Q^2/(Q-1)",
      zero(ti - d*(Q/(1-mu) - d)/(c*Q/(1-mu))))
cons = {"T": T(d), "S- o S+": Sm(Sp(d)), "(1-rho/a) S+": kk_*Sp(d), "H (m=1)": -Sv(d)/sp.sqrt(Q),
        "T o P_T (m=1/2)": T(PT(d))}
cons["H (m=1)"] = (Q*(-Sv(d)/sp.sqrt(Q)))/(1 + (-Sv(d)/sp.sqrt(Q)))
for name, f in cons.items():
    ti, to = times(f)
    check(f"{name}: round trip = 2d/c exactly", zero(ti + to - 2*d/c), f"lag = {sp.factor(ti)}")
ti, _ = times(cons["H (m=1)"]); PH = Q*sp.sqrt(Q)/(sp.sqrt(Q)+1)
ti2, _ = times(cons["T o P_T (m=1/2)"]); PH2 = Q**2/(Q+1)
check("helix horizons are real at these maps: H (m=1) P = Q sqrt Q/(sqrt Q + 1); T o P_T (m=1/2) P = Q^2/(Q+1)",
      zero(ti - d*(PH-d)/(c*PH)) and zero(ti2 - d*(PH2-d)/(c*PH2)))
ti, to = times(E(d))
bad = sp.simplify(ti + to - 2*d/c)
check("E = A o S+ with the ABSOLUTE log-slope: round trip FAILS (the rule assumes the perceiver is fixed)", not zero(bad), f"excess {sp.factor(bad)}")
ti, to = times(E(d), rel=True)
check("E with the log-slope taken from the perceiver's image (f(d)-f(0)): round trip = 2d/c, lag = S+'s d(Q-d)/(cQ)",
      zero(ti + to - 2*d/c) and zero(ti - d*(Q-d)/(c*Q)))
ti, to = times(d + 2*Q - 1, rel=True)
check("closure translation (relative log-slope): textbook, round trip 2d/c", zero(ti + to - 2*d/c))
ok = True
for q in QS:
    for dd in [Fr(j, 3) for j in range(1, 3*q, max(1, q//4))]:
        mu_ = Fr(1, q); beta = (mu_-1)/q
        t_in, t_out = dd*(1+beta*dd), dd*(1-beta*dd)
        ok &= t_in + t_out == 2*dd and t_in == dd*(Fr(q*q, q-1)-dd)/Fr(q*q, q-1)
check("exact Fractions, all Q: T round trip 2d and lag horizon Q^2/(Q-1)", ok)

# =========================================================== numbers
print("\n== numbers")
for q in QS:
    print(f"Q={q:5d}  E turn {math.degrees(2*math.acos(1/(2*math.sqrt(q)))):8.3f} deg   AoT turn {math.degrees(2*math.acos(1/math.sqrt(q))):8.3f} deg   "
          f"T pole {q*q/(q-1):10.4f}   cone/turn m=1/2 {q**2}, m=1 {q}, m=Q {q**(1/q):.5f}")
fails = [nm for nm, ok in results if not ok]
print(f"\n{len(results)} checks. " + ("ALL PASS" if not fails else f"SOME FAIL: {fails}"))
