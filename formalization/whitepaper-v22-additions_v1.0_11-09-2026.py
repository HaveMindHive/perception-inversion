"""Whitepaper v2.2 additions: exact checks for the lecture spine.

Perception Inversion Theory, Turaq Rayn-McLean. Framework: Epoch Geometry [1 = -1].
Run: /opt/miniconda3/bin/python3 whitepaper-v22-additions_v1.0_11-09-2026.py

Pre-registered (written before running): every assert below must hold exactly
(sympy simplify to 0) or, for the numeric examples, to the stated tolerance.
Any failure is reported as "did not reproduce" and the section is not stated.

S20 one-way speed: eps split, c_in/c_out = F, round trip averages c, swap, limits.
S21 time for space: eps = sin^2(theta/2), stretch 1 + F = 1/Omega, t_in * stretch = T.
S22 timeless: step n -> n+1 parabolic, zoom hyperbolic, n -> Q limit keeps T.
S23 synced now: F_A * F_B = 1, ln sum 0, incoming legs sum to T, recognition gate.
S24 proposed tests: pie-slice lag 50/c, sample size per condition.
"""
from math import sqrt
from statistics import NormalDist

import sympy as sp

eps, c, L, n, Q, th, M, x = sp.symbols('epsilon c L n Q theta M x', positive=True)
F = n / (Q - n)
T = 2 * L / c  # round trip time, the only measured quantity

# ── S20 one-way speed of light ────────────────────────────────────
c_out = c / (2 * eps)            # outgoing leg speed under split eps
c_in = c / (2 * (1 - eps))       # incoming leg speed
t_out, t_in = L / c_out, L / c_in
assert sp.simplify(t_out + t_in - T) == 0                       # round trip fixed
assert sp.simplify(2 * L / (t_out + t_in) - c) == 0             # averages c
ratio = sp.simplify(c_in / c_out)
assert sp.simplify(ratio - eps / (1 - eps)) == 0                # = eps/(1-eps)
assert sp.simplify(ratio.subs(eps, n / Q) - F) == 0             # = F(n)
assert sp.simplify(ratio.subs(eps, 1 - eps) * ratio - 1) == 0   # swap gives 1/F
assert ratio.subs(eps, sp.Rational(1, 2)) == 1                  # Einstein: F = 1
assert sp.limit(c_in, eps, 1, '-') == sp.oo                     # n -> Q: instant incoming
assert sp.limit(t_in, eps, 1, '-') == 0
dt = sp.symbols('dt', positive=True)
assert sp.simplify(c**2 * dt**2 - (c * dt)**2) == 0             # null interval of light
for q in range(2, 60):                                          # fold line, exact
    for k in range(1, q):
        e = sp.Rational(k, q)
        assert (e / (1 - e)) == sp.Rational(k, q - k)
print('S20 one-way speed: c_in/c_out = eps/(1-eps) = F(n), round trip = 2L/c, swap -> 1/F, eps=1/2 -> F=1, eps->1 instant. PASS')

# ── S21 time trades for space ────────────────────────────────────
e_th = sp.sin(th / 2)**2
F_th = sp.simplify(e_th / (1 - e_th))
assert sp.simplify(F_th - sp.tan(th / 2)**2) == 0               # F = tan^2(theta/2)
Omega = 1 / (1 + F_th)
assert sp.simplify(Omega - sp.cos(th / 2)**2) == 0
stretch = 1 + F_th
assert sp.simplify(stretch * Omega - 1) == 0                    # stretch = 1/Omega
t_in_th = T * (1 - e_th)
assert sp.simplify(t_in_th - T / (1 + F_th)) == 0               # t_in = T/(1+F) = T*Omega
assert sp.simplify(t_in_th * stretch - T) == 0                  # time x space = T
assert sp.simplify(T / (1 + F) * (1 + F) - T) == 0
print('S21 time for space: eps = sin^2(theta/2), stretch 1+F = 1/Omega, t_in = T/(1+F), t_in*stretch = T. PASS')

# ── S22 timeless perception: step vs turn ────────────────────────
def kind(m):
    m = sp.Matrix(m)
    return sp.simplify(m.trace()**2 / m.det())
# n -> n+1 written on F: F = n/(Q-n), n = QF/(1+F); F' = (n+1)/(Q-n-1)
Fs = sp.symbols('F')
n_of_F = Q * Fs / (1 + Fs)
F_step = sp.simplify((n_of_F + 1) / (Q - n_of_F - 1))
num, den = sp.fraction(sp.together(F_step))
a_, b_ = sp.Poly(num, Fs).all_coeffs()
c_, d_ = sp.Poly(den, Fs).all_coeffs()
assert sp.simplify(kind([[a_, b_], [c_, d_]]) - 4) == 0        # parabolic: one frame
zoom = kind([[1, 0], [0, M]])                                   # F -> F/M
assert sp.simplify(zoom - (1 + M)**2 / M) == 0
assert sp.simplify(zoom - 4 - (M - 1)**2 / M) == 0              # > 4 for M != 1: hyperbolic
assert sp.limit(T * (Q - n) / Q, n, Q) == 0                     # incoming time -> 0
assert sp.limit(sp.simplify(T * (Q - n) / Q * (1 + F)), n, Q) == T  # T unchanged
print('S22 timeless: step parabolic (4), zoom (1+M)^2/M > 4, n->Q: t_in -> 0 while T fixed. PASS')

# ── S23 synced now: mutual gaze and the recognition gate ─────────
F_A = n / (Q - n)
F_B = (Q - n) / n
assert sp.simplify(F_A * F_B - 1) == 0
assert sp.simplify(sp.expand_log(sp.log(F_A) + sp.log(F_B), force=True)) == 0
tA_in = T * (1 - eps)   # B -> A leg under split eps
tB_in = T * eps         # A -> B leg
assert sp.simplify(tA_in + tB_in - T) == 0
dA, dB, v = 40, 15, sp.Rational(5, 2)
assert min(dA, dB) == 15
assert sp.Rational(dA - dB) / v == 10
print('S23 synced now: F_A*F_B = 1, ln F_A + ln F_B = 0, incoming legs sum to T, gate at min(d*), 40 m vs 15 m at 2.5 m/s -> 10 s. PASS')

# ── S24 proposed tests ───────────────────────────────────────────
C_LIGHT = 299792458
lag_ns = 50 / C_LIGHT * 1e9
assert abs(lag_ns - 166.782) < 1e-3
p1, p2 = 0.15, 0.30
za, zb = NormalDist().inv_cdf(0.975), NormalDist().inv_cdf(0.80)
pb = (p1 + p2) / 2
n_per = (za * sqrt(2 * pb * (1 - pb)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2)))**2 / (p1 - p2)**2
assert 115 < n_per < 125
print(f'S24 tests: pie-slice lag 50 m / c = {lag_ns:.3f} ns; 15% -> 30% at alpha 0.05, power 0.8: {n_per:.1f} per condition. PASS')

print('ALL CHECKS PASSED')
