# Quick checks of "Closure Defects and Atom-Interferometer Phase Shear" Results A-D.
from mpmath import mp, mpf, zeta, siegeltheta, zetazero, exp, mpc, pi, floor
import sympy as sp, statistics as st
mp.dps = 30
# A: chi(1/2+it) = e^{-2i theta}
for t in [5, 14.134725, 50, 100.5]:
    s = mpc(0.5, t); r = zeta(s)/zeta(1-s)
    assert abs(r - exp(-2j*siegeltheta(t))) < mpf(10)**-25 and abs(abs(r)-1) < mpf(10)**-25
print("A ok")
# B: offset of theta(gamma_n)/pi from n-1, first N zeros
mp.dps = 20; N = 300
off = [float(siegeltheta(zetazero(n).imag)/pi - (n-1)) for n in range(1, N+1)]
print(f"B: N={N} mean={st.mean(off):.4f} sd={st.stdev(off):.3f} min={min(off):.3f} max={max(off):.3f}")
# C: curvature of ds^2 = c(x)^2 dt^2 - dx^2, c = c0(1-a/x^2)
x, a, c0 = sp.symbols('x a c0', positive=True); c = c0*(1-a/x**2)
K = sp.simplify(-sp.diff(c, x, 2)/c); print("C: K =", sp.factor(K))
assert sp.simplify(K - 6*a/(x**2*(x**2-a))) == 0
h, m, lam, Ac = 6.62607015e-34, 87*1.66053906660e-27, 3e-3, 1.0
thr = h/(m*lam*Ac); print(f"C: c^2K threshold = {thr:.3e} s^-2; a limit at L=1 m = {thr/(6*299792458**2):.2e} m^2")
# D: L(8,q) chirality and classes
assert not any((q*q) % 8 == 7 for q in range(8))
cls = {frozenset({q % 8, -q % 8, pow(q, -1, 8), -pow(q, -1, 8) % 8}) for q in (1, 3, 5, 7)}
print("D: classes", [sorted(c) for c in cls], "| 1729 mod 8 =", 1729 % 8)
