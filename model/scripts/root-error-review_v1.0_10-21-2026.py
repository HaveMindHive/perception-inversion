import numpy as np
from fractions import Fraction as F
print("1. Abdelkader: is c 'local to the perceiver' in his map?")
a=1.0
for R in (1.5, 5.0, 40.0):
    r=a*a/R
    coord_speed=(r/a)**2          # coordinate light speed in G (eq.16, rho=0)
    ruler=(r/a)**2                # a unit rod at R also shrinks by the same factor (p.83: 'everything shrinks')
    print(f"   R={R:5.1f}: coordinate speed {coord_speed:.4f}c, local ruler {ruler:.4f}, speed measured with local rods = {coord_speed/ruler:.4f}c")
print("   -> locally measured c is c everywhere. The r^2 law is a coordinate effect, not a per-perceiver c.")

print("\n2. Is Q a length or a length squared?")
Q=30
print("   fold-vs-inversion check: (F(n)+1)(Q-n)=Q  is rR=a^2 with a^2=Q  ->", all((F(n,Q-n)+1)*(Q-n)==Q for n in range(1,Q)))
d=7; print("   model section 1:        d'=a d/(a+d)=Q*S-(d) needs a=Q       ->", F(Q*d,Q+d)==Q*F(d,d+Q))
print("   -> same symbol Q identified with a^2 in one place and a in another.")

print("\n3. Was local c derived, or chosen?")
for name,L in [("model d(Q-d)/Q",lambda d:d*(Q-d)/Q),("random admissible",lambda d:d*(1-0.3*np.sin(d/5)**2)),("instant",lambda d:0*d)]:
    dd=np.linspace(0.1,Q-0.1,50); out=2*dd-L(dd)
    print(f"   {name:18s} round trip = 2d/c for all d: {np.allclose(L(dd)+out,2*dd)}")
print("   -> ANY lag function passes the round-trip test, because the outbound leg is defined as the remainder.")

print("\n4. Are the 'discoveries' specific to 1729 / perception?")
for Qx,primes in [(1729,(7,13,19)),(165,(3,5,11)),(1001,(7,11,13))]:
    roots=[p for p in range(Qx) if p*p%Qx==1]
    print(f"   Q={Qx}: square roots of 1 = {len(roots)}; p-adic size of Q at its primes = {[f'1/{p}' for p in primes]}")
print("   -> 8 roots for ANY product of 3 distinct odd primes; |Q|_p = 1/p for any Q. Generic number theory.")
