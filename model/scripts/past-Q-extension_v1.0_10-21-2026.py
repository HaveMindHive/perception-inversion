"""Light past the horizon Q, using the continuation rules in RAMTORQ_MATH_SYSTEM_v2.0 (section 6-7).
First order (0..Q): perceived age L(d) = d(Q-d)/(cQ)  [derived earlier, round trip exact].
Naive |Q-d| continuation: breaks the round trip -> rejected (shown).
Reading 1 ORDERS: each order spans Q; age restarts at every singularity kQ:  u = d mod Q, L = u(Q-u)/(cQ).
Reading 2 CYLINDER: -n and 2Q-1-n are one point (circumference 2Q-1). Past Q the ray is on the mirror (S-) side
          at n = 2Q-1-w, read with the converging side's slope.
In every reading the outbound leg is the complement 2d/c - L, so all round trips stay 2d/c by construction;
what is checked is that 0 <= L <= 2d/c (no light arriving before it left, no negative outbound time).
"""
import numpy as np
c, Q = 1.0, 30.0

naive_rt = lambda d: d*(Q+d)/(c*Q) + d*abs(Q-d)/(c*Q)
print(f"naive |Q-d|: round trip at d=2Q is {naive_rt(2*Q):.1f}, must be {2*2*Q/c:.1f} -> rejected")

def L1(d):
    u = np.mod(d, Q); return u*(Q-u)/(c*Q)
def L2(d):
    w = np.mod(d, 2*Q-1)
    if w <= Q: return w*(Q-w)/(c*Q)
    n = 2*Q-1-w                      # same point on the mirror side
    return n*Q/(c*(Q+n)) * (n/Q) if n > 0 else 0.0   # n * (S- log-slope Q/(Q+n)) * (n/Q): converging-side age

D = [0.5*Q, Q, 1.5*Q, 2*Q-1, 2*Q, 2.5*Q, 3*Q-1, 10*Q+7, 1e3*Q+12.3, 1e9*Q+4.4]
print(f"\n{'distance':>16} {'textbook age':>14} {'R1 orders':>10} {'R2 cylinder':>12}")
for d in D:
    a1, a2 = L1(d), L2(d)
    assert 0 <= a1 <= 2*d/c and 0 <= a2 <= 2*d/c
    print(f"{d:16.1f} {d/c:14.1f} {a1:10.3f} {a2:12.3f}")
dd = np.linspace(0, 10*Q, 100001)
print(f"\nmax perceived age over 0..10Q: R1 {L1(dd).max():.3f} (= Q/4c = {Q/(4*c):.2f}), "
      f"R2 {max(L2(x) for x in dd[::50]):.3f}")
print("both readings: perceived age stays bounded by ~Q/c at ANY distance; textbook grows without limit")
print(f"structural folds kQ-1 (R1): age {L1(np.array([2*Q-1,3*Q-1,4*Q-1]))} -> {(Q-1)/(c*Q):.3f} each: almost now, every time")
