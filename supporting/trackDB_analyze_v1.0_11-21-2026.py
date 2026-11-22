"""trackDB analysis: Delta4(n, beta) by trapezoid from beta = 0, errors propagated; checks from trackDB_preregistration."""
import csv, math
import numpy as np
R = {}
for r in csv.DictReader(open('trackDB_runs_v1.0_11-21-2026.csv')):
    R[int(r['L']), float(r['beta'])] = (float(r['P']), float(r['err']))
BETAS = sorted({b for _, b in R})
M0 = {2.2: 1.44, 2.3: 1.216, 2.4: 0.936, 2.5: 0.70}

def delta4(n):
    """cumulative Delta4 at each beta: 6 (2n)^4 * trapezoid of dP from 0 (dP(0) = 0)"""
    out, xs, ds, es = {}, [0.0], [0.0], [0.0]
    for b in BETAS:
        if (n, b) not in R or (2 * n, b) not in R: break
        (p1, e1), (p2, e2) = R[n, b], R[2 * n, b]
        xs.append(b); ds.append(p1 - p2); es.append(math.hypot(e1, e2))
        w = np.zeros(len(xs))                       # trapezoid weights
        for i in range(1, len(xs)): h = xs[i] - xs[i - 1]; w[i - 1] += h / 2; w[i] += h / 2
        f = 6 * (2 * n) ** 4
        out[b] = (f * float(w @ ds), f * math.sqrt(float((w ** 2) @ np.square(es))), p1 - p2, math.hypot(e1, e2))
    return out

D = {n: delta4(n) for n in (2, 4)}
print("beta | dP(2v4) | Delta4(2) | dP(4v8) | Delta4(4) | m_eff | a m0 | D4(4)/D4(2)^2")
c1 = c2 = True; c3 = []
for b in BETAS:
    a, c = D[2].get(b), D[4].get(b)
    if not a: continue
    row = f"{b:.1f} | {a[2]:+.2e}({a[3]:.0e}) | {a[0]:.4g} ± {a[1]:.2g}"
    if a[0] < -2 * a[1]: c1 = False
    if c:
        row += f" | {c[2]:+.2e}({c[3]:.0e}) | {c[0]:.4g} ± {c[1]:.2g}"
        if c[0] < -2 * c[1]: c1 = False
        if a[0] > 2 * a[1] and c[0] > 2 * c[1]:
            if not c[0] < a[0]: c2 = False
            m = math.log(a[0] * 8 / c[0]) / 2
            row += f" | {m:.3f} | {M0.get(b, '-')} | {c[0] / a[0] ** 2:.3g}"
            if b in M0: c3.append((b, m, 0.5 <= m / M0[b] <= 2))
    print(row)
print(f"\n1 sign (>= -2 sigma): {'PASS' if c1 else 'FAIL'}")
print(f"2 shrinks with box:   {'PASS' if c2 else 'FAIL'}")
print("3 m_eff within x2 of a m0 at 2.2-2.5:", c3 if c3 else "not resolved", "->",
      ('PASS' if c3 and all(x[2] for x in c3) else 'FAIL' if c3 else 'n/a'))
