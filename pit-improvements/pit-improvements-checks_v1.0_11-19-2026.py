"""PIT improvements, checks (11-19-2026). Theory: Turaq Rayn-McLean. Checks: Claude (agent).
Every claim in pit-improvements_v1.0_11-19-2026.md that carries math is checked here.
Exact (sympy / Fraction) where the claim is an identity; floats with stated tolerance otherwise.
Pre-registered expectations are written in each block's docstring line BEFORE the assert.
Run: python3 pit-improvements-checks_v1.0_11-19-2026.py   (a few seconds)
"""
from fractions import Fraction as Fr
from math import log, log10, sqrt, asin, pi, gcd, isclose
import sympy as sp

n, Q, p, th, M, e, x = sp.symbols('n Q p theta M e x', positive=True)
F = n / (Q - n)
ok = lambda name: print(f"PASS {name}")

# ---------- I1. Area, occupation, partition function, leak ----------
# Expect: cap of height n on a sphere of diameter Q has area pi*Q*n (Archimedes), fraction n/Q;
# F = enclosed/beyond area ratio; Omega = 1/(1+F) = 1/Z with Z = 1 + exp(-e), e = -ln F; leak/(4 pi) = n/Q.
R = Q / 2
cap = 2 * sp.pi * R * n
assert sp.simplify(cap / (4 * sp.pi * R**2) - n / Q) == 0
assert sp.simplify(cap / (4 * sp.pi * R**2 - cap) - F) == 0
Z = 1 + sp.exp(-(-sp.log(F)))
assert sp.simplify(1 / Z - (Q - n) / Q) == 0
assert sp.simplify(4 * sp.pi * n / Q / (4 * sp.pi) - cap / (4 * sp.pi * R**2)) == 0
ok("I1 area share = occupation; Omega = 1/Z = beyond share; leak/4pi = enclosed share")

# ---------- I2. Information geometry is the sphere ----------
# Expect: with p = sin^2(theta/2) (whitepaper Cor 5.2), the Fisher metric dp^2/(p(1-p)) = dtheta^2,
# and the thermodynamic metric Var(e) de^2 (two-state, gap e = -ln(p/(1-p))) is the same metric.
pp = sp.sin(th / 2)**2
dp = sp.diff(pp, th)
assert sp.simplify(dp**2 / (pp * (1 - pp)) - 1) == 0
de_dp = sp.diff(-sp.log(p / (1 - p)), p)                      # = -1/(p(1-p))
assert sp.simplify(de_dp + 1 / (p * (1 - p))) == 0
assert sp.simplify(p * (1 - p) * de_dp**2 - 1 / (p * (1 - p))) == 0   # Var(e) de^2 = dp^2/(p(1-p))
# Fisher-Rao length from p=0 to p=1 is pi; from unity to an end is pi/2
assert sp.simplify(2 * sp.asin(sp.sqrt(1)) - 2 * sp.asin(0) - sp.pi) == 0
# log-odds coordinate diverges at both ends while the angle stays finite
lo = sp.log(p / (1 - p))
assert sp.limit(lo, p, 0, '+') == -sp.oo and sp.limit(lo, p, 1, '-') == sp.oo
H = -(p * sp.log(p) + (1 - p) * sp.log(1 - p))
assert sp.simplify(H.subs(p, sp.Rational(1, 2)) - sp.log(2)) == 0
assert sp.limit(H, p, 0, '+') == 0 and sp.limit(H, p, 1, '-') == 0
ok("I2 Fisher = thermodynamic metric = dtheta^2; hole at information distance pi; ln F infinite at both ends; entropy ln2 at unity, 0 at ends")

