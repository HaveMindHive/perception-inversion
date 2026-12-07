"""trackLA: center-twisted partition functions vs the box-doubling number Delta4 on real SU(2) (Wilson heatbath).

Theorem (trackLA md, Thm A): on an n^4 torus, with r_t = Z_t/Z for the 7 nontrivial temporal center twists t in Z2^3,
    Delta4(n) >= 8 p_1(n^4) >= 8 log[ 8 / (1 + sum_{t != 0} r_t^2) ] >= 8 log[ 2/(1 + r_1) ] >= 4 (1 - r_1).
By hypercubic symmetry: 3 single twists share r_1, 3 double twists share r_2, 1 triple twist r_3.
Exact identity used to measure r_t:  log r_t(beta) = N_p Int_0^beta [ <P_s>_t - <P> ] dbeta',  P_s = (1/N_p) sum_p s_p (1/2)tr U_p,
s_p = -1 on the twisted sheet(s): plaquettes in plane (0,i) at x_0 = 0, x_i = 0 (all x_j, x_k).  Z_t = Z = 1 at beta = 0.
Run:  python3 trackLA_twist-vs-delta4_v1.0_11-21-2026.py [workers]      -> writes trackLA_twist-runs_v1.0_11-21-2026.csv
Analyse: python3 trackLA_twist-vs-delta4_v1.0_11-21-2026.py analyze      -> uses trackDB_runs csv for <P> and Delta4
"""
import sys, csv, math, importlib.util, numpy as np
from multiprocessing import Pool
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
s = importlib.util.spec_from_file_location('hb', f'{HERE}/trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py')
hb = importlib.util.module_from_spec(s); s.loader.exec_module(hb)
qmul, qdag, sh = hb.qmul, hb.qdag, hb.sh

BETAS = [0.6, 1.0, 1.4, 1.8, 2.0, 2.2, 2.3, 2.4, 2.5, 2.6]   # subset of the trackDB grid; twist integrand is ~0 below 0.6
DB_BETAS = [round(0.2 * k, 1) for k in range(1, 11)] + [2.1, 2.2, 2.3, 2.4, 2.5, 2.6]   # trackDB grid, for Delta4
SWEEPS = {2: 30000, 4: 20000}
THERM, NBIN = 500, 50
TWISTS = {1: (1,), 2: (1, 2), 3: (1, 2, 3)}      # planes (0,i) carrying a sheet

def signs(L, twist):
    """sgn[mu][nu] = sign array of plaquettes at base x in plane (mu,nu); -1 on the sheet(s)."""
    sg = np.ones((4, 4) + (L,) * 4)
    x = np.indices((L,) * 4)
    for i in TWISTS[twist]:
        m = (x[0] == 0) & (x[i] == 0)
        sg[0, i][m] = -1; sg[i, 0][m] = -1
    return sg

def staple_s(U, mu, sg):
    S = 0
    for nu in range(4):
        if nu == mu: continue
        f = sg[mu, nu][..., None]                                   # plaquette at base x
        b = sh(sg[mu, nu], nu, -1)[..., None]                       # plaquette at base x - nu
        S = S + f * qmul(qmul(sh(U[nu], mu, 1), qdag(sh(U[mu], nu, 1))), qdag(U[nu]))
        d = sh(U[nu], nu, -1)
        S = S + b * qmul(qmul(qdag(sh(d, mu, 1)), qdag(sh(U[mu], nu, -1))), d)
    return S

