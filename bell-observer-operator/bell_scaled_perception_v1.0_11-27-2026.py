"""Bell weight from his scaled-perception law. Follows
PREREGISTRATION_bell-scaled-perception_v1.0_11-27-2026.txt. Run: python3 <this file>  (about 1 min)
Same circle grid, outcomes and CHSH grid as bell_observer_operator_v1.0_11-27-2026.py."""
import numpy as np

N = 72000
lam = (np.arange(N) + 0.5) * 2 * np.pi / N
sg = lambda x: np.sign(np.cos(x))
TS = 2 * np.sqrt(2)
out = []
def say(s): print(s); out.append(s)


def circle_model(weight):
    ds = np.radians(np.arange(0, 360, 1.0))
    E, MA, MB = [], [], []
    for d in ds:
        a, b = d, 0.0
        w = weight(a, b, lam); w = w / w.sum()
        A, B = sg(a - lam), -sg(b - lam)
        E.append((w * A * B).sum()); MA.append((w * A).sum()); MB.append((w * B).sum())
    return ds, np.array(E), np.array(MA), np.array(MB)


def chsh_max(E):
    f = lambda deg: E[np.round(deg).astype(int) % 360]
    g = np.arange(0, 360, 5.0)
    d1, d2, d3 = np.meshgrid(g, g, g, indexing="ij")
    return np.abs(f(d1) + f(d2) + f(d3) - f(d3 + d2 - d1)).max()


def chsh_std(E):
    f = lambda deg: E[int(round(deg)) % 360]
    return f(-45) + f(45) + f(45) - f(135)


def report(name, weight):
    ds, E, MA, MB = circle_model(weight)
    dev = np.abs(E + np.cos(ds)).max(); marg = max(np.abs(MA).max(), np.abs(MB).max())
    s, smax = chsh_std(E), chsh_max(E)
    # reduction to the projection weight: w(phi)/w(0) vs |cos phi| (a = 0, b irrelevant for one-leg weights)
    w = weight(0.0, 0.0, lam); red = np.abs(w / w.max() - np.abs(np.cos(lam))).max()
    hit = dev < 1e-3 and marg < 1e-3 and abs(abs(s) - TS) < 1e-3 and abs(smax - TS) < 1e-3
    say(f"{name:40s} max|E+cos|={dev:.6f} max|marg|={marg:.6f} CHSH(std)={s:+.6f} "
        f"max|CHSH|={smax:.6f} |w-|cos||={red:.2e} {'REPRODUCES' if hit else 'no'}")
    return hit


def r2(D, a, l):
    """squared distances from the now point X = D(cos l, sin l) to the past end +u/2 and future end -u/2."""
    c = np.cos(a - l)
    return D * D + 0.25 - D * c, D * D + 0.25 + D * c


def asym(g):                       # perceived past/future asymmetry for size law g(r)
    def make(D):
        def w(a, b, l):
            rA, rB = (np.sqrt(x) for x in r2(D, a, l))
            gA, gB = g(rA), g(rB)
            return np.abs(gA - gB) / (gA + gB)
        return w
    return make


def F(D, a, l):
    pA, pB = r2(D, a, l)
    return pA / pB                 # F_{past,future}(X) = |XA|^2/|XB|^2  (PIT D6)


def s_verg(D, t):
    """ONL:105 law: perceived scale of an equidistant object at offset phi, t = cos phi in [0, 1]."""
    with np.errstate(divide="ignore", invalid="ignore"):
        c = (D * D - 0.25) / (2 * D * t)
        s = D * 4 * (np.sqrt(c * c + 0.25) - c)      # D / (c + sqrt(c^2 + 1/4))
    return np.where(t > 0, s, 0.0 if D > 0.5 else 1.0)


# 0. L1 law check against ONL:105 values (1, 0.93, 0.82, 0.65, 0.37 at 0, 30, 45, 60, 75; 0.750/0.714/0.688 at 52/55/57)
vals = [s_verg(np.sqrt(3) / 2, np.cos(np.radians(p))) for p in [0, 30, 45, 52, 55, 57, 60, 75]]
say("L1 s(phi; sqrt3/2) at 0,30,45,52,55,57,60,75 deg: " + " ".join(f"{float(v):.4f}" for v in vals))
say("L1 large-D limit: s(phi; 1e6) - cos(phi) at 30, 60 deg: "
    + " ".join(f"{float(s_verg(1e6, np.cos(np.radians(p))) - np.cos(np.radians(p))):.2e}" for p in [30, 60]))

Ds = {"1/2": 0.5, "sqrt3/2": np.sqrt(3) / 2, "1": 1.0, "pi/2": np.pi / 2, "inf(1e6)": 1e6}
hits = {}
say("\nP1  L2 asymmetry |F-1|/(F+1) (one leg, station A)")
for k, D in Ds.items():
    hits[("P1", k)] = report(f"  D={k}", lambda a, b, l, D=D: np.abs(F(D, a, l) - 1) / (F(D, a, l) + 1))
say("P2  L2 bigger image's share max(F,1/F)/(1+max(F,1/F))")
for k, D in Ds.items():
    if D > 1e5: continue
    def w2(a, b, l, D=D):
        f = F(D, a, l); m = np.maximum(f, 1 / f); return m / (1 + m)
    hits[("P2", k)] = report(f"  D={k}", w2)
say("P3  L2 ratio max(F,1/F)")
for k, D in Ds.items():
    if D in (0.5,) or D > 1e5: continue      # D = 1/2: F blows up at one point (X on the future end)
    hits[("P3", k)] = report(f"  D={k}", lambda a, b, l, D=D: np.maximum(F(D, a, l), 1 / F(D, a, l)))
