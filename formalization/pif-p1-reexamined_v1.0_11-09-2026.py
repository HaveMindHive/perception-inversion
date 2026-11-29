"""P1 re-examined under tUrUq's reading: hyperbolic turns (v1.0, 11-09-2026).

His words (round 3): "dead is maybe you not percieving my interpretation correctly. lets see what we are
calling dead i think hyperbolic turns in a tetrahelical representation like my shadow helix."

PRE-STATED CRITERIA (fixed in this header before the first run; printed at run start):
  H1 [algebra]  The power law d' = k D^n is exactly a hyperbolic turn (squeeze) of the log-log plane,
                its exponent is a fold value n = F(sigma) = e^(2 phi), composition adds rapidities (tanh law),
                inversion is n -> 1/n, and it is the Q -> infinity limit of every finite-Q hyperbolic form
                below. Dead if any sympy identity fails.
  H2 [data, 2 params each]  Hyperbolic-turn form (power) vs the single-sphere charts used in P1
                (tan, fold pole, tanh; each level + Q). Pooled over the primary set. Hyperbolic reading
                is data-consistent if power beats EACH by pooled dAIC >= 10. (Not fresh: power already won
                8/8 far series on 11-09; the extension to all series is new.)
  H3 [data, finite Q]  Finite-Q hyperbolic turns, 3 params each (level, n, Q):
                HT-a perceived is the infinite chart:   ln d' = a + n ln(D/(Q-D))
                HT-b physical is the chart (bubble):    d' = e^a D^n / (1 + e^a D^n / Q)
                HT-c both sides finite, turn in chart:  F(d'/Q) = e^a Q^(n-1) F(D/Q)^n   (primary; "held together")
                Q is SEEN only if HT-c beats power by pooled dAIC >= 2 after the +1 parameter per series,
                AND beats the generic 3-param log-quadratic (equal count) by dAIC >= 2.
                Otherwise: Q not reached by these data; P1 changes meaning to "perception = hyperbolic
                turn with exponent n", no Q. HT-a/HT-b are reported, polarity is his call.
  Primary set: every corpus series with >= 4 distinct distances (3 params need >= 1 residual dof).
  Error model: one common Gaussian sigma in log space across series (same averaging as the 11-09 test).
"""
import os
import numpy as np, pandas as pd, sympy as sp
from scipy.optimize import least_squares, minimize_scalar

CSV = os.path.expanduser('~/HaveMindHive/seeing-q-distance-data_v2.0_10-30-2026.csv')


# ---------------- H1: algebra ----------------
def algebra():
    D, k, n, n1, n2, Q, s, eta, a, x = sp.symbols('D k n n1 n2 Q sigma eta a x', positive=True)
    X, Y, phi = sp.symbols('X Y phi', real=True)
    # power law in log-log: Y = n X + ln k. Squeeze about the diagonal fixed point X0 with null axes through it.
    X0 = sp.log(k) / (1 - n)
    # squeeze (u,v) -> (e^phi u, e^-phi v) with u = X - X0, v = Y - X0 sends the identity line v = u to v = e^(-2phi) u
    assert sp.simplify(sp.exp(-2 * phi).subs(phi, -sp.log(n) / 2) - n) == 0
    assert sp.simplify((n * X + sp.log(k)) - X0 - n * (X - X0)) == 0       # power law = line of slope n through (X0,X0)
    # exponent is a fold value: n = sigma/(1-sigma) with sigma = n/(1+n); mirror sigma -> 1-sigma is n -> 1/n
    sg = n / (1 + n)
    assert sp.simplify(sg / (1 - sg) - n) == 0 and sp.simplify((1 - sg) / sg - 1 / n) == 0
    # fold line is e^(2 eta) with tanh(eta) = 2 sigma - 1 (fixed points sigma = 0, 1 <-> tanh = -1, +1)
    sig_eta = (1 + sp.tanh(eta)) / 2
    assert sp.simplify((sig_eta / (1 - sig_eta)).rewrite(sp.exp) - sp.exp(2 * eta)) == 0
    # composition of power laws multiplies exponents = adds rapidities = tanh velocity addition
    v = lambda m: (m - 1) / (m + 1)
    assert sp.simplify(v(n1 * n2) - (v(n1) + v(n2)) / (1 + v(n1) * v(n2))) == 0
    assert sp.simplify((k * (k * D ** n) ** n) - k ** (1 + n) * D ** (n ** 2)) == 0
    # inverse of a power law is a power law with 1/n (perceived <-> physical swap = mirror)
    dp = sp.symbols('dp', positive=True)
    assert sp.simplify(((dp / k) ** (1 / n)).subs(dp, k * D ** n) - D) == 0
    # pair pencil on the axis: F_AB = |XA|^2/|XB|^2 = F(x)^2, so a turn on F_AB is a turn on F (exponent kept, level sqrt)
    FAB = x ** 2 / (Q - x) ** 2
    assert sp.simplify(FAB - (x / (Q - x)) ** 2) == 0
    # a Moebius hyperbolic turn fixing both observers multiplies F_AB by lambda^2: exponent stays 1, only level moves
    lam = sp.symbols('lam', positive=True)
    z = x / (x - Q)  # (X-A)/(X-B) with A=0, B=Q
    assert sp.simplify(sp.Abs(lam * z) ** 2 / sp.Abs(z) ** 2 - lam ** 2) == 0
    # finite-Q forms collapse to the power law as Q -> infinity
    ht_a = sp.exp(a) * Q ** n * (D / (Q - D)) ** n            # level written so the limit is e^a D^n
    ht_b = sp.exp(a) * D ** n / (1 + sp.exp(a) * D ** n / Q)
    G = sp.exp(a) * Q ** (n - 1) * (D / (Q - D)) ** n
    ht_c = Q * G / (1 + G)
    for f in (ht_a, ht_b, ht_c):
        assert sp.simplify(sp.limit(f, Q, sp.oo) - sp.exp(a) * D ** n) == 0
    # local log-slope of HT-c: s = n (1+F)/(1+F')  (F = D/(Q-D), F' = d'/(Q-d'))
    Ff = D / (Q - D); dpc = ht_c; Fp = dpc / (Q - dpc)
    slope = sp.diff(sp.log(dpc), D) * D
    chk = [(slope - n * (1 + Ff) / (1 + Fp)).subs({D: dv, Q: 10, n: nv, a: av}).evalf()
           for dv, nv, av in [(1, sp.Rational(6, 5), 0), (3, sp.Rational(4, 5), sp.Rational(1, 3)), (7, 2, -1)]]
    assert all(abs(c) < 1e-20 for c in chk)
    return True


