"""P4: phase steps on wrapping loops. Proof checks + published-data circular test.
Run: /opt/miniconda3/bin/python3 p4-proof-and-data_v1.0_11-09-2026.py
Labels: [checked] verified here, [structure] true for any p/Q, [cited] external number used as given.
"""
from fractions import Fraction as Fr
from math import gcd, pi, exp, sqrt, log, cos, sin, atan2, degrees
import cmath

LOOPS = {"A L(9,2)": (9, 2), "B L(8,q)": (8, 7), "C L(1729,12)": (1729, 12), "D L(13832,5199)": (13832, 5199)}

# ---------- PRE-REGISTRATION (fixed before any residual was read; copied verbatim) ----------
INFORMATIVE_RBAR = 0.5      # point counts for step s only if exp(-0.5*(2*pi*u/s)^2) >= 0.5  <=> u <= 0.1874 s
N_MIN = 5                   # fewer informative points -> UNTESTABLE
P_SUPPORT = 0.01            # support needs p < 0.01, mean angle within s/8 of 0, AND a nonzero lattice hit (|d|>3u)
# kill: N >= 5 and some |d|>3u lies more than s/4 from every lattice point

print("=" * 72)
print("PART 1  PROOF CHECKS")
print("=" * 72)

# T1. Flat holonomy on Z_p: a character h(g)=exp(2 pi i k/p); h(g)^p = 1 forces it. Steps seen for sector k:
#     {j*k/p mod 1} = multiples of gcd(k,p)/p  -> step 360*gcd(k,p)/p.
def step_set(p, k):
    return sorted({Fr(j * k % p, p) for j in range(p)})

