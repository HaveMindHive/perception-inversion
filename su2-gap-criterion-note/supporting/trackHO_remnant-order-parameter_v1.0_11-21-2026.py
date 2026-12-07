"""trackHO: Coulomb-gauge remnant-symmetry order parameter Q on the 4^4 box vs the Delta4(4) switch-on (trackDB).
Pre-registration is in trackHO_hidden-observer-gauge-frame_v1.0_11-21-2026.md Sec. 7 (fixed before this ran).

Per time slice, Los Alamos gauge fixing to a local minimum of sum_{x,i} (1 - (1/2) tr U_i(x,t)) (lattice Coulomb gauge),
leaving the remnant g(t): U_0(x,t) -> g(t) U_0(x,t) g(t+1)^dag.  Order parameter (Greensite-Olejnik-Zwanziger 2004):
  Q = mean_t |mean_x U_0(x,t)|^2 = (1/2) tr(U~_0 U~_0^dag),  U~_0(t) = L^-3 sum_x U_0(x,t).
Also: equal-time time-link correlator G(R) = <(1/2) tr U_0(x,t) U_0^dag(x+R i,t)>, R = 1, 2, and the Polyakov loop.
Run:  python3 trackHO_remnant-order-parameter_v1.0_11-21-2026.py [workers]   -> csv + table on stdout.
"""
import sys, os, csv, importlib.util, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('hb', f'{HERE}/trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py')
hb = importlib.util.module_from_spec(s); s.loader.exec_module(hb)
qmul, qdag, sh = hb.qmul, hb.qdag, hb.sh

L = 4
BETAS = [1.6, 1.8, 2.0, 2.2, 2.3, 2.4, 2.5, 2.6]
THERM, NMEAS, GAP = 300, 150, 10
ID = np.array([1.0, 0, 0, 0])

def gauge_transform(U, g):
    """U_mu(x) -> g(x) U_mu(x) g(x+mu)^dag on every link (keeps the configuration on its gauge orbit)."""
    return np.stack([qmul(qmul(g, U[mu]), qdag(sh(g, mu, 1))) for mu in range(4)])

def coulomb_K(U):
    """K(x) = sum_{i=1..3} [U_i(x) + U_i(x-i)^dag]; the slice functional sum_i Re U_i is Re(g K) under g at x."""
    return sum(U[i] + qdag(sh(U[i], i, -1)) for i in (1, 2, 3))

def coulomb_fix(U, par3, tol=1e-9, maxit=5000):
    """Los Alamos checkerboard sweeps, all time slices at once. Returns (U, residual, iterations)."""
    U = U.copy()
    for it in range(1, maxit + 1):
        for p in (0, 1):
            K = coulomb_K(U)
            g = qdag(K) / np.linalg.norm(K, axis=-1, keepdims=True)     # maximises Re(g K) at every site
            g = np.where((par3 == p)[..., None], g, ID)                  # one spatial parity at a time: exact update
            U = gauge_transform(U, g)
        res = np.abs(coulomb_K(U)[..., 1:]).max()                        # Coulomb condition: vector part of K = 0
        if res < tol: break
    return U, res, it

def measure(U):
    """Q, G(1), G(2), Polyakov loop from a Coulomb-fixed configuration."""
    U0 = U[0]
    Ut = U0.mean(axis=(1, 2, 3))                                         # (L, 4): U~_0(t)
    Q = float((Ut ** 2).sum(-1).mean())
    G1 = float(np.mean([(U0 * sh(U0, i, 1)).sum(-1).mean() for i in (1, 2, 3)]))
    G2 = float(np.mean([(U0 * sh(U0, i, 2)).sum(-1).mean() for i in (1, 2, 3)]))
    P = U0[0]
    for t in range(1, L): P = qmul(P, U0[t])
    return Q, G1, G2, float(P[..., 0].mean())

def run(beta):
    rng = np.random.default_rng([1729, 7, int(beta * 100)])
    g4 = np.indices((L,) * 4).sum(0) % 2
    par3 = np.indices((L,) * 4)[1:].sum(0) % 2
    U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
    for _ in range(THERM): hb.heatbath(U, beta, rng, g4)
    rows = []
    for _ in range(NMEAS):
        for _ in range(GAP): hb.heatbath(U, beta, rng, g4)
        p_before = hb.plaq(U)
        V, res, it = coulomb_fix(U, par3)
        assert abs(hb.plaq(V) - p_before) < 1e-10, "gauge fixing changed a gauge-invariant observable"
        assert res < 1e-6, f"Coulomb residual {res} not converged after {it} sweeps"
        rows.append((*measure(V), res, it))
    a = np.array(rows)
    m, e = a.mean(0), a.std(0, ddof=1) / np.sqrt(NMEAS)                   # measurements 10 sweeps apart: errors are naive
    return beta, m, e

if __name__ == "__main__":
    out = f'{HERE}/trackHO_remnant-runs_v1.0_11-21-2026.csv'
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else len(BETAS)) as pool, open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['beta', 'Q', 'Qerr', 'G1', 'G1err', 'G2', 'G2err', 'Ploop', 'Perr', 'res', 'gf_sweeps'])
        res = sorted(pool.imap_unordered(run, BETAS))
        print(f"L = {L}, {NMEAS} configs x {GAP} sweeps after {THERM} therm.  1/L^3 = {1/L**3:.4f}")
        print("beta |    Q         | Q - 1/L^3 |  G(1)        |  G(2)        | Polyakov     | gf sweeps")
        for beta, m, e in res:
            w.writerow([beta, m[0], e[0], m[1], e[1], m[2], e[2], m[3], e[3], m[4], m[5]])
            print(f"{beta:.1f}  | {m[0]:.4f}±{e[0]:.4f} | {m[0]-1/L**3:+.4f}  | {m[1]:.4f}±{e[1]:.4f} | {m[2]:.4f}±{e[2]:.4f} "
                  f"| {m[3]:+.4f}±{e[3]:.4f} | {m[5]:.0f}")
    b = np.array([r[0] for r in res]); Q = np.array([r[1][0] for r in res])
    slope = np.diff(Q) / np.diff(b); mid = (b[1:] + b[:-1]) / 2
    print("\ndQ/dbeta at midpoints:", " ".join(f"{x:.2f}:{y:+.3f}" for x, y in zip(mid, slope)))
    k = int(np.argmax(slope))
    verdict = "FAIL (remnant order parameter switches on with Delta4(4))" if mid[k] in (2.25, 2.35) else "PASS (no switch-on at the Delta4(4) band)"
    print(f"largest slope at beta = {mid[k]:.2f}  ->  pre-registered check C2: {verdict}")
