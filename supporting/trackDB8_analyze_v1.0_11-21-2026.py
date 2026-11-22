"""trackDB8 analysis: dP(8 vs 16) per beta and the three pre-registered checks."""
import csv, math
R = {(int(r['L']), float(r['beta'])): (float(r['P']), float(r['err'])) for r in csv.DictReader(open('trackDB8_runs_v1.0_11-21-2026.csv'))}
B = sorted({b for _, b in R})
d = {b: (R[8, b][0] - R[16, b][0], math.hypot(R[8, b][1], R[16, b][1])) for b in B}
for b in B: print(f"{b:.2f}  P8 {R[8,b][0]:.5f}  P16 {R[16,b][0]:.5f}  dP {d[b][0]:+.2e} ± {d[b][1]:.0e}")
bp = max(B, key=lambda b: d[b][0]); peak = d[bp][0]
c1 = 2.45 <= bp <= 2.60; c2 = all(d[b][0] < peak / 5 for b in B if b <= 2.35); c3 = bp > 2.3
print(f"peak at {bp} ({peak:.2e})\n1 peak in [2.45,2.60]: {'PASS' if c1 else 'FAIL'}\n2 below 2.35 < peak/5: {'PASS' if c2 else 'FAIL'}\n3 above n=4 peak 2.3: {'PASS' if c3 else 'FAIL'}")