for name, (p, q) in LOOPS.items():
    s = Fr(360, p)
    for k in range(p if p < 20 else 0):
        st = step_set(p, k)
        g = gcd(k, p)
        assert st == [Fr(m * g, p) for m in range(p // g)], (name, k)
    # every character is a p-th root of unity (exact): (k/p)*p is an integer
    assert all((Fr(k, p) * p).denominator == 1 for k in range(p))
    divs = [d for d in range(1, p + 1) if p % d == 0 and d > 1]
    steps = ", ".join(f"360/{d}={360/d:.6g}" for d in divs) if len(divs) <= 8 else f"{len(divs)} divisor orders, finest 360/{p}"
    print(f"T1 {name:18s} base step 360/{p} = {float(s):.6f} deg; possible observed steps (by sector order d|p): {steps}")
# 1729: observed step orders are exactly the fold-axis products
d1729 = [d for d in range(2, 1730) if 1729 % d == 0]
assert d1729 == [7, 13, 19, 91, 133, 247, 1729]
print("T1 [checked] L(1729,12): sector orders are 7, 13, 19, 91, 133, 247, 1729 -> steps 51.43, 27.69, 18.95 deg, ... 0.20821 deg")

# T2. Gauss-Bonnet cannot force sub-2pi steps: Euclidean RHS 2*pi*chi is a multiple of 360 deg (invisible mod 360);
#     Lorentzian RHS is 0. So any sub-360 step must come from torsion of pi_1 (T1) or from discrete addresses (T3).
for chi in range(-6, 7):
    assert (Fr(360) * chi) % 360 == 0
print("T2 [checked] 2*pi*chi mod 360 = 0 for chi in -6..6; Lorentzian sum = 0. Gauss-Bonnet adds no sub-360 step.")

# T3. Model leak on integer heights: leak(n) = 4*pi*n/Q (Theorem 5.4). Mod 360 the reachable set is multiples of
#     360*gcd(2,Q)/Q: odd Q -> 360/Q, even Q -> 720/Q.
for Q in range(3, 400):
    reach = {Fr(720 * n, Q) % 360 for n in range(Q)}
    step = Fr(360 * gcd(2, Q), Q)
    assert reach == {step * m for m in range(int(Fr(360) / step))}, Q
for Q in (9, 8, 1729, 13832):
    print(f"T3 [checked] fold-line leak at integer n, Q={Q}: raw step 720/{Q} = {720/Q:.6f}, step mod 360 = {360*gcd(2,Q)/Q:.6f} deg")
print("T3 note: odd Q (9, 1729) leak lattice = lens lattice 360/Q; even Q (8, 13832) leak lattice is TWICE the lens step.")

# T4. Mixed loop: phase(gamma) = int_Sigma F (continuous) + 2 pi j k/p. Two loops in one class differ continuously;
#     the step lives only in the residue after the continuous part is removed. Numeric illustration:
for name, (p, q) in LOOPS.items():
    curv = 0.37123  # arbitrary continuous enclosed-curvature phase (rad)
    k = 1
    vals = [(curv + 2 * pi * j * k / p) % (2 * pi) for j in range(4)]
    resid = [((v - curv) % (2 * pi)) * p / (2 * pi) for v in vals]
    assert all(abs(r - round(r)) < 1e-9 for r in resid)
print("T4 [checked] residue (phase - curvature part) * p/2pi is an integer for every class j: quantization is in the residue.")

# T5. Wrap length. Round L(p,1) of radius R: shortest non-contractible loop = 2*pi*R/p. To wrap with arm scale Lw: R <= p*Lw/(2 pi).
for name, (p, q) in LOOPS.items():
    for Lw in (0.25, 100.0):
        print(f"T5 {name:18s} arm scale {Lw:6.2f} m wraps only if R <= {p*Lw/(2*pi):.4g} m")
CHI_REC = 13.9e9 * 3.0857e16  # [cited] comoving distance to last scattering ~13.9 Gpc, in m
print(f"T5 [cited] Planck 2015 XVIII: inscribed radius of any compact domain > 0.94 chi_rec ~ {0.94*CHI_REC:.2e} m;"
      f" lab arms (0.25-100 m) are {log(0.94*CHI_REC/100,10):.1f} to {log(0.94*CHI_REC/0.25,10):.1f} orders short of wrapping physical space.")

print()
print("=" * 72)
print("PART 2  PUBLISHED RESIDUALS (measured - a priori prediction, converted to phase)")
print("=" * 72)
hbar = 1.054571817e-34
u_amu = 1.66053906660e-27
# (a) Panda et al., Nature 631 (2024), arXiv 2310.01344 [cited]: a_anomaly = -1.9 +- 6.3 nm/s^2; phi = m_Cs*a*dz*tau/hbar,
#     dz = 4.2 um, tau = 2.3 s (representative fringe, Fig 2b). Prediction a_calc = 35.2 nm/s^2 is a priori (no fitted offset).
fac = 132.905451933 * u_amu * 4.2e-6 * 2.3 / hbar
panda = (degrees(-1.9e-9 * fac), degrees(6.3e-9 * fac))
# (b) Asenbaum et al., PRL 125, 191101 (2020) [cited]: eta = 1.6 +- 1.8(stat) +- 3.4(sys) e-12, prediction 0 (EP);
#     8 mrad per shot <-> 1.4e-11 g, so phase/eta = 8e-3/1.4e-11 rad.
u_eta = sqrt(1.8**2 + 3.4**2) * 1e-12
asen = (degrees(1.6e-12 * 8e-3 / 1.4e-11), degrees(u_eta * 8e-3 / 1.4e-11))
# cross-check the conversion: n k g T^2 with n=8, 780 nm, T=0.955 s
assert abs((8 * 2 * pi / 780e-9 * 9.80 * 0.955**2) / (8e-3 / 1.4e-11) - 1) < 0.02
DATA = {"Panda 2024 (Cs lattice, source mass)": panda, "Asenbaum 2020 (Rb85/Rb87 EP)": asen}
for k, (d, u) in DATA.items():
    print(f"  {k:38s} d = {d:+.5f} deg  u = {u:.5f} deg  ({d/u:+.2f} sigma)")
print("  Excluded (pre-stated rule: need a priori prediction + stated u, no fitted offset):")
print("   Asenbaum 2017 (1.0 rad brick phase, 'in agreement', residual only in figure); Overstreet 2022 Science and")
print("   2209.02214 (points only in Fig. 2, reduced chi2 = 1.1); Rosi 2014 (G is the fitted quantity, residual 0 by construction);")
print("   Swan & Hogan 2025 (theory only, no data); Muller-group recoil/alpha (phase fitted to recoil frequency).")


def rayleigh(angles):
    n = len(angles)
    C = sum(cos(a) for a in angles); S = sum(sin(a) for a in angles)
    Rn = sqrt(C * C + S * S)
    p = exp(sqrt(1 + 4 * n + 4 * (n * n - Rn * Rn)) - (1 + 2 * n))  # Zar 27.4
    return Rn / n, min(1.0, p), atan2(S, C)


print()
verdicts = {}
for name, (pp, q) in LOOPS.items():
    s = 360 / pp
    inf = [(d, u) for d, u in DATA.values() if exp(-0.5 * (2 * pi * u / s) ** 2) >= INFORMATIVE_RBAR]
    nonzero_hits = [d for d, u in inf if abs(d) > 3 * u]
    kill = [d for d in nonzero_hits if abs(((d / s + 0.5) % 1) - 0.5) * s > s / 4]
    if len(inf) >= 1:
        Rbar, pval, mu = rayleigh([2 * pi * d / s for d, _ in inf])
        stat = f"Rbar={Rbar:.3f} p={pval:.3f} mean={degrees(mu)*s/360:+.4f} deg"
    else:
        stat = "no informative point"
    if len(inf) < N_MIN:
        v = "UNTESTABLE (n_inf < 5)"
    elif kill:
        v = "KILL"
    elif pval < P_SUPPORT and nonzero_hits:
        v = "SUPPORT"
    else:
        v = "INCONCLUSIVE"
    verdicts[name] = v
    on_zero = sum(1 for d, u in inf if abs(d) <= 3 * u)
    print(f"  step {s:10.6f} deg ({name:16s}): u_max for informative = {0.1874*s:.5f} deg; n_inf={len(inf)}; "
          f"at lattice 0: {on_zero}; nonzero hits: {len(nonzero_hits)}; {stat} -> {v}")
assert all(v.startswith("UNTESTABLE") for v in verdicts.values())

print()
print("=" * 72)
print("PART 3  WHAT AN EXPERIMENT NEEDS (pre-stated thresholds applied)")
print("=" * 72)
for name, (pp, q) in LOOPS.items():
    s = 360 / pp
    umax = 0.1874 * s
    for sig_mrad in (1.0, 0.1):
        sig = degrees(sig_mrad * 1e-3)
        Rb = exp(-0.5 * (2 * pi * sig / s) ** 2)
        need = 4.61 / Rb**2 if Rb > 1e-12 else float("inf")  # z = n Rbar^2 >= ln 100
        nn = "impossible" if need == float("inf") or need > 1e9 else f"{max(N_MIN, int(need) + 1)}"
        print(f"  {name:18s} step {s:.6f} deg: needs u <= {umax:.5f} deg = {umax*pi/180*1e3:.4f} mrad; "
              f"at {sig_mrad} mrad per point, N for p<0.01 ~ {nn}")
print("\nALL PASS")
