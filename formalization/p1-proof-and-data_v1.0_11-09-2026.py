"""P1 proof and data: perceived distance as a hyperbolic turn; chained steps add rapidities (v1.0, 11-09-2026).

PRE-STATED CRITERIA: copied from p1-preregistration_v1.0_11-09-2026.txt, which was written before any
literature number was fetched. Printed at run start.

Part A (proof, sympy, exact): what the model forces, what is generic, what the fold structure adds.
Part B (data): literature exponents for chained perception (memory psychophysics: perceive, store,
re-perceive), the distance meta-analysis, and estimation vs production (the mirror test).
Every number in Part B is a cited literature value, typed in below with its source. [cited]
The arithmetic on them is [checked] by this script.

Run: /opt/miniconda3/bin/python3 p1-proof-and-data_v1.0_11-09-2026.py
"""
import os
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))


# ======================= PART A: PROOF =======================
def part_a():
    D, x, Q, lam = sp.symbols('D x Q lambda', positive=True)
    n, n1, n2, k1, k2, c1, c2, b, m = sp.symbols('n n1 n2 k1 k2 c1 c2 beta m', positive=True)
    s1, s2 = sp.symbols('sigma1 sigma2', positive=True)
    f1, f2, g = sp.Function('f1'), sp.Function('f2'), sp.Function('g')
    out = []

    # A1 GENERIC: local log-exponent of a composition = product of local exponents (chain rule). Any monotone maps.
    le = lambda expr, var: var * sp.diff(expr, var) / expr
    comp = f2(f1(D))
    lhs = le(comp, D)
    y = sp.Symbol('y', positive=True)
    rhs = (le(f2(y), y)).subs(y, f1(D)) * le(f1(D), D)
    assert sp.simplify(lhs - rhs.doit()) == 0
    out.append('A1 [structure] local exponents multiply under ANY composition (chain rule in log coordinates)')

    # A2 power laws: closed, exponents multiply, inverse is 1/n
    P = lambda k, e, z: k * z ** e
    assert sp.simplify(P(k2, n2, P(k1, n1, D)) - k2 * k1 ** n2 * D ** (n1 * n2)) == 0
    assert sp.simplify(P(k1, n1, (D / k1) ** (1 / n1)) - D) == 0
    out.append('A2 [structure] power laws are closed under chaining (n = n1*n2) and inversion (n -> 1/n)')

    # A3 uniqueness: scale covariance f(lam D) = g(lam) f(D)  ==>  D f'(D) = g'(1) f(D)  ==>  f = C D^g'(1)
    f = sp.Function('f'); a = sp.Symbol('a', real=True)
    sol = sp.dsolve(sp.Eq(D * f(D).diff(D), a * f(D)), f(D)).rhs
    assert sp.simplify(sol / D ** a).free_symbols <= {sp.Symbol('C1'), sp.Symbol('C2')} and not sp.simplify(sol / D ** a).has(D)
    out.append('A3 [structure] the only scale-covariant laws are power laws, so constant chained exponents force power laws')

    # A4 the fold reading is a reparametrisation: sigma = n/(1+n), n = F(sigma); chaining multiplies F,
    #     i.e. sigma composes as s1 s2 / (s1 s2 + (1-s1)(1-s2)); v = 2 sigma - 1 = tanh(eta) adds as a boost
    F = lambda s: s / (1 - s)
    sig = lambda e: e / (1 + e)
    assert sp.simplify(sig(F(s1) * F(s2)) - s1 * s2 / (s1 * s2 + (1 - s1) * (1 - s2))) == 0
    assert sp.simplify(sig(1 / F(s1)) - (1 - s1)) == 0                       # inverse task = mirror
    v = lambda e: (e - 1) / (e + 1)
    assert sp.simplify(v(n1 * n2) - (v(n1) + v(n2)) / (1 + v(n1) * v(n2))) == 0
    assert sp.simplify(2 * sig(n) - 1 - v(n)) == 0
    out.append('A4 [checked] sigma, v, eta are bijections of n: every exponent-only statement is the same in both readings')

    # A5 RIVALS
    #  (i) linear compression d' = cD: n = 1 at every step, chain n = 1. Product rule holds trivially (1*1).
    #  (ii) additive bias d' = D + b: local exponent D/(D+b) drifts with D; no global n.
    sb = le(D + b, D); assert sp.simplify(sb - D / (D + b)) == 0
    #  (iii) two-stage response model: R = (S^beta)^m (sensation beta, response stage m), measured n = beta m.
    #       Re-perception with ONE response stage at the end: R = ((S^beta)^beta)^m -> nc = beta^2 m.
    #       Turn reading (each step is a whole measured turn): nc = n^2 = beta^2 m^2. Defect delta = -ln m.
    nc_two_stage = b ** 2 * m
    delta_two = sp.log(nc_two_stage) - 2 * sp.log(b * m)
    assert sp.simplify(sp.expand_log(delta_two + sp.log(m), force=True)) == 0
    out.append('A5 [structure] rival two-stage model gives memory defect delta = -ln m: compressive response (m<1) -> delta > 0')

    # A6 FOLD-SPECIFIC: finite-Q turns F(d'/Q) = c F(D/Q)^n with a SHARED Q are closed under chaining and inversion
    FQ = lambda z: z / (Q - z)
    inv = lambda w: Q * w / (1 + w)
    step = lambda c, e, z: inv(c * FQ(z) ** e)
    chained = step(c2, n2, step(c1, n1, D))
    direct = inv(c2 * c1 ** n2 * FQ(D) ** (n1 * n2))
    w, u = sp.symbols('w u', positive=True)                    # u = F(D/Q) > 0 for 0 < D < Q
    assert sp.simplify(FQ(inv(w)) - w) == 0                      # inv is the exact inverse chart
    Fstep = lambda c, e, z: c * z ** e                           # a turn written in the F coordinate
    assert sp.simplify(sp.powsimp(sp.expand_power_base(Fstep(c2, n2, Fstep(c1, n1, u)), force=True))
                       - c2 * c1 ** n2 * u ** (n1 * n2)) == 0
    assert sp.simplify(Fstep((1 / c1) ** (1 / n1), 1 / n1, Fstep(c1, n1, u)) - u) == 0
    for vals in [{Q: 10, n1: sp.Rational(6, 5), n2: sp.Rational(4, 5), c1: 2, c2: sp.Rational(1, 3), D: 3},
                 {Q: 1729, n1: 2, n2: sp.Rational(7, 10), c1: 1, c2: 5, D: 600}]:
        assert abs((chained - direct).subs(vals).evalf(50)) < 1e-40       # raw coordinates, 50 digits
    #  intermediate percept cancels in the chained local exponent: s = n1 n2 (Q - d'')/(Q - D)
    d1 = step(c1, n1, D); d2 = step(c2, n2, d1)
    s_chain = le(d2, D)
    for vals in [{Q: 10, n1: sp.Rational(6, 5), n2: sp.Rational(4, 5), c1: 2, c2: sp.Rational(1, 3), D: 3},
                 {Q: 1729, n1: 2, n2: sp.Rational(7, 10), c1: 1, c2: 5, D: 600}]:
        lhs_v = s_chain.subs(vals).evalf(40)
        rhs_v = (n1 * n2 * (Q - d2) / (Q - D)).subs(vals).evalf(40)
        assert abs(lhs_v - rhs_v) < 1e-30
    out.append('A6 [checked] shared-Q fold turns form a group: chain exponent n1*n2, same Q; intermediate cancels: s = n1 n2 (Q-d")/(Q-D)')

    # A7 contrast: different Q per step is NOT in the family; log-quadratic per step is NOT closed (degree 4)
    L = sp.Symbol('L')
    q1 = sp.Symbol('a1') + n1 * L + sp.Symbol('b1') * L ** 2
    q2 = sp.Symbol('a2') + n2 * q1 + sp.Symbol('b2') * q1 ** 2
    assert sp.degree(sp.expand(q2), L) == 4
    Dg = np.geomspace(1, 60, 40)
    def stepn(c, e, z, q): w = c * (z / (q - z)) ** e; return q * w / (1 + w)
    out_mix = stepn(1.3, 0.9, stepn(0.8, 1.2, Dg, 100.0), 200.0)
    best = np.inf
    for qq in np.geomspace(61, 1e6, 400):
        X = np.log(Dg / (qq - Dg)); Y = np.log(out_mix / (qq - out_mix))
        if not np.all(np.isfinite(Y)): continue
        A = np.vstack([X, np.ones_like(X)]).T
        r = Y - A @ np.linalg.lstsq(A, Y, rcond=None)[0]
        best = min(best, float(np.sum(r ** 2)))
    assert best > 1e-6
    out.append(f'A7 [checked] mixed-Q chain leaves the family (best single-Q residual SSE {best:.3g} > 0); log-quadratic chain is degree 4')
    return out


