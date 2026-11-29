"""Angle-chain check (137/139, M7 lock, Mersenne spiral) -- 11-09-2026.

Recomputes every numeric claim in the Master Proof / Manifesto v5 / Hyperbolic Spiral
docs with mpmath.siegeltheta, runs the pre-registered null, the M7 rescue sweep, the
Mersenne-interval extension and the alpha^-1 test. Writes CSVs for the PySR script.
Run: /opt/miniconda3/bin/python3 angle-chain-check_v1.0_11-09-2026.py
"""
import csv, json, os, random
import mpmath as mp
from scipy import stats
from sympy import primerange, isprime

HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 40
PI = mp.pi


def theta_mod(t):
    """Riemann-Siegel theta(t) mod 2pi, precision scaled to the size of t."""
    t = mp.mpf(t)
    old = mp.mp.dps
    mp.mp.dps = max(40, int(mp.log10(abs(t) + 10)) + 40)
    v = mp.siegeltheta(t) % (2 * mp.pi)
    mp.mp.dps = old
    return v


def deg(x):
    return float(x * 180 / PI)


def d45(a_deg):
    """distance (deg) to nearest multiple of 45 deg"""
    r = a_deg % 45.0
    return min(r, 45.0 - r)


def stirling(t):  # the docs' own 3-term formula
    t = mp.mpf(t)
    return (t / 2 * mp.log(t / (2 * PI)) - t / 2 - PI / 8) % (2 * PI)


def t_of(n, gap=2):
    """t = centre / ln((p+gap)/p), p = n (lower member)"""
    p = mp.mpf(n)
    return (p + gap / 2) / mp.log((p + gap) / p)


XI = t_of(137)  # 138/ln(139/137)


# ---------------------------------------------------------------- 1. claims table
def claims():
    rows = []
    def add(doc, what, claimed, actual):
        rows.append((doc, what, claimed, actual))
    add("MP/M5", "t_alpha = 138/ln(139/137)", "9521.8217", mp.nstr(XI, 12))
    add("HS", "Xi = 138/ln(139/137)", "9521.8333", mp.nstr(XI, 12))
    a = theta_mod(XI)
    add("MP/M5", "theta(t_alpha) mod 2pi [rad]", "2.35619 (=3pi/4)", mp.nstr(a, 8))
    add("MP/M5", "  same, degrees", "135.00", f"{deg(a):.4f}")
    a_doc = theta_mod(mp.mpf("9521.8217"))
    add("MP/M5", "theta at the docs' own t=9521.8217 [deg]", "135.00", f"{deg(a_doc):.4f}")
    add("MP/M5", "t_M7 = t_alpha*127", "1,209,271.35", mp.nstr(XI * 127, 12))
    m7 = theta_mod(XI * 127)
    add("MP/M5", "theta(t_alpha*127) [rad]", "3.14154 (=pi)", mp.nstr(m7, 8))
    add("MP/M5", "  same, degrees", "180.00", f"{deg(m7):.4f}")
    m7d = theta_mod(mp.mpf("9521.8217") * 127)
    add("MP/M5", "theta(9521.8217*127) [deg] (docs' own t)", "180.00", f"{deg(m7d):.4f}")
    t1 = XI * 889
    add("HS", "t1 = Xi*7*127", "8,464,909.8037", mp.nstr(t1, 14))
    th1 = theta_mod(t1)
    add("HS/MP/M5", "theta(t1) [rad]", "1.78166", mp.nstr(th1, 8))
    add("HS/MP/M5", "theta(t1)/pi", "0.5671209", mp.nstr(th1 / PI, 8))
    t2 = XI * 31 * 8191
    add("HS", "t2 = Xi*31*8191", "2,417,794,333.3733", mp.nstr(t2, 16))
    th2 = theta_mod(t2)
    add("HS/MP/M5", "theta(t2) [rad]", "3.31564", mp.nstr(th2, 8))
    add("HS/MP/M5", "theta(t2)/pi", "1.0554039 (MP: 1.05540 ~ 1+1/18=1.05556)", mp.nstr(th2 / PI, 8))
    dth = (th2 - th1) / PI
    add("HS", "Delta theta / pi", "0.488283", mp.nstr(dth, 8))
    add("HS", "Delta theta [deg]", "87.89 ~ 90.00", f"{float(dth) * 180:.4f}")
    add("MP/HS", "0.56712 = 'Siegel zero / Landau-Page constant'", "named constant",
        "no such fixed constant exists; nearest named number Omega=W(1)=" + mp.nstr(mp.lambertw(1).real, 8))
    # Stirling vs exact at t_alpha (is the docs' truncated formula the problem? no)
    add("check", "|Stirling3 - siegeltheta| at t_alpha [rad]", "-", mp.nstr(abs(stirling(XI) - theta_mod(XI)), 3))
    return rows, dict(a=deg(a), a_doc=deg(a_doc), m7=deg(m7), m7d=deg(m7d),
                      r1=float(th1 / PI), r2=float(th2 / PI), dth_deg=float(dth) * 180)


