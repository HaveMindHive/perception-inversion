"""Quantum energy in tUrUq's fold / perception terms. Exact checks (Fraction, mpmath). 11-27-2026.
Run: python3 perception_quantum_energy_v1.0_11-27-2026.py  (asserts are the tests)."""
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 50

def F(n, Q): return Fr(n) / (Q - n)            # his fold inversion

out = []
def say(*a): out.append(" ".join(str(x) for x in a))

# T1a / T2: now of odd fold Q = 2n+1 sits at Q/2 = n + 1/2
for n in range(0, 50):
    Q = 2*n + 1
    lo, hi = Fr(Q-1, 2), Fr(Q+1, 2)
    assert (lo + hi) / 2 == Fr(Q, 2) == n + Fr(1, 2)
say("T1a Q=1 straddling pair (0,1), now at", Fr(1, 2), "; F(0,1) =", F(0, 1))
say("T2 odd-fold nows Q/2 = n + 1/2 for n = 0..49: all exact; step Q->Q+2 gives level step 1")

# T1b: cone of half-angle a opened flat = sin(a) of the full disk of the same slant
say("T1b flat share sin(30 deg) =", mp.nstr(mp.sin(mp.pi/6), 50))
assert mp.almosteq(mp.sin(mp.pi/6), mp.mpf(1)/2, 1e-45)

# T3a: hydrogen line = g^2/(Q d), fold Q = n+m, mirror pair n <-> Q-n = m
for n in range(1, 41):
    for m in range(n+1, 41):
        Q, d = n + m, m - n
        assert F(n, Q) * F(m, Q) == 1
        g = F(m, Q) - F(n, Q)
        assert g**2 / (Q*d) == Fr(1, n*n) - Fr(1, m*m)
say("T3a 1/n^2 - 1/m^2 = g^2/(Q d) for all 780 pairs n<m<=40: exact")
# T3b adjacent = (unity gap)^2/Q
for n in range(1, 200):
    Q = 2*n + 1
    gap = Fr(4*Q, Q*Q - 1)
    assert F(n+1, Q) - F(n, Q) == gap
    assert gap**2 / Q == Fr(1, n*n) - Fr(1, (n+1)**2)
say("T3b adjacent line = (4Q/(Q^2-1))^2/Q, Q=2n+1, n=1..199: exact. Lyman alpha Q=3:", Fr(12, 8)**2/3)

# T3 generic: is 1/n^k - 1/m^k a monomial g^a Q^b d^c P^e (small exps) for k=1..4?
import itertools
pairs = [(1, 2), (2, 5), (3, 7), (1, 4), (4, 9), (2, 3)]
def mono_hits(k):
    hits = []
    for a, b, c, e in itertools.product(range(-4, 5), repeat=4):
        ok = True
        for n, m in pairs:
            Q, d, P = n+m, m-n, n*m
            g = Fr(m, n) - Fr(n, m)
            if g**a * Fr(Q)**b * Fr(d)**c * Fr(P)**e != Fr(1, n**k) - Fr(1, m**k):
                ok = False; break
        if ok: hits.append((a, b, c, e))
    return hits
for k in (1, 2, 3, 4):
    say(f"T3 generic k={k}: monomials g^a Q^b d^c P^e matching (exps -4..4):", mono_hits(k))

# T4: alternating facing cube sum, Abel limit
closed = lambda x: x*(1 - 4*x + x**2) / (1 + x)**4      # sum (-1)^(n+1) n^3 x^n
s = sum((-1)**(n+1) * n**3 * mp.mpf("0.999")**n for n in range(1, 200000))
assert mp.almosteq(s, closed(mp.mpf("0.999")), 1e-20)
eta = Fr(1 - 4 + 1, 16)
say("T4 facing-alternating cube sum (Abel) =", eta, "; zeta(-3) =", mp.zeta(-3), "= eta/(1-2^4) =", eta / (1 - 16))
assert eta / (1 - 16) == Fr(1, 120) and mp.almosteq(mp.zeta(-3), mp.mpf(1)/120)

# T5: two spheres radius r=1, centre distance x
def shares(x):
    x = Fr(x)
    vol = (4 + x) * (2 - x)**2 / 16          # lens volume / sphere volume
    disk = (4 - x*x) / 16                    # now-disk area / sphere area
    surf = (2 - x) / 2                       # lens surface / sphere area
    rho2 = 1 - x*x/4                         # now-disk radius^2
    return vol, disk, surf, rho2
v, dk, sf, rho2 = shares(1)
say("T5a x=1: lens vol", v, "now-disk", dk, "lens surface", sf, "disk radius^2", rho2, "(his ring sqrt3/2 squared = 3/4)")
assert v == Fr(5, 16) and rho2 == Fr(3, 4) and dk + v == sf
say("T5b x=2 (diameter tP, centres tP apart):", shares(2))
# generic: where do disk+vol=surf, disk+surf=vol, vol+surf=disk hold on (0,2)?
X = mp.mpf
for name, fn in [("disk+vol=surf", lambda x: (4-x*x)/16 + (4+x)*(2-x)**2/16 - (2-x)/2),
                 ("disk+surf=vol", lambda x: (4-x*x)/16 + (2-x)/2 - (4+x)*(2-x)**2/16),
                 ("vol+surf=disk", lambda x: (4+x)*(2-x)**2/16 + (2-x)/2 - (4-x*x)/16)]:
    roots = [r for r in mp.polyroots(mp.taylor(fn, 0, 3)[::-1]) if abs(mp.im(r)) < 1e-30 and 0 < mp.re(r) < 2]
    say("T5 generic", name, "roots in (0,2):", [mp.nstr(mp.re(r), 30) for r in roots])

# T6: one turn of C = pi D, E = h/T = 2 pi hbar c/(pi D) = 2 hbar c / D, any D
for D in (Fr(1), Fr(7, 3), Fr(10)**-35):
    assert (2 * Fr(1)) / D * D == 2          # count of hbar c / D per turn: 2 at every D
say("T6 one C=pi D turn = 2 (hbar c/D) at every D; C=2pi D turn = 1")
# mirror product: E ~ 1/T, T T' = T*^2  =>  E E' = E*^2 ; fold: T_past=n, T_future=Q-n, E ratio = 1/F
for Q in (7, 13, 19, 1729):
    for n in range(1, Q):
        assert (Fr(1, n) / Fr(1, Q - n)) == 1 / F(n, Q)
say("T6 energy ratio past/future across the now = 1/F(n): exact for Q in 7,13,19,1729")

print("\n".join(out))