# ---------- I3. The 'little past' is the sum of KL steps ~ half the sum of squared angle steps ----------
# Expect (pre-registered): (a) lattice excess W - dA equals sum KL(p_k || p_{k-1}) to 1e-12;
# (b) excess / (1/2 sum dtheta^2) -> 1, within 3% at Q = 1729 and closer at 1e5;
# (c) share of the excess paid in cells k <= sqrt(Q) is between 0.45 and 0.65 for Q >= 1000;
# (d) an equal-angle protocol with the same endpoints and the same number of steps costs less, for every Q >= 10,
#     and the lattice/equal-angle ratio grows with Q.
def kl(a, b): return a * log(a / b) + (1 - a) * log((1 - a) / (1 - b))
def lattice(Qv):
    k0 = Qv // 2
    e_ = lambda k: -log(k / (Qv - k))
    th_ = lambda k: 2 * asin(sqrt(k / Qv))
    W = sum((k / Qv) * (e_(k - 1) - e_(k)) for k in range(k0, 1, -1))
    dA = log(1 + k0 / (Qv - k0)) - log(1 + 1 / (Qv - 1))
    KL = [kl(k / Qv, (k - 1) / Qv) for k in range(k0, 1, -1)]
    S = 0.5 * sum((th_(k) - th_(k - 1))**2 for k in range(k0, 1, -1))
    near = sum(kl(k / Qv, (k - 1) / Qv) for k in range(k0, 1, -1) if k <= sqrt(Qv))
    # equal-angle protocol: same start (k0/Q) and end (1/Q), same number of sudden steps
    N = k0 - 1
    t0, t1 = th_(k0), th_(1)
    ps = [__import__('math').sin((t0 + (t1 - t0) * j / N) / 2)**2 for j in range(N + 1)]
    eqa = sum(kl(ps[j], ps[j + 1]) for j in range(N))
    return W, dA, sum(KL), S, near / sum(KL), eqa
prev_ratio = 0
print("   Q      excess       sumKL        ratio_to_half_dtheta2  share_k<=sqrtQ  equal-angle  lattice/equal-angle  lattice-ln2")
for Qv in (10, 30, 100, 1000, 1728, 1729, 10000, 100000):
    W, dA, sKL, S, share, eqa = lattice(Qv)
    exc = W - dA
    r = exc / eqa
    print(f"  {Qv:6d}  {exc:.6e}  {sKL:.6e}  {exc/S:.4f}               {share:.3f}          {eqa:.4e}   {r:.3f}              {W-log(2):+.3e}")
    assert abs(exc - sKL) < 1e-12
    assert exc > eqa
    if Qv >= 1000: assert 0.45 < share < 0.65
    if Qv == 1729: assert abs(exc / S - 1) < 0.03
    if Qv == 100000: assert abs(exc / S - 1) < 0.02
    if Qv in (10, 100, 1000, 10000, 100000): assert r > prev_ratio; prev_ratio = r
ok("I3 excess = sum KL; ~ half sum of squared angle steps; ~half paid in first sqrt(Q) cells; equal-angle stepping is cheaper")

# ---------- I4. Coin vs ends: one line read in T and in 1/T ----------
# Expect: with unit gap, beta = -ln F, T = 1/beta. T -> +0 at n->0, T -> -0 at n->Q, T -> +inf / -inf either side of unity.
# The angle chart theta is finite and smooth at all three points.
Qn = sp.Integer(1729)
Tn = -1 / sp.log(n / (Qn - n))
assert sp.limit(Tn, n, 0, '+') == 0 and sp.limit(Tn, n, Qn, '-') == 0
assert sp.limit(Tn, n, Qn / 2, '-') == sp.oo and sp.limit(Tn, n, Qn / 2, '+') == -sp.oo
assert (Tn.subs(n, 1) > 0) == True and (Tn.subs(n, 1728) < 0) == True
thn = 2 * sp.asin(sp.sqrt(n / Qn))
assert [thn.subs(n, v) for v in (0, Qn / 2, Qn)] == [0, sp.pi / 2, sp.pi]
ok("I4 T-chart fails at the coin (+inf meets -inf); beta/log-odds chart fails at the ends; angle chart fails nowhere")

