"""Analyse trackAC run 4 (Sec. 0d rule). Usage: python3 this.py trackAC_run4-*.txt  -> table, slopes, verdict, plot png."""
import sys, re, collections, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

TS = np.array([0.25, 0.5, 1.0, 2.0, 4.0, 8.0])
PREF = {2.2: 0.5693, 2.3: 0.6022}
cells = collections.defaultdict(lambda: dict(paths=[], obs=[]))
for f in sys.argv[1:]:
    key = None
    for line in open(f):
        m = re.match(r"# run4 (\w+) L=(\d+) beta=([\d.]+)", line)
        if m: key = (m.group(1), int(m.group(2)), float(m.group(3))); continue
        m = re.match(r"path \d+ (.*?)\s+\[", line)
        if m:
            cells[key]["obs"].append({k: float(v) for k, v in re.findall(r"(\w+)=([-\d.]+)", m.group(1))})
            cells[key]["paths"].append([]); continue
        m = re.match(r"\s+t=\s*([\d.]+) K_sub=([\d.]+) tau_sub=([\d.]+) K_lb=([\d.]+) tau_lb=([\d.]+)", line)
        if m: cells[key]["paths"][-1].append([float(x) for x in m.groups()])
for c in cells.values():
    c["paths"] = [p for p in c["paths"] if len(p) == len(TS)]        # complete paths only
    c["A"] = np.array(c["paths"])                                    # (n, t, 5)

out = []
pr = lambda s="": (print(s), out.append(s))
res = {}
for est, col in (("K_sub (primary)", 1), ("K_lb (secondary)", 3)):
    pr(f"== {est}")
    pr("group beta L  n  excess mean  spread(SD)  SE(+free)  | plaq  poly(limit)  | median tau per t")
    for (mode, L, beta), c in sorted(cells.items()):
        if beta == 0: continue
        fr = cells[(mode, L, 0.0)]["A"]; A = c["A"]
        if len(A) == 0 or len(fr) == 0: continue
        kf = fr[:, :, col].mean(0); kf_se = fr[:, :, col].std(0, ddof=1) / np.sqrt(len(fr))
        ex = np.trapezoid(A[:, :, col] - kf, TS, axis=1)
        se = np.hypot(ex.std(ddof=1) / np.sqrt(len(ex)), np.trapezoid(kf_se, TS))
        tau = np.median(A[:, :, col + 1], axis=0)
        ob = c["obs"][: len(A)]
        flags = []
        if mode == "su2":
            P = np.mean([o["P"] for o in ob]); poly = np.mean([o["poly"] for o in ob]); lim = 5 * 0.5 / np.sqrt(L ** 3)
            if abs(P - PREF[beta]) > 0.005: flags.append("PLAQ")
            if poly > lim: flags.append("DECONF")
            obs = f"{P:.4f}  {poly:.3f}({lim:.3f})"
        else:
            obs = f"cos={np.mean([o['cos'] for o in ob]):.4f}       "
        if tau.max() > 6: flags.append("TAU")
        res[(est, mode, beta, L)] = (ex.mean(), ex.std(ddof=1), se, len(ex), flags)
        pr(f"{mode} {beta} {L:2d} {len(ex):2d}  {ex.mean():8.3f}  {ex.std(ddof=1):8.3f}  {se:7.3f}  | {obs} | {np.round(tau,1).tolist()} {' '.join(flags)}")
    pr("free baseline K(t) per L: " + "; ".join(f"{m} L{L}: {np.round(c['A'][:, :, col].mean(0), 3).tolist()}" for (m, L, b), c in sorted(cells.items()) if b == 0))


def slope(est, mode, beta, exclude_flags=()):
    pts = [(np.log(L), *res[(est, mode, beta, L)][:3]) for L in (8, 12, 16)
           if (est, mode, beta, L) in res and not set(res[(est, mode, beta, L)][4]) & set(exclude_flags)]
    if len(pts) < 2: return np.nan, np.nan
    x, y, _, se = map(np.array, zip(*pts)); w = 1 / se ** 2
    xm = (w * x).sum() / w.sum(); s = (w * (x - xm) * (y - (w * y).sum() / w.sum())).sum() / (w * (x - xm) ** 2).sum()
    return s, np.sqrt(1 / (w * (x - xm) ** 2).sum())


verdicts = {}
for est in ("K_sub (primary)", "K_lb (secondary)"):
    sU, eU = slope(est, "u1", 1.2)
    pr(f"\n== slopes vs log L, {est}\nU(1) beta 1.2: s = {sU:.3f} +- {eU:.3f}  (control valid: {sU / eU >= 2})")
    for beta in (2.2, 2.3):
        s, e = slope(est, "su2", beta, exclude_flags=("PLAQ", "DECONF"))
        if not sU / eU >= 2: v = "INCONCLUSIVE (control)"
        elif e > 0.5 * sU: v = "INCONCLUSIVE (resolution)"
        elif abs(s) <= 2 * e and s < 0.5 * sU: v = "PASS (saturation)"
        elif s > 0 and s >= 2 * e and s >= 0.5 * sU: v = "KILL"
        else: v = "PARTIAL"
        verdicts[(est, beta)] = v
        pr(f"SU(2) beta {beta}: s = {s:.3f} +- {e:.3f}  ->  {v}")

fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), constrained_layout=True)
for a, est in zip(ax, ("K_sub (primary)", "K_lb (secondary)")):
    for (mode, beta), col, lab in ((("su2", 2.2), "#2a6fb0", "SU(2) beta 2.2"), (("su2", 2.3), "#1b9e77", "SU(2) beta 2.3"), (("u1", 1.2), "#d95f02", "U(1) beta 1.2")):
        pts = [(L, *res[(est, mode, beta, L)][:3]) for L in (8, 12, 16) if (est, mode, beta, L) in res]
        if not pts: continue
        L, m, sd, se = map(np.array, zip(*pts))
        a.errorbar(np.log(L), m, yerr=se, marker="o", capsize=3, color=col, label=lab)
    if est.startswith("K_sub"):
        x = np.log([8, 12, 16]); a.plot(x, [0.74, 1.28, 1.58], ls="--", color="#d95f02", alpha=0.5, label="U(1) Gaussian ref")
    a.set_xticks(np.log([8, 12, 16])); a.set_xticklabels(["8", "12", "16"]); a.set_xlabel("box L (log scale)")
    a.set_ylabel("excess integral (mean +- SE over paths)"); a.set_title(est, fontsize=10); a.grid(alpha=0.3)
ax[0].legend(fontsize=8)
fig.savefig("trackAC_run4_excess-vs-logL_v1.0_11-22-2026.png", dpi=130)
open("trackAC_run4_analyze-output_v1.0_11-22-2026.txt", "w").write("\n".join(out) + "\n")
