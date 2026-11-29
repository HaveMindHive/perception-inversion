#!/usr/bin/env python3
"""P3 (moon law) proof + data check. 11-09-2026.
Pre-registration (written before any new data were gathered or fitted): p3-preregistration_v1.0_11-09-2026.txt
Run: /opt/miniconda3/bin/python3 p3-proof-and-data_v1.0_11-09-2026.py

PART 1 (proof, sympy, exact):
  1a stereographic chart of the sky sphere, observer at zenith, hole at nadir: magnification 2/(1+sin e),
     so S(90)/S(0) = 1/2 exactly, no free parameter.
  1b hole moved along the vertical axis to z=-c (inversion that preserves the sky sphere and swaps zenith<->nadir,
     i.e. the Apollonian pair-swap |XA| = k|XB| of Theorem 6.3): S(e)/S(0) = 1/(1 + r sin e), r = 2c/(1+c^2)
     = (k^4-1)/(k^4+1) <= 1. Equality only at c=1 (hole on the sphere). So the family has ONE free parameter
     and a hard bound S(90)/S(0) >= 1/2.
  1c inversion radius (the "unit", Prop 7.1) cancels in every ratio: true scale does not enter S(e)/S(0).
  1d same family as the 10-21 atmosphere law M = (a+h)/(a sin e + h) with r = a/h, and = 1+F with
     sigma = (r/(1+r))(1-sin e) (BR2).
  1e shared focus off the zenith (Theorem 7.4 chart at P tilted by alpha toward the moon's azimuth):
     size is smallest at elevation 90-alpha, not at the zenith (non-monotone; azimuth dependent).
PART 2 (data): Holway & Boring 1940 (3 subjects, digitized 10-30), Rudrauf et al. 2020 VR (env On, digitized
  here from arXiv:1809.04414 Fig 3b), King & Gruber 1962 (0/45/90, secondary source), Rock & Kaufman 1962 (zenith).
"""
import numpy as np, sympy as sp
from scipy.optimize import minimize_scalar

OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); OUT.append(s)

# ---------------- PART 1: proof ----------------
e, c, k, R, r, a, h = sp.symbols('e c k R r a h', positive=True)
X = sp.Matrix([sp.cos(e), 0, sp.sin(e)])            # sky direction at elevation e, unit sphere (Q = 2)

def mag(H, rad2):                                    # inversion magnification at X, centre H, radius^2 rad2
    d2 = sp.expand((X - H).dot(X - H))
    return rad2 / sp.simplify(d2.subs(sp.cos(e)**2, 1 - sp.sin(e)**2))

# 1a stereographic: hole at nadir, radius Q = 2
m_a = sp.simplify(mag(sp.Matrix([0, 0, -1]), 4))
assert sp.simplify(m_a - 2 / (1 + sp.sin(e))) == 0
assert sp.simplify(m_a.subs(e, sp.pi / 2) / m_a.subs(e, 0)) == sp.Rational(1, 2)
F = (1 - sp.sin(e)) / (1 + sp.sin(e))                # n/Q = sin^2(theta/2), theta = 90 - e
assert sp.simplify(1 + F - m_a) == 0
say('1a stereographic: S(e)/S(0) = 1/(1+sin e); zenith/horizon = 1/2 exactly; F(horizon)=1 (balance)  [checked]')

# 1b hole on the axis at z=-c, radius^2 = c^2-1 (c>1: sphere preserved)
m_b = mag(sp.Matrix([0, 0, -c]), c**2 - 1)
ratio_b = sp.simplify(m_b / m_b.subs(e, 0))
rr = 2 * c / (1 + c**2)
assert sp.simplify(ratio_b - 1 / (1 + rr * sp.sin(e))) == 0
# preserves sphere and swaps zenith and nadir
zen = sp.Matrix([0, 0, 1]); H = sp.Matrix([0, 0, -c])
img = H + (c**2 - 1) * (zen - H) / (zen - H).dot(zen - H)
assert sp.simplify(img - sp.Matrix([0, 0, -1])) == sp.zeros(3, 1)
# bound r <= 1, equality iff c = 1
assert sp.simplify(1 - rr - (c - 1)**2 / (1 + c**2)) == 0
# Apollonian ratio k: centre of |XA| = k|XB|, A=zenith, B=nadir, is at z = -(k^2+1)/(k^2-1)
r_k = sp.simplify(rr.subs(c, (k**2 + 1) / (k**2 - 1)))
assert sp.simplify(r_k - (k**4 - 1) / (k**4 + 1)) == 0
# inside hole c<1 (anti-inversion) gives the same law with c -> 1/c
assert sp.simplify(rr.subs(c, 1 / c) - rr) == 0
say('1b axial pair-swap family: S(e)/S(0) = 1/(1+r sin e), r = 2c/(1+c^2) = (k^4-1)/(k^4+1) <= 1;'
    ' zenith ratio 1/(1+r) >= 1/2; one free parameter  [checked]')