# ---------- I5. Compton / Schwarzschild: Planck at the coin; crossing time sqrt2 t_P ----------
# Expect: F = r_s / lambdabar = 2 (m/m_P)^2; unity at m = m_P/sqrt2; t_C = t_S at t = sqrt2 t_P;
# sqrt(t_C t_S) = sqrt2 t_P for every m (the page's sqrt(t_C t_S / 2) = t_P is the same identity divided by 2);
# a microscope zoom L -> L/M on this map is F -> M^2 F: hyperbolic, fixes 0 and inf, crosses unity at finite M.
m, hb, G, c, L = sp.symbols('m hbar G c L', positive=True)
mP = sp.sqrt(hb * c / G); tP = sp.sqrt(hb * G / c**5)
tC = hb / (m * c**2); tS = 2 * G * m / c**3
Fm = tS / tC
assert sp.simplify(Fm - 2 * (m / mP)**2) == 0
ms = sp.solve(sp.Eq(Fm, 1), m)[0]
assert sp.simplify(ms - mP / sp.sqrt(2)) == 0
assert sp.simplify(tC.subs(m, ms) - sp.sqrt(2) * tP) == 0
assert sp.simplify(sp.sqrt(tC * tS) - sp.sqrt(2) * tP) == 0
assert sp.simplify(sp.sqrt(tC * tS / 2) - tP) == 0
mL = hb / (L * c)                                   # probe whose reduced Compton length is L
FL = sp.simplify(Fm.subs(m, mL))
assert sp.simplify(FL.subs(L, L / M) - M**2 * FL) == 0
assert sp.solve(sp.Eq(FL, 1), L)[0] == sp.sqrt(2) * sp.sqrt(hb * G / c**3)
tP_num = sqrt(1.054571817e-34 * 6.67430e-11 / 299792458.0**5)
print(f"   t_P = {tP_num:.4e} s; crossing sqrt2 t_P = {sqrt(2)*tP_num:.4e} s; h-convention crossing 2 sqrt(pi) t_P = {2*sqrt(pi)*tP_num:.4e} s")
assert isclose(sqrt(2) * tP_num, 7.624e-44, rel_tol=1e-3)
ok("I5 Planck at unity of the mass map; crossing at sqrt2 t_P; microscope zoom crosses unity, ends at m -> inf (pure horizon)")

# ---------- I6. 'Planck scalarly further than the big bang' (standard-model distances, cited) ----------
# Expect: from a 1 m perceiver, decades to l_P exceed decades to the horizon; crossover scale sqrt(l_P R) ~ 1e-5..1e-4 m.
lP = 1.616255e-35
for Rname, Rv in (("particle horizon 4.40e26 m", 4.40e26), ("c x age 1.30e26 m", 299792458.0 * 4.351e17)):
    dP, dR = log10(1.0 / lP), log10(Rv / 1.0)
    cross = sqrt(lP * Rv)
    print(f"   from 1 m: {dP:.2f} decades in to l_P, {dR:.2f} decades out to {Rname}; equal at {cross:.2e} m")
    assert dP > dR and 1e-5 < cross < 1e-4
ok("I6 for any perceiver larger than ~0.05-0.09 mm, Planck is more decades away than the horizon")

# ---------- I7. Zoom as an odds update ----------
# Expect: F -> F/M is ln F -> ln F - ln M (= log2 M bits of log-odds); two zooms add; the angle moves by
# tan(theta/2) -> tan(theta/2)/sqrt(M) (since F = tan^2(theta/2)); entropy erased from unity all the way to IP=IO is ln 2
# (finite) while the log-odds shift needed is infinite (third-law form: approached, never reached in finitely many finite steps).
M1, M2, Fs = sp.symbols('M1 M2 F', positive=True)
assert sp.simplify(sp.log(Fs / M1 / M2) - (sp.log(Fs) - sp.log(M1) - sp.log(M2))) == 0
assert sp.simplify(sp.tan(th / 2)**2 / M - (sp.tan(th / 2) / sp.sqrt(M))**2) == 0
assert sp.simplify(H.subs(p, sp.Rational(1, 2)) - sp.limit(H, p, 0, '+') - sp.log(2)) == 0
# angle step for a fixed zoom shrinks to 0 near IP=IO: d theta / d(ln F) = sin(theta)/2
assert sp.simplify(sp.diff(2 * sp.atan(sp.exp(x / 2)), x) - sp.sin(2 * sp.atan(sp.exp(x / 2))) / 2) == 0
ok("I7 zoom = log-odds shift ln M; composes additively; one bit from the coin to IP=IO; angle per zoom -> 0 at the ends")

