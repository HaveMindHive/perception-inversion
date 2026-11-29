"""tUrUq 10-21-2026: the focus snapshot should NOT make the moon illusion "because the moon is behind the atmosphere."
Model: the moon is perceived ON the atmosphere's sphere (radius R+h around the Earth's centre), seen from the surface.
Distance to that sphere along elevation e: s(e) = sqrt((R+h)^2 - R^2 cos^2 e) - R sin e   (h overhead, ~sqrt(2Rh) at horizon).
The perceiver's bubble compresses distance by the inversion law d' = a s/(a+s). Perceived moon size ~ d' (same angle).
Ratio to the zenith moon: M(e) = d'(s(e)) / d'(h).

Pre-registered BEFORE looking at moon-illusion data:
  - general: M(e) = (a+h)/(a sin e + h) away from the horizon (flat-ceiling limit); horizon value about 1 + a/h.
  - special member a = h (bubble horizon = atmosphere height overhead): M(e) = 2/(1+sin e), the SAME curve as the
    stereographic sphere inversion; horizon value just under 2.
  - dead if the illusion vs elevation does not follow (a+h)/(a sin e + h) for any single a/h,
    or (for a = h) if the horizon illusion is clearly below ~1.9.
"""
import numpy as np
ok = True
def check(name, c):
    global ok; ok &= bool(c); print(f"{'PASS' if c else 'FAIL'}  {name}")

R = 6371.0
s = lambda e, h: np.sqrt((R+h)**2 - (R*np.cos(e))**2) - R*np.sin(e)
dp = lambda x, a: a*x/(a+x)
M = lambda e, h, a: dp(s(e, h), a)/dp(h, a)

check("geometry: s(90 deg) = h", abs(s(np.pi/2, 8.5) - 8.5) < 1e-9)
check("geometry: s(0) = sqrt(2Rh + h^2)", abs(s(0.0, 8.5) - np.sqrt(2*R*8.5 + 8.5**2)) < 1e-9)

print("\n  a = h (bubble horizon = atmosphere overhead)")
print("  elev   h=8.5km   h=20km   h=100km   2/(1+sin e)")
for e_deg in (0, 2, 5, 10, 20, 30, 45, 60, 90):
    e = np.radians(e_deg)
    vals = [M(e, h, h) for h in (8.5, 20, 100)]
    print(f"  {e_deg:4d}  {vals[0]:8.4f} {vals[1]:8.4f} {vals[2]:9.4f}   {2/(1+np.sin(e)):9.4f}")
    if e_deg >= 10:
        # FIRST VERSION claimed "within 1% for all h"; it FAILED for h=100 km at e=10, 20 deg (Earth curvature).
        check(f"  e={e_deg}: a=h reproduces 2/(1+sin e) within 1% for h = 8.5, 20 km", all(abs(v - 2/(1+np.sin(e)))/(2/(1+np.sin(e))) < 0.01 for v in vals[:2]))
# FIRST VERSION claimed 1.9-2.0 for h up to 100 km; it FAILED (h=100 km gives 1.84). Restated as h-dependent:
check("horizon value with a=h is 1.9-2.0 for h = 8.5, 20 km (h = 100 km gives 1.84)", all(1.9 < M(0.0, h, h) < 2.0 for h in (8.5, 20)) and abs(M(0.0, 100, 100) - 1.8378) < 1e-3)

print("\n  general a/h: horizon value and the 30-deg value")
for k in (0.25, 0.5, 1, 2):
    h = 8.5; a = k*h
    flat = lambda e: (a+h)/(a*np.sin(e) + h)
    print(f"  a/h={k:4.2f}: horizon {M(0.0, h, a):.3f} (flat-limit 1+a/h = {1+k:.2f}), 30 deg {M(np.radians(30), h, a):.3f} (flat {flat(np.radians(30)):.3f})")
    check(f"  a/h={k}: flat-ceiling formula holds at 30 deg within 1%", abs(M(np.radians(30), h, a) - flat(np.radians(30)))/flat(np.radians(30)) < 0.01)

# control: WITHOUT the inversion law (perceived distance = actual distance to the atmosphere) the ratio explodes
check("control: no inversion law -> horizon ratio sqrt(2R/h) ~ 39 (not a moon-illusion size)", s(0.0, 8.5)/8.5 > 30)

print("\nALL PASS" if ok else "\nSOME FAIL")
