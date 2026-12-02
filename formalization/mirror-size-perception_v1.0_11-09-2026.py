import os
"""Mirror size perception: the perceptual math of a plane mirror in the two-observer model,
and an honest re-measurement of photo 18 (toothpicks on a ruler into a mirror).

Run: /opt/miniconda3/bin/python3 mirror-size-perception_v1.0_11-09-2026.py
Pre-registration: mirror-size-preregistration_v1.0_11-09-2026.txt (written before the measurement).
"""
import numpy as np
import sympy as sp
from PIL import Image
from scipy.ndimage import median_filter, uniform_filter1d, gaussian_filter1d
from scipy.optimize import least_squares

PHOTO = os.path.expanduser("~/HaveMindHive/mirror_toothpick_05-07-2026/blurred_perpendicular_05-08-2026.jpeg")
rng = np.random.default_rng(1729)

# =====================================================================
# PART 1: the perceptual math (exact, symbolic)
# =====================================================================
print("=" * 70, "\nPART 1  perceptual math of a plane mirror\n" + "=" * 70)
a, d, h, D, k, Q, x, y_ = sp.symbols("a d h D k Q x y", positive=True)

# Eye A at height a in front of the glass (z = a), glass is z = 0, twin B at z = -a.
# An object point at lateral offset h, distance d in front of the glass, has its virtual image at z = -d.
# The ray from the eye to the virtual point crosses the glass at lateral offset x_g:
t = sp.symbols("t")
z_ray = a + t * (-d - a)               # parametrize eye -> virtual point
t_g = sp.solve(sp.Eq(z_ray, 0), t)[0]
x_g = sp.simplify(t_g * h)
trace_ratio = sp.simplify(x_g / h)
assert sp.simplify(trace_ratio - a / (a + d)) == 0
print("trace on glass / true size        =", trace_ratio, "  [structure: similar triangles]")

# Own face: object is at the eye, d = a.
face = sp.simplify(trace_ratio.subs(d, a))
assert face == sp.Rational(1, 2)
print("own face (d = a)                  =", face, " for every a  [structure]")

# (i) bubble law d' = a d/(a + d): the trace ratio IS d'/d.
bubble = a * d / (a + d)
assert sp.simplify(bubble / d - trace_ratio) == 0
assert sp.simplify(bubble.subs(d, a) - a / 2) == 0
print("bubble law d'/d = a/(a+d) = trace ratio; at balance a = d: d' = d/2   [checked]")

# (ii) the model's scale law Omega = 1/(1+F) with F = d/a (axial chart, Q = a = eye-to-glass distance)
F = d / a
assert sp.simplify(1 / (1 + F) - trace_ratio) == 0
print("Omega = 1/(1+F), F = d/a           = trace ratio; F = 1 (the twin) gives 1/2  [checked identity]")

# (iii) two pins (Whitepaper Prop 7.1c): observer pin Omega_D = 1/(1+F), mirror pin Omega_R = 2/(1+F)
assert sp.simplify((2 / (1 + F)).subs(d, a)) == 1
print("mirror-pinned scale 2/(1+F) at the twin = 1 (life size); observer pin = 1/2   [checked; reading]")

# (iv) the glass is the pair mirror M_AB of A=(0,a) and B=(0,-a): F_AB = |XA|^2/|XB|^2 = 1 on z = 0
FAB_on_glass = sp.simplify(((x - 0) ** 2 + (0 - a) ** 2) / ((x - 0) ** 2 + (0 + a) ** 2))
assert FAB_on_glass == 1
# the segment from A to its own twin B is cut by M_AB at its midpoint: the 1/2 is that midpoint (intercept theorem)
print("glass = M_AB (F_AB = 1 for every point on it); A->B cut at the midpoint -> 1/2  [structure]")

# (v) Thales sum for the pair line: observer share + object share = 1
assert sp.simplify(a / (a + d) + d / (a + d) - 1) == 0

