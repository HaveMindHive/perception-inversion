"""Independent recomputation of headline identities for the final report. stdlib only."""
import math, random
from fractions import Fraction as Fr

alpha = 1/137.035999177
mc2 = 510.99895  # keV

# 1. Compton share as fold map and ruler addition
for Q, n in [(1729, 1), (1729, 864), (30, 7), (9, 4)]:
    x = Fr(n, Q - n)
    assert x/(1+x) == Fr(n, Q) and 1/(1+x) == Fr(Q-n, Q)
# wavelength: lam' = lam + dlam ; share = dlam/lam' ; x = dlam/lam
lam, dlam = Fr(5), Fr(3)
x = dlam/lam
assert x/(1+x) == dlam/(lam+dlam)
print("1. share identity: OK")

# 2. Klein-Nishina split: (1/2) P^2 (P + 1/P - sin^2) == (1/2)[s^2(1+cos^2) + s f^2], s=P, f=1-s
random.seed(1729)
worst = 0
for _ in range(5000):
    eps = random.uniform(0.001, 10); th = random.uniform(0, math.pi)
    x = eps*(1-math.cos(th)); P = 1/(1+x); f = 1-P
    kn = 0.5*P*P*(P + 1/P - math.sin(th)**2)
    fold = 0.5*(P*P*(1+math.cos(th)**2) + P*f*f)
    worst = max(worst, abs(kn-fold)/kn)
assert worst < 1e-12
# touch term s f^2 = (1-f) f^2 peaks at f = 2/3 -> x = f/(1-f) = 2
fs = [i/100000 for i in range(1, 100000)]
fpk = max(fs, key=lambda f: (1-f)*f*f)
assert abs(fpk - 2/3) < 1e-4
print("2. Klein-Nishina split OK (worst rel %.1e); touch term peak f=%.5f -> x=%.4f" % (worst, fpk, fpk/(1-fpk)))

# 3. Tribimaximal = fold shapes n=3,4,6
th = lambda n: math.degrees(math.acos(min(1.0, 1/(2*math.sin(math.pi/n)))))
t12 = math.degrees(math.asin(math.sqrt(1/3))); t23 = 45.0; t13 = 0.0
assert abs(t12 - (90 - th(3))) < 1e-9 and abs(t23 - th(4)) < 1e-9 and abs(t13 - th(6)) < 1e-9
print("3. tribimaximal: theta12=%.6f = 90-theta(3)=%.6f ; theta23=theta(4)=%.1f ; theta13=theta(6)=%.1f OK" % (t12, 90-th(3), th(4), th(6)))

# 4. Turning shifts 1/(2R^2) at central angle 2pi/n ; rational at n=2,3,4,6 ; half-Compton cells 4,3,2,1
R = lambda n: 1/(2*math.sin(math.pi/n))
for n in range(2, 200):
    assert abs((1-math.cos(2*math.pi/n)) - 1/(2*R(n)**2)) < 1e-12
cells = {n: 2*(1-math.cos(2*math.pi/n)) for n in (2, 3, 4, 6)}
assert all(abs(v - round(v)) < 1e-12 for v in cells.values())
assert [round(cells[n]) for n in (6, 4, 3, 2)] == [1, 2, 3, 4]
# direct x inverse = 2
for n in range(6, 200):
    assert abs((1/(2*R(n)**2))*(4*R(n)**2) - 2) < 1e-12
print("4. turning shifts: n=6,4,3,2 -> %s half-Compton cells; direct*inverse=2 OK" % [round(cells[n]) for n in (6,4,3,2)])

# 5. Mirror-address law and 12^3 = -1
Q = 1729
assert pow(12, 3, Q) == Q - 1
for j, k in [(1,2),(1,3),(2,3),(1,4),(3,4),(1,6),(5,6),(1,12)]:
    assert (Q-1) % k == 0
    cell = (Q*j)//k
    assert (cell*k) % Q == (-j) % Q   # cell holds -j/k mod Q
    assert ((cell+1)*k) % Q == (k-j) % Q  # cell above holds (k-j)/k
assert Fr(1729, 864*865)*Q > 4 - 1e-5
print("5. mirror-address law (Q=mk+1 => floor cell = -j/k) OK; 12^3 = -1 mod 1729 OK; Q*gap = %.7f" % (Fr(1729,864*865)*Q))

# 6. Z^2 + Z'^2 = alpha^-2 mirror ; E_1s/mc2 = Z' alpha
for Z in (1, 26, 82, 92):
    Zp = math.sqrt(alpha**-2 - Z*Z)
    assert abs(math.sqrt(1-(Z*alpha)**2) - Zp*alpha) < 1e-14
    th1 = math.asin(Z*alpha); th2 = math.asin(Zp*alpha)
    assert abs(th1 + th2 - math.pi/2) < 1e-12
