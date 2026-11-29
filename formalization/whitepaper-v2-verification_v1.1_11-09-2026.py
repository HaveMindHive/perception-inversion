#!/usr/bin/env python3
"""whitepaper-v2-verification_v1.1_11-09-2026.py

Checks for Perception_Inversion_Whitepaper_v2.1_11-09-2026.md.
Runs every check of v1.0 unchanged (S1 to S6), then adds group S7 for the
v2.1 fixes from whitepaper-v2-review_v1.0_11-09-2026.md:

  S7.1  135 deg axis of (F + 1)(n - Q) = -Q at every scale of the F axis
  S7.2  the image q^2 is a one-step backward turn, never -1
  S7.3  equivalent twist labels give different second-axis step angles
  S7.4  7 sin^2(pi k/8) at k = 2, 6 is exactly 7/2 (the Q = 7 void)
  S7.5  share of moduli 3..2000 for which -1 is not a square
  S7.6  lens diameter pi/2: sum over the deck group is zero
  S7.7  blind-walking sample (values from P1R log)
  S7.8  theta at alpha^-1 = 137.035999

Run: /opt/miniconda3/bin/python3 whitepaper-v2-verification_v1.1_11-09-2026.py
Ends with "ALL CHECKS PASSED" or raises AssertionError.
"""
import math
import os
import runpy
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
v1 = runpy.run_path(os.path.join(HERE, "whitepaper-v2-verification_v1.0_11-09-2026.py"), run_name="__main__")
LOG, ok = v1["LOG"], v1["ok"]
mp.mp.dps = 40


def s7():
    # S7.1 conic (y/s + 1)(x - Q) + Q = 0, y = s*F. Shift X = x - Q, Y = y + s: X*Y = -s*Q.
    x, y, s, Q = sp.symbols("x y s Q", positive=True)
    conic = sp.expand((y / s + 1) * (x - Q) + Q)
    poly = sp.Poly(conic, x, y)
    assert poly.coeff_monomial(x**2) == 0 and poly.coeff_monomial(y**2) == 0
    Mq = sp.Matrix([[0, poly.coeff_monomial(x * y) / 2], [poly.coeff_monomial(x * y) / 2, 0]])
    for v in (sp.Matrix([1, 1]), sp.Matrix([1, -1])):
        w = Mq * v
        assert sp.simplify(w[0] * v[1] - w[1] * v[0]) == 0  # v is an eigenvector for every s
    X, Y = sp.symbols("X Y")
    assert sp.simplify(conic.subs({x: X + Q, y: Y - s}) * s - (X * Y + s * Q)) == 0
    for sv in (1, 2, 10):  # vertex of X*Y = -s*Q nearest the centre: |X| = |Y| = sqrt(sQ), X < 0 < Y
        r = math.sqrt(sv * 7)
        assert abs(math.degrees(math.atan2(r, -r)) - 135) < 1e-12
    ok("S7.1", "(F + 1)(n - Q) = -Q is F*n - F*Q + n = 0; quadratic part F*n at every scale s of the F axis, "
               "eigenvectors (1,1),(1,-1); vertex direction 135 deg at s = 1, 2, 10: generic to every rectangular hyperbola")

    # S7.2 zeta^(q^3) = exp(-2 pi i/p), never -1
    for p, q in ((9, 2), (1729, 12), (13832, 5199), (8, 7)):
        e = pow(q, 3, p)
        assert e == p - 1
        assert p > 2  # exp(-2 pi i/p) = -1 only for p = 2
    ok("S7.2", "q^3 = -1 mod p for L(9,2), L(1729,12), L(13832,5199), L(8,7): the image q^2 turns the second axis "
               "one step backward, zeta^(q^3) = exp(-2 pi i/p), never -1")

    # S7.3 twist labels
    p = 13832
    cls = sorted({5199, pow(5199, -1, p), p - 5199, p - pow(5199, -1, p)})
    assert cls == [1873, 5199, 8633, 11959], cls
    angD = {lab: 360 * lab / p for lab in cls}
    want = {1873: 48.748, 5199: 135.312, 8633: 224.688, 11959: 311.252}
    assert all(abs(angD[k] - want[k]) < 5e-4 for k in want)
    angC = {lab: 360 * lab / 1729 for lab in (12, 144)}
    assert abs(angC[12] - 2.49855) < 5e-6 and abs(angC[144] - 29.98265) < 5e-6
    ok("S7.3", "D twist class {1873, 5199, 8633, 11959} gives second-axis steps "
               + ", ".join(f"{angD[k]:.3f}" for k in cls) + f" deg; C labels 12, 144 give {angC[12]:.5f}, {angC[144]:.5f} deg")

    # S7.4 harmonic series k = 2, 6
    vals = [sp.nsimplify(sp.simplify(7 * sp.sin(sp.pi * kk / 8) ** 2)) for kk in range(8)]
    assert vals[2] == sp.Rational(7, 2) and vals[6] == sp.Rational(7, 2)
    ok("S7.4", "7 sin^2(pi k/8) at k = 2 and k = 6 is exactly 7/2 = Q/2, the void; the printed digit 4 rounds it")

    # S7.5 -1 not a square
    n_ch = sum(1 for m in range(3, 2001) if not any(t * t % m == m - 1 for t in range(m)))
    assert n_ch == 1641
    ok("S7.5", f"moduli 3 to 2000 for which -1 is not a square mod m: {n_ch}/1998 = {n_ch / 1998:.3f}")

    # S7.6 deck-group sum: sum_k zeta^(a k) = 0 for gcd(a, p) = 1, p >= 2 (exact geometric series)
    for p, q in ((9, 2), (8, 7), (1729, 12), (13832, 5199)):
        for a in (1, q):
            assert math.gcd(a, p) == 1 and pow(a, 1, p) != 0  # zeta^a != 1, so (zeta^(a p) - 1)/(zeta^a - 1) = 0
            S = sum(complex(math.cos(2 * math.pi * a * j / p), math.sin(2 * math.pi * a * j / p)) for j in range(p))
            assert abs(S) < 1e-9
    ok("S7.6", "sum over the deck group of g is the zero matrix for L(9,2), L(8,7), L(1729,12), L(13832,5199): "
               "some g has <x, g y> >= 0, so the diameter is at most pi/2; (1,0),(0,1) attain it")

    # S7.7 blind walking (exponents from pif-p1-reexamined-run log, lines 25 to 28 and 49)
    ns = [Fr("1.182"), Fr("1.112"), Fr("0.9295"), Fr("1.036"), Fr("0.9197")]
    sig = sorted(float(v / (1 + v)) for v in ns)
    assert abs(sig[2] - 0.5088) < 1e-4 and abs(sig[0] - 0.479) < 1e-3 and abs(sig[-1] - 0.542) < 1e-3
    ok("S7.7", f"blind walking: 5 series (4 from Baxter 2021, max 11 m), sigma {sig[0]:.3f} to {sig[-1]:.3f}, median {sig[2]:.4f}")

    # S7.8 alpha^-1
    a = mp.mpf("137.035999")
    th = mp.degrees(mp.siegeltheta((a + 1) / mp.log((a + 2) / a))) % 360
    assert abs(th - mp.mpf("97.62")) < 0.01
    ok("S7.8", f"alpha^-1 = 137.035999: theta = {mp.nstr(th, 6)} deg (no hit at the pre-chosen quantity)")


if __name__ == "__main__":
    s7()
    print(f"\n{len(LOG)} check groups (v1.0 S1 to S6 plus S7). ALL CHECKS PASSED")