# ---------- I8. Two observers: view difference is a zoom; discrete shared information ----------
# Expect: a chart map with ratio k = d_B/d_A shifts log-odds by ln k (nodal model N2 rapidity); mutual gaze k = 1 -> 0.
# Discrete: I(x mod QA ; x mod QB) = log2 gcd(QA, QB) bits, 0 failures over 2..40.
dA_, dB_ = sp.symbols('d_A d_B', positive=True)
assert sp.simplify(sp.log(Fs * dB_ / dA_) - sp.log(Fs) - sp.log(dB_ / dA_)) == 0
from math import log2
bad = 0
for a in range(2, 41):
    for b in range(2, 41):
        Lc = a * b // gcd(a, b); joint = {}
        for xx in range(Lc): joint[(xx % a, xx % b)] = joint.get((xx % a, xx % b), 0) + 1
        I = sum(cc / Lc * log2((cc / Lc) * a * b) for cc in joint.values())
        bad += not isclose(I, log2(gcd(a, b)), abs_tol=1e-9)
assert bad == 0
ok("I8 view difference = zoom of power d_B/d_A; discrete perceivers share log2 gcd(QA,QB) bits")

# ---------- I9. Ledger: the forms of the now at odd Q ----------
# Expect: F gap 4Q/(Q^2-1) exact; log-odds gap 2 ln((Q+1)/(Q-1)) = 4/Q + 4/(3Q^3) + O(Q^-5);
# enclosed curvature (leak) per cell exactly 4 pi/Q, so leak-per-cell / pi = 4/Q exactly; p cell 1/Q; Doppler b cell 2/Q.
for Qv in range(3, 1730, 2):
    mm = (Qv - 1) // 2
    assert Fr(mm + 1, mm) - Fr(mm, mm + 1) == Fr(4 * Qv, Qv * Qv - 1)
    assert Fr(4 * (mm + 1), Qv) - Fr(4 * mm, Qv) == Fr(4, Qv)               # leak/pi per cell (leak = 4 pi n/Q)
    assert (2 * Fr(mm + 1, Qv) - 1) - (2 * Fr(mm, Qv) - 1) == Fr(2, Qv)      # Doppler b per cell
s = sp.series(2 * sp.log((Q + 1) / (Q - 1)), Q, sp.oo, 6).removeO()
assert sp.simplify(s - (4 / Q + sp.Rational(4, 3) / Q**3 + sp.Rational(4, 5) / Q**5)) == 0
Qv = 1729
print(f"   Q=1729: 4/Q={4/Qv:.10f}  F-gap={4*Qv/(Qv*Qv-1):.10f}  log-odds gap={2*log((Qv+1)/(Qv-1)):.10f}  angle of now cell={2*(asin(sqrt(865/Qv))-asin(sqrt(864/Qv))):.10f}")
ok("I9 4/Q exact as leak per cell / pi; leading-order for the F gap and the log-odds gap")

# ---------- I10. Past IP = IO: two continuations ----------
# Expect: axial chart D = Q F scaled by mu < 0 gives F < 0 and negative lag (page Z6);
# sphere chart d = Q tan(theta/2) scaled by s < 0 gives the same F > 0 (theta -> -theta, through the focus), lag stays positive.
mu, s_, Fp = sp.symbols('mu s F_p')
lag = lambda f: f / (1 + f)**2
f_ax = (Fp * mu).subs({Fp: 1, mu: -sp.Rational(1, 100)})
assert f_ax < 0 and lag(f_ax) < 0
f_sp = ((sp.Integer(1) * s_)**2).subs(s_, -sp.Rational(1, 10))
assert f_sp > 0 and lag(f_sp) > 0
ok("I10 continuation past IP=IO is chart-dependent: axial -> polarity flip (negative lag); sphere -> through the focus (lag stays positive)")

print("ALL CHECKS PASSED")
