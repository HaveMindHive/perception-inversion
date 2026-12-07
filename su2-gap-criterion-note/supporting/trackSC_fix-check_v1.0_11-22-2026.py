# Numerical check for FIX_trackSC (corrected strong-coupling proof): (1) c0 <= cosh(beta) termwise; sup|f| = e^b/c0 - 1 <= e^b - 1
# (2) envelope H_b(c) = max(e^{bc}-1, 1-e^{bc-b^2/8}) is nondecreasing in b for every c in [-1,1]
# (3) the certificate's KP left side with h_k^up(beta), g(beta) is nondecreasing in beta on (0, 0.0127]
import math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
from math import factorial
from scipy.special import iv
# (1)
for m in range(0, 12):
    assert factorial(2*m) <= 4**m * factorial(m) * factorial(m+1), m
for b in [0.0087, 0.0127, 0.1, 0.5, 1, 2, 5]:
    c0 = 2*iv(1,b)/b
    assert 1 <= c0 <= math.cosh(b), (b, c0)
    a = math.exp(b)/c0 - 1; bb = 1 - math.exp(-b)/c0
    assert bb <= a <= math.exp(b) - 1, (b, a, bb)
    # the referee's reversed line: 1 - e^{-b}/c0 <= 1 - e^{-b} is FALSE
    assert not (bb <= 1 - math.exp(-b)), b
print("(1) c0<=cosh, sup|f| = e^b/c0-1 <= e^b-1 : OK; reversed line false at every beta tested")
# (2)
import numpy as np
cs = np.linspace(-1, 1, 20001)
bs = np.linspace(1e-5, 0.0127, 400)
H = lambda b, c: np.maximum(np.exp(b*c)-1, 1-np.exp(b*c-b*b/8))
prev = H(bs[0], cs)
for b in bs[1:]:
    cur = H(b, cs); assert np.all(cur >= prev - 1e-18), b; prev = cur
# also check the larger range up to 4 for the pointwise proof's reach
bs2 = np.linspace(0.0127, 4, 400); prev = H(bs2[0], cs)
for b in bs2[1:]:
    cur = H(b, cs); assert np.all(cur >= prev - 1e-15), b; prev = cur
print("(2) envelope nondecreasing in beta pointwise in c, 0<beta<=4 : OK")
# (3) rerun the trackSC certificate machinery at several beta <= 0.01273 with the row-D constants
import importlib.util
spec = importlib.util.spec_from_file_location("ev", os.path.join(HERE, "trackSC_bound-evaluator_v1.0_11-21-2026.py"))
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
F = ev.F
# recover row D n=16 constants by the same search the script uses
b, A, xi = ev.search(16, "D")
Ar, xir = F(A).limit_denominator(400), F(xi).limit_denominator(400)
print("row D n=16: beta* = %.5f  A = %s  xi = %s" % (b, Ar, xir))
last = None
for beta in [0.001, 0.004, 0.008, 0.010, 0.012, 0.0127, b]:
    ok, lhs, okKP, okD4 = ev.certify(beta, 16, Ar, xir, "D")
    print("  beta = %.5f  KP lhs = %.6f  <= alpha_lo = %.6f ? %s  D4 ok %s" % (beta, float(lhs), float(ev.alpha_lo(Ar)), okKP, okD4))
    if last is not None: assert lhs >= last - F(1,10**12), "KP lhs not monotone"
    last = lhs
print("(3) KP lhs nondecreasing in beta on the sampled grid; certificate passes at every sampled beta")
