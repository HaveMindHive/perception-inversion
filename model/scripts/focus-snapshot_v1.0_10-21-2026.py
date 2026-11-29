"""Focus snapshot model (tUrUq 10-21-2026): "perception has a focus. we head in the direction we face when we do it
effectively, we are 'trusting' when we do anything else. peripheral is possibility. focus can and does shift
constantly. so it is a static state phenomena, only something that has meaning in a snapshot of time."

Snapshot = the visual sphere inverted about the point OPPOSITE the focus (stereographic, focus at the centre).
Checks (each can fail):
 1. scale at angle theta from focus = 2/(1+cos theta): 1 at focus, 2 at 90 deg, -> infinity directly behind.
 2. area: the front hemisphere maps to a finite disc of area 4*pi (twice its own 2*pi); the back hemisphere maps to
    the whole rest of the plane (unbounded).
 3. a focus SHIFT relates two snapshots by a Mobius map (cross-ratio preserved). A non-conformal snapshot map
    (gnomonic) fails the same test, so the test is not vacuous.
"""
import numpy as np
ok = True
def check(name, c):
    global ok; ok &= bool(c); print(f"{'PASS' if c else 'FAIL'}  {name}")

def snap(v, f):
    """stereographic coordinate (complex) of direction v in the snapshot focused on f (f -> 0)."""
    f = f/np.linalg.norm(f); v = v/np.linalg.norm(v)
    e1 = np.cross(f, [0.2, 0.9, 0.4]); e1 /= np.linalg.norm(e1); e2 = np.cross(f, e1)
    x, y, z = v@e1, v@e2, v@f
    return 2*(x + 1j*y)/(1 + z)                      # inversion about -f, radius^2 = 4, onto the plane tangent at f

f = np.array([0, 0, 1.0])
# 1. scale vs angle from focus
for th_deg in (0, 30, 60, 90, 120, 150, 179):
    th = np.radians(th_deg); eps = 1e-6
    v1 = np.array([np.sin(th), 0, np.cos(th)]); v2 = np.array([np.sin(th+eps), 0, np.cos(th+eps)])
    s = abs(snap(v2, f) - snap(v1, f))/eps
    check(f"theta={th_deg:3d}: scale {s:9.4f} = 2/(1+cos theta) {2/(1+np.cos(th)):9.4f}", abs(s - 2/(1+np.cos(th))) < 1e-4*max(1, s))

# 2. area of the front hemisphere in the snapshot = integral of scale^2 over the hemisphere
th = np.linspace(0, np.pi/2, 200001)
area = np.trapezoid((2/(1+np.cos(th)))**2 * 2*np.pi*np.sin(th), th)
check(f"front hemisphere: snapshot area {area:.6f} = 4*pi = 2 x its own area 2*pi", abs(area - 4*np.pi) < 1e-6)
th_b = np.linspace(np.pi/2, np.pi - 1e-3, 200001)
back = np.trapezoid((2/(1+np.cos(th_b)))**2 * 2*np.pi*np.sin(th_b), th_b)
print(f"      back hemisphere (to 0.06 deg from directly behind): area {back:.1f} and growing without bound")

# 3. focus shift = Mobius map between snapshots (cross-ratio test)
rng = np.random.default_rng(3)
def cross_ratio(a, b, c, d): return (a-c)*(b-d)/((a-d)*(b-c))
def gnomonic(v, f):
    f = f/np.linalg.norm(f); e1 = np.cross(f, [0.2, 0.9, 0.4]); e1 /= np.linalg.norm(e1); e2 = np.cross(f, e1)
    return (v@e1 + 1j*(v@e2))/(v@f)
f2 = np.array([np.sin(0.7), 0, np.cos(0.7)])         # focus shifted by 40 deg
worst_st, worst_gn = 0, 0
for _ in range(200):
    V = rng.normal(size=(4, 3)); V /= np.linalg.norm(V, axis=1)[:, None]
    V[:, 2] = np.abs(V[:, 2]) + 0.5; V /= np.linalg.norm(V, axis=1)[:, None]     # keep points in front of both foci
    a1 = [snap(v, f) for v in V]; a2 = [snap(v, f2) for v in V]
    worst_st = max(worst_st, abs(cross_ratio(*a1) - cross_ratio(*a2)))
    g1 = [gnomonic(v, f) for v in V]; g2 = [gnomonic(v, f2) for v in V]
    worst_gn = max(worst_gn, abs(cross_ratio(*g1) - cross_ratio(*g2)))
check(f"focus shift: inversion snapshots related by a Mobius map (cross-ratio error {worst_st:.1e})", worst_st < 1e-9)
check(f"control: flat-perspective snapshots are NOT (cross-ratio error {worst_gn:.2f})", worst_gn > 1e-3)

print("\nALL PASS" if ok else "\nSOME FAIL")