# (vi) angular size of the face is NOT fixed: 2 atan(h/(4a)) at virtual distance 2a
ang = 2 * sp.atan(h / (2 * (2 * a)))
assert sp.limit(ang, a, sp.oo) == 0
print("angular size of own face = 2 atan(h/4a): falls with distance; trace stays 1/2")

# (vii) spacing in front of vs behind the glass, camera on the line of the objects at distance D.
# pinhole image coordinate of a point on the line at range r: y = c0 + f/r (camera raised, image ~ 1/r).
# real mark k at range D - k, virtual mark k at range D + k. gap ratio virtual/real for the symmetric pair:
f_ = sp.symbols("f", positive=True)
img = lambda r: f_ / r
ratio_sym = sp.simplify((img(D) - img(D + k)) / (img(D - k) - img(D)))
assert sp.simplify(ratio_sym - (D - k) / (D + k)) == 0
u = k / D
cayley = (1 + u) / (1 - u)
assert sp.simplify(ratio_sym - 1 / cayley) == 0
print("spacing ratio behind/in front     =", ratio_sym, "= 1/C(k/D), C(u) = (1+u)/(1-u)")
print("   (Cayley map of Prop 8.1: radius chart with R = D, origin on the glass)  [checked identity]")

# general camera (any tilt): any line images by y = (A m + B)/(c m + 1); symmetric-pair ratio = (1 + c k)/(1 - c k)
A_, B_, c_ = sp.symbols("A B c", real=True)
Y = lambda m: (A_ * m + B_) / (c_ * m + 1)
gen = sp.simplify((Y(0) - Y(-k)) / (Y(k) - Y(0)))
assert sp.simplify(gen - (1 + c_ * k) / (1 - c_ * k)) == 0
print("any tilt: ratio = (1 + c k)/(1 - c k) = (Dp - k)/(Dp + k), Dp = -1/c   [structure: cross-ratio]")
# the ratio is a function of depth k: it cannot be one fixed constant like sqrt(2/3) at every depth
vals = [float(((sp.Rational(185, 10) - kk) / (sp.Rational(185, 10) + kk))) for kk in (2, 4, 6, 8)]
assert len(set(round(v, 6) for v in vals)) == 4

# what depth factor kappa does to the face trace: virtual at kappa*d  -> ratio a/(a + kappa d), face: 1/(1+kappa)
kap = sp.symbols("kappa", positive=True)
face_k = (a / (a + kap * a)).simplify()
preds = {"standard kappa=1": 1.0, "kappa=30 sqrt(3)/2": float(sp.sqrt(3) / 2), "sqrt(2/3)": float(sp.sqrt(sp.Rational(2, 3)))}
print("own-face trace ratio under depth factor kappa = 1/(1+kappa):")
for nm, kv in preds.items():
    print(f"   {nm:22s} -> {float(face_k.subs(kap, kv)):.4f}")
assert abs(float(face_k.subs(kap, 1)) - 0.5) < 1e-15

# =====================================================================
# PART 2: photo 18 re-measured
# =====================================================================
print("\n" + "=" * 70, "\nPART 2  photo 18, pinhole (projective) fit\n" + "=" * 70)
im = np.asarray(Image.open(PHOTO).convert("L")).astype(float)
H, W = im.shape
assert (W, H) == (1219, 5167)

# ruler centreline: robust straight-line fits to the left and right ruler edges (image of a straight ruler is straight)
def ruler_edges():
    ys, L, R = [], [], []
    for yy in range(1250, 3400, 25):
        r = np.convolve(im[yy], np.ones(9) / 9, "same")
        m = r > 0.8 * np.percentile(r[500:1000], 90)
        xs = np.where(m)[0]
        runs = np.split(xs, np.where(np.diff(xs) > 3)[0] + 1)
        best = max(runs, key=len)
        ys.append(yy); L.append(best[0]); R.append(best[-1])
    out = []
    for e in (np.array(L, float), np.array(R, float)):
        yv = np.array(ys, float); keep = np.ones(len(yv), bool)
        for _ in range(6):
            p = np.polyfit(yv[keep], e[keep], 1)
            res = e - np.polyval(p, yv)
            s = 1.4826 * np.median(np.abs(res[keep]))
            keep = np.abs(res) < 2.5 * max(s, 2)
        out.append(p)
    return out

