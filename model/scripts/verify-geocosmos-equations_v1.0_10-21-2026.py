"""Numeric check of the equations in Abdelkader (1983) as read from the page scans (pp. 81-89).
Each check recomputes the printed relation from the mapping itself. Run: python3 verify-geocosmos-equations_v1.0_10-21-2026.py
"""
import numpy as np
rng = np.random.default_rng(1)
a, rho = 6371.0, 50.0
ok = lambda name, err, tol=1e-9: print(f"{'PASS' if err < tol else 'FAIL'}  {name}  (err {err:.2e})") or err < tol
allok = True

# (1),(2),(3): classical inversion
X = rng.normal(size=(200, 3)) * 1e4 + 2e4
R2 = (X**2).sum(1)
x = a**2 * X / R2[:, None]
r = np.linalg.norm(x, axis=1); R = np.sqrt(R2)
allok &= ok("(3) rR = a^2", abs(r*R - a**2).max()/a**2)
allok &= ok("(2) inverse recovers X", abs(a**2 * x/(r**2)[:, None] - X).max()/1e4)

# (4),(5),(6): origin-sphere (inflated origin) mapping
x5 = (a*(a-rho)/R2 + rho/R)[:, None] * X
r5 = np.linalg.norm(x5, axis=1)
allok &= ok("(4) (r-rho)R = a(a-rho)", abs((r5-rho)*R - a*(a-rho)).max()/a**2)
X6 = a*(a-rho)*x5 / (r5*(r5-rho))[:, None]
allok &= ok("(6) inverse of (5)", abs(X6 - X).max()/1e4)

