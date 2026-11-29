"""Synced now vs published data (tUrUq / Turaq Rayn-McLean, Perception Inversion Theory, SHARED_BRIEF rounds 7-13).

Every input number below is copied from the cited source (see data-synced-now_v1.0_11-09-2026.md).
Everything else is computed here. Pre-registration: data-synced-now-prereg_v1.0_11-09-2026.txt.
Run: /opt/miniconda3/bin/python3 data-synced-now_v1.0_11-09-2026.py
"""
from math import sqrt, asin, comb, erf

Z95 = 1.959963984540054


def wilson(k, n, z=Z95):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


def binom_upper(k, n, p0=0.5):
    """P(X >= k) for X ~ Bin(n, p0), exact."""
    return sum(comb(n, i) * p0 ** i * (1 - p0) ** (n - i) for i in range(k, n + 1))


def cohen_h(p1, p2):
    return 2 * asin(sqrt(p1)) - 2 * asin(sqrt(p2))


def peta2(F, df1, df2):
    return F * df1 / (F * df1 + df2)


def z_from_p(p_two_sided):
    # invert the normal CDF by bisection (stdlib only)
    lo, hi = 0.0, 10.0
    target = 1 - p_two_sided / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if 0.5 * (1 + erf(mid / sqrt(2))) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


out = []
say = out.append

# ---------------- T1 stare-in-the-crowd (claim a, faster-line half) ----------------
# Palanica & Itier 2011, J Vision 11(2):19, N = 24, F(1,23) main effect of target gaze, t(23) peripheral.
N_pal = 24
F_gaze, t_periph = 10.04, 4.99
eta_gaze = peta2(F_gaze, 1, 23)
dz_main = sqrt(F_gaze / N_pal)
dz_periph = t_periph / sqrt(N_pal)
assert abs(eta_gaze - 0.30) < 0.01            # matches the paper's reported eta^2 = 0.30
assert 0.6 < dz_main < 0.7 and 1.0 < dz_periph < 1.05
# same paper: more ERRORS for direct-gaze targets, F(1,23)=8.50
eta_err = peta2(8.50, 1, 23)
say(f"T1 Palanica&Itier 2011 N=24: direct faster, partial eta2={eta_gaze:.3f}, dz(main)={dz_main:.2f}, "
    f"dz(peripheral)={dz_periph:.2f}, central=no difference; direct-gaze error excess partial eta2={eta_err:.3f}")

# ---------------- T2 live vs picture eye contact (claim a, two-perceiver half) ----------------
# Ponkanen et al. 2011 SCAN 6:486, N = 20. Gaze effects in LIVE condition; picture condition no gaze effect.
pon = {"N170 live": (3.92, 2, 38), "EPN live": (5.88, 1.4, 27.0), "arousal live": (15.02, 2, 38),
       "valence live": (9.09, 2, 38)}
pon_eta = {k: peta2(*v) for k, v in pon.items()}
# picture condition: N170/EPN/ratings gaze effects reported non-significant, F values not given in text
assert all(e > 0.15 for e in pon_eta.values())
say("T2 Ponkanen 2011 N=20 live-face gaze effects partial eta2: " +
    ", ".join(f"{k}={v:.3f}" for k, v in pon_eta.items()) + "; picture condition: no significant gaze effect on any of these")

# ---------------- T3 remote staring over CCTV, physiological (claim c) ----------------
# Schmidt, Schneider, Utts & Walach 2004 Br J Psychol 95:235. 15 remote-staring studies, d = 0.13, p = .01.
d_rs, p_rs = 0.13, 0.01
for label, z in (("two-sided", z_from_p(p_rs)), ("one-sided", z_from_p(2 * p_rs))):
    se = d_rs / z
    lo, hi = d_rs - Z95 * se, d_rs + Z95 * se
    assert lo > 0
    say(f"T3 Schmidt 2004 remote staring d=0.13 p=.01 ({label}): back-calculated SE={se:.4f}, 95% CI [{lo:.3f}, {hi:.3f}]")
# DMILS (distant intention, not staring) for the record: all 36 studies d=.11; best-evidence 7 studies d=.05 p=.50
se_be = 0.05 / z_from_p(0.50)
say(f"T3 same paper DMILS best-evidence (7 studies) d=0.05 p=.50: back-calc 95% CI "
    f"[{0.05 - Z95 * se_be:.3f}, {0.05 + Z95 * se_be:.3f}]")

