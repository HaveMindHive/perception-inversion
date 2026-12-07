"""trackDB: Delta4(n) = 6 (2n)^4 Int_0^beta [<P>_{n^4} - <P>_{(2n)^4}] dbeta' on real SU(2) Wilson heatbath.
Runs every (L, beta) job in parallel, writes rows to trackDB_runs_v1.0_11-21-2026.csv. Analysis: trackDB_analyze."""
import sys, csv, importlib.util, numpy as np
from multiprocessing import Pool
s = importlib.util.spec_from_file_location('hb', 'trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py')
hb = importlib.util.module_from_spec(s); s.loader.exec_module(hb)

BETAS = [round(0.2 * k, 1) for k in range(1, 11)] + [2.1, 2.2, 2.3, 2.4, 2.5, 2.6]
SWEEPS = {2: 200000, 4: 200000, 8: 30000}   # 8^4 has 16x the plaquettes per sweep
THERM, NBIN = 500, 50

def run(job):
    L, beta = job
    rng = np.random.default_rng([1729, L, int(beta * 100)])
    U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
    g = np.indices((L,) * 4).sum(0) % 2
    for _ in range(THERM): hb.heatbath(U, beta, rng, g)
    ps = np.empty(SWEEPS[L])
    for i in range(SWEEPS[L]): hb.heatbath(U, beta, rng, g); ps[i] = hb.plaq(U)
    b = ps.reshape(NBIN, -1).mean(1)
    return L, beta, ps.mean(), b.std(ddof=1) / np.sqrt(NBIN)

if __name__ == "__main__":
    jobs = sorted([(L, b) for L in SWEEPS for b in BETAS], key=lambda j: -SWEEPS[j[0]] * (3 if j[0] == 8 else 1))
    with open('trackDB_runs_v1.0_11-21-2026.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['L', 'beta', 'P', 'err'])
        with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 14) as pool:
            for r in pool.imap_unordered(run, jobs):
                w.writerow(r); f.flush(); print(*r, flush=True)
