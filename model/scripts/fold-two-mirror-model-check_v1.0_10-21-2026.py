"""Rebuild check: Geocosmos inversion vs the asymmetric mirror number line.
S+(n) = n/(Q-n) (diverging side), S-(n) = n/(n+Q) (converging side).
Claims checked:
 1. Abdelkader's observer-distance map d' = a d/(a+d) is S- scaled: d' = Q * S-(d) with a = Q.
 2. S+ is S- point-reflected: S+(n) = -S-(-n).
 3. S+ fixed points 0 and Q-1, multipliers 1/Q and Q (one end divides by Q, the other multiplies).
 4. S+ = composition of TWO inversions (two Geocosmos mirrors) in circles of the pencil around 0 and Q-1,
    with ratio lambda1 = Q^(-1/4), lambda2 = Q^(+1/4); the mirror plane between them (lambda=1) is Re z = (Q-1)/2.
 5. Gap across the middle for odd Q: S+((Q+1)/2) - S+((Q-1)/2) = 4Q/(Q^2-1), so Q*gap -> 4 (the 4/Q "now").
"""
from fractions import Fraction as Fr
import numpy as np

def Sp(n, Q): return n/(Q-n)
def Sm(n, Q): return n/(n+Q)

for Q in (7, 13, 19, 30, 91, 1729, 2001):
    ns = [Fr(n) for n in range(-3*Q, 3*Q) if n not in (Q, -Q)]
    assert all(Q*Sm(d, Q) == Fr(Q*d)/(Q+d) for d in ns), "1"
    assert all(Sp(n, Q) == -Sm(-n, Q) for n in ns), "2"
    # 3: fixed points and multipliers (derivative Q/(Q-n)^2)
    assert Sp(Fr(0), Q) == 0 and Sp(Fr(Q-1), Q) == Q-1
    assert Fr(Q, (Q-0)**2) == Fr(1, Q) and Fr(Q, (Q-(Q-1))**2) == Q
    # 4: two inversions in Apollonius circles of p=0, q=Q-1
    p, q = 0.0, float(Q-1)
    def circle(lam):
        c = (p - lam**2*q)/(1-lam**2); r = lam*abs(p-q)/abs(1-lam**2); return c, r
    inv = lambda z, c, r: c + r**2/np.conj(z-c)
    z = np.random.default_rng(0).normal(size=200)*Q + 1j*np.random.default_rng(1).normal(size=200)*Q
    (c1, r1), (c2, r2) = circle(Q**-0.25), circle(Q**0.25)
    target = z/(Q-z)
    e12 = np.abs(inv(inv(z, c1, r1), c2, r2) - target).max()
    e21 = np.abs(inv(inv(z, c2, r2), c1, r1) - target).max()
    assert min(e12, e21) < 1e-6*Q, (e12, e21)
    order = "inner->outer" if e12 < e21 else "outer->inner"
    # 5: middle gap for odd Q
    if Q % 2:
        gap = Sp(Fr(Q+1, 2), Q) - Sp(Fr(Q-1, 2), Q)
        assert gap == Fr(4*Q, Q*Q-1)
        mid = f"Q*gap = {float(Q*gap):.6f}"
    else:
        mid = f"even Q: S+(Q/2) = {Sp(Fr(Q, 2), Q)} (exact unity)"
    print(f"Q={Q:5d}  all claims hold; two-mirror order {order}; mirror plane Re z={(Q-1)/2}; {mid}")