# 1c unit cancels
m_c = mag(sp.Matrix([0, 0, -c]), R**2)
assert sp.simplify(m_c / m_c.subs(e, 0) - ratio_b) == 0
say('1c inversion radius (the observer unit) cancels from S(e)/S(0): only r is observable  [checked]')

# 1d same as atmosphere law and 1+F
M_atm = (a + h) / (a * sp.sin(e) + h)
assert sp.simplify(M_atm / M_atm.subs(e, 0) - (1 / (1 + r * sp.sin(e))).subs(r, a / h)) == 0
sig = r / (1 + r) * (1 - sp.sin(e)); FF = sig / (1 - sig)
assert sp.simplify((1 + FF) - (1 + r) / (1 + r * sp.sin(e))) == 0
assert sp.simplify(FF.subs(e, 0) - r) == 0
say('1d = atmosphere law (a+h)/(a sin e+h) with r=a/h, = 1+F with F(horizon)=r  [checked]')

# 1e focus tilted by alpha toward the moon: size ~ 2/(1+cos(phi)), phi = |90-alpha-e|; minimum at e = 90-alpha
alpha = 20.0
ee = np.linspace(0, 90, 9001)
Sf = 2 / (1 + np.cos(np.radians(90 - alpha - ee)))
assert abs(ee[np.argmin(Sf)] - (90 - alpha)) < 0.02
say(f'1e shared focus tilted {alpha:.0f} deg: smallest moon at e = {ee[np.argmin(Sf)]:.1f} deg, not the zenith'
    ' (non-monotone, azimuth dependent)  [checked]')

# ---------------- PART 2: data ----------------
HB = {   # Holway & Boring 1940, digitized 10-30-2026 (Borghuis 1999 Fig 9 from Higashiyama 1992); ref e0 = 2.4
 'HB_EGB': [(2.4,1.008),(7,0.94),(13,0.87),(17,0.83),(20,0.80),(23,0.65),(27,0.625),(30,0.60),(34,0.50),(50,0.50),(52,0.575),(55,0.52)],
 'HB_AHH': [(2.4,1.00),(7,0.94),(13,0.875),(20,0.79),(26,0.70),(29,0.70),(31,0.715),(50,0.66),(53,0.59),(55,0.58)],
 'HB_LMH': [(2.4,1.02),(5,1.01),(5,0.915),(8.5,0.915),(16,0.90),(17,0.84),(21,0.83),(25,0.78),(28,0.71),(31,0.765),(50,0.80),(53,0.625)],
}
# Rudrauf et al. 2020 VR, environment On, group mean data (dashed blue), relative AREA - 1, normalized at 10 deg;
# digitized 11-09-2026 from arXiv:1809.04414 p.9 Fig 3b (error ~ +/-0.01). Diameter ratio = sqrt(area ratio).
RU_area = [(10,0.0),(20,-0.030),(30,-0.070),(40,-0.107),(50,-0.135),(60,-0.165),(70,-0.150)]
SERIES = dict(HB)
SERIES['RU_VR'] = [(el, float(np.sqrt(1 + v))) for el, v in RU_area]
SERIES['KG_1962'] = [(0, 1.0), (45, 1/1.5), (90, 1/1.625)]   # King & Gruber 1962 via secondary summary
REF = {'RU_VR': 10.0, 'KG_1962': 0.0}
ZENITH = {'King & Gruber 1962 (afterimage)': 1/1.625, 'Rock & Kaufman 1962 (artificial moon)': 1/1.34}

sn = lambda x: np.sin(np.radians(x))
def S_B(E, r, e0): return (1 + r * sn(e0)) / (1 + r * sn(E))
def dome_t(E, kk):
    c0 = (1 - kk**2) / 2
    return c0 * sn(E) + np.sqrt(c0**2 * sn(E)**2 + kk**2)
def S_D(E, kk, e0): return dome_t(E, kk) / dome_t(e0, kk)

assert abs(dome_t(0, 3.0) - 3.0) < 1e-12 and abs(dome_t(90, 3.0) - 1.0) < 1e-12

def fit(model, E, M, e0, lo, hi):
    f = lambda p: float(np.sum((M - model(E, p, e0))**2))
    res = minimize_scalar(f, bounds=(lo, hi), method='bounded', options={'xatol': 1e-10})
    return res.x, res.fun

say('\nReproduce the 10-30 number (old method: pooled HB 2.4-55 deg, no e0 normalization, free r):')
Eall = np.array([p[0] for v in HB.values() for p in v]); Mall = np.array([p[1] for v in HB.values() for p in v])
r_old, _ = fit(lambda E, r, e0: 1 / (1 + r * sn(E)), Eall, Mall, 0, 0.01, 10)
say(f'  r = {r_old:.4f} (whitepaper 0.847)'); assert abs(r_old - 0.847) < 0.002