pL, pR = ruler_edges()
xc = lambda yy: 0.5 * (np.polyval(pL, yy) + np.polyval(pR, yy))
print(f"ruler centreline x_c(1400) = {xc(1400):.0f}, x_c(3150) = {xc(3150):.0f}")

RGB = np.asarray(Image.open(PHOTO).convert("RGB")).astype(float)
TAN = uniform_filter1d(RGB[..., 0] - RGB[..., 2], 7, axis=1)   # toothpick wood is tan: red minus blue
GRAY = uniform_filter1d(RGB.mean(2), 7, axis=1)

def robust_line(pts):
    pts = np.asarray(pts, float); keep = np.ones(len(pts), bool)
    for _ in range(6):
        p = np.polyfit(pts[keep, 0], pts[keep, 1], 1)
        res = pts[:, 1] - np.polyval(p, pts[:, 0])
        s = 1.4826 * np.median(np.abs(res[keep]))
        keep = np.abs(res) < 2.5 * max(s, 1.0)
    return p, keep, res

def at_centre(p):
    yc = np.polyval(p, 700)
    for _ in range(4):
        yc = np.polyval(p, xc(yc))
    return float(yc)

def band_centroid(x, g, w, minpk):
    """half-maximum centroid of the tan band of one toothpick in column x (its image axis)."""
    y0, y1 = g - w - 25, g + w + 26
    pr = gaussian_filter1d(TAN[y0:y1, x], 1.5)
    base = np.median(np.r_[pr[:20], pr[-20:]])
    seg = pr[25:25 + 2 * w + 1]; j = int(np.argmax(seg)); pk = seg[j] - base
    if pk < minpk:
        return None
    hm = base + pk / 2; lo = hi = j
    while lo > 0 and seg[lo - 1] > hm: lo -= 1
    while hi < len(seg) - 1 and seg[hi + 1] > hm: hi += 1
    if lo == 0 or hi == len(seg) - 1:
        return None
    wt = seg[lo:hi + 1] - hm
    return y0 + 25 + float((wt * np.arange(lo, hi + 1)).sum() / wt.sum())

def stick_row(g, w, minpk=20):
    pts = [(x, r) for x in range(30, 1210, 6) if (r := band_centroid(x, g, w, minpk)) is not None]
    p, keep, res = robust_line(pts)
    return at_centre(p), float(res[keep].std()), int(keep.sum())

def glass_pair():
    """the glass toothpick T6 and its reflection T6' sit ~21 px apart: merged band first, then two brightness maxima."""
    pm, _, _ = robust_line([(x, r) for x in range(30, 1210, 6) if (r := band_centroid(x, 1426, 22, 20)) is not None])
    up, dn = [], []
    for x in range(30, 1210, 4):
        yc = np.polyval(pm, x); y0 = int(yc) - 20
        pr = gaussian_filter1d(GRAY[y0:y0 + 41, x], 1.2)
        for lst, (lo, hi) in ((up, (4, 19)), (dn, (22, 37))):
            j = lo + int(np.argmax(pr[lo:hi]))
            if j in (lo, hi - 1):
                continue
            between = pr[19:23].min()
            if pr[j] - between < 6:
                continue
            off = 0.5 * (pr[j - 1] - pr[j + 1]) / (pr[j - 1] - 2 * pr[j] + pr[j + 1])
            lst.append((x, y0 + j + off))
    out = []
    for lst in (dn, up):
        p, keep, res = robust_line(lst)
        out.append((at_centre(p), float(res[keep].std()), int(keep.sum())))
    return out

