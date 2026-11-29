"""Third way: the line is neither stacked orders (R1) nor a 2Q-1 cylinder (R2).
Read every distance through the fold value S = d/(Q-d) and put S on a closed circle: phi = 2*arctan(S).
Checks: quarter points, perceived age as a function of phi, structural folds, what happens past Q.
"""
import numpy as np
c, Q = 1.0, 30.0
S = lambda d: d/(Q-d)
phi = lambda s: np.mod(2*np.arctan(s), 2*np.pi)

# 1. the four quarter points
print("perceiver d=0      S =", S(0.0), " phi/pi =", phi(S(0.0))/np.pi)
print("unity    d=Q/2     S =", S(Q/2), " phi/pi =", phi(S(Q/2))/np.pi)
print("singularity d=Q    S = inf        phi/pi = 1")
for d in (1e3*Q, 1e6*Q, 1e12*Q):
    print(f"far      d={d:.0e}  S = {S(d):.9f}  phi/pi = {phi(S(d))/np.pi:.9f}")
print("-> infinite distance lands at S = -1, opposite the unity point S = +1 (1 and -1 on one circle)")

# 2. perceived age on the circle: L = d(Q-d)/(cQ) equals (Q/2c) sin(phi)/(1+sin(phi)) exactly
d = np.linspace(0.001, 0.999, 999)*Q
p = phi(S(d))
assert np.allclose(d*(Q-d)/(c*Q), (Q/(2*c))*np.sin(p)/(1+np.sin(p)))
print("\nfirst order: age = (Q/2c) * sin(phi)/(1+sin(phi))  [exact]")

# 3. structural folds kQ-1 march toward the infinity point -1 as -k/(k-1)
for k in (2, 3, 4, 5, 10):
    print(f"   fold {k}Q-1: S = {S(k*Q-1):+.4f}   (large-Q limit {-k/(k-1):+.4f})")

# 4. past the singularity the same formula continues around the circle and its sign flips
for d in (1.2*Q, 2*Q, 5*Q, 50*Q):
    pp = phi(S(d)); L = (Q/(2*c))*np.sin(pp)/(1+np.sin(pp))
    print(f"   d={d/Q:5.1f}Q  phi/pi={pp/np.pi:.4f}  age {L:+10.3f}")
print("-> past Q the age is negative: the light is placed AHEAD of now, more so toward the infinity point")