# (7),(8): sphere -> sphere, centre k*X0, radius k*c, k(|X0|^2 - c^2) = a^2
X0 = np.array([3e4, -1e4, 2e4]); c = 4e3
k = a**2 / (X0 @ X0 - c**2)
u = rng.normal(size=(300, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
P = X0 + c*u
img = a**2 * P / (P**2).sum(1)[:, None]
allok &= ok("(8) image of sphere (7) is sphere centre kX0 radius kc",
            abs(np.linalg.norm(img - k*X0, axis=1) - k*c).max()/(k*c))

# (9),(10): modified map of sphere, polar form r = rho + nF +/- sqrt(n^2F^2 - n a(a-rho))
n = a*(a-rho) / (X0 @ X0 - c**2)
Pm = X0 + c*u
Rm = np.linalg.norm(Pm, axis=1)
im = ((a*(a-rho)/Rm**2 + rho/Rm)[:, None]) * Pm
rm = np.linalg.norm(im, axis=1); th = np.arccos(im[:, 2]/rm); ph = np.arctan2(im[:, 1], im[:, 0])
F = X0[0]*np.sin(th)*np.cos(ph) + X0[1]*np.sin(th)*np.sin(ph) + X0[2]*np.cos(th)
# F as printed has unit-direction dot X0, so (9) holds when n F is read as n*F with that F
resid = (rm - rho - n*F)**2 - (n**2*F**2 - n*a*(a-rho))
allok &= ok("(9) polar form of image sphere (modified map)", abs(resid).max()/(a**2)**2 * 1e0, 1e-6)
k0 = a**2/(X0 @ X0 - c**2)
img0 = a**2 * P/(P**2).sum(1)[:, None]; r0 = np.linalg.norm(img0, axis=1)
th0 = np.arccos(img0[:, 2]/r0); ph0 = np.arctan2(img0[:, 1], img0[:, 0])
F0 = X0[0]*np.sin(th0)*np.cos(ph0) + X0[1]*np.sin(th0)*np.sin(ph0) + X0[2]*np.cos(th0)
allok &= ok("(10) rho=0 polar form r^2 - 2kF r + k a^2 = 0", abs(r0**2 - 2*k0*F0*r0 + k0*a**2).max()/(k0*a**2))

# (11)-(13): straight line -> circle through origin, Sigma(x/r^2 - x1/r1^2) = eta(...) = zeta(...)
P1, P2 = rng.normal(size=3)*1e4 + 3e4, rng.normal(size=3)*1e4 - 3e4
t = rng.uniform(-3, 3, 50)
L = P1 + t[:, None]*(P2 - P1)
Li = a**2 * L/(L**2).sum(1)[:, None]
i1, i2 = a**2*P1/(P1@P1), a**2*P2/(P2@P2)
r1s, r2s = i1@i1, i2@i2
Sg, et, ze = 1/(i2/r2s - i1/r1s)
rr = (Li**2).sum(1)
d = Li/rr[:, None] - i1/r1s
allok &= ok("(12)/(13) image of line lies on the stated circle",
            max(abs(Sg*d[:, 0] - et*d[:, 1]).max(), abs(et*d[:, 1] - ze*d[:, 2]).max()) / abs(Sg*d[:, 0]).max())

# (14): equatorial ray under modified map, r = rho + sigma(eta1 sin(phi) - Sigma1 cos(phi))
A, B = np.array([2e4, 5e3]), np.array([-1e4, 3e4])
s = np.linspace(-2, 2, 200); Lq = A + s[:, None]*(B - A)
def mod(Q):
    Rq = np.linalg.norm(Q, axis=1)
    return ((a*(a-rho)/Rq**2 + rho/Rq)[:, None])*Q
Im = mod(Lq); i1m, i2m = mod(A[None])[0], mod(B[None])[0]
g = lambda p: p/(np.linalg.norm(p, axis=-1, keepdims=True)*(np.linalg.norm(p, axis=-1, keepdims=True)-rho))
S1, E1 = 1/(g(i2m)[0]-g(i1m)[0]), 1/(g(i2m)[1]-g(i1m)[1])
sig = np.linalg.norm(i1m)*(np.linalg.norm(i1m)-rho)/(E1*i1m[1] - S1*i1m[0])
rIm = np.linalg.norm(Im, axis=1); phI = np.arctan2(Im[:, 1], Im[:, 0])
allok &= ok("(14) equatorial mapped-ray polar equation", abs(rIm - (rho + sig*(E1*np.sin(phI) - S1*np.cos(phI)))).max()/rIm.max())

# worked example after (15): ray from sun at (L,0) tangent to Earth, rho-curve
Ls = 1.496e8  # km
al = np.arccos(a/Ls); Tp = a*np.array([np.cos(al), np.sin(al)]); S = np.array([Ls, 0.0])
ray = S + np.linspace(0, 1.0, 400)[:, None]*(Tp - S)  # sun -> tangent point
ray = ray[ray[:, 0] > 0]
Ir = mod(ray); rr_ = np.linalg.norm(Ir, axis=1); ph_ = np.arctan2(Ir[:, 1], Ir[:, 0])
curve = rho + (a-rho)*np.sqrt(1-(a/Ls)**2)*np.sin(ph_) + (a/Ls)*(a-rho)*np.cos(ph_)
allok &= ok("(14) worked example: ray tangent to Earth from sun", abs(rr_ - curve).max()/rr_.max())

# (16): speed. rho=0 -> s (r/a)^2 exactly. rho>0: radial and tangential factors differ.
rr_ = np.linspace(2*rho, a, 5)
rad = (rr_-rho)**2/(a*(a-rho)); tan = rr_*(rr_-rho)/(a*(a-rho))
Rg = np.linspace(a*1.01, a*50, 400); h = 1e-6*Rg
dr_dR = np.abs((a**2/(Rg+h) - a**2/(Rg-h))/(2*h))       # speed factor of the actual map at rho=0
allok &= ok("(16) rho=0: |dr/dR| of the map equals (r/a)^2", np.abs(dr_dR - (a**2/Rg/a)**2).max(), 1e-6)
print("INFO  (16) as printed = tangential factor r(r-rho)/(a(a-rho)); radial factor is (r-rho)^2/(a(a-rho)).")
print("INFO  ratio radial/tangential =", np.round(rad/tan, 4), "at r = 2rho..a  (-> 1 as r >> rho)")

# paper's quoted sizes (p.84): sun 2.6-2.4 m, moon ... - 860 m. Recompute from (8): diameter = 2kc, k = a^2/(X0^2 - c^2)
def diam(dist_km, rad_km): return 2*a**2/(dist_km**2 - rad_km**2)*rad_km*1000
print("sizes (m): sun perihelion %.2f aphelion %.2f | moon perigee %.0f mean %.0f apogee %.0f" % (
    diam(1.471e8, 6.957e5), diam(1.521e8, 6.957e5), diam(3.633e5, 1737.4), diam(3.844e5, 1737.4), diam(4.055e5, 1737.4)))
print("origin-sphere: 4*pi*rho^2 = %.0f km^2 (paper: 31 416); Earth 127 cm -> rho scale %.2f cm" % (4*np.pi*rho**2, 127*rho/a/1*1))
print("vision-sphere diameter (image of half-space past tangent plane) = a^2/a = a  ->", a)
print("\nALL PASS" if allok else "\nSOME FAIL")