say('\nT1 shape: moon family B (r in [0,1]) vs flattened dome D (k >= 1), one parameter each, per series:')
rssB = rssD = 0.0; nTot = 0; rss_free = 0.0
for name, pts in SERIES.items():
    E = np.array([p[0] for p in pts], float); M = np.array([p[1] for p in pts], float); e0 = REF.get(name, 2.4)
    rB, sB = fit(S_B, E, M, e0, 0.0, 1.0)
    rF, sF = fit(S_B, E, M, e0, 0.0, 20.0)
    kD, sD = fit(S_D, E, M, e0, 1.0, 50.0)
    rssB += sB; rssD += sD; nTot += len(E); rss_free += sF
    say(f'  {name:8s} n={len(E):2d}  B: r={rB:.3f} (free r={rF:.3f}) RSS={sB:.5f} | D: k={kD:.3f} RSS={sD:.5f} | '
        f'zenith pred B={1/(1+rB):.3f} D={1/kD:.3f}')
dAIC = nTot * np.log(rssD / rssB)
say(f'  pooled n={nTot}: RSS_B={rssB:.5f} RSS_D={rssD:.5f}  dAIC = AIC_D - AIC_B = {dAIC:+.2f}')
say('  T1 verdict: ' + ('moon law favoured' if dAIC >= 2 else 'dome favoured' if dAIC <= -2 else 'no decision (|dAIC| < 2)'))
say(f'  secondary (not registered): r unbounded: RSS_B={rss_free:.5f}, dAIC = {nTot*np.log(rssD/rss_free):+.2f}')
nx = nTot - len(HB['HB_EGB']); bx = rssB - fit(S_B, np.array([q[0] for q in HB['HB_EGB']],float), np.array([q[1] for q in HB['HB_EGB']],float), 2.4, 0.0, 1.0)[1]
dx = rssD - fit(S_D, np.array([q[0] for q in HB['HB_EGB']],float), np.array([q[1] for q in HB['HB_EGB']],float), 2.4, 1.0, 50.0)[1]
say(f'  secondary (not registered): without HB_EGB, n={nx}: dAIC = {nx*np.log(dx/bx):+.2f}')

say('\nT2 bound: family requires measured zenith ratio >= 0.5 (kill below 0.45):')
for nm, z in ZENITH.items():
    say(f'  {nm}: {z:.3f}  -> {"inside" if z >= 0.5 else "below 0.5"}')
T2_pass = all(z >= 0.45 for z in ZENITH.values())
say('  T2 verdict: ' + ('holds (no measured zenith ratio below 0.45)' if T2_pass else 'KILLED'))

say('\nT3 P3 proper: r from HB data at <= 31 deg only (normalized at 2.4 deg), predict zenith 1/(1+r):')
E30 = Eall[Eall <= 31]; M30 = Mall[Eall <= 31]
r30, _ = fit(S_B, E30, M30, 2.4, 0.0, 1.0)
r30f, _ = fit(S_B, E30, M30, 2.4, 0.0, 20.0)
rng = np.random.default_rng(1729); boots = []
for _ in range(2000):
    i = rng.integers(0, len(E30), len(E30))
    boots.append(fit(S_B, E30[i], M30[i], 2.4, 0.0, 20.0)[0])
lo, hi = np.percentile(boots, [2.5, 97.5])
pred = 1 / (1 + r30)
say(f'  r(<=31 deg) = {r30:.3f} (unconstrained {r30f:.3f}, bootstrap 95% {lo:.3f}..{hi:.3f}); predicted zenith ratio = {pred:.3f}'
    f' (95% {1/(1+hi):.3f}..{1/(1+lo):.3f})')
say(f'  the 10-30 value 0.847 -> 1/1.847 = {1/1.847:.4f}')
dev = {nm: z - pred for nm, z in ZENITH.items()}
for nm, d in dev.items(): say(f'  {nm}: measured {ZENITH[nm]:.3f}, deviation {d:+.3f}')
T3 = 'pass' if all(abs(d) <= 0.05 for d in dev.values()) else 'fail' if any(abs(d) > 0.10 for d in dev.values()) else 'unclear'
say(f'  T3 verdict: {T3}')

say('\nT4 balance (model A, zero parameters): zenith 0.50 +/- 0.05:')
T4 = all(abs(z - 0.5) <= 0.05 for z in ZENITH.values())
say('  T4 verdict: ' + ('pass' if T4 else 'fail: measured zenith ratios ' + ', '.join(f'{z:.3f}' for z in ZENITH.values())
                      + ' are above the balance value 0.5'))

# where the HB curve falls below the family bound (points, not zenith)
low = [(nm, el, m) for nm, pts in HB.items() for el, m in pts if m < 1 / (1 + sn(el)) - 0.05]
say(f'\nHB points more than 0.05 below the r=1 (balance) curve, i.e. outside the whole family: {len(low)} -> {low}')

with open(__file__.replace('.py', '-run.log'), 'w') as fh: fh.write('\n'.join(OUT) + '\n')
print('\nALL ASSERTS PASSED')
