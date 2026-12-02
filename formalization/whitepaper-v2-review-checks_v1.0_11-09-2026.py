"""Independent reviewer checks for Perception_Inversion_Whitepaper_v2.0 (11-09-2026)."""
import math
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 40
out = []
def say(k, s):
    out.append(f"[{k}] {s}"); print(out[-1])

# 1. Focus chart Omega = 1 - (l/Q)^2 : chord geometry, any sphere (Thales)
phi, Q = sp.symbols("phi Q", positive=True)
l = Q*sp.sin(phi/2)                       # chord P->X on sphere of diameter Q
XH = Q*sp.cos(phi/2)                      # chord X->(-P)
Om = XH**2/Q**2                           # inversion centred at -P radius Q: substrate/chart = |XH|^2/Q^2
say("1", f"Omega - (1-(l/Q)^2) = {sp.simplify(Om-(1-(l/Q)**2))}; Omega - (Q-n)/Q with n=l^2/Q: {sp.simplify(Om-(Q-l**2/Q)/Q)}  -> Thm 7.4 is Thm 5.1 with observer renamed P (any sphere, any Q): structure")

# 2. D8 vs Thm 7.4: personal scale at own position is 1 by D4/D8; in focus chart at angle phi it is cos^2(phi/2)
for ph in (30, 90, 150):
    say("2", f"observer at phi={ph} deg from focus: own-chart scale at self = 1.000 (D8); focus-chart scale at self = {math.cos(math.radians(ph)/2)**2:.4f}  -> same symbol Omega_A, two meanings")

# 3. Boost conjugation
n, Qs, t = sp.symbols("n Q t", positive=True)
F = n/(Qs-n); w = lambda x: 1 - 2*x/(Qs-1); tq = (Qs-1)/(Qs+1)
boost = (w(n)+tq)/(1+tq*w(n))
say("3", f"w(F(n)) - boost(w(n)) = {sp.simplify(w(F)-boost)}; rapidity artanh(t) - ln(Q)/2 = {sp.simplify(sp.atanh(tq).rewrite(sp.log)-sp.log(Qs)/2)}")
M = sp.Matrix([[1,0],[-1,Qs]]); ev = list(M.eigenvals()); say("3", f"F as Moebius matrix eigenvalues {ev}: multiplier Q, tr^2/det = {sp.simplify((M.trace()**2)/M.det())}")
Mb = sp.Matrix([[1,tq],[tq,1]]); Mm = sp.Matrix([[0,1],[1,0]]); C = Mm*Mb
evs = list(C.eigenvals()); say("3", f"boost-then-mirror eigenvalue ratio = {sp.simplify(evs[0]/evs[1])} (multiplier -Q or -1/Q); tr^2/det = {sp.simplify(C.trace()**2/C.det())}")
even_hit = [q for q in range(4, 401, 2) if Fr(q-1, q+1) in {Fr(k, q-k) for k in range(1, q)}]
say("3", f"even Q where t=(Q-1)/(Q+1) is a value of the line: {even_hit} (expect none)")

# 4. L(13832, 5199)
p, q = 13832, 5199
cubes = [x for x in range(p) if pow(x,3,p) == p-1 and math.gcd(x,p)==1]
in1729 = [x for x in cubes if x % 1729 in {12,144,1585,1717}]
cls = sorted({q, pow(q,-1,p), p-q, p-pow(q,-1,p)})
say("4", f"q^3=-1 mod 13832 count={len(cubes)}; in 1729-class: {in1729}; class of 5199: {cls}; 5199 mod 1729={q%1729}, mod 8={q%8}; gcd={math.gcd(q,p)}")
say("4", f"second-axis step = {360*q/p:.5f} deg; 135 deg = {3*p//8} steps; 5199-{3*p//8} = {q-3*p//8}; 1729 steps = {1729*360/p} deg; antipode step 6916: ({pow(-1,1)}, {'-1' if (6916*q)%p==p//2 else 'no'})")
say("4", f"neg-one a square mod p? 8:{any(x*x%8==7 for x in range(8))} 9:{any(x*x%9==8 for x in range(9))} 1729:{any(x*x%1729==1728 for x in range(1729))} 13832:{any(x*x%13832==13831 for x in range(13832))}")
chiral = sum(1 for m in range(3, 2001) if not any(x*x % m == m-1 for x in range(m)))
say("4", f"moduli 3..2000 with -1 not a square: {chiral}/1998 = {chiral/1998:.3f}")