real_guess = {"T1": (3140, 30), "T2": (2550, 28), "T3": (2148, 24), "T4": (1850, 22), "T5": (1615, 20)}
virt_guess = {"T5'": (1268, 20), "T4'": (1158, 20), "T3'": (1067, 18), "T2'": (994, 18), "T1'": (922, 24)}
rows, rms = {}, {}
print(f"{'stick':5s} {'y@centre':>9s} {'line rms':>8s} {'cols':>5s}")
(t6, t6v) = glass_pair()
found = {}
for nm, (g, w) in real_guess.items():
    found[nm] = stick_row(g, w)
found["T6"], found["T6'"] = t6, t6v
for nm, (g, w) in virt_guess.items():
    found[nm] = stick_row(g, w, minpk=10)
for nm in ["T1", "T2", "T3", "T4", "T5", "T6", "T6'", "T5'", "T4'", "T3'", "T2'", "T1'"]:
    rows[nm], rms[nm], n = found[nm]
    print(f"{nm:5s} {rows[nm]:9.1f} {rms[nm]:8.2f} {n:5d}")
    assert n >= 8, f"too few columns for {nm}"
assert rows["T6"] > rows["T6'"] + 10, "glass toothpick should be resolved into real + reflected"
order = ["T1", "T2", "T3", "T4", "T5", "T6", "T6'", "T5'", "T4'", "T3'", "T2'", "T1'"]
assert all(rows[order[i]] > rows[order[i + 1]] for i in range(len(order) - 1)), "rows must be monotone"

marks = np.array([10, 8, 6, 4, 2, 0], float)  # T1..T6, inches from the glass toothpick
yreal = np.array([rows[t] for t in ["T1", "T2", "T3", "T4", "T5", "T6"]])
vnames = ["T6'", "T5'", "T4'", "T3'", "T2'", "T1'"]
vmarks = np.array([0, 2, 4, 6, 8, 10], float)
yvirt = np.array([rows[t] for t in vnames])

proj = lambda p, m: (p[0] * m + p[1]) / (p[2] * m + 1)

def fit_real(yr):
    Am = np.column_stack([marks, np.ones(6), -marks * yr])
    p0 = np.linalg.lstsq(Am, yr, rcond=None)[0]
    return least_squares(lambda p: proj(p, marks) - yr, p0).x

def inv(p, yy):  # mark coordinate of an image row
    return (yy - p[1]) / (p[0] - p[2] * yy)

def predict(yr, y6v, kappa=1.0):
    p = fit_real(yr)
    two_delta = -inv(p, y6v)                 # T6' sits at mark -2 delta
    return p, two_delta / 2, proj(p, -(kappa * vmarks[1:] + two_delta))

p, delta, ypred = predict(yreal, yvirt[0])
res_real = proj(p, marks) - yreal
dof = 3
sig_fit = float(np.sqrt(np.sum(res_real ** 2) / dof))
Dp = -1 / p[2]
print(f"\nprojective fit to 6 real toothpicks: residuals {np.round(res_real, 2)} px, sigma_fit = {sig_fit:.2f} px")
print(f"Dp (line distance from glass toothpick to camera's image-parallel plane) = {Dp:.2f} in")
print(f"reflecting plane beyond glass toothpick: delta = {delta:.3f} in = {delta * 25.4:.2f} mm (back-silvered glass)")

# uncertainty (pre-registered pipeline): per-row sigma = max(real-fit scatter, line rms, 1.5 px floor)
sig_row = {nm: max(sig_fit, rms[nm], 1.5) for nm in order}
sr = np.array([sig_row[t] for t in ["T1", "T2", "T3", "T4", "T5", "T6"]])
sv = np.array([sig_row[t] for t in vnames])

N = 4000
mc_pred, mc_kappa, mc_delta, mc_raw, mc_rawpred = [], [], [], [], []
def fit_kappa(yr, yv):
    pp = fit_real(yr)
    f = lambda q: proj(pp, -(q[0] * vmarks + 2 * q[1])) - yv
    return least_squares(f, [1.0, 0.1]).x