print("6. Z^2+Z'^2=alpha^-2 mirror OK; unity Z = 1/(alpha sqrt2) = %.3f" % (1/(alpha*math.sqrt(2))))
# Dirac 1s binding = mc2 (1 - cos theta), sin theta = Z alpha
Z = 1; b = mc2*1000*(1-math.sqrt(1-(Z*alpha)**2))
print("   Dirac 1s H binding = %.4f eV (1 - cos theta, sin theta = alpha)" % b)

# 7. Q_e = 4 pi/alpha ; 4/Q_e = alpha/pi ; F-map position of g-2
Qe = 4*math.pi/alpha
ae = 0.00115965218062
g2 = 2*ae
assert abs(4/Qe - alpha/math.pi) < 1e-18
lin = 1729*g2; fmap = 1729*g2/(1+g2)
print("7. Q_e=4pi/alpha=%.4f ; 4/Q_e=alpha/pi=%.7f ; g-2=%.7f ; linear cell=%.4f ; F-map pos=%.4f ; Q where g-2=F_Q(4): %.3f" % (Qe, alpha/math.pi, g2, lin, fmap, 4/g2 + 4))
# V1 - V4 at upper straddler = gap
for Qs in (1725, 1729, 11):
    n = Fr(Qs+1, 2)
    V1 = n/(Qs-n); V4 = (Qs-n)/n
    assert V1 - V4 == Fr(4*Qs, Qs*Qs-1) and V1*V4 == 1
print("   V1-V4 at upper straddler = 4Q/(Q^2-1) OK")

# 8. Koide K = 1/(3 cos^2 phi)
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
r = [math.sqrt(m) for m in (me, mmu, mtau)]
K = sum((me, mmu, mtau))/sum(r)**2
cosphi = sum(r)/(math.sqrt(3)*math.sqrt(sum(x*x for x in r)))
assert abs(K - 1/(3*cosphi**2)) < 1e-14
print("8. Koide K=%.7f ; phi=%.4f deg (theta(4)=45) ; K-2/3=%.2e" % (K, math.degrees(math.acos(cosphi)), K-2/3))

# 9. Thomson polarization at cube angles
P = lambda d: math.sin(math.radians(d))**2/(1+math.cos(math.radians(d))**2)
vals = [(30, Fr(1,7)), (math.degrees(math.atan(math.sqrt(2))) - 0, None), (45, Fr(1,3)), (th(3), Fr(1,2)), (60, Fr(3,5))]
assert abs(P(30)-1/7) < 1e-12 and abs(P(45)-1/3) < 1e-12 and abs(P(60)-3/5) < 1e-12 and abs(P(th(3))-1/2) < 1e-12
assert abs(P(math.degrees(math.acos(math.sqrt(2/3)))) - 1/5) < 1e-12
print("9. polarization at 30,35.26,45,54.74,60 = 1/7,1/5,1/3,1/2,3/5 OK; ratios P30/P45=%.4f (3/7) P45/P60=%.4f (5/9)" % (P(30)/P(45), P(45)/P(60)))

# 10. deuteron 6/7, t/h 7/5
mud = 0.8574382335; mut = 2.9789624656; muh = 2.1276253498
print("10. mu_d/mu_N vs 6/7: %+.4f %% ; mu_t/|mu_h| vs 7/5: %+.4f %%" % (100*(mud/(6/7)-1), 100*(mut/muh/1.4-1)))

# 11. proton horizons: straddler vs gap, 0.41 cells
ap = 1.792847
Qstr = 1 + 2/ap; Qgap = (1+math.sqrt(1+ap*ap))/ap
print("11. proton Q_str=%.4f Q_gap=%.4f diff=%.4f ; electron diff=%.4f" % (Qstr, Qgap, Qstr-Qgap, (1+2/ae) - (1+math.sqrt(1+ae*ae))/ae))

# 12. tau: Q_tau = 2/a_tau
atau = 0.0011772
print("12. Q_tau = 2/a_tau = %.2f ; alpha/2pi = %.7f ; a_tau - alpha/2pi = %+.2e" % (2/atau, alpha/(2*math.pi), atau - alpha/(2*math.pi)))

# 13. 1 - cos theta_n = (gamma-1)/gamma with sin theta_n = v/c
for n in (3, 4, 5):
    c = 1/(2*math.sin(math.pi/n)); s = math.sqrt(1-c*c); g = 1/math.sqrt(1-s*s)
    assert abs((1-c) - (g-1)/g) < 1e-14
print("13. fold-shape squat identity OK")

# 14. Pell straddlers n2^2 - 2 n1^2 = +-1 for n2 <= 100
pell = [(n2, n1) for n1 in range(1, 100) for n2 in range(n1+1, 101) if abs(n2*n2 - 2*n1*n1) == 1]
print("14. Pell pairs n2<=100:", pell)
print("ALL INDEPENDENT CHECKS PASS")
