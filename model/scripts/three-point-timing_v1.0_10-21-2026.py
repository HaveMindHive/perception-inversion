"""Three unequal distances, timed out: textbook (flat now) vs two-mirror model (bowl now, local c).
Model: inbound avg speed cQ/(Q-d), lag d(Q-d)/(cQ), assigned event time = t_event + d^2/(cQ).
Units: c = 1 distance-unit per time-unit, Q = 30 (scale-free: everything scales with Q).
"""
import numpy as np
c, Q = 1.0, 30.0
D = np.array([5.0, 12.0, 24.0])              # unequal on purpose; 12 and 24 do not mirror about Q/2=15
lag_tb = D/c
lag_m = D*(Q-D)/(c*Q)
cin = c*Q/(Q-D)                                # average inbound speed along each path
cloc_src = c*Q/(Q-2*D)   # local inbound speed at the source end; NEGATIVE past the mirror plane Q/2 (audit fix: was masked as inf)

print("A. ONE EVENT at t=0, THREE PERCEIVERS at distances", D)
print(f"   {'d':>5} {'arrives':>8} {'tb lag':>7} {'model lag':>10} {'avg c_in':>9} {'c_in at source':>15} {'assigned t_event':>17}")
for d, a, m, ci, cs in zip(D, lag_tb, lag_m, cin, cloc_src):
    print(f"   {d:5.1f} {a:8.3f} {a:7.3f} {m:10.3f} {ci:9.3f} {cs:15.3f} {d*d/(c*Q):17.3f}")
print(f"   spread of perceived lags: textbook {np.ptp(lag_tb):.3f}, model {np.ptp(lag_m):.3f}  "
      f"(model compresses the disagreement to {np.ptp(lag_m)/np.ptp(lag_tb):.0%})")
print("   arrival times are the same in both (instruments see no difference); only the perceived age differs.")

print("\nB. ONE PERCEIVER, THREE FLASHES that are simultaneous in the textbook frame, at the same distances")
order_tb = np.argsort(D/c)
print(f"   textbook: seen at {D/c} -> reconstructed as simultaneous (all t=0)")
print(f"   model: seen at the same moments, judged to have happened at {np.round(D**2/(c*Q),3)}")
print("   -> the farther flash is judged LATER than the near one; a flat 'simultaneous' looks curved.")
print(f"   flashes the perceiver DOES judge simultaneous (same assigned time) must occur earlier with distance:"
      f" t_event = -d^2/(cQ) = {np.round(-D**2/(c*Q),3)}")

print("\nC. the shape of perceived age vs distance (Q=30)")
for d in (1, 5, 10, 12, 15, 18, 20, 24, 28, 29.9):
    m = d*(Q-d)/(c*Q)
    print(f"   d={d:5.1f}  textbook age {d/c:6.2f}  model age {m:6.3f}  " + "#"*int(round(m*4)))

print("\nD. same law for SOUND (v=343 m/s): delay where sound and light feel simultaneous")
v = 343.0
for Qs in (60.0, 100.0, 400.0):
    pss = lambda d: 1000*d*(Qs-d)/(v*Qs)      # ms
    row = "  ".join(f"{d:>3.0f}m {pss(d):5.1f}" for d in (1, 5, 10, 20, 40))
    print(f"   Q={Qs:5.0f} m: {row} ms | textbook 3.0 ms/m forever | peak at {Qs/2:.0f} m then falls")
print("   reported (Sugita & Suzuki 2003, from summary): ~3 ms/m, linear to at least 10 m.")
dev10 = lambda Qs: 1000*100/(v*Qs)
print(f"   model departure from linear at 10 m: Q=60 -> {dev10(60):.1f} ms, Q=100 -> {dev10(100):.1f} ms, Q=400 -> {dev10(400):.1f} ms")