def raw_ratio(yr, yv, k_idx=1):
    # as in the 05-08 analysis: centre = the merged glass toothpick (mean of T6 and T6')
    yc6 = 0.5 * (yr[5] + yv[0])
    return (yc6 - yv[k_idx]) / (yr[5 - k_idx] - yc6)

for _ in range(N):
    yr = yreal + rng.normal(0, sr); yv = yvirt + rng.normal(0, sv)
    pp, dd, yp = predict(yr, yv[0])
    mc_pred.append(yp); mc_delta.append(dd)
    mc_kappa.append(fit_kappa(yr, yv)[0])
    mc_raw.append([raw_ratio(yr, yv, i) for i in range(1, 5)])
    ypf = np.concatenate([[yv[0]], yp])
    mc_rawpred.append([raw_ratio(yr, ypf, i) for i in range(1, 5)])
mc_pred = np.array(mc_pred); mc_kappa = np.array(mc_kappa); mc_raw = np.array(mc_raw); mc_rawpred = np.array(mc_rawpred)

print("\nzero-parameter standard prediction of the reflections (delta read from T6' alone):")
print(f"{'stick':5s} {'measured':>9s} {'predicted':>10s} {'resid':>7s} {'sigma_tot':>9s} {'z':>6s}")
zs = []
for i, nm in enumerate(vnames[1:]):
    s_tot = float(np.hypot(sv[i + 1], mc_pred[:, i].std()))
    r = yvirt[i + 1] - ypred[i]
    zs.append(r / s_tot)
    print(f"{nm:5s} {yvirt[i + 1]:9.1f} {ypred[i]:10.1f} {r:7.1f} {s_tot:9.1f} {r / s_tot:6.2f}")
zs = np.array(zs)

kap_hat = fit_kappa(yreal, yvirt)
k_lo, k_hi = np.percentile(mc_kappa, [0.135, 99.865])
print(f"\nfree depth factor kappa (virtual at -(kappa m + 2 delta)): {kap_hat[0]:.4f}, "
      f"MC sd {mc_kappa.std():.4f}, 3-sigma interval [{k_lo:.4f}, {k_hi:.4f}], delta = {kap_hat[1]:.3f} in")

print("\nsymmetric-pair ratios (reflected gap / real gap), centre = merged glass toothpick:")
print(f"{'depth':>5s} {'measured':>9s} {'+-':>6s} {'std pred':>9s} {'sqrt(2/3)':>9s} {'(Dp-k)/(Dp+k)':>14s}")
meas_raw = np.array([raw_ratio(yreal, yvirt, i) for i in range(1, 5)])
pred_raw = np.array([raw_ratio(yreal, np.concatenate([[yvirt[0]], ypred]), i) for i in range(1, 5)])
sd_raw = mc_raw.std(0)
for i, kk in enumerate([2, 4, 6, 8]):
    print(f"{kk:5d} {meas_raw[i]:9.4f} {sd_raw[i]:6.4f} {pred_raw[i]:9.4f} {np.sqrt(2 / 3):9.4f} {(Dp - kk) / (Dp + kk):14.4f}")

# =====================================================================
# verdicts (criteria from the pre-registration)
# =====================================================================
print("\n" + "=" * 70, "\nVERDICTS\n" + "=" * 70)
PA = bool(np.all(np.abs(zs) < 3) and k_lo <= 1 <= k_hi)
PB = bool(k_lo <= np.sqrt(3) / 2 <= k_hi and not (k_lo <= 1 <= k_hi))
zC = np.abs(meas_raw - np.sqrt(2 / 3)) / sd_raw
PC_fail = bool(np.any(zC > 3))
zD = abs(meas_raw[0] - pred_raw[0]) / np.hypot(sd_raw[0], mc_rawpred[:, 0].std())
print(f"P-A standard plane mirror     : {'PASS' if PA else 'FAIL'} (max |z| = {np.abs(zs).max():.2f}, kappa 3-sigma [{k_lo:.3f},{k_hi:.3f}])")
print(f"P-B kappa = sqrt(3)/2         : {'PASS' if PB else 'FAIL'} (0.866 is {abs(kap_hat[0] - np.sqrt(3) / 2) / mc_kappa.std():.1f} sd from the fit)")
print(f"P-C fixed sqrt(2/3) at all k  : {'FAIL' if PC_fail else 'PASS'} (z vs 0.8165 at 2,4,6,8 in: {np.round(zC, 1)})")
print(f"P-D raw 2-in ratio as evidence: {'YES' if zD > 3 else 'NO'} (measured {meas_raw[0]:.4f} vs zero-parameter standard {pred_raw[0]:.4f}, z = {zD:.2f})")
D_needed = 2 * (1 + np.sqrt(2 / 3)) / (1 - np.sqrt(2 / 3))
print(f"camera line-distance that makes the 2-in ratio equal sqrt(2/3) exactly: Dp = {D_needed:.2f} in "
      f"(this photo: {Dp:.2f} in)")

