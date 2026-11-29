"""tUrUq 10-21-2026: "we perceive spheres... both spheres and inverted... our round eyes and brains only can do
spherical. lensing effects would be inversions for perceived moon size. the effect is just seen as opposite."

Model: the visual field is a sphere (unit sphere, zenith at the top). Perception maps it by sphere inversion.
Fact checked first: stereographic projection from the nadir onto the plane tangent at the zenith IS an inversion
(centre = nadir, radius^2 = 4) restricted to the sphere.
Consequence: perceived size scale relative to the zenith = 2/(1 + sin e), e = elevation above the horizon.
Pre-registered BEFORE looking at any moon-illusion data:
  pure inversion:        horizon/zenith = 2,  curve S(e) = 2/(1+sin e)
  'both' (sphere x inverted, geometric mean): sqrt(2) = 1.414, curve sqrt(S(e))
  The moon must stay ROUND at the horizon (conformal). A non-conformal map that enlarges the horizon stretches it.
  Dead if: the illusion's elevation curve does not fall like S(e) or sqrt(S(e)); or the horizon moon is reported
  as non-round in proportion to its enlargement.
"""
import numpy as np
ok = True
def check(name, c):
    global ok; ok &= bool(c); print(f"{'PASS' if c else 'FAIL'}  {name}")

N = np.array([0, 0, -1.0])                      # nadir = inversion centre
inv = lambda P: N + 4*(P-N)/np.dot(P-N, P-N)    # radius^2 = 4

# 1. inversion maps the unit sphere onto the plane z = 1 (tangent at the zenith) = stereographic projection
rng = np.random.default_rng(0); u = rng.normal(size=(500, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
u = u[u[:, 2] > -0.99]
img = np.array([inv(p) for p in u])
check("inversion (centre nadir, r^2=4) sends the visual sphere onto the tangent plane at the zenith", np.allclose(img[:, 2], 1))

# 2. local size scale, measured numerically from the map. General orientation: the bubble's axis points at the
#    focus direction f; the inversion centre is the antipode of f. (Bug fix: the first version took an azimuth
#    step at the zenith, which has zero length there -> 0/0 -> nan. Now steps are taken in two directions
#    perpendicular to the viewing direction, which never degenerate.)
def scale_at(v, f, eps=1e-6):
    v = v/np.linalg.norm(v); f = f/np.linalg.norm(f)
    Nc = -f; inv_f = lambda P: Nc + 4*(P-Nc)/np.dot(P-Nc, P-Nc)
    a1 = np.cross(v, [0.3, 0.5, 0.8]); a1 /= np.linalg.norm(a1); a2 = np.cross(v, a1)
    out = []
    for ax in (a1, a2):
        q = v*np.cos(eps) + ax*np.sin(eps)
        out.append(np.linalg.norm(inv_f(q)-inv_f(v))/np.linalg.norm(q-v))
    return out
elev = lambda e: np.array([np.cos(np.radians(e)), 0, np.sin(np.radians(e))])   # sky direction at elevation e
zen = np.array([0, 0, 1.0])

print("\n  ZENITH-CENTRED bubble (axis up, like Abdelkader's observer on the Earth)")
print("  elevation   size vs zenith   2/(1+sin e)   'both' sqrt   roundness")
z_ref = scale_at(zen, zen)[0]
for e in (0, 10, 20, 30, 45, 60, 90):
    s1, s2 = scale_at(elev(e), zen); rel = s1/z_ref; fm = 2/(1+np.sin(np.radians(e)))
    print(f"  {e:5d}      {rel:12.4f}   {fm:11.4f}   {np.sqrt(fm):11.4f}   {s2/s1:9.6f}")
    check(f"zenith-centred e={e}: scale = 2/(1+sin e), round", abs(rel-fm) < 1e-4 and abs(s2/s1-1) < 1e-4)

print("\n  FOCUS-CENTRED bubble (tUrUq: 'the bubble always faces and heads to the center of focus')")
print("  moon elevation   moon size when FIXATED   object 30 deg off focus   60 deg off   90 deg off")
for e in (0, 30, 60, 90):
    f = elev(e); ref = scale_at(f, f)[0]
    offs = []
    for off in (30, 60, 90):
        ax = np.cross(f, [0, 1.0, 0]); ax = ax/np.linalg.norm(ax) if np.linalg.norm(ax) > 1e-9 else np.array([1.0, 0, 0])
        v = f*np.cos(np.radians(off)) + ax*np.sin(np.radians(off))
        offs.append(scale_at(v, f)[0]/ref)
    print(f"  {e:10d}       {ref/ref:18.4f}   {offs[0]:21.4f}   {offs[1]:10.4f}   {offs[2]:10.4f}")
    check(f"focus-centred: fixated moon at e={e} has the same scale (no horizon/zenith difference)", abs(ref - scale_at(zen, zen)[0]) < 1e-6)
    check(f"focus-centred: off-focus scale = 2/(1+cos theta)", all(abs(o - 2/(1+np.cos(np.radians(t)))) < 1e-4 for o, t in zip(offs, (30, 60, 90))))

# 3. genericness: does a NON-inversion map also enlarge the horizon? gnomonic (flat-screen perspective)
th = np.radians(60)                               # 30 deg elevation
gn_az = 1/np.cos(th); gn_el = 1/np.cos(th)**2
check("gnomonic (non-inversion) also enlarges, but stretches the moon (not round)", abs(gn_el/gn_az - 1) > 0.5)
print("  -> enlargement alone is generic; enlargement WITH roundness is what only the conformal (inversion) map gives.")
print("  -> gnomonic at the horizon is infinite; inversion gives exactly 2.")

print("\nALL PASS" if ok else "\nSOME FAIL")
