"""Infinite telescope and infinite microscope, in light-times. 11-10-2026.
Pre-registered checks (written before running):
 T1 lag ladder d/c for hand, room, Moon, Sun, Proxima, Andromeda (standard-model distances).
 T2 binoculars: power M shows a plane at d exactly as from d/M (M*y/d == y/(d/M)).
 T3 zoom F -> F/M: as M -> oo every finite F -> 0 (n -> 0, IP = IO); as M -> 0, F -> oo (n -> Q).
 T4 Planck meeting: sqrt(t_C * t_S / 2) = sqrt(hbar G / c^5), mass cancels.
"""
import sympy as sp
c=299_792_458.0
ly=9.4607304725808e15
for name,d in [("hand 0.5 m",0.5),("room 5 m",5),("Moon",3.844e8),("Sun",1.496e11),("Proxima",4.2465*ly),("Andromeda",2.537e6*ly)]:
    t=d/c; print(f"T1 {name:12s} lag {t:.4g} s  ({t/3.15576e7:.4g} yr)")
M,y,d,F,Q,n,m,hb,G,C=sp.symbols('M y d F Q n m hbar G c',positive=True)
assert sp.simplify(M*y/d - y/(d/M))==0; print("T2 pass")
nF=Q*F/(1+F)
assert sp.limit((F/M),M,sp.oo)==0 and sp.limit(Q*(F/M)/(1+F/M),M,sp.oo)==0
assert sp.limit(Q*(F/M)/(1+F/M),M,0)==Q; print("T3 pass: M->oo gives n->0 (IP=IO); M->0 gives n->Q")
tC=hb/(m*C**2); tS=2*G*m/C**3
assert sp.simplify(sp.sqrt(tC*tS/2)-sp.sqrt(hb*G/C**5))==0
print("T4 pass: t_P =",float(sp.sqrt(1.054571817e-34*6.67430e-11/c**5)),"s, mass cancels")
print("ALL CHECKS PASSED")