# =====================================================================
# PART 2B (added after the first run, disclosed): joint model with toothpick placement error.
# The 6 real-only residuals (~5 px, 3 dof) are far above the ~1-3 px detection scatter, so the toothpicks are
# not exactly on their marks. Each reflection inherits its own toothpick's placement error, so the honest
# model fits the true mark m_k of each toothpick (prior: nominal +- sigma_m) jointly with the camera map,
# delta, and (optionally) kappa. Data: 12 rows. Sensitivity reported over sigma_px and sigma_m.
# =====================================================================
print("\n" + "=" * 70, "\nPART 2B  joint fit: camera map + mirror plane + true toothpick marks\n" + "=" * 70)
yv_T = yvirt[::-1]          # T1'..T6' to match T1..T6
p_init = fit_real(yreal)

def joint(kfree, spx, sm):
    def r(q):
        pp, dl, kp, m = q[:3], q[3], (q[4] if kfree else 1.0), q[-6:]
        return np.concatenate([(proj(pp, m) - yreal) / spx,
                               (proj(pp, -(kp * m + 2 * dl)) - yv_T) / spx,
                               (m - marks) / sm])
    q0 = np.concatenate([p_init, [0.13], [1.0] if kfree else [], marks])
    sol = least_squares(r, q0, x_scale="jac")
    J = sol.jac; cov = np.linalg.pinv(J.T @ J)
    return sol, float(np.sum(sol.fun ** 2)), cov

print(f"{'sig_px':>6s} {'sig_m(in)':>9s} {'chi2 k=1':>9s} {'chi2 free':>9s} {'kappa':>7s} {'+-':>6s} {'(k-1)/sd':>8s} {'(k-.866)/sd':>11s} {'delta(mm)':>9s}")
grid = {}
for spx in (1.5, 2.5, 4.0):
    for sm in (0.02, 0.04, 0.08):
        s1, c1, _ = joint(False, spx, sm)
        s2, c2, cov = joint(True, spx, sm)
        kh, ksd = s2.x[4], float(np.sqrt(cov[4, 4]))
        grid[(spx, sm)] = (c1, c2, kh, ksd, s1.x[3])
        print(f"{spx:6.1f} {sm:9.2f} {c1:9.2f} {c2:9.2f} {kh:7.4f} {ksd:6.4f} {(kh - 1) / ksd:8.2f} {(kh - np.sqrt(3) / 2) / ksd:11.2f} {s1.x[3] * 25.4:9.2f}")
# dof with kappa=1: 12 rows + 6 placement priors - 10 params (3 map, delta, 6 marks) = 8
base = grid[(2.5, 0.04)]
print(f"baseline (sig_px 2.5 px, sig_m 0.04 in = 1 mm): kappa = {base[2]:.4f} +- {base[3]:.4f}; "
      f"chi2(kappa=1) = {base[0]:.2f} on 8 dof, chi2(kappa free) = {base[1]:.2f} on 7 dof")
sb, _, _ = joint(False, 2.5, 0.04)
print("baseline kappa=1 fitted toothpick marks (in):", np.round(sb.x[-6:], 3), " shifts (mm):", np.round((sb.x[-6:] - marks) * 25.4, 2))