def heatbath_s(U, beta, rng, par, sg):
    """Kennedy-Pendleton heatbath with weight exp(beta * (1/2) tr(U V)), V = signed staple sum (same as hb.heatbath for sg = 1)."""
    for mu in range(4):
        for p in (0, 1):
            V = staple_s(U, mu, sg)
            k = np.linalg.norm(V, axis=-1)
            tiny = (k < 1e-8).ravel()                   # signed staples can cancel exactly (sheet links at cold start)
            k = np.maximum(k, 1e-8); Vh = V / k[..., None]; Vh.reshape(-1, 4)[tiny] = (1, 0, 0, 0)
            n = k.size; a0 = np.empty(n); kk = (beta * k).ravel()
            todo = np.flatnonzero(~tiny)
            if tiny.any():                              # flat weight: Haar a0, density (2/pi) sqrt(1 - a0^2)
                h = rng.normal(size=(int(tiny.sum()), 4)); a0[tiny] = h[:, 0] / np.linalg.norm(h, axis=1)
            while todo.size:
                r1, r2, r3 = rng.random((3, todo.size))
                lam2 = -(np.log(1 - r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(1 - r3)) / (2 * kk[todo])
                ok = rng.random(todo.size) ** 2 <= 1 - lam2
                a0[todo[ok]] = 1 - 2 * lam2[ok]; todo = todo[~ok]
            a0 = a0.reshape(k.shape)
            v = rng.normal(size=k.shape + (3,)); v /= np.linalg.norm(v, axis=-1, keepdims=True)
            X = np.concatenate([a0[..., None], np.sqrt(1 - a0 ** 2)[..., None] * v], -1)
            new = qmul(X, qdag(Vh))
            m = par == p
            U[mu][m] = new[m]

def plaq_s(U, sg):
    """signed mean plaquette P_s = (1/N_p) sum_p s_p (1/2) tr U_p."""
    s = 0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s += np.mean(sg[mu, nu] * qmul(qmul(U[mu], sh(U[nu], mu, 1)), qmul(qdag(sh(U[mu], nu, 1)), qdag(U[nu])))[..., 0])
    return s / 6

def run(job):
    L, beta, tw = job
    rng = np.random.default_rng([1729, 7, L, tw, int(beta * 100)])
    sg = signs(L, tw)
    U = rng.normal(size=(4,) + (L,) * 4 + (4,)); U /= np.linalg.norm(U, axis=-1, keepdims=True)   # hot (Haar) start
    g = np.indices((L,) * 4).sum(0) % 2
    for _ in range(THERM): heatbath_s(U, beta, rng, g, sg)
    ps = np.empty(SWEEPS[L])
    for i in range(SWEEPS[L]): heatbath_s(U, beta, rng, g, sg); ps[i] = plaq_s(U, sg)
    b = ps.reshape(NBIN, -1).mean(1)
    return L, beta, tw, ps.mean(), b.std(ddof=1) / np.sqrt(NBIN)

def selfcheck():
    """signed staple with all signs +1 must equal hb.staple; sheet count = 3 * L^2 for the triple twist."""
    L = 4; rng = np.random.default_rng(0)
    U = rng.normal(size=(4,) + (L,) * 4 + (4,)); U /= np.linalg.norm(U, axis=-1, keepdims=True)
    assert np.allclose(staple_s(U, 2, np.ones((4, 4) + (L,) * 4)), hb.staple(U, 2))
    sg = signs(L, 3); assert sum((sg[0, i] < 0).sum() for i in (1, 2, 3)) == 3 * L * L
    assert np.isclose(plaq_s(U, np.ones((4, 4) + (L,) * 4)), hb.plaq(U))

def analyze():
    T, R = {}, {}
    for r in csv.DictReader(open(f'{HERE}/trackLA_twist-runs_v1.0_11-21-2026.csv')):
        T[int(r['L']), float(r['beta']), int(r['twist'])] = (float(r['Ps']), float(r['err']))
    try:
        for r in csv.DictReader(open(f'{HERE}/trackDB_runs_v1.0_11-21-2026.csv')):
            R[int(r['L']), float(r['beta'])] = (float(r['P']), float(r['err']))
    except FileNotFoundError: pass
    for L in (2, 4):
        Np = 6 * L ** 4
        print(f"\n== n = {L} ==  beta | r1 r2 r3 (Z_t/Z) | bound 4(1-r1) | bound 8log(2/(1+r1)) | bound 8log(8/(1+S)) | Delta4(n) [trackDB] | ratio")
        xs, cum = [0.0], {1: [0.0], 2: [0.0], 3: [0.0]}
        logr = {}
        for b in BETAS:
            if (L, b) not in R or any((L, b, t) not in T for t in (1, 2, 3)): break
            xs.append(b)
            for t in (1, 2, 3): cum[t].append(T[L, b, t][0] - R[L, b][0])
            w = np.zeros(len(xs))
            for i in range(1, len(xs)): h = xs[i] - xs[i - 1]; w[i - 1] += h / 2; w[i] += h / 2
            logr[b] = {t: Np * float(w @ np.array(cum[t])) for t in (1, 2, 3)}
        D4 = delta4_from(R, L)
        for b, lr in logr.items():
            r1, r2, r3 = (math.exp(lr[t]) for t in (1, 2, 3))
            S = 3 * r1 ** 2 + 3 * r2 ** 2 + r3 ** 2
            b1, b2, b3 = 4 * (1 - r1), 8 * math.log(2 / (1 + r1)), 8 * math.log(8 / (1 + S))
            d = D4.get(b)
            ds = f"{d[0]:.4g} ± {d[1]:.2g}" if d else "pending"
            flag = "" if not d else ("  OK" if d[0] + 2 * d[1] >= b3 else "  VIOLATION")
            print(f"{b:.1f} | {r1:.4f} {r2:.4f} {r3:.4f} | {b1:.3f} | {b2:.3f} | {b3:.3f} | {ds} | {(b3 / d[0] if d and d[0] > 0 else float('nan')):.3f}{flag}")

def delta4_from(R, n):
    """Delta4(n) = 6 (2n)^4 Int_0^beta [<P>_n - <P>_2n], trapezoid, from trackDB rows (same formula as trackDB_analyze)."""
    out, xs, ds, es = {}, [0.0], [0.0], [0.0]
    for b in DB_BETAS:
        if (n, b) not in R: break
        if (2 * n, b) not in R:
            if b > 0.6: break
            R[2 * n, b] = R[n, b]        # strong-coupling fallback: finite-size shift of <P> is O((beta/4)^{2n}) < 1e-5 here
        (p1, e1), (p2, e2) = R[n, b], R[2 * n, b]
        xs.append(b); ds.append(p1 - p2); es.append(math.hypot(e1, e2))
        w = np.zeros(len(xs))
        for i in range(1, len(xs)): h = xs[i] - xs[i - 1]; w[i - 1] += h / 2; w[i] += h / 2
        f = 6 * (2 * n) ** 4
        out[b] = (f * float(w @ np.array(ds)), f * math.sqrt(float((w ** 2) @ np.square(es))))
    return out

if __name__ == "__main__":
    selfcheck()
    if len(sys.argv) > 1 and sys.argv[1] == "analyze":
        analyze(); sys.exit()
    jobs = sorted([(L, b, t) for L in SWEEPS for b in BETAS for t in (1, 2, 3)], key=lambda j: (j[0], -j[1]))   # 2^4 first, informative betas first
    with open(f'{HERE}/trackLA_twist-runs_v1.0_11-21-2026.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['L', 'beta', 'twist', 'Ps', 'err'])
        with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as pool:
            for r in pool.imap_unordered(run, jobs):
                w.writerow(r); f.flush(); print(*r, flush=True)