# 5. theta(t_alpha), alpha^-1, ranks
ta = mp.mpf(138)/mp.log(mp.mpf(139)/137)
th = mp.degrees(mp.siegeltheta(ta)) % 360
say("5", f"t_alpha={mp.nstr(ta,12)} theta={mp.nstr(th,8)} deg, chi phase={mp.nstr((-2*mp.degrees(mp.siegeltheta(ta)))%360,8)}; miss to 135 = {mp.nstr(th-135,5)}")
a = mp.mpf('137.035999'); tA = (a+1)/mp.log((a+2)/a)
say("5", f"alpha^-1=137.035999: theta = {mp.nstr(mp.degrees(mp.siegeltheta(tA))%360,6)} deg")
c = mp.mpf(138); say("5", f"t - (c^2/2 - 1/6) = {mp.nstr(ta-(c*c/2-mp.mpf(1)/6),6)}; predicted -2/(45c^2) = {mp.nstr(-2/(45*c*c),6)}")
say("5", f"rank p: 2/1225={2/1225:.5f}, 8/1225={8/1225:.5f}")

# 6. hyperbola axis under rescale of the F axis: conic (y/s + 1)(x - Q) = -Q, y = s*F
for s_ in (1, 2, 10):
    Qv = 7.0
    # quadratic part is x*y/s -> eigenvectors (1,1),(1,-1) for every s; vertex = closest point to centre (Q, -s)
    xs = np.linspace(-200, Qv-1e-6, 2000001)
    ys = s_*(-Qv/(xs-Qv) - 1)
    d2 = (xs-Qv)**2 + (ys+s_)**2
    i = int(np.argmin(d2)); vx, vy = xs[i]-Qv, ys[i]+s_
    say("6", f"F-axis scale {s_}: vertex direction from centre = {math.degrees(math.atan2(vy, vx)):.2f} deg; quadratic form x*y/{s_} eigenvectors (1,1),(1,-1) -> axis 135 deg for every scale")
# 7. q^2 image exponent
for (pp, qq) in ((9,2),(1729,12),(13832,5199),(8,7)):
    e = pow(qq,3,pp); z = complex(math.cos(2*math.pi*e/pp), math.sin(2*math.pi*e/pp))
    say("7", f"L({pp},{qq}): q^3 mod p = {e} = p-1: {e==pp-1}; zeta^(q^3) = {z.real:.4f}{z.imag:+.4f}i (is -1? {abs(z+1)<1e-9})")

# 8. harmonic series, k=2 value exact
vals = [7*math.sin(math.pi*k/8)**2 for k in range(8)]
say("8", f"7 sin^2(pi k/8): {[round(v,4) for v in vals]}; k=2 value = {vals[2]} (exactly Q/2 = 3.5, the void; printed digit 4 is a rounding choice)")

# 9. gap at Q=7, Q*gap-4
say("9", f"Q=7: 4/3-3/4 = {Fr(4,3)-Fr(3,4)}; Q*gap-4 = {7*(Fr(4,3)-Fr(3,4))-4} = 4/(Q^2-1) = {Fr(4,48)}")

# 10. P2, P3
say("10", f"P2: 360(1-cos20) = {360*(1-math.cos(math.radians(20))):.3f}; P3: 1/1.847 = {1/1.847:.4f}")

# 11. tetrahelix law, closures, ideal
for (A,B) in ((135,45),(132,12),(144,72)):
    say("11", f"(1+2cos{A})(1+2cos{B}) = {(1+2*math.cos(math.radians(A)))*(1+2*math.cos(math.radians(B))):.6f}")
ca = (1-math.sqrt(13))/4; chl = (1+math.sqrt(13))/4
say("11", f"ideal: alpha={math.degrees(math.acos(ca)):.4f} deg, l={math.acosh(chl):.6f}, |k|=e^l={math.exp(math.acosh(chl)):.6f}, (1+2ca)(1+2chl)={(1+2*ca)*(1+2*chl):.6f}")
x = math.acos(-2/3)/(2*math.pi); cf=[]; y=x
for _ in range(7):
    a_=int(math.floor(y)); cf.append(a_); y=1/(y-a_)
say("11", f"arccos(-2/3)/2pi = {x:.6f}, CF {cf}")
# closures scan p<=2000: (1+2cos(2pi a/p))(1+2cos(2pi b/p)) = -1 with gcd(a,p)=gcd(b,p)=1
hits=set()
for pp in range(2, 2001):
    cs = {aa: 1+2*math.cos(2*math.pi*aa/pp) for aa in range(1, pp) if math.gcd(aa,pp)==1}
    for aa, va in cs.items():
        if abs(va) < 1e-12: continue
        need = -1/va
        for bb, vb in cs.items():
            if abs(vb-need) < 1e-9: hits.add(pp); break
        if pp in hits: break