# glass-pair sensitivity: T6 and T6' are 22 px apart and partly merged; shift each by +-3 px and refit (baseline errors)
yreal0, yv_T0 = yreal.copy(), yv_T.copy()
kk = []
for s6 in (-3, 0, 3):
    for s6v in (-3, 0, 3):
        yreal = yreal0.copy(); yv_T = yv_T0.copy(); yreal[5] += s6; yv_T[5] += s6v
        sol, _, cv = joint(True, 2.5, 0.04); kk.append(sol.x[4])
yreal, yv_T = yreal0, yv_T0
print(f"glass-pair +-3 px sensitivity: kappa from {min(kk):.4f} to {max(kk):.4f}")

# mirror-tilt systematic, simulated: a 2D pinhole camera at height Hc, 20 in from the glass, aimed at the mirror base.
# The mirror is out of square with the ruler by eps. Run the SAME pipeline (projective fit to reals, delta from T6',
# free kappa) on the synthetic rows and find the eps that fakes kappa = 0.95.
from scipy.optimize import brentq
def cam(P, xcam, Hc, phi, f=4000.0):
    v = P - np.array([xcam, Hc]); ax = np.array([-np.cos(phi), -np.sin(phi)]); nn = np.array([-np.sin(phi), np.cos(phi)])
    return -f * (v @ nn) / (v @ ax)
def kappa_eff(eps, xcam, Hc, phi, dl=0.14):
    yr_ = np.array([cam(np.array([m, 0.0]), xcam, Hc, phi) for m in marks])
    nmir = np.array([np.cos(eps), np.sin(eps)])
    yv_ = []
    for m in vmarks:
        P = np.array([m, 0.0]); dd = (P - np.array([-dl, 0.0])) @ nmir
        yv_.append(cam(P - 2 * dd * nmir, xcam, Hc, phi))
    pp = least_squares(lambda p: proj(p, marks) - yr_, [100, 0, -0.05]).x
    return least_squares(lambda q: proj(pp, -(q[0] * vmarks + 2 * q[1])) - np.array(yv_), [1, 0.1]).x[0]
print("mirror tilt that fakes kappa (camera 20 in from glass):")
for Hc in (3.0, 6.0, 10.0):
    phi = np.arctan2(Hc, 25.0)
    assert abs(kappa_eff(0.0, 20.0, Hc, phi) - 1) < 1e-6      # untilted mirror -> pipeline returns kappa = 1 exactly
    e95 = np.degrees(brentq(lambda e: kappa_eff(e, 20.0, Hc, phi) - 0.95, -0.2, 0.2))
    e866 = np.degrees(brentq(lambda e: kappa_eff(e, 20.0, Hc, phi) - np.sqrt(3) / 2, -0.4, 0.4))
    print(f"   camera height {Hc:4.1f} in: kappa_eff 0.95 needs eps = {abs(e95):.2f} deg; 0.866 needs {abs(e866):.2f} deg")

print("\nPART 2B verdicts (joint placement model, all 9 error settings):")
ks = np.array([v[2] for v in grid.values()]); ksd = np.array([v[3] for v in grid.values()])
print(f"   kappa range {ks.min():.3f} to {ks.max():.3f}; distance from 1: {np.abs((ks - 1) / ksd).min():.1f} to {np.abs((ks - 1) / ksd).max():.1f} sd; "
      f"from sqrt(3)/2: {np.abs((ks - np.sqrt(3) / 2) / ksd).min():.1f} to {np.abs((ks - np.sqrt(3) / 2) / ksd).max():.1f} sd; "
      f"from sqrt(2/3): {np.abs((ks - np.sqrt(2 / 3)) / ksd).min():.1f} to {np.abs((ks - np.sqrt(2 / 3)) / ksd).max():.1f} sd")
assert np.all(ks > np.sqrt(3) / 2) and np.all(ks < 1.0)
print("all self-checks passed")