# ======================= PART B: DATA [cited] =======================
# Re-perception (memory psychophysics): perception exponent n, memory exponent nc. Chain = two equal turns.
# Source: Hubbard, T. L. (1994) Memory psychophysics. Psychological Research 56:237-250, Tables 1-3 and text.
# Hubbard 1988 SDs are SDs of subject exponents (N not given in the review) -> fixed 0.10 tolerance used.
MEM = [
    # (label, dimension, delay, n_perception, n_memory, source)
    ('Moyer78 length',      'distance/length', '24h',   0.87, 0.70, 'Hubbard94 T1'),
    ('Moyer78 area',        'area',            '24h',   0.64, 0.46, 'Hubbard94 T1'),
    ('Moyer78 volume',      'volume',          '24h',   0.73, 0.53, 'Hubbard94 text'),
    ('KerstHoward78 dist',  'distance/length', 'imm',   1.04, 1.10, 'Hubbard94 T1'),
    ('KerstHoward78 area',  'area',            'imm',   0.79, 0.60, 'Hubbard94 T1'),
    ('BradleyVido84 dist',  'distance (3-D)',  '24h',   0.81, 0.60, 'Hubbard94 T1'),
    ('AlgomWolfBergman85',  'area',            'n/a',   0.76, 0.66, 'Hubbard94 T1'),
    ('DaSilvaRM87 s1 dist', 'distance/length', 'imm',   1.05, 0.86, 'Hubbard94 T1'),
    ('DaSilvaRM87 s2 dist', 'distance/length', 'imm',   1.06, 0.72, 'Hubbard94 T1'),
    ('DaSilvaMR87 e1 area', 'area',            'imm',   0.79, 0.63, 'Hubbard94 T1'),
    ('DaSilvaMR87 e2s1',    'area',            'imm',   0.84, 0.60, 'Hubbard94 T1'),
    ('DaSilvaMR87 e2s2',    'area',            'imm',   0.81, 0.64, 'Hubbard94 T1'),
    ('KerstHG87 imm',       'distance/length', 'imm',   1.09, 0.77, 'Hubbard94 T2'),
    ('KerstHG87 delayed',   'distance/length', '1wk',   1.09, 0.66, 'Hubbard94 T2 (text says 24h)'),
    ('Kemp88 2min',         'area',            '2min',  0.82, 0.67, 'Hubbard94 T2'),
    ('Kemp88 90min',        'area',            '90min', 0.82, 0.65, 'Hubbard94 T2'),
    ('Kemp88 1wk',          'area',            '1wk',   0.82, 0.54, 'Hubbard94 T2'),
    ('WiestBell85 meta',    'distance (meta)', 'mixed', 1.08, 0.91, 'Wiest & Bell 1985 Psych Bull 98:457 (via secondary)'),
]
H88 = {'distance': 0.98, 'height': 1.09, 'area': 0.85}           # Hubbard 1988 perception, Table 3
H88_MEM = {  # delay: (distance, height, area)
    'imm': (0.91, 0.97, 0.82), '6h': (0.91, 0.89, 0.72), '12h': (0.94, 0.94, 0.76), '1d': (0.97, 0.95, 0.75),
    '2d': (0.96, 0.94, 0.79), '1wk': (0.87, 0.80, 0.75), '2wk': (0.89, 0.79, 0.74)}
