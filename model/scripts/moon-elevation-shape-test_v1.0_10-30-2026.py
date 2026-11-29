#!/usr/bin/env python3
"""Moon illusion vs elevation: shape test of the inverted-perception curve.
Data: Holway & Boring (1940) three subjects, digitized 10-30-2026 from Fig. 9 of
Borghuis (1999) literature thesis (figure reproduced from Higashiyama 1992,
Perception & Psychophysics 51:218-230). Apparent size relative to horizon moon
vs elevation (angle of regard). Digitizing error ~ +/-0.02 in ratio, +/-1 deg.
Pre-registered (written before running, see handwave-clues-catalog_v1.0_10-30-2026.md):
  model A  a=h fixed:   M = 1/(1+sin e)          (0 params)
  model B  free r=a/h:  M = 1/(1+r sin e)        (1 param)
  control C linear:     M = 1 - k e              (1 param)
  control D flat sky:   M = sin(e0)/sin(e)       (0 params; SDIH on a flat ceiling)
  model E  exact sphere: s(e) = -R sin e + sqrt(R^2 sin^2 e + 2Rh + h^2), h=8.5 km,
           d' = a s/(a+s), M = d'(e)/d'(e0)      (1 param a)
HOLDS (B) if RMS_B <= 1.25 * RMS_C and residual sign runs show no curvature (runs test p>0.05).
"""
import numpy as np
from scipy.optimize import minimize_scalar

pts = {
 'EGB': [(2.4,1.008),(7,0.94),(13,0.87),(17,0.83),(20,0.80),(23,0.65),(27,0.625),(30,0.60),(34,0.50),(50,0.50),(52,0.575),(55,0.52)],
 'AHH': [(2.4,1.00),(7,0.94),(13,0.875),(20,0.79),(26,0.70),(29,0.70),(31,0.715),(50,0.66),(53,0.59),(55,0.58)],
 'LMH': [(2.4,1.02),(5,1.01),(5,0.915),(8.5,0.915),(16,0.90),(17,0.84),(21,0.83),(25,0.78),(28,0.71),(31,0.765),(50,0.80),(53,0.625)],
}
E = np.array([e for v in pts.values() for e,_ in v], float)
M = np.array([m for v in pts.values() for _,m in v], float)
s = np.sin(np.radians(E))
e0 = 2.4; s0 = np.sin(np.radians(e0))

def rms(pred): return float(np.sqrt(np.mean((M-pred)**2)))
def runs_p(res):
    sg = np.sign(res[np.argsort(E)]); sg = sg[sg!=0]
    n1=(sg>0).sum(); n2=(sg<0).sum(); runs=1+(np.diff(sg)!=0).sum()
    mu=1+2*n1*n2/(n1+n2); var=2*n1*n2*(2*n1*n2-n1-n2)/((n1+n2)**2*(n1+n2-1))
    z=(runs-mu)/np.sqrt(var); from math import erf; return runs, 2*(1-0.5*(1+erf(abs(z)/np.sqrt(2))))

# A
predA = 1/(1+s);
# B
fB = lambda r: rms(1/(1+r*s)); rB = minimize_scalar(fB,bounds=(0.01,10),method='bounded').x; predB=1/(1+rB*s)
# C
fC = lambda k: rms(1-k*E); kC = minimize_scalar(fC,bounds=(0,0.05),method='bounded').x; predC=1-kC*E
# D
predD = s0/s
# E
R=6371.0; h=8.5
S = -R*s + np.sqrt(R**2*s**2 + 2*R*h + h**2); S0 = -R*s0+np.sqrt(R**2*s0**2+2*R*h+h**2)
def predE(a): return (a*S/(a+S))/(a*S0/(a+S0))
fE = lambda la: rms(predE(10**la)); laE = minimize_scalar(fE,bounds=(-2,4),method='bounded').x; aE=10**laE

print(f"n points = {len(E)} (3 subjects), elevation 2.4-55 deg")
for name,pred,extra in [('A a=h fixed 1/(1+sin e)',predA,''),
                        (f'B free r: 1/(1+r sin e), r=a/h={rB:.3f} -> horizon/zenith={1+rB:.2f}',predB,''),
                        (f'C linear 1-k e, k={kC:.5f}/deg -> extrap zenith ratio={1/(1-kC*90):.2f}',predC,''),
                        ('D flat sky sin(e0)/sin(e)',predD,''),
                        (f'E exact atmosphere sphere h=8.5km, a={aE:.1f} km (a/h={aE/h:.2f})',predE(aE),'')]:
    r = M-pred; runs,p = runs_p(r)
    print(f"{name:75s} RMS={rms(pred):.4f}  runs={runs} p={p:.3f}")
print()
print("Model values at 10/20/30/45/55/90 deg (relative to horizon):")
for e in [10,20,30,45,55,90]:
    se=np.sin(np.radians(e))
    print(f"  {e:3d}: A={1/(1+se):.3f}  B={1/(1+rB*se):.3f}  C={1-kC*e:.3f}  data_mean={np.mean(M[np.abs(E-e)<=4]) if (np.abs(E-e)<=4).any() else float('nan'):.3f}")
print()
print(f"Verdict B HOLDS? RMS_B/RMS_C = {rms(predB)/rms(predC):.3f} (bar 1.25)")
assert rms(predD) > rms(predC), "control D should be far worse than linear"
