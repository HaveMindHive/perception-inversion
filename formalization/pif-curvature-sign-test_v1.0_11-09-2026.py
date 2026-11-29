"""Curvature-sign test of perceived distance (v1.0, 11-09-2026).
Pre-registered in pif-integration_v1.0_11-09-2026.md section 1 (written before this ran).
  circular  (v6 sphere, d' = cQ tan(D/Q)):  local log-slope >= 1, rising
  hyperbolic (PIF bubble side, cQ tanh(D/Q)): slope <= 1, falling
  two-sided ([1=-1]): slope < 1 near (<20 m), > 1 far (>70 m), Spearman(slope, lnD) > 0, p < .05
Data: ~/HaveMindHive/seeing-q-distance-data_v2.0_10-30-2026.csv (corpus, read-only).
Also re-runs the Holway & Boring 1940 moon points (digitized 10-30 in the corpus) as a sanity check.
"""
import os
import numpy as np, pandas as pd
from scipy.stats import spearmanr, binomtest
from scipy.optimize import minimize_scalar, least_squares

CSV = os.path.expanduser('~/HaveMindHive/seeing-q-distance-data_v2.0_10-30-2026.csv')


def local_slopes():
    df = pd.read_csv(CSV)
    df = df[(df.physical_distance_m > 0) & (df.perceived_distance_m > 0)]
    rows, series = [], []
    for ds, g in df.groupby('dataset_id'):
        g = g.assign(lp=np.log(g.perceived_distance_m)).groupby('physical_distance_m').lp.mean()
        if len(g) < 3:
            continue
        D, lp = g.index.values.astype(float), g.values
        sl = np.diff(lp) / np.diff(np.log(D))
        mid = np.sqrt(D[:-1] * D[1:])
        method = df[df.dataset_id == ds].method.iloc[0]
        env = df[df.dataset_id == ds].environment_type.iloc[0]
        for s_, m_ in zip(sl, mid):
            rows.append(dict(series=ds, method=method, env=env, Dmid=m_, slope=s_))
        series.append(dict(series=ds, method=method, env=env, n=len(D), Dmin=D.min(), Dmax=D.max(),
                           mean_slope=float(np.mean(sl)), overall_slope=float((lp[-1] - lp[0]) / np.log(D[-1] / D[0])),
                           trend=float(sl[-1] - sl[0]) if len(sl) > 1 else np.nan))
    return pd.DataFrame(rows), pd.DataFrame(series)


def fit_far(S):
    """for series reaching >70 m: fit c*Q*tan(D/Q), c*Q*D/(Q-D), c*Q*tanh(D/Q), power; log-space SSE"""
    df = pd.read_csv(CSV)
    out = []
    for ds in S[S.Dmax > 70].series:
        g = df[df.dataset_id == ds].assign(lp=lambda x: np.log(x.perceived_distance_m)).groupby('physical_distance_m').lp.mean()
        D, lp = g.index.values.astype(float), g.values
        res = {}
        for name, f, lo in [('tan', lambda x: np.tan(x), 2 / np.pi), ('fold', lambda x: x / (1 - x), 1.0),
                            ('tanh', lambda x: np.tanh(x), 1e-9)]:
            def sse(lq, f=f):
                Qv = np.exp(lq); pred = np.log(Qv * f(D / Qv))
                return float(np.sum((lp - pred - np.mean(lp - pred)) ** 2))
            lo_q = np.log(D.max() * lo * 1.0001) if name != 'tanh' else np.log(D.min() * 1e-2)
            o = minimize_scalar(sse, bounds=(lo_q, np.log(D.max() * 1e4)), method='bounded')
            best = (o.fun, float(np.exp(o.x)))
            res[name] = best
        n_, lk = np.polyfit(np.log(D), lp, 1)
        res['power'] = (float(np.sum((lp - lk - n_ * np.log(D)) ** 2)), n_)
        out.append(dict(series=ds, n=len(D), Dmax=D.max(), **{f'sse_{k}': v[0] for k, v in res.items()},
                        Q_tan=res['tan'][1], Q_fold=res['fold'][1], Q_tanh=res['tanh'][1], power_n=res['power'][1]))
    return pd.DataFrame(out)