# ---------------- data ----------------
def series():
    df = pd.read_csv(CSV)
    df = df[(df.physical_distance_m > 0) & (df.perceived_distance_m > 0)]
    out = {}
    for ds, g in df.groupby('dataset_id'):
        m = g.assign(lp=np.log(g.perceived_distance_m)).groupby('physical_distance_m').lp.mean()
        if len(m) >= 3:
            out[ds] = (m.index.values.astype(float), m.values, g.method.iloc[0])
    return out


def sse_level(pred_shape, lp):
    r = lp - pred_shape
    return float(np.sum((r - r.mean()) ** 2))


def fit_power(D, lp):
    n, a = np.polyfit(np.log(D), lp, 1)
    return float(np.sum((lp - a - n * np.log(D)) ** 2)), n, a


def fit_pole(D, lp, f, lo):
    o = minimize_scalar(lambda lq: sse_level(np.log(np.exp(lq) * f(D / np.exp(lq))), lp),
                        bounds=(np.log(D.max() * lo), np.log(D.max() * 1e5)), method='bounded')
    return o.fun, float(np.exp(o.x))


def fit_logquad(D, lp):
    L = np.log(D) - np.log(D).mean()
    c = np.polyfit(L, lp, 2)
    return float(np.sum((lp - np.polyval(c, L)) ** 2)), c[0]


def ht_pred(kind, p, D, Q):
    a, n = p
    if kind == 'a':
        return a + n * np.log(Q) + n * np.log(D / (Q - D))
    if kind == 'b':
        g = a + n * np.log(D)
        return g - np.logaddexp(0, g - np.log(Q))
    lg = a + (n - 1) * np.log(Q) + n * np.log(D / (Q - D))   # c
    return np.log(Q) + lg - np.logaddexp(0, lg)


def fit_ht(kind, D, lp, p0):
    best = (np.inf, None, None)
    lo = D.max() * 1.0005 if kind != 'b' else D.max() * 1e-3
    for Q in np.exp(np.linspace(np.log(lo), np.log(D.max() * 1e5), 160)):
        r = least_squares(lambda p: ht_pred(kind, p, D, Q) - lp, p0, method='lm')
        s = float(np.sum(r.fun ** 2))
        if s < best[0]:
            best = (s, Q, r.x)
    return best


def pooled(sse_list, N, k_total):
    S = sum(sse_list)
    return N * np.log(S / N) + 2 * k_total, N * np.log(S / N) + np.log(N) * k_total


