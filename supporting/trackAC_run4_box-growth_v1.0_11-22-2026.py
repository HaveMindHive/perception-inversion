"""Track AC run 4 (v1.0, 11-22-2026): box growth of the excess integral at fixed confined coupling, maximal-tree gauge, many paths.
Pre-registration: trackAC_averaged-curvature_v1.0_11-22-2026.md Sec. 0d (written before this script produced any number).

Per path: X = untilted Wilson sample (tree gauge; consecutive paths 20 sweeps apart on one chain), one Brownian path B on the t grid
(B_{t_k} = B_{t_{k-1}} + sqrt(dt) G), y_t = t X + B_t on free links. X is an exact sample of nu_t (posterior), so each tilted chain starts
stationary at X. Per t: K_sub = split-half top variance in the low-momentum tangent subspace (9 functions {1, cos, sin of 2 pi x_j / L}
x 4 directions x generators, tangent at X), K_lb = split-half top variance of the full embedding (runs 1-3 estimator, BBP-limited),
tau_int of the projection on each chosen direction.
Usage: python3 -W ignore this.py su2|u1 L beta npaths nsamp seed [full=1]
"""
import sys, time, importlib.util, numpy as np

_here = __file__.rsplit("/", 1)[0]
_sp = importlib.util.spec_from_file_location("ac", _here + "/trackAC_averaged-curvature_v1.0_11-22-2026.py")
ac = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(ac)
hb, qmul, qdag, sh = ac.hb, ac.qmul, ac.qdag, ac.sh

TS = [0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
E = np.eye(4)[1:]                                                    # unit imaginary quaternions (left generators)


def tau_int(x):
    """Sokal-window integrated autocorrelation time in units of samples."""
    x = x - x.mean(); n = len(x); f = np.fft.rfft(x, 2 * n); c = np.fft.irfft(f * np.conj(f))[:n]; c /= c[0]
    tau = 0.5
    for w in range(1, n):
        tau += c[w]
        if w >= 6 * tau: break
    return tau


def split_sub(P, G):
    """P (n, m) projections on un-normalised directions with Gram G (may be singular: tree-masked modes coincide);
    whiten on range(G), top eigvec of the half-A covariance, unbiased variance of that fixed unit direction on half B."""
    g, V = np.linalg.eigh(G); k = g > 1e-8 * g.max(); W = V[:, k] / np.sqrt(g[k])
    Pw = P @ W; n = len(Pw); A, B = Pw[: n // 2], Pw[n // 2:]
    c = np.linalg.eigh(np.cov(A.T))[1][:, -1]
    return float(np.var(B @ c, ddof=1)), Pw @ c


def split_full(S):
    n = len(S); A, B = S[: n // 2], S[n // 2:]
    _, _, vt = np.linalg.svd(A - A.mean(0), full_matrices=False); v = vt[0]
    return float(np.var(B @ v, ddof=1)), S @ v


def polyakov(U):
    """max over directions of |volume average of (1/2) Tr prod of links along mu|."""
    out = []
    for mu in range(4):
        P = U[mu].copy()
        for s in range(1, U.shape[1]): P = qmul(P, sh(U[mu], mu, s))
        out.append(abs(P[..., 0].mean()))
    return max(out)


def main():
    mode, L, beta, npaths, nsamp, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    full = len(sys.argv) < 8 or sys.argv[7] == "1"
    rng = np.random.default_rng(seed); su2 = mode == "su2"
    free = ac.tree_mask(L); par = np.indices((L,) * 4).sum(0) % 2
    co = np.indices((L,) * 4)
    F = [np.ones((L,) * 4)] + [f(2 * np.pi * co[j] / L) for j in range(4) for f in (np.cos, np.sin)]
    F = np.array(F)                                                  # (9, L^4)
    Gb = [np.einsum("ixyzw,jxyzw->ij", F * free[mu], F) for mu in range(4)]
    ng = 3 if su2 else 1
    G = __import__('scipy.linalg').linalg.block_diag(*[Gb[mu] for mu in range(4) for a in range(ng)])   # block order (mu, a), 9 functions each
    print(f"# run4 {mode} L={L} beta={beta} npaths={npaths} nsamp={nsamp} seed={seed} full={int(full)} ts={TS}", flush=True)
    t0 = time.time()
    if su2:
        U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
        upd = lambda U, Y: ac.heatbath_tilt(U, beta, Y, rng, par, free)
        Z = np.zeros_like(U)
    else:
        U = np.zeros((4,) + (L,) * 4); Z = np.zeros(U.shape, dtype=complex)
        upd = lambda U, Y: ac.u1_sweep(U, beta, Y, rng, par, free=free)
    for _ in range(200): upd(U, Z)
    for p in range(npaths):
        if p: [upd(U, Z) for _ in range(20)]
        X = U.copy()
        if su2:
            obs = f"P={hb.plaq(X):.4f} poly={polyakov(X):.4f}"
            tang = np.stack([qmul(e, X) for e in E])                 # (3, 4, L^4, 4)
            feat = lambda V: np.einsum("amxyzwk,mxyzwk->maxyzw", tang, V).reshape(4 * 3, -1)
            emb = lambda V: V.ravel()
        else:
            obs = f"cos={np.mean([np.cos(X[mu] + np.angle(ac.u1_staple_phase(X, mu))).mean() for mu in range(4)]):.4f}"
            feat = lambda V: np.sin(V - X).reshape(4, -1)
            emb = lambda V: np.concatenate([np.cos(V).ravel(), np.sin(V).ravel()])
        print(f"path {p} {obs}  [{time.time()-t0:.0f}s]", flush=True)
        Bt = np.zeros(X.shape if su2 else X.shape, dtype=float if su2 else complex); tprev = 0.0
        for t in TS:
            dt = t - tprev; tprev = t
            Bt = Bt + np.sqrt(dt) * (rng.normal(size=X.shape) if su2 else rng.normal(size=X.shape) + 1j * rng.normal(size=X.shape))
            Y = t * X + Bt if su2 else t * np.exp(1j * X) + Bt
            Y[~free] = 0
            Ut = X.copy()
            for _ in range(10): upd(Ut, Y)
            Pf = np.empty((nsamp, G.shape[0]))
            S = np.empty((nsamp, X.size * (1 if su2 else 2)), dtype=np.float32) if full else None
            for s in range(nsamp):
                upd(Ut, Y); upd(Ut, Y)
                g = feat(Ut)                                        # (blocks, L^4)
                Pf[s] = (g @ F.reshape(9, -1).T).ravel()
                if full: S[s] = emb(Ut)
            ks, ser = split_sub(Pf, G)
            line = f"  t={t:5.2f} K_sub={ks:.4f} tau_sub={tau_int(ser):.1f}"
            if full:
                kl, ser2 = split_full(S.astype(np.float64) if S.shape[1] < 400000 else S)
                line += f" K_lb={kl:.4f} tau_lb={tau_int(ser2):.1f}"
            print(line + f"  [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
