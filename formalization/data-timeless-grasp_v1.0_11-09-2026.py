"""Timeless grasp vs film: published numbers run through the pre-registered measures.
Pre-registration: data-timeless-grasp-prereg_v1.0_11-09-2026.txt (written before extraction).
Every input number below is copied from a source named beside it. SECONDARY = taken from a
secondary source or search snippet, not read in the paper's own full text.
Run: /opt/miniconda3/bin/python3 data-timeless-grasp_v1.0_11-09-2026.py
"""
from fractions import Fraction as F
from statistics import mean
from math import sqrt


def lean_T2(r, shortest_ms):
    if r >= 0.5 and shortest_ms <= 400:
        return "TURN"
    if r < 0.25:
        return "STEP"
    return "MIXED"


def lean_T3(rel):
    if rel < 0.10:
        return "TURN"
    if rel > 0.30:
        return "STEP"
    return "MIXED"


def main():
    out = []

    # ---------------- T1 jump vs ramp ----------------
    # Metcalfe & Wiebe 1987: interval-by-interval warmth NOT ACCESSED (paywalled). J not computable.
    # Hedne, Norman & Metcalfe 2016 (Front Psychol 7:1314, PMC5005374), magic tricks:
    dw_ins, sd_ins, dw_non, sd_non = 2.92, 23.26, 0.30, 19.52      # differential warmth
    aw_ins, asd_ins, aw_non, asd_non = 0.41, 2.60, -0.004, 0.29    # angular warmth
    d_diff = (dw_ins - dw_non) / sqrt((sd_ins**2 + sd_non**2) / 2)
    d_ang = (aw_ins - aw_non) / sqrt((asd_ins**2 + asd_non**2) / 2)
    assert abs(d_diff - 0.1220) < 1e-3 and abs(d_ang - 0.2238) < 1e-3
    out.append(f"T1 Hedne2016 effect size insight-vs-noninsight: differential d={d_diff:.3f}, angular d={d_ang:.3f} (equal-n pooled SD; small)")
    # Jung-Beeman et al. 2004 (PLoS Biol 2:e97): gamma burst onset ~0.3 s before insight response;
    # Exp 2 mean insight solution time 9.94 s; alpha 1.4 s -> 0.4 s before.
    lead_frac = F(3, 10) / F(994, 100)
    assert abs(float(lead_frac) - 0.03018) < 1e-4
    out.append(f"T1 JungBeeman2004 gamma lead 0.3 s / 9.94 s solve = {float(lead_frac):.4f} of the solve window (final 3.0%)")
    # insight vs noninsight latency (s): Exp1 10.25 vs 11.28, Exp2 9.94 vs 9.25
    lat = {"exp1": (10.25, 11.28), "exp2": (9.94, 9.25)}
    for k, (a, b) in lat.items():
        out.append(f"T1 JungBeeman2004 {k} latency insight {a} s vs noninsight {b} s, diff {a-b:+.2f} s")

    # ---------------- T2 minimal input ----------------
    rows = []
    # Schellenberg, Iverson & McKinnon 1999 (PB&R 6:641-646): 5-way matching, chance mean = 1 correct;
    # pretest 20 s excerpts required 5/5. Means: 200 ms 3.45, 100 ms 1.70.
    for ms, m in ((200, F(345, 100)), (100, F(170, 100))):
        r = (m - 1) / (5 - 1)
        rows.append(("Schellenberg1999 song match", ms, float(r)))
    assert rows[0][2] == 0.6125 and rows[1][2] == 0.175
    # McKellar & Cohen 2015 (Krumhansl 2010 replication, Can. Acoustics), free recall, chance ~0:
    for lab, a400, a15 in (("title", 33.24, 72.94), ("artist", 29.51, 57.25)):
        rows.append((f"McKellarCohen2015 {lab} (400 ms vs 15 s)", 400, a400 / a15))
    # Greene & Oliva 2009 (Psych Sci 20:464): 2AFC chance 50%, 75% thresholds 19-67 ms.
    # Asymptote <= 100% so r >= (75-50)/(100-50) = 0.5 at threshold (lower bound).
    rows.append(("GreeneOliva2009 gist 75% threshold (lower bound)", 67, 0.5))
    for name, ms, r in rows:
        out.append(f"T2 {name}: shortest {ms} ms, r = {r:.4f} -> {lean_T2(r, ms)}")
    assert [lean_T2(r, ms) for _, ms, r in rows] == ["TURN", "STEP", "MIXED", "TURN", "TURN"]
    # Potter et al. 2014 (APP 76:270): d' = t * SEM (one-sample t vs 0).
    pot = {"exp1 before 13ms": (4.45, 0.162), "exp1 after 13ms": (7.91, 0.139),
           "exp1 after 27ms": (5.60, 0.122), "exp2 before 13ms": (3.28, 0.152),
           "exp2 after 13ms": (2.83, 0.155)}
    for k, (t, sem) in pot.items():
        out.append(f"T2 Potter2014 {k}: derived d' = {t*sem:.3f}")
    assert abs(4.45 * 0.162 - 0.7209) < 1e-4
    out.append("T2 Potter2014 grand mean d' 6-picture 1.33 vs 12-picture 1.06 (ratio %.3f)" % (1.06 / 1.33))
    # Not computable (no long-duration baseline / chance level accessed): Krumhansl 2010 (25% at 400 ms),
    # Gjerdingen & Perrott 2008 (250 ms vs 3 s label agreement 44%), Bigand 2005 (250 ms differentiation).

    # ---------------- T3 complexity scaling ----------------
    # Rousselet, Fabre-Thorpe & Thorpe 2002 (Nat Neurosci 5:629) SECONDARY: median RT 390 ms (1 image)
    # vs 391 ms (2 images); accuracy 90.4% vs 86.7%.
    rt1, rt2 = 390, 391
    slope = (rt2 - rt1) / (2 - 1)
    rel = slope * (2 - 1) / mean([rt1, rt2])
    assert abs(rel - 0.00256) < 1e-4 and lean_T3(rel) == "TURN"
    out.append(f"T3 Rousselet2002 content x2: slope {slope:.1f} ms/image, rel {rel:.4f} -> {lean_T3(rel)}; accuracy cost {90.4-86.7:.1f} pts")
    # Greene & Oliva 2009 Table 2: depth of description (global property vs basic-level category).
    glob = [35, 26, 19, 36, 47, 29, 45]
    basic = [47, 55, 30, 51, 46, 55, 67]
    g, b = mean(glob), mean(basic)
    rel_go = (b - g) / mean(glob + basic)
    assert abs(g - 33.857) < 1e-3 and abs(b - 50.143) < 1e-3 and lean_T3(rel_go) == "STEP"
    out.append(f"T3 GreeneOliva2009 global {g:.2f} ms vs basic {b:.2f} ms, diff {b-g:.2f} ms, rel {rel_go:.3f} -> {lean_T3(rel_go)} (absolute size 16 ms)")
    # Groen et al. 2013 (PMC6618700): clutter (spatial coherence) did not correlate with RT;
    # ambiguous scenes 571 ms vs consistent 520 ms.
    rel_amb = (571 - 520) / mean([520, 571])
    out.append(f"T3 Groen2013 clutter-RT: no correlation reported; ambiguity +51 ms, rel {rel_amb:.3f} -> {lean_T3(rel_amb)}")
    assert lean_T3(rel_amb) == "TURN"
    # Control shape, Wolfe 1998 (Psych Sci 9:33) Table 1: target-present slopes mean 14.6, median 8.4,
    # 90th pct 37.0 ms/item; serial-type searches 20-30 ms/item (present), 40-60 (absent).
    out.append("T3 control Wolfe1998: present-slope mean 14.6, median 8.4, 90th pct 37.0 ms/item (per-item cost exists in search)")
    # Insight latency vs problem complexity: no published number found (NOT ACCESSED).

    print("\n".join(out))
    print("ALL ASSERTS PASSED")


if __name__ == "__main__":
    main()