# ---------------- T4 direct-looking guessing trials (claim c) ----------------
# Sheldrake Table 1 (Psi Encyclopedia summary of Sheldrake 1998-2002): 30,803 trials, 16,849 right; sign test 853 + / 466 -.
k, n = 16849, 30803
p, lo, hi = wilson(k, n)
assert abs(p - 0.547) < 0.0005 and lo > 0.5
h = cohen_h(p, 0.5)
ps, slo, shi = wilson(853, 853 + 466)
assert slo > 0.5
say(f"T4 Sheldrake pooled: hit rate {p:.4f}, naive Wilson 95% CI [{lo:.4f}, {hi:.4f}] (treats trials as independent), "
    f"Cohen h={h:.3f}; subjects more-right {ps:.4f} [{slo:.4f}, {shi:.4f}] of 1319 non-tied")
# Real-life hidden-looker turns, BBC: 27 turns staring vs 12 not staring. Geese: 10 vs 3.
# ASSUMPTION (not stated in source): equal total time in staring and not-staring periods -> p0 = 0.5.
for lab, a, b in (("BBC turns", 27, 12), ("geese", 10, 3)):
    pu = binom_upper(a, a + b)
    say(f"T4 {lab}: {a} vs {b}, share in staring periods {a/(a+b):.3f}, exact one-sided P(X>={a}|p0=.5)={pu:.4f} (equal-time assumption)")
assert binom_upper(27, 39) < 0.05

# ---------------- T5 CCTV vs direct looking (claim b) ----------------
# Different outcome measures (EDA d vs guess hit rate h), so no like-for-like ratio. Record both magnitudes.
say(f"T5 one-sided channel (target cannot perceive the starer, CCTV, EDA): d=0.13; direct looking guessing: h={h:.3f}. "
    "Not the same metric; both point the same direction (>0).")

# ---------------- T6 gait synchrony vs channel (claim b) ----------------
# Zivotofsky & Hausdorff 2007 J NeuroEng Rehabil 4:28. 14 pairs x 4 conditions. Counts out of 14.
inphase_tactile = 7
outphase = {"auditory": 4, "visual": 1, "tactile": 4, "none": 5}
assert sum(outphase.values()) == 14           # paper: 14/56 out-of-phase
assert 12 - inphase_tactile == 5              # paper: 12/56 in-phase total, other 3 conditions share 5 (split not in text)
for c, kk in [("tactile in-phase", inphase_tactile)] + [(f"{c} out-of-phase", v) for c, v in outphase.items()]:
    pp, l, u = wilson(kk, 14)
    say(f"T6 Zivotofsky 2007 {c}: {kk}/14 = {pp:.2f} [{l:.2f}, {u:.2f}]")
any_none_min = outphase["none"] / 14
assert any_none_min >= 5 / 14
say(f"T6 no-feedback (blinders + white noise + no touch) any-synchrony >= {any_none_min:.2f}; authors' chance line 0.10")

# Oullier et al. 2008 Social Neurosci 3:178, 6 pairs x 10 trials, finger oscillation, eyes open vs closed.
cv = {"C-O-C closed1": 0.95, "C-O-C open": 0.56, "C-O-C closed2": 0.85,
      "O-C-O open1": 0.50, "O-C-O closed": 0.88, "O-C-O open2": 0.53}
R = {k: 1 - v for k, v in cv.items()}         # mean resultant length = 1 - circular variance
open_R = [v for k, v in R.items() if "open" in k]
closed_R = [v for k, v in R.items() if "closed" in k]
assert min(open_R) > max(closed_R)
assert R["C-O-C closed2"] > R["C-O-C closed1"]  # after seeing each other, residual coupling ("social memory")
say("T6 Oullier 2008 phase-locking R=1-CV: " + ", ".join(f"{k}={v:.2f}" for k, v in R.items()) +
    f"; open mean {sum(open_R)/3:.3f} vs closed mean {sum(closed_R)/3:.3f}")

# ---------------- T7 unequal perception (claim b, one-sided) ----------------
# Konvalinka, Sebanz & Knoblich 2026 Ann NY Acad Sci (PMC13131310). Heart-rhythm in-phase % occurrence.
# bidirectional: both see each other's breathing; unidirectional: participant sees confederate, confederate sees nothing.
konv = {"bidirectional Rayleigh z": 6.33, "baseline Rayleigh z": 0.88, "unidirectional Rayleigh z": 0.52,
        "d bi vs uni": 0.992, "d bi vs baseline": 1.026, "d uni vs baseline": -0.034}
f_eta = peta2(8.15, 2, 46)
assert konv["d bi vs uni"] > 0.8 and abs(konv["d uni vs baseline"]) < 0.1
say(f"T7 Konvalinka 2026: heart in-phase sync, condition F(2,46)=8.15 partial eta2={f_eta:.3f}; " +
    ", ".join(f"{k}={v}" for k, v in konv.items()))

print("\n".join(out))
print(f"\nOK: {len(out)} lines, all asserts passed")
