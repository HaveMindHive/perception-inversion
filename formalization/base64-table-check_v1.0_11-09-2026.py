# Check the pasted "Base-64 Conformal Phase Transition" table and test runs, using its OWN formula:
# t = Xi * (d*127)/128, theta = Stirling form, mod 2pi. Also exact siegeltheta.
from mpmath import mp, mpf, log, pi, siegeltheta, fmod
mp.dps = 30
Xi = mpf(138)/log(mpf(139)/137)
st = lambda t: t/2*log(t/(2*pi)) - t/2 - pi/8
deg = lambda x: float(fmod(x, 2*pi)*180/pi)
claims = {1: 82.50, 2: 230.70, 4: 135.00, 8: 143.79, 9: 190.00, 27: 239.30, 33: 270.00, 63: 320.70, 64: 190.00}
print(" d  claimed   doc-formula   exact-theta")
for d, c in claims.items():
    t = Xi*d*127/128
    print(f"{d:2d}  {c:7.2f}   {deg(st(t)):9.2f}   {deg(siegeltheta(t)):9.2f}")