def moon_sanity():
    pts = {'EGB': [(2.4,1.008),(7,0.94),(13,0.87),(17,0.83),(20,0.80),(23,0.65),(27,0.625),(30,0.60),(34,0.50),(50,0.50),(52,0.575),(55,0.52)],
           'AHH': [(2.4,1.00),(7,0.94),(13,0.875),(20,0.79),(26,0.70),(29,0.70),(31,0.715),(50,0.66),(53,0.59),(55,0.58)],
           'LMH': [(2.4,1.02),(5,1.01),(5,0.915),(8.5,0.915),(16,0.90),(17,0.84),(21,0.83),(25,0.78),(28,0.71),(31,0.765),(50,0.80),(53,0.625)]}
    E = np.array([p[0] for v in pts.values() for p in v]); M = np.array([p[1] for v in pts.values() for p in v])
    s = np.sin(np.radians(E))
    rms = lambda p: float(np.sqrt(np.mean((M - p) ** 2)))
    rA = rms(1 / (1 + s))
    rB = minimize_scalar(lambda r: rms(1 / (1 + r * s)), bounds=(0.01, 10), method='bounded').x
    return rA, rB, rms(1 / (1 + rB * s))


if __name__ == '__main__':
    pd.set_option('display.width', 220)
    L, S = local_slopes()
    print(S.to_string(index=False, float_format=lambda v: f'{v:.3g}'))
    N = len(S); n_lt = int((S.mean_slope < 1).sum()); n_gt = int((S.mean_slope > 1).sum())
    rho, p = spearmanr(L.slope, np.log(L.Dmid))
    near = L[L.Dmid < 20].slope; far = L[L.Dmid > 70].slope
    print(f'\nkept series: {N}, local slopes: {len(L)}')
    print(f'series mean slope <1: {n_lt}   >1: {n_gt}')
    print(f'pooled Spearman(slope, lnD) = {rho:.3f}, p = {p:.3g}')
    print(f'median slope near (<20 m): {near.median():.3f} (n={len(near)});  far (>70 m): {far.median():.3f} (n={len(far)})')
    tr = S.trend.dropna(); print(f'within-series trend (last-first slope): rising {int((tr>0).sum())}, falling {int((tr<0).sum())} of {len(tr)}; '
                                 f'sign test p = {binomtest(int((tr>0).sum()), int((tr!=0).sum())).pvalue:.3g}')
    # by method, to expose the method/range confound
    for meth, g in L.groupby('method'):
        print(f'  method {meth:22s} n={len(g):3d} Dmid {g.Dmid.min():8.2f}-{g.Dmid.max():8.1f}  median slope {g.slope.median():.3f}')
    verbal = L[L.method.str.contains('verbal')]
    rv, pv = spearmanr(verbal.slope, np.log(verbal.Dmid))
    print(f'verbal only: Spearman = {rv:.3f}, p = {pv:.3g}, near median {verbal[verbal.Dmid<20].slope.median():.3f}, far median {verbal[verbal.Dmid>70].slope.median():.3f}')

    circ_dead = (n_lt > N / 2) or (rho <= 0)
    hyp_dead = (n_gt > N / 2) or (rho >= 0)
    two_dead = not (near.median() < 1 and far.median() > 1 and rho > 0 and p < 0.05)
    print(f'\nVERDICTS  circular-only: {"DEAD" if circ_dead else "survives"} | hyperbolic-only: {"DEAD" if hyp_dead else "survives"} '
          f'| two-sided: {"DEAD" if two_dead else "survives"}')

    Fz = fit_far(S)
    print('\nfar series (>70 m) shape fits, log-space SSE (level c fitted out):')
    print(Fz.to_string(index=False, float_format=lambda v: f'{v:.3g}'))

    # POST-HOC (not pre-registered): sensitivity without the pictorial/VR Houck series (85 of the slopes)
    Lx = L[~L.series.str.startswith('houck')]; Sx = S[~S.series.str.startswith('houck')]
    rx, px = spearmanr(Lx.slope, np.log(Lx.Dmid))
    print(f'\nPOST-HOC without houck: series {len(Sx)}, mean slope >1: {int((Sx.mean_slope>1).sum())}, Spearman {rx:.3f} p {px:.3g}, '
          f'near median {Lx[Lx.Dmid<20].slope.median():.3f}, far median {Lx[Lx.Dmid>70].slope.median():.3f}')
    print(f'POST-HOC power wins (lowest SSE) in {int((Fz[["sse_tan","sse_fold","sse_tanh"]].min(axis=1) > Fz.sse_power).sum())} of {len(Fz)} far series; '
          f'pole at pi*Q_tan/2 over Dmax: ' + ', '.join(f'{np.pi*q/2/dm:.2f}' for q, dm in zip(Fz.Q_tan, Fz.Dmax)))

    rA, rB, rmsB = moon_sanity()
    print(f'\nmoon sanity: model A RMS {rA:.4f}; model B r = F_horizon = {rB:.3f}, RMS {rmsB:.4f}')
    assert abs(rA - 0.0755) < 5e-4 and abs(rB - 0.847) < 5e-3, 'moon re-run must reproduce the 10-30 numbers'
    assert N >= 10 and len(L) >= 30
    print('SELF-CHECKS PASS')
