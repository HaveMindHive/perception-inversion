"""Derive per-perceiver one-way light speed from the asymmetric mirror line.
Postulate: outbound light runs on the converging side S-(d) = d/(Q+d) (Abdelkader's mirror),
inbound light runs on the diverging side S+(d) = d/(Q-d) (the fold). Speed factor = each side's local log-slope.
Everything else below is derived and checked.
"""
from fractions import Fraction as Fr
import numpy as np

c = 1.0
def logslope(f, d):
    h = 1e-5*d  # relative step; a fixed step loses precision at large d
    return d*(np.log(f(d+h)) - np.log(f(d-h)))/(2*h)

for Q in (7.0, 30.0, 1729.0):
    d = np.linspace(0.01*Q, 0.99*Q, 99)
    Sm, Sp = (lambda x: Q*x/(Q+x)), (lambda x: Q*x/(Q-x))
    # 1. log-slopes of the two sides are Q/(Q+d) and Q/(Q-d)
    assert np.allclose(logslope(Sm, d), Q/(Q+d)) and np.allclose(logslope(Sp, d), Q/(Q-d))
    c_out, c_in = c*Q/(Q+d), c*Q/(Q-d)          # average one-way speeds over a leg of length d
    # 2. round trip is exactly the textbook 2d/c: the two sides of the line are an allowed pair
    assert np.allclose(d/c_out + d/c_in, 2*d/c)
    # 3. split e(d) = (Q-d)/(2Q): 1/2 at the perceiver, 0 at the horizon Q
    e = (d/c_in)/(2*d/c); assert np.allclose(e, (Q-d)/(2*Q))
    # 4. perceived lag and the now-surface: lag = d(Q-d)/(cQ)  <=>  T = t + d^2/(cQ)  (a bowl, curvature 1/(cQ))
    lag = d/c_in; assert np.allclose(lag, d/c - d**2/(c*Q))
    # 5. local one-way speeds from the bowl: inbound cQ/(Q-2r), outbound cQ/(Q+2r); local round trip = c everywhere
    r = np.linspace(0, 0.49*Q, 50)
    ci_loc, co_loc = c*Q/(Q-2*r), c*Q/(Q+2*r)
    assert np.allclose(1/ci_loc + 1/co_loc, 2/c)
    # integrating the local inbound speed reproduces the lag (checked at d < Q/2)
    dd = 0.4*Q; rr = np.linspace(0, dd, 200001)
    assert abs(np.trapezoid((Q-2*rr)/(c*Q), rr) - dd*(Q-dd)/(c*Q)) < 1e-9*Q
    # 6. lag is maximal and flat at the mirror plane Q/2: lag(Q/2) = Q/(4c), d lag/dd = 0 there
    print(f"Q={Q:6.0f}: round trip exact; e(0)=1/2, e(Q)=0; lag max {Q/(4*c):.2f} at d=Q/2 "
          f"(textbook lag there {Q/(2*c):.2f}); inbound light instant at r=Q/2")

# 7. two perceivers, same event, different distances and different Q: each has its own c and its own now
for (d1, Q1, d2, Q2) in [(3, 30, 11, 30), (14, 30, 16, 30), (29, 30, 29.5, 30), (10, 30, 10, 60)]:
    l1, l2 = d1*(Q1-d1)/(c*Q1), d2*(Q2-d2)/(c*Q2)
    print(f"   P1 d={d1:<4} Q={Q1:<3} lag {l1:6.3f} | P2 d={d2:<4} Q={Q2:<3} lag {l2:6.3f} | textbook {d1/c:.1f} vs {d2/c:.1f}")