say("P4  L1 vergence scale of the past image s(fold(a-l); D)")
for k, D in Ds.items():
    hits[("P4", k)] = report(f"  D={k}", lambda a, b, l, D=D: s_verg(D, np.abs(np.cos(a - l))))
say("P1s both legs: P1(a) * P1(b)")
for k, D in [("sqrt3/2", np.sqrt(3) / 2), ("1", 1.0)]:
    p1 = lambda x, l, D=D: np.abs(F(D, x, l) - 1) / (F(D, x, l) + 1)
    report(f"  D={k}", lambda a, b, l, D=D, p1=p1: p1(a, l) * p1(b, l))

# P1 on the sphere (Fibonacci lattice), D = sqrt3/2 and 1
M = 2_000_000
i = np.arange(M) + 0.5
z = 1 - 2 * i / M; r = np.sqrt(1 - z * z); ph = np.pi * (1 + 5 ** 0.5) * i
P = np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)
for D in [np.sqrt(3) / 2, 1.0]:
    worst = margs = 0.0
    for deg in range(0, 181, 5):
        t = np.radians(deg); av = np.array([np.sin(t), 0.0, np.cos(t)])
        pa = P[:, 0] * av[0] + P[:, 2] * av[2]
        dA, dB = D * D + 0.25 - D * pa, D * D + 0.25 + D * pa
        w = np.abs(dA - dB) / (dA + dB); w /= w.sum()
        A, B = np.sign(pa), -np.sign(P[:, 2])
        worst = max(worst, abs((w * A * B).sum() + np.cos(t)))
        margs = max(margs, abs((w * A).sum()), abs((w * B).sum()))
    say(f"P1-3D sphere D={D:.4f}: max|E + a.b|={worst:.6f} max|marg|={margs:.6f}")

# product-1 check
say("\nPRODUCT-1 CHECK (lambda grid, a = 0)")
for k, D in Ds.items():
    if D == 0.5 or D > 1e5: continue
    f = F(D, 0.0, lam); fBA = (lambda p: p[1] / p[0])(r2(D, 0.0, lam))
    SA = 1 / r2(D, 0.0, lam)[0]; SB = 1 / r2(D, 0.0, lam)[1]; tot = SA + SB
    say(f"  D={k}: max|F_AB*F_BA - 1|={np.abs(f * fBA - 1).max():.1e}; normalised shares S_p*S_f "
        f"ranges {np.ptp(SA * SB / tot**2):.3f} (not fixed); ln F_AB + ln F_BA max {np.abs(np.log(f) + np.log(fBA)).max():.1e}")
t = np.cos(np.radians(np.arange(0, 90, 1.0)))
say(f"  L1 (D=sqrt3/2): s(phi)*s(90-phi) range {np.ptp(s_verg(np.sqrt(3)/2, t) * s_verg(np.sqrt(3)/2, np.sqrt(1 - t*t))):.3f}; "
    "s(past)*s(future) with future at 180-phi = 0 (no reading behind the eyes' line): not 1")

# generic check
say("\nGENERIC CHECK: asymmetry |g(rA)-g(rB)|/(g(rA)+g(rB)) for other size laws")
laws = {"r^-2 (his)": lambda r: r ** -2.0, "r^-1": lambda r: 1 / r, "r^-3": lambda r: r ** -3.0,
        "r^-4": lambda r: r ** -4.0, "exp(-r)": lambda r: np.exp(-r)}
for name, g in laws.items():
    for k in ["sqrt3/2", "1", "pi/2"]:
        report(f"  {name:10s} D={k}", asym(g)(Ds[k]))
for k in ["sqrt3/2", "1"]:
    D = Ds[k]
    report(f"  unnormalised |rA^-2-rB^-2| D={k}", lambda a, b, l, D=D: np.abs(1 / r2(D, a, l)[0] - 1 / r2(D, a, l)[1]))

# FACING TEST (addendum, his "f/p is -1. p/f is 1"): no hand sign; each station reads ln of its size ratio
say("\nFACING TEST: A reads p/f, B reads f/p, outcome = sign of the log reading, weight |tanh(R/2)| (P1)")
def facing_run(oA, oB, D=np.sqrt(3) / 2):
    ds = np.radians(np.arange(0, 360, 1.0)); E, MA, MB = [], [], []
    for d in ds:
        a, b = d, 0.0
        Rpf = lambda x: np.log(r2(D, x, lam)[1] / r2(D, x, lam)[0])     # ln(size_past/size_future)
        RA, RB = oA * Rpf(a), oB * Rpf(b)                               # order p/f: +1 facing, f/p: -1
        w = np.abs(np.tanh(RA / 2)); w /= w.sum()
        A, B = np.sign(RA), np.sign(RB)
        E.append((w * A * B).sum()); MA.append((w * A).sum()); MB.append((w * B).sum())
    E = np.array(E)
    return np.abs(E + np.cos(ds)).max(), np.abs(E - np.cos(ds)).max(), max(np.abs(MA).max(), np.abs(MB).max()), chsh_std(E), chsh_max(E)
for name, oA, oB in [("A p/f, B f/p", 1, -1), ("both p/f (control)", 1, 1), ("both f/p (control)", -1, -1)]:
    dm, dp, mg, s0, sm = facing_run(oA, oB)
    say(f"  {name:22s} max|E+cos|={dm:.6f} max|E-cos|={dp:.6f} max|marg|={mg:.6f} CHSH(std)={s0:+.6f} max|CHSH|={sm:.6f}")

# self-checks
for k in Ds:
    assert hits[("P1", k)], k
assert not hits[("P4", "sqrt3/2")]
open(__file__.replace(".py", "_results.txt"), "w").write("\n".join(out) + "\n")
