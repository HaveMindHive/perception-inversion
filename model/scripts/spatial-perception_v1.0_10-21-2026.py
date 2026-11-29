"""Spatial perception as inversion (restart after the root-error review).
Setup = Abdelkader's own geometry, with the perceiver's bubble in place of the Earth:
bubble sphere radius a, centre C at the origin, perceiver O on the sphere at (0,0,a), outward normal n = +z.
A physical point P in front of the perceiver (outside the bubble) maps to P' = a^2 P/|P|^2.
Every check below is stated first and can fail. Units: a = 1.
"""
import numpy as np
a = 1.0
O = np.array([0, 0, a]); n = np.array([0, 0, 1.0])
inv = lambda P: a*a*P/np.dot(P, P)
ok_all = True
def check(name, cond):
    global ok_all; ok_all &= bool(cond); print(f"{'PASS' if cond else 'FAIL'}  {name}")

def P_at(d, th):  # physical point at distance d from the perceiver, angle th from the normal
    return O + d*np.array([np.sin(th), 0, np.cos(th)])

# 1. Distance law. Claim: |P'-O| = a d / |CP| (inversion distance identity), = a d/(a+d) along the normal.
errs = []
for d in (0.1, 1, 5, 40):
    for th in np.radians([0, 30, 60, 89]):
        P = P_at(d, th); errs.append(abs(np.linalg.norm(inv(P)-O) - a*d/np.linalg.norm(P)))
check("perceived distance d' = a d/|CP| (all d, theta)", max(errs) < 1e-12)
check("along the normal d' = a d/(a+d)", abs(np.linalg.norm(inv(P_at(3, 0))-O) - 3/(1+3)) < 1e-12)

# 2. Direction. Claim: the image of a ray leaves O along the MIRROR of the ray across the tangent plane (local reflection).
for th in np.radians([10, 45, 80]):
    u = np.array([np.sin(th), 0, np.cos(th)]); t = 1e-7
    tang = (inv(O + t*u) - O)/t; tang /= np.linalg.norm(tang)
    mirror = u - 2*np.dot(u, n)*n
    check(f"image ray at the perceiver = mirror of physical ray (theta={np.degrees(th):.0f})", np.allclose(tang, mirror, atol=1e-5))

# 3. Far field. Claim: every direction's infinity is perceived at distance a (finite dome).
far = [np.linalg.norm(inv(P_at(1e9, th))-O) for th in np.radians([0, 45, 89])]
check("infinitely far objects perceived at distance a in every direction", np.allclose(far, a, rtol=1e-6))

# 4. ANISOTROPY (the inversion-specific prediction). Same physical distance, different direction:
#    d'(90deg)/d'(0deg) = (a+d)/sqrt(a^2+d^2); max sqrt(2) at d = a; -> 1 near and far.
print("\n   d/a    perceived along normal  perceived sideways  ratio")
for d in (0.1, 0.5, 1, 2, 5, 20, 1e3):
    d0 = np.linalg.norm(inv(P_at(d, 0))-O); d90 = np.linalg.norm(inv(P_at(d, np.radians(89.999)))-O)
    print(f"   {d:6.1f}  {d0:22.4f}  {d90:18.4f}  {d90/d0:6.4f}")
import sympy as sp
A, D = sp.symbols('a d', positive=True)
r2 = (A+D)**2/(A**2+D**2)
crit = sp.solve(sp.diff(r2, D), D)            # exact critical points (grid test was too coarse for its 1e-9 tolerance)
check("anisotropy peaks exactly at d = a with ratio sqrt(2)", crit == [A] and sp.simplify(sp.sqrt(r2.subs(D, A)) - sp.sqrt(2)) == 0)

# 5. Two readings of "perceived position", computed, not assumed.
#    Reading A (image point): the perceived scene IS the image P'. Reading B (line of sight): perceived
#    direction = physical direction, perceived distance = |P'-O|. Depth/width of a small object straight ahead:
eps = 1e-6
print("\n   d/a   A: depth/width   B: depth/width   a/(a+d)")
for d in (0.5, 1, 3, 10):
    P0, Pd, Pw = P_at(d, 0), P_at(d+eps, 0), P_at(d, 0) + np.array([eps, 0, 0])
    A_depth = np.linalg.norm(inv(Pd)-inv(P0)); A_width = np.linalg.norm(inv(Pw)-inv(P0))
    f = lambda x: a*x/(a+x)                                   # reading B distance law along the normal
    B_depth = f(d+eps)-f(d); B_width = (eps/d)*f(d)           # angle x perceived distance
    print(f"   {d:4.1f}   {A_depth/A_width:14.6f}   {B_depth/B_width:14.6f}   {a/(a+d):8.6f}")
    ok_A = abs(A_depth/A_width - 1) < 1e-4; ok_B = abs(B_depth/B_width - a/(a+d)) < 1e-4
    check(f"d={d}: reading A keeps shapes (ratio 1), reading B compresses depth by a/(a+d)", ok_A and ok_B)
print("   NOTE: an isotropic law (e.g. a power law) has no direction dependence BY DEFINITION; that is not a test.")
print("   NOTE: size-distance invariance holds by construction under reading B for ANY law; not a prediction.")
print("   NOTE: depth/width falling with distance separates inversion from a power law, NOT from other saturating laws.")

# 6. Reading A far field: every direction converges to the single point C (distance a straight in).
conv = [inv(P_at(1e9, th)) for th in np.radians([0, 45, 89])]
check("reading A: all far directions converge to one point (the centre)", all(np.linalg.norm(c) < 1e-6 for c in conv))

print("\nALL PASS" if ok_all else "\nSOME FAIL")