if __name__ == '__main__':
    print('PRE-STATED' + __doc__.split('PRE-STATED')[1])
    assert algebra(); print('H1 algebra: all sympy identities hold -> power law IS the hyperbolic-turn form [checked]')

    S = series()
    rows = []
    for ds, (D, lp, meth) in S.items():
        sp_, n, a = fit_power(D, lp)
        r = dict(series=ds, method=meth.split(' (')[0], m=len(D), Dmax=D.max(), n=n,
                 sigma=n / (1 + n), v=(n - 1) / (n + 1), Dstar=np.exp(a / (1 - n)) if abs(1 - n) > 1e-3 else np.nan,
                 power=sp_, tan=fit_pole(D, lp, np.tan, 2 / np.pi * 1.0001)[0],
                 fold=fit_pole(D, lp, lambda x: x / (1 - x), 1.0001)[0],
                 tanh=fit_pole(D, lp, np.tanh, 1e-6)[0])
        if len(D) >= 4:
            r['logquad'], r['quad_b'] = fit_logquad(D, lp)
            for kd in 'abc':
                s_, Q_, p_ = fit_ht(kd, D, lp, np.array([a, n]))
                r[f'ht_{kd}'] = min(s_, sp_); r[f'Q_{kd}'] = Q_ if s_ < sp_ - 1e-12 else np.inf
                r[f'n_{kd}'] = p_[1]
                assert s_ <= sp_ + 1e-6 or Q_ > D.max() * 1e4, f'nesting broke: {ds} {kd}'
        rows.append(r)
    T = pd.DataFrame(rows)
    pd.set_option('display.width', 250)

    # reproduce 11-09 numbers
    old = {'ciucurel2026_vista': 0.00429, 'daum2009_exp3_field_upright': 0.00447, 'daum2009_exp1_plane_prone': 0.00782}
    for kk, vv in old.items():
        assert abs(T.set_index('series').loc[kk, 'power'] - vv) < 5e-5, kk
    assert len(T) == 25

    print('\nPer series: exponent n as fold value (sigma = n/(1+n), v = tanh(phi) = (n-1)/(n+1)), D* = pivot where d\' = D')
    print(T[['series', 'method', 'm', 'Dmax', 'n', 'sigma', 'v', 'Dstar']].to_string(index=False, float_format=lambda z: f'{z:.4g}'))
    for meth, g in T.groupby('method'):
        print(f'  {meth:16s} series {len(g):2d}  median n {g.n.median():.3f}  median sigma {g.sigma.median():.4f}')

    P = T[T.m >= 4].copy(); N = int(P.m.sum()); ns = len(P)
    print(f'\nPRIMARY SET: {ns} series with >= 4 distances, N = {N} points')
    A = {}
    for col, kper in [('power', 2), ('tan', 2), ('fold', 2), ('tanh', 2), ('logquad', 3), ('ht_a', 3), ('ht_b', 3), ('ht_c', 3)]:
        A[col] = pooled(P[col], N, kper * ns)
        print(f'  {col:8s} SSE {P[col].sum():.5f}  AIC {A[col][0]:8.2f}  BIC {A[col][1]:8.2f}')

    d2 = {c: A[c][0] - A['power'][0] for c in ('tan', 'fold', 'tanh')}
    H2 = all(v >= 10 for v in d2.values())
    print('\nH2 dAIC (chart - power), equal 2 params: ' + ', '.join(f'{c} {v:+.1f}' for c, v in d2.items()) +
          f'  -> {"PASS: hyperbolic-turn form beats every single-sphere chart" if H2 else "FAIL"}')
    print(f'   power wins per series (lowest SSE of 4): {int((P[["tan","fold","tanh"]].min(axis=1) > P.power).sum())} of {ns}')

    dQ = A['power'][0] - A['ht_c'][0]; dQB = A['power'][1] - A['ht_c'][1]; dLQ = A['logquad'][0] - A['ht_c'][0]
    H3 = dQ >= 2 and dLQ >= 2
    print(f'\nH3 HT-c vs power (AIC gain for finite Q, +{ns} params): {dQ:+.2f}  (BIC {dQB:+.2f});  HT-c vs log-quadratic (equal 3): {dLQ:+.2f}')
    for kd in 'ab':
        print(f'   HT-{kd} vs power: AIC {A["power"][0]-A[f"ht_{kd}"][0]:+.2f}  vs logquad {A["logquad"][0]-A[f"ht_{kd}"][0]:+.2f}')
    print(f'   logquad vs power: AIC {A["power"][0]-A["logquad"][0]:+.2f};  log-quadratic curvature b < 0 in {int((P.quad_b<0).sum())} of {ns}')
    print(f'   finite Q chosen (HT-c) in {int(np.isfinite(P.Q_c).sum())} of {ns}; Q/Dmax where finite: ' +
          ', '.join(f'{q/d:.3g}' for q, d in zip(P.Q_c, P.Dmax) if np.isfinite(q)))
    print(f'   -> H3 {"PASS: Q seen" if H3 else "FAIL: Q not reached by these data (P1 changes meaning: exponent only)"}')

    Px = P[~P.series.str.startswith('houck')]; Nx = int(Px.m.sum())
    ax = {c: pooled(Px[c], Nx, (2 if c == 'power' else 3) * len(Px))[0] for c in ('power', 'logquad', 'ht_a', 'ht_b', 'ht_c')}
    print(f'\nSENSITIVITY (not pre-stated) without pictorial houck: {len(Px)} series, N={Nx}: ' +
          ', '.join(f'{c} gain over power {ax["power"]-ax[c]:+.2f}' for c in ('logquad', 'ht_a', 'ht_b', 'ht_c')))
    print('SELF-CHECKS PASS')
