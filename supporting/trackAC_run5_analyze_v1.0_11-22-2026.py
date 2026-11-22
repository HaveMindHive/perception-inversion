"""Pooled analysis of trackAC runs 4 + 5 (Sec. 0e pooling rule, Sec. 0d rule), primary estimator K_sub only.
Usage: python3 this.py trackAC_run4-*.txt trackAC_run5-*.txt  -> table, slopes (0d-form SE binding, direct SE reported), verdict, plot."""
import sys, re, collections, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

TS = np.array([0.25, 0.5, 1.0, 2.0, 4.0, 8.0])
PREF = {2.2: 0.5693, 2.3: 0.6022}
cells = collections.defaultdict(lambda: dict(paths=[], obs=[], run=[]))
for f in sys.argv[1:]:
    run = 5 if "run5-" in f else 4; key = None
    for line in open(f):
        m = re.match(r"# run4 (\w+) L=(\d+) beta=([\d.]+)", line)
        if m: key = (m.group(1), int(m.group(2)), float(m.group(3))); continue
        m = re.match(r"path \d+ (.*?)\s+\[", line)
        if m:
            c = cells[key]; c["obs"].append({k: float(v) for k, v in re.findall(r"(\w+)=([-\d.]+)", m.group(1))})
            c["paths"].append([]); c["run"].append(run); continue
        m = re.match(r"\s+t=\s*([\d.]+) K_sub=([\d.]+) tau_sub=([\d.]+)", line)
        if m: cells[key]["paths"][-1].append([float(x) for x in m.groups()])
for c in cells.values():
    ok = [i for i, p in enumerate(c["paths"]) if len(p) == len(TS)]
    c["A"] = np.array([c["paths"][i] for i in ok]); c["obs"] = [c["obs"][i] for i in ok]; c["run"] = [c["run"][i] for i in ok]

out = []
pr = lambda s="": (print(s), out.append(s))
res = {}
pr("group beta L  n(r4+r5)  excess mean  SD   SE_0d  SE_direct | nfree | plaq  poly(limit) | median tau per t  flags")
for (mode, L, beta), c in sorted(cells.items()):
    if beta == 0: continue
    fr = cells[(mode, L, 0.0)]["A"][:, :, 1]; A = c["A"][:, :, 1]
    kf = fr.mean(0)
    ex = np.trapezoid(A - kf, TS, axis=1); n = len(ex)
    se0 = np.hypot(ex.std(ddof=1) / np.sqrt(n), np.trapezoid(fr.std(0, ddof=1) / np.sqrt(len(fr)), TS))
    sed = np.hypot(ex.std(ddof=1) / np.sqrt(n), np.trapezoid(fr, TS, axis=1).std(ddof=1) / np.sqrt(len(fr)))
    tau = np.median(c["A"][:, :, 2], axis=0); flags = []
    if mode == "su2":
        P = np.mean([o["P"] for o in c["obs"]]); poly = np.mean([o["poly"] for o in c["obs"]]); lim = 5 * 0.5 / np.sqrt(L ** 3)
        if abs(P - PREF[beta]) > 0.005: flags.append("PLAQ")
        if poly > lim: flags.append("DECONF")
        obs = f"{P:.4f}  {poly:.3f}({lim:.3f})"
    else:
        obs = f"cos={np.mean([o['cos'] for o in c['obs']]):.4f}      "
    if tau.max() > 6: flags.append("TAU")
    r = c["run"]; res[(mode, beta, L)] = dict(m=ex.mean(), sd=ex.std(ddof=1), se0=se0, sed=sed, n=n, flags=flags)
    # run-4-only vs run-5-only means (same pooled baseline), consistency check
    e4 = ex[np.array(r) == 4]; e5 = ex[np.array(r) == 5]
    pr(f"{mode} {beta} {L:2d} {n:3d}({len(e4)}+{len(e5)})  {ex.mean():7.3f}  {ex.std(ddof=1):6.3f}  {se0:6.3f}  {sed:6.3f} | {len(fr):3d} | {obs} | "
       f"{np.round(tau,1).tolist()} {' '.join(flags)} | r4 {e4.mean():.3f} r5 {e5.mean():.3f}")
pr("pooled free baseline K_sub(t): " + "; ".join(f"{m} L{L} (n={len(c['A'])}): {np.round(c['A'][:, :, 1].mean(0), 3).tolist()}"
                                              for (m, L, b), c in sorted(cells.items()) if b == 0))


def slope(mode, beta, sekey):
    pts = [(np.log(L), res[(mode, beta, L)]["m"], res[(mode, beta, L)][sekey]) for L in (8, 12, 16)
           if (mode, beta, L) in res and not {"PLAQ", "DECONF"} & set(res[(mode, beta, L)]["flags"])]
    x, y, se = map(np.array, zip(*pts)); w = 1 / se ** 2
    xm = (w * x).sum() / w.sum(); s = (w * (x - xm) * (y - (w * y).sum() / w.sum())).sum() / (w * (x - xm) ** 2).sum()
    return s, np.sqrt(1 / (w * (x - xm) ** 2).sum())


for sekey, lab in (("se0", "0d-form SE (BINDING)"), ("sed", "direct SE (reported)")):
    sU, eU = slope("u1", 1.2, sekey)
    pr(f"\n== slopes vs log L, {lab}\nU(1) beta 1.2: s = {sU:.3f} +- {eU:.3f}  ({sU/eU:.2f} sigma; control valid: {sU / eU >= 2})")
    for beta in (2.2, 2.3):
        s, e = slope("su2", beta, sekey)
        if not sU / eU >= 2: v = "INCONCLUSIVE (control)"
        elif e > 0.5 * sU: v = "INCONCLUSIVE (resolution)"
        elif abs(s) <= 2 * e and s < 0.5 * sU: v = "PASS (saturation)"
        elif s > 0 and s >= 2 * e and s >= 0.5 * sU: v = "KILL"
        else: v = "PARTIAL"
        pr(f"SU(2) beta {beta}: s = {s:.3f} +- {e:.3f}  ->  {v}")

fig, ax = plt.subplots(figsize=(5.6, 3.8), constrained_layout=True)
for (mode, beta), col, lab, dx in ((("su2", 2.2), "#2a6fb0", "SU(2) beta 2.2", -0.012), (("su2", 2.3), "#1b9e77", "SU(2) beta 2.3", 0.012), (("u1", 1.2), "#d95f02", "U(1) beta 1.2", 0)):
    Ls = [L for L in (8, 12, 16) if (mode, beta, L) in res]
    ax.errorbar(np.log(Ls) + dx, [res[(mode, beta, L)]["m"] for L in Ls], yerr=[res[(mode, beta, L)]["se0"] for L in Ls],
                marker="o", capsize=3, color=col, label=lab)
ax.plot(np.log([8, 12, 16]), [0.74, 1.28, 1.58], ls="--", color="#d95f02", alpha=0.5, label="U(1) Gaussian ref")
ax.axhline(0, color="0.6", lw=0.8)
ax.set_xticks(np.log([8, 12, 16])); ax.set_xticklabels(["8", "12", "16"]); ax.set_xlabel("box L (log scale)")
ax.set_ylabel("excess integral, K_sub (mean +- SE_0d)"); ax.set_title("Track AC runs 4+5 pooled", fontsize=10)
ax.grid(alpha=0.3); ax.legend(fontsize=8)
fig.savefig("trackAC_run5_excess-vs-logL_v1.0_11-22-2026.png", dpi=130)
open("trackAC_run5_analyze-output_v1.0_11-22-2026.txt", "w").write("\n".join(out) + "\n")
