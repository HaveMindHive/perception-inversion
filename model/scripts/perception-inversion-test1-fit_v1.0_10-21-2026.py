"""Test 1: inversion vs power vs fold on perceived-distance data. See preregistration file.
Data: Norman et al. 2024, Sci Rep 14:3317 (PMC10853545), method of equal-appearing intervals.
Perceived distance is i*17 m by construction; physical positions from the paper's figures.
"""
import numpy as np
from scipy.optimize import least_squares

Dp = 17.0 * np.arange(1, 7)  # perceived: 17, 34, ..., 102 m

# Observer KL, Fig. 2: interval lengths printed on the figure (exact)
kl = np.cumsum([17, 21.1, 26.3, 39.2, 29.0, 43.8])          # -> 176.4 total, matches figure
# Group mean, Fig. 3: mean placement error per adjustable cone, read from bar tops (~±0.5 m)
err = np.array([8.7, 18.3, 29.2, 38.6, 49.0])
grp = np.concatenate([[17.0], Dp[1:] + err])

models = {
    "INV  c*a*d/(a+d)": (lambda p, d: p[0]*p[1]*d/(p[1]+d), [1.0, 300.0], ([1e-3, 1e-3], [1e3, 1e7])),
    "POW  k*d^n":       (lambda p, d: p[0]*d**p[1],         [1.0, 0.9],   ([1e-3, 0.05], [1e3, 3.0])),
    "FOLD c*Q*d/(Q-d)": (None, None, None),  # Q must exceed max d; set per dataset
    "LIN  k*d":         (lambda p, d: p[0]*d,               [1.0],        ([1e-3], [1e3])),
}

def fit(name, f, p0, bounds, d, y):
    r = least_squares(lambda p: np.log(f(p, d)) - np.log(y), p0, bounds=bounds)
    rss = (r.fun**2).sum(); n, k = len(d), len(p0)
    return name, r.x, rss, n*np.log(rss/n) + 2*k

def run(label, d, y):
    print(f"\n=== {label}  (n={len(d)}, physical {d.min():.0f}-{d.max():.0f} m)")
    out = []
    for name, (f, p0, b) in models.items():
        if name.startswith("FOLD"):
            f = lambda p, d: p[0]*p[1]*d/(p[1]-d)
            p0, b = [1.0, d.max()*5], ([1e-3, d.max()*1.0001], [1e3, 1e7])
        out.append(fit(name, f, p0, b, d, y))
    best = min(o[3] for o in out if not o[0].startswith("LIN"))
    for name, p, rss, aic in out:
        tag = "  <- best (2-param)" if aic == best else ""
        hit = "  [param at bound: collapses toward LIN]" if (name[:3] in ("INV", "FOL") and p[1] > 9e6) else ""
        print(f"  {name:20s} params {np.round(p, 4)!s:28s} RSS {rss:.5f}  AIC {aic:7.2f}{tag}{hit}")
    # local log-slope: power law says constant; INV says falling a/(a+d); FOLD says rising Q/(Q-d)
    ls = np.diff(np.log(y)) / np.diff(np.log(d))
    print("  local log-slope by step:", np.round(ls, 3))
    return out

run("Norman 2024, observer KL (Fig 2, exact)", kl, Dp)
run("Norman 2024, group mean of 16 (Fig 3, read off)", grp, Dp)

# Fig. 4: per-observer power exponents (read off, ±0.01). INV family can only give n<1, FOLD only n>1.
n_obs = {"WB":1.17,"AH":1.14,"RJ":1.09,"WS":1.03,"TJ":0.99,"RB":0.97,"EN":0.95,"AM":0.91,
         "WC":0.89,"AL":0.87,"CS":0.87,"VL":0.86,"SSP":0.84,"XC":0.75,"JFN":0.74,"KL":0.71}
comp = [k for k, v in n_obs.items() if v < 0.98]; exp_ = [k for k, v in n_obs.items() if v > 1.02]
print(f"\nFig 4: compressive (n<0.98, INV side) {len(comp)}/16 {comp}")
print(f"       expansive  (n>1.02, FOLD side) {len(exp_)}/16 {exp_}")
print(f"       ~linear: {[k for k in n_obs if k not in comp + exp_]}")