for dl, vals in H88_MEM.items():
    for dim, nm in zip(('distance', 'height', 'area'), vals):
        MEM.append((f'Hubbard88 {dim} {dl}', dim, dl, H88[dim], nm, 'Hubbard94 T3'))

# Mirror test (estimate, then the inverse task). Loudness, cross-study; within-study ratios reach 2 (qualitative).
MIRROR = [
    ('loudness ME 0.60 vs MP 0.70 (Stevens & Greenbaum 1966; Stevens & Guirao 1962)', 0.60, 0.70),
    ('loudness ME 0.60 vs MP 0.81 (Hellman 1981, 1 kHz)', 0.60, 0.81),
    ('regression effect ceiling: MP/ME "factors reaching two or more" (Stevens & Greenbaum 1966)', 1.0, 2.0),
]


def part_b():
    lines = []
    d1 = np.array([np.log(nc) - 2 * np.log(n) for _, _, _, n, nc, _ in MEM])   # product rule, n1 = n2 = n
    d0 = np.array([np.log(nc) - np.log(n) for _, _, _, n, nc, _ in MEM])       # rival R0: no second turn
    passed = np.abs(d1) <= 0.10
    lines.append(f'{"case":24s} {"n":>5s} {"n_c":>5s} {"n^2":>6s} {"delta(n^2)":>10s} {"delta(n)":>9s} pass favours')
    for (lab, dim, dl, n, nc, src), a, z, p in zip(MEM, d1, d0, passed):
        lines.append(f'{lab:24s} {n:5.2f} {nc:5.2f} {n*n:6.3f} {a:+10.3f} {z:+9.3f}  {"Y" if p else "-"}   '
                     f'{"turn(n^2)" if abs(a) < abs(z) else "store(n)"}')
    N = len(MEM); med = float(np.median(np.abs(d1))); frac = passed.mean()
    neg = float((d1 < 0).mean())
    fam_pass = med <= 0.10 and frac >= 2 / 3
    fam_kill = med > 0.20 or (max(neg, 1 - neg) >= 0.8 and med > 0.10)
    verdict = 'PASS' if fam_pass else ('KILL' if fam_kill else 'MIXED, not decided')
    r1 = int((np.abs(d1) < np.abs(d0)).sum())
    lines.append(f'\nN = {N} cases. Product rule n_c = n^2: median |delta| = {med:.3f}, single passes {passed.sum()}/{N} '
                 f'({frac:.0%}), delta < 0 in {neg:.0%}. Family verdict (pre-stated): {verdict}')
    lines.append(f'Rival discrimination: second turn (n^2) closer in {r1}/{N}, stored percept (n) closer in {N - r1}/{N}')

    # secondary, not pre-stated: subsets and a free log-log fit
    imm = np.array([dl in ('imm', '2min', 'n/a') for _, _, dl, *_ in MEM])
    lines.append(f'Secondary (not pre-stated): immediate-delay cases median |delta| {np.median(np.abs(d1[imm])):.3f} '
                 f'({passed[imm].sum()}/{imm.sum()} pass); delayed cases {np.median(np.abs(d1[~imm])):.3f} '
                 f'({passed[~imm].sum()}/{(~imm).sum()} pass)')
    ln_n = np.log([r[3] for r in MEM]); ln_c = np.log([r[4] for r in MEM])
    slope, icpt = np.polyfit(ln_n, ln_c, 1)
    lines.append(f'Secondary: free fit ln n_c = {slope:.2f} ln n {icpt:+.3f}  (turn reading: slope 2, intercept 0; '
                 f'stored: slope 1, intercept 0). Unique n values: {len(set(np.round(ln_n, 4)))}')
    dist = np.array(['dist' in r[1] or 'length' in r[1] for r in MEM])
    lines.append(f'Distance-only cases: {dist.sum()}, median |delta| {np.median(np.abs(d1[dist])):.3f}, '
                 f'pass {passed[dist].sum()}/{dist.sum()}, mean delta {d1[dist].mean():+.3f}')
    # sharp subset (secondary, not pre-stated): where n > 1 the second turn predicts n_c > n (expansion grows);
    # a generic 'memory shrinks' account predicts n_c < n. Where n < 1 both predict n_c < n, so no contrast there.
    up = np.array([r[3] > 1 for r in MEM]); grew = np.array([r[4] > r[3] for r in MEM])
    lines.append(f'Sharp subset n > 1 (secondary): {up.sum()} cases, n_c > n in {int((grew & up).sum())}/{up.sum()}; '
                 f'product rule passes {int((passed & up).sum())}/{up.sum()}. n < 1: {(~up).sum()} cases, '
                 f'product rule passes {int((passed & ~up).sum())}/{(~up).sum()}')
    h88 = np.array([r[0].startswith('Hubbard88') for r in MEM])
    lines.append(f'Dependence note: {h88.sum()}/{N} cases are Hubbard 1988 (7 delays share 3 perception exponents). '
                 f'Without them: median |delta| {np.median(np.abs(d1[~h88])):.3f}, pass {passed[~h88].sum()}/{(~h88).sum()}')
    R_up = (int(up.sum()), int((grew & up).sum()))
    # fold reading of the gap: sigma of the memory turn vs the predicted sigma(n^2)
    lines.append('\nMirror test (perceive, then invert). mu = ln nE - ln nP, pass |mu| <= 0.10; round-trip sigma = sigma(nE/nP):')
    mus = []
    for lab, nE, nP in MIRROR:
        mu = np.log(nE / nP); mus.append(mu)
        rt = (nE / nP) / (1 + nE / nP)
        lines.append(f'  {lab}: mu = {mu:+.3f}  round-trip sigma = {rt:.3f}  {"PASS" if abs(mu) <= 0.10 else "FAIL"}')
    return lines, dict(up=R_up, med=med, frac=frac, neg=neg, verdict=verdict, r1=r1, N=N, slope=slope, mus=mus, d1=d1)


if __name__ == '__main__':
    print(open(os.path.join(HERE, 'p1-preregistration_v1.0_11-09-2026.txt')).read())
    print('=== PART A: proof ===')
    for l in part_a():
        print(l)
    print('\n=== PART B: data ===')
    lines, R = part_b()
    print('\n'.join(lines))
    # self-checks on the arithmetic of a few hand-verifiable cases
    assert abs(np.log(1.10) - 2 * np.log(1.04) - 0.01686) < 1e-4          # Kerst & Howard distance
    assert abs(np.log(0.91) - 2 * np.log(1.08) - (-0.2483)) < 1e-3          # Wiest & Bell
    assert R['N'] == 18 + 21
    assert all(abs(m) > 0.10 for m in R['mus'])                            # mirror test fails in every listed case
    assert R['up'][0] == 13
    print('\nSELF-CHECKS PASS')
