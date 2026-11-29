"""Bell / CHSH readings of the observer/operator geometry. Follows
PREREGISTRATION_bell-observer-operator_v1.0_11-27-2026.txt. Run: python3 <this file>"""
import numpy as np

N = 72000                                   # circle grid (0.005 deg)
lam = (np.arange(N) + 0.5) * 2 * np.pi / N
sg = lambda x: np.sign(np.cos(x))
TS = 2 * np.sqrt(2)


def window30(x):                             # R2: +1 within 30 deg of the now axis or its mirror
    c = np.abs(np.cos(x))
    return np.where(c >= np.cos(np.radians(30)), 1.0, -1.0)


def circle_model(weight, outA=sg, outB=sg):
    """weight(a, b, lam) -> unnormalised density. Returns E(d), <A>(d), <B>(d) on d = a - b grid (a = 0)."""
    ds = np.radians(np.arange(0, 360, 1.0))
    E, MA, MB = [], [], []
    for d in ds:
        a, b = d, 0.0
        w = weight(a, b, lam); w = w / w.sum()
        A, B = outA(a - lam), -outB(b - lam)
        E.append((w * A * B).sum()); MA.append((w * A).sum()); MB.append((w * B).sum())
    return ds, np.array(E), np.array(MA), np.array(MB)


def chsh_max(ds, E):
    """max |E(d1)+E(d2)+E(d3)-E(d1'... )| over a 5-degree grid; E depends on a-b only."""
    f = lambda deg: E[np.round(deg).astype(int) % 360]
    g = np.arange(0, 360, 5.0)
    d1, d2, d3 = np.meshgrid(g, g, g, indexing="ij")      # a-b, a-b', a'-b
    d4 = d3 + d2 - d1                                      # a'-b'
    S = f(d1) + f(d2) + f(d3) - f(d4)
    return np.abs(S).max()


def chsh_std(E):
    f = lambda deg: E[int(round(deg)) % 360]
    return f(0 - 45) + f(0 + 45) + f(90 - 45) - f(90 + 45)


def report(name, ds, E, MA, MB, out):
    dev = np.abs(E + np.cos(ds)).max()
    marg = max(np.abs(MA).max(), np.abs(MB).max())
    s, smax = chsh_std(E), chsh_max(ds, E)
    hit = dev < 1e-3 and marg < 1e-3 and abs(abs(s) - TS) < 1e-3 and abs(smax - TS) < 1e-3
    line = (f"{name:44s} max|E+cos|={dev:.6f}  max|marg|={marg:.6f}  CHSH(std)={s:+.6f}  "
            f"max|CHSH|(5deg)={smax:.6f}  {'REPRODUCES singlet' if hit else 'no'}")
    print(line); out.append(line)
    return dev, smax


out = []
print("2 sqrt 2 =", TS)
readings = {
    "R1  uniform now (MI), sign":           (lambda a, b, l: np.ones_like(l), sg),
    "R2  uniform now (MI), 30 deg window":  (lambda a, b, l: np.ones_like(l), window30),
    "R3  now weighted |cos(a-l)|":          (lambda a, b, l: np.abs(np.cos(a - l)), sg),
    "R3s now weighted |cos(a-l)||cos(b-l)|": (lambda a, b, l: np.abs(np.cos(a - l) * np.cos(b - l)), sg),
    "R3q now weighted cos^2(a-l)":          (lambda a, b, l: np.cos(a - l) ** 2, sg),
}
for name, (w, o) in readings.items():
    report(name, *circle_model(w, o, o), out)

# R5: sphere version of R3, Fibonacci lattice
M = 2_000_000
i = np.arange(M) + 0.5
z = 1 - 2 * i / M; r = np.sqrt(1 - z * z); ph = np.pi * (1 + 5 ** 0.5) * i
P = np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)
bvec = np.array([0.0, 0.0, 1.0])
worst, margs = 0.0, 0.0
for deg in range(0, 181, 5):
    t = np.radians(deg); avec = np.array([np.sin(t), 0.0, np.cos(t)])
    pa = P[:, 0] * avec[0] + P[:, 2] * avec[2]          # explicit dot (macOS BLAS matmul gives spurious warnings)
    w = np.abs(pa); w /= w.sum()
    A, B = np.sign(pa), -np.sign(P[:, 2])
    worst = max(worst, abs((w * A * B).sum() + np.cos(t)))
    margs = max(margs, abs((w * A).sum()), abs((w * B).sum()))
line = f"R5  sphere, now weighted |a.l|             max|E+cos|={worst:.6f}  max|marg|={margs:.6f}  (E=-a.b on 5-deg grid)"
print(line); out.append(line)

# Generic check 1: family |cos|^p
out.append("GENERIC family density |cos(a-l)|^p:")
for p in [0, 0.5, 1, 1.5, 2, 3]:
    report(f"  p={p}", *circle_model(lambda a, b, l, p=p: np.abs(np.cos(a - l)) ** p), out)

# Generic check 2: random positive densities w(a-l)
rng = np.random.default_rng(1127)
hits, best = 0, 9.0
for k in range(200):
    co = rng.normal(0, 0.7, (4, 2))
    def w(a, b, l, co=co):
        x = a - l
        return np.exp(sum(co[n, 0] * np.cos((n + 1) * x) + co[n, 1] * np.sin((n + 1) * x) for n in range(4)))
    ds, E, MA, MB = circle_model(w)
    dev = np.abs(E + np.cos(ds)).max(); best = min(best, dev); hits += dev < 1e-3
line = f"GENERIC 200 random positive densities w(a-l): {hits} reproduce -cos within 1e-3; best max|E+cos| = {best:.4f}"
print(line); out.append(line)

# self-checks: Bell for MI readings, exact singlet for R3
assert chsh_max(*circle_model(readings["R1  uniform now (MI), sign"][0])[:2]) <= 2 + 1e-9
ds, E, *_ = circle_model(readings["R3  now weighted |cos(a-l)|"][0])
assert np.abs(E + np.cos(ds)).max() < 1e-3

open(__file__.replace(".py", "_results.txt"), "w").write("\n".join(out) + "\n")