say("11", f"round tetrahelix closures p<=2000 (free action): {sorted(hits)}")

# 12. lens diameter pi/2, exact argument: sum over the deck group of g is the zero matrix (both characters nontrivial),
#     so for any x, y some g has <x, g y> >= 0, i.e. d <= pi/2; the pair (1,0),(0,1) attains pi/2.
for (pp, qq) in ((9,2),(8,7),(1729,12),(13832,5199)):
    k = np.arange(pp); S1 = np.exp(2j*np.pi*k/pp).sum(); S2 = np.exp(2j*np.pi*qq*k/pp).sum()
    say("12", f"L({pp},{qq}): sum_g zeta^k = {abs(S1):.1e}, sum_g zeta^(qk) = {abs(S2):.1e} -> diameter <= pi/2; attained by (1,0),(0,1): 90 deg exactly")
# 13. fold coords and 137
f = lambda x: (x%7, x%13, x%19)
say("13", f"1723 {f(1723)} 1728 {f(1728)} 1733 {f(1733)}; 1723+1733 mod 1729 = {(1723+1733)%1729} (= -2); 73*137={73*137}; order of 10 mod 137 = {sp.n_order(10,137)}; 1/137 digits: {str(mp.mpf(1)/137)[2:18]}")
say("13", f"C: 138 step = {138*360/1729:.2f} deg; D: {138*360/13832:.2f} deg; 648 steps of 1729-loop = {648*360/1729:.5f}, 649 = {649*360/1729:.5f}")

# 14. H*, P*
for th_deg in (30, 100, 170):
    th_ = math.radians(th_deg); Qd = 1729.0; R = Qd/2
    A = np.array([R,0,0]); B = np.array([R*math.cos(th_), R*math.sin(th_), 0])
    Ps = (A+B); Ps = R*Ps/np.linalg.norm(Ps); Hs = -Ps
    say("14", f"theta={th_deg}: |H*A|/Q = {np.linalg.norm(Hs-A)/Qd:.6f} vs cos(th/4) = {math.cos(th_/4):.6f}; |P*A|/Q = {np.linalg.norm(Ps-A)/Qd:.6f} vs sin(th/4)={math.sin(th_/4):.6f}")

# 15. Planck / electron (standard identities)
import scipy.constants as K
lP = math.sqrt(K.hbar*K.G/K.c**3)
say("15", f"l_P = {lP:.6e}; sqrt(lambdaC*r_g) for electron / l_P = {math.sqrt((K.hbar/(K.m_e*K.c))*(K.G*K.m_e/K.c**2))/lP:.12f}; r_e/(alpha*lambdaC) = {K.physical_constants['classical electron radius'][0]/(K.alpha*K.hbar/(K.m_e*K.c)):.9f}")

# 16. P1 blind-walking spread
ns = [1.182, 1.112, 0.9295, 1.036, 0.9197]
sig = [v/(1+v) for v in ns]
say("16", f"blind walking sigma per series: {[round(s,3) for s in sig]}; median {np.median(sig):.4f}; range {min(sig):.3f}..{max(sig):.3f}; 4 of 5 from one study (Baxter 2021), max 11 m")

# 16b. equivalent twist labels of D give different second-axis angles
for lab in (1873, 5199, 8633, 11959):
    say("16b", f"label {lab}: second-axis step {360*lab/13832:.3f} deg")
# 17. Twin-prime rank: how many twins < 1e5 land within 0.1807 deg of 135 (need CSV)
import csv, os
fn = os.path.expanduser("~/HaveMindHive/perception-inversion-formalization_v1.0_11-09-2026/angle-chain-twins_v1.0_11-09-2026.csv")
if os.path.exists(fn):
    with open(fn) as fh:
        rows = list(csv.DictReader(fh))
    say("17", f"twins csv rows={len(rows)} cols={list(rows[0].keys())}")
    col = [c for c in rows[0] if 'deg' in c.lower() or 'theta' in c.lower()]
    if col:
        cname = col[0]
        d135 = [(abs((float(r[cname])-135+180)%360-180), r) for r in rows]
        d135.sort(key=lambda z: z[0])
        say("17", f"closest to 135 by {cname}: {[(round(z[0],4), list(z[1].values())[0]) for z in d135[:3]]}")
        d45 = sorted([(abs((float(r[cname])+22.5)%45-22.5), list(r.values())[0]) for r in rows])
        say("17", f"closest to any 45k: {[(round(a,4), b) for a,b in d45[:9]]}")
print("\nDONE", len(out), "lines")