# ---------------------------------------------------------------- 2. null
def family(ns, gap):
    out = []
    for n in ns:
        a = deg(theta_mod(t_of(n, gap)))
        out.append((n, a, d45(a)))
    return out


def null_test():
    N = 100_000
    P = list(primerange(3, N))
    Ps = set(P)
    twins = [p for p in P if p + 2 in Ps]
    cousins = [p for p in P if p + 4 in Ps]
    rng = random.Random(20261109)
    rand = rng.sample(range(3, N), 3000)
    fam = {"twin": family(twins, 2), "cousin": family(cousins, 4),
           "all_primes": family(P, 2), "random_int": family(rand, 2)}
    res = {}
    for k, v in fam.items():
        d = [x[2] for x in v]
        ks = stats.kstest(d, "uniform", args=(0, 22.5))
        hits = sum(1 for x in d if x <= 0.2)
        res[k] = dict(N=len(d), ks_p=ks.pvalue, hits_0p2=hits, exp_hits=len(d) * 0.2 / 22.5,
                      mean_d=sum(d) / len(d))
    tw = fam["twin"]
    d137 = [x for x in tw if x[0] == 137][0][2]
    rank_p = sum(1 for x in tw if x[2] <= d137) / len(tw)
    exact135 = sum(1 for x in tw if abs(x[1] - 135) <= abs([y for y in tw if y[0] == 137][0][1] - 135)) / len(tw)
    res["twin_vs_random_ks_p"] = stats.ks_2samp([x[2] for x in tw], [x[2] for x in fam["random_int"]]).pvalue
    res["twin_vs_allprimes_ks_p"] = stats.ks_2samp([x[2] for x in tw], [x[2] for x in fam["all_primes"]]).pvalue
    res["d137"] = d137
    res["rank_p_any45"] = rank_p
    res["rank_p_exact135"] = exact135
    res["twins_closer_than_137"] = sorted([(x[0], round(x[2], 4)) for x in tw if x[2] <= d137])
    # docs' own t (9521.8217) gives 132.74: under that reading d = 2.26 deg
    with open(os.path.join(HERE, "angle-chain-twins_v1.0_11-09-2026.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["p", "t", "theta_deg_mod360", "d45"])
        for n, a, d in tw:
            w.writerow([n, mp.nstr(t_of(n), 15), f"{a:.6f}", f"{d:.6f}"])
    # smoothness fact: t(n) = (n+1)^2/2 - 1/6 + O(1/n^2)
    res["t_alpha_minus_138sq_over2_plus_1over6"] = float(XI - mp.mpf(138) ** 2 / 2 + mp.mpf(1) / 6)
    return res


# ---------------------------------------------------------------- 3. M7 rescue
def m7_rescue():
    """Pre-registered list of 'natural' M7 scalings. Target: pi (180 deg) within 0.2 deg."""
    th = theta_mod(XI)
    cands = {}
    for k in [126, 127, 128, 709, 7, 13, 19, 1729, 889]:  # 709 = 127th prime
        cands[f"theta(t*{k})"] = deg(theta_mod(XI * k))
        cands[f"{k}*theta(t)"] = deg((k * th) % (2 * PI))
        cands[f"theta(t+{k})"] = deg(theta_mod(XI + k))
        cands[f"theta(t/{k})"] = deg(theta_mod(XI / k))
        cands[f"theta(t*sqrt{k})"] = deg(theta_mod(XI * mp.sqrt(k)))
    for name, t in [("docs t=9521.8217 *127", mp.mpf("9521.8217") * 127),
                    ("t*2^7", XI * 2 ** 7), ("t*127/128", XI * 127 / 128),
                    ("t*ln127", XI * mp.log(127)), ("t^(127/126)", XI ** (mp.mpf(127) / 126))]:
        cands[name] = deg(theta_mod(t))
    hits = {k: v for k, v in cands.items() if abs(v - 180) <= 0.2}
    near45 = {k: v for k, v in cands.items() if d45(v) <= 0.2}
    n = len(cands)
    p_any = 1 - (1 - 0.4 / 360) ** n
    return dict(n_variants=n, hits_pi=hits, hits_any45=near45, p_at_least_one_pi_by_chance=p_any,
                exp_any45=n * 0.4 / 45, table=cands)


# ---------------------------------------------------------------- 4b. Mersenne ladder
MEXP = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253,
        4423, 9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049]  # known Mersenne exponents


def mersenne():
    rows = []
    for i in range(len(MEXP) - 2):
        a, b = MEXP[i], MEXP[i + 2]
        MA, MB = 2 ** a - 1, 2 ** b - 1
        old = mp.mp.dps
        mp.mp.dps = int((MA * MB).bit_length() * 0.30103) + 60
        xi = t_of(137)
        val = theta_mod(xi * MA * MB)
        r = float(val / mp.pi)
        mp.mp.dps = old
        rows.append(dict(k=i, a=a, b=b, theta_over_pi=r))
    for i in range(1, len(rows)):
        rows[i]["step_over_pi"] = (rows[i]["theta_over_pi"] - rows[i - 1]["theta_over_pi"]) % 2
    steps = [r["step_over_pi"] for r in rows[1:]]
    # null: steps uniform on [0,2) (in units of pi)
    ks = stats.kstest(steps, "uniform", args=(0, 2))
    near_half = sum(1 for s in steps if abs(s - 0.5) <= 0.05)
    near_half_excl_doc = sum(1 for i, s in enumerate(steps) if abs(s - 0.5) <= 0.05 and i != 1)  # i=1 is the docs' own step
    near_three_half = sum(1 for s in steps if abs(s - 1.5) <= 0.05)
    binom_p = stats.binom.sf(near_half_excl_doc - 1, len(steps) - 1, 0.05)
    mean_step = sum(steps) / len(steps)
    with open(os.path.join(HERE, "angle-chain-mersenne_v1.0_11-09-2026.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["k", "expA", "expB", "theta_over_pi", "step_over_pi"])
        for r in rows:
            w.writerow([r["k"], r["a"], r["b"], f"{r['theta_over_pi']:.8f}", f"{r.get('step_over_pi', float('nan')):.8f}"])
    return dict(rows=rows, ks_p=ks.pvalue, near_half=near_half, n_steps=len(steps), mean_step=mean_step,
                near_half_excl_doc=near_half_excl_doc, binom_p=binom_p, near_three_half=near_three_half,
                exp_near_half=len(steps) * 0.1 / 2)


# ---------------------------------------------------------------- 4c. alpha^-1
def alpha_test():
    """Pre-reg: replace 137 by x near 137.036 in t(x)=(x+1)/ln((x+2)/x). Find the x nearest
    137.0359992482 (and CODATA 137.035999177) where theta = 3pi/4 exactly. Chance: roots of
    theta(t(x))=3pi/4 are spaced ~2pi/(dtheta/dx); a root within delta of a pre-chosen x has
    probability 2*delta/spacing."""
    out = {}
    target = 3 * PI / 4
    f = lambda x: mp.siegeltheta(t_of(x)) - target
    dfdx = mp.diff(lambda x: mp.siegeltheta(t_of(x)), 137)
    spacing = 2 * PI / dfdx
    out["dtheta_dx_rad"] = float(dfdx)
    out["root_spacing_x"] = float(spacing)
    for lab, x0 in [("candidate_137.0359992482", mp.mpf("137.0359992482")),
                    ("CODATA_137.035999177", mp.mpf("137.035999177"))]:
        th = mp.siegeltheta(t_of(x0))
        k = mp.nint((th - target) / (2 * PI))
        root = mp.findroot(lambda x: f(x) - 2 * PI * k, x0)
        delta = abs(root - x0)
        out[lab] = dict(theta_deg=deg(th % (2 * PI)), nearest_root=mp.nstr(root, 14),
                        delta=float(delta), p_chance=float(2 * delta / spacing))
    # root at 137 itself (nearest x to 137 that would give exactly 135 deg)
    th = mp.siegeltheta(XI)
    k = mp.nint((th - target) / (2 * PI))
    out["root_near_137"] = mp.nstr(mp.findroot(lambda x: f(x) - 2 * PI * k, 137), 14)
    return out


def zero_check():
    """Where t_alpha sits relative to the zeta zeros / Gram grid (ties to Closure-Defects Result B)."""
    n = mp.nzeros(XI)
    g0, g1 = mp.zetazero(n).imag, mp.zetazero(n + 1).imag
    return dict(N_t=int(n), zero_below=mp.nstr(g0, 10), zero_above=mp.nstr(g1, 10),
                frac_between=float((XI - g0) / (g1 - g0)),
                theta_over_pi_mod1=float((mp.siegeltheta(XI) / PI) % 1),
                chi_phase_deg=deg((-2 * mp.siegeltheta(XI)) % (2 * PI)))


def main():
    rows, c = claims()
    nul = null_test()
    m7 = m7_rescue()
    me = mersenne()
    al = alpha_test()
    print("=== claims"); [print(" | ".join(map(str, r))) for r in rows]
    print("=== null", json.dumps({k: v for k, v in nul.items()}, indent=1, default=str))
    print("=== M7", json.dumps({k: v for k, v in m7.items() if k != "table"}, indent=1, default=str))
    print("=== M7 table"); [print(f"  {k:28s} {v:9.4f}") for k, v in m7["table"].items()]
    print("=== Mersenne"); [print("  ", r) for r in me["rows"]]
    print("  ks_p", me["ks_p"], "near_half", me["near_half"], "/", me["n_steps"], "exp", me["exp_near_half"],
          "excl_doc", me["near_half_excl_doc"], "binom_p", me["binom_p"], "near_1.5", me["near_three_half"], "mean_step", me["mean_step"])
    zr = zero_check(); print("=== zeros near t_alpha", zr)
    print("=== alpha", json.dumps(al, indent=1, default=str))

    # ---- assert self-check (the facts this report leans on)
    assert abs(float(XI) - 9521.833331) < 1e-5
    assert abs(c["a"] - 135.18) < 0.01 and abs(c["a_doc"] - 132.74) < 0.01
    assert abs(c["m7"] - 332.31) < 0.01 and abs(c["m7d"] - 177.42) < 0.01
    assert abs(deg(theta_mod(mp.mpf("1209271.35"))) - 175.36) < 0.01  # docs' printed t_M7
    assert abs(c["r1"] - 0.56712) < 1e-4 and abs(c["r2"] - 1.05540) < 1e-4
    assert abs(nul["t_alpha_minus_138sq_over2_plus_1over6"]) < 1e-4
    assert nul["twin"]["N"] == 1224
    assert not m7["hits_pi"].get("theta(t*127)")
    print("self-check OK")


if __name__ == "__main__":
    main()
