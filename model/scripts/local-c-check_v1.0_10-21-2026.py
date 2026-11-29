"""Local c in the two-mirror model.
A. Abdelkader eq (16), rho=0: coordinate light speed c'(r) = c*(r/a)^2 -> equals c exactly on the perceiver's sphere r=a.
B. One mirror cannot change WHEN: under inversion, path length and light speed shrink by the same factor,
   so travel time is unchanged. A single Geocosmos re-sizes the world but keeps the clock.
C. One-way c: only the closed round trip is fixed. Inbound speed c/(2e), outbound c/(2(1-e)), any 0<e<1,
   gives the same round trip 2d/c. Per-perceiver choice e -> 0 inbound = light arrives instantly at THAT
   perceiver. Two perceivers at different distances each receive the event at its moment of happening, each
   in their own synchrony, and every round-trip comparison they can make still agrees.
"""
import numpy as np
c, a = 1.0, 1.0

# A
r = np.array([0.25, 0.5, 1.0, 1.5])
print("A  c'(r)/c at r/a =", r, "->", (r/a)**2, " (=1 only at the perceiver's sphere)")

# B: radial ray from R0 (outside) to the sphere R=a, timed in outside coords and in inverted coords
R = np.linspace(40.0, a, 200001)
t_out = np.trapezoid(np.ones_like(R), -R) / c                 # dR / c
rr = a**2 / R                                                  # image positions
t_in = np.trapezoid(1.0 / (c*(rr/a)**2), rr)                   # dr / c'(r)
print(f"B  travel time outside {t_out:.6f}  inverted {t_in:.6f}  (one mirror leaves time unchanged)")
assert abs(t_out - t_in) < 1e-6

# C
d1, d2 = 3.0, 11.0                       # two perceivers' distances to the event
for e in (0.5, 0.25, 0.01):
    rt = [d/(c/(2*e)) + d/(c/(2*(1-e))) for d in (d1, d2)]
    assert np.allclose(rt, [2*d1/c, 2*d2/c])
print("C  round trips identical for every e (only the closed loop is measurable)")
for e in (0.5, 1e-9):
    lag = [d/(c/(2*e)) for d in (d1, d2)]
    print(f"   e={e:g}: perceived lag behind the event  P1 {lag[0]:.6f}  P2 {lag[1]:.6f}")
print("   e=0.5 is the textbook choice (different lags). e->0 per perceiver: both lags 0, both see it in their now.")
