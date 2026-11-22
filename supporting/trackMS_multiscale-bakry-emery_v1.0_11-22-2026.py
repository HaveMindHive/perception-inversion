"""Track MS: two-scale (fine-given-coarse) quotient Bakry-Emery proxy, 4D lattice SU(2), Wilson action.
Pre-registration and predictions: trackMS_multiscale-bakry-emery_v1.0_11-22-2026.md Sec. 0 (written before running).

Coarse map (straight-path decimation): V_mu(X) = U_mu(2X) U_mu(2X+mu).  Fibers are totally geodesic in
M = SU(2)^links (the M-geodesic (e^{t x1} U1, e^{-t Ad(U1^-1) x1} U2) keeps U1 U2 fixed), the coarea factor is
constant (d pi d pi^T = 2 I), so the conditional measure on a fiber is e^{-beta S} x induced Haar volume.
Tensor (SZZ units, Ric_SU(2) = 1), on H_fine = (im D + im dpi^T)^perp:
  K_fine = [Ric_M - Sec(W) + QA + beta Hess S - (1/2) Hess log det D^T D]|_{H_fine},  W = im D + im dpi^T,
  Sec(W)(X,X) = sum_j K_M(X, w_j) over an ON basis of W (vertical + fiber-normal sectional curvatures; Gauss eq.).
QA = full-quotient O'Neill term (upper bound for the fiber-quotient one) => K_fine is an optimistic proxy.
Usage: python3 -W ignore this.py L nconf beta,beta,...
"""
import sys, time, importlib.util, numpy as np

_here = __file__.rsplit("/", 1)[0]
_sp = importlib.util.spec_from_file_location("cv", _here + "/trackCV_orbit-curvature_v1.0_11-21-2026.py")
cv = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(cv)
hb = cv.hb


def decimation_jacobian(Uf, L):
    """d pi as a (3 nC x 3 nL) matrix: d(U1 U2) = (x1 + Ad(U1) x2) U1 U2."""
    V = L ** 4; nL = 4 * V; Lc = L // 2
    co = np.array(np.unravel_index(np.arange(Lc ** 4), (Lc,) * 4)).T * 2          # even sites
    site = lambda c: np.ravel_multi_index(tuple((c % L).T), (L,) * 4)
    rows = []
    for mu in range(4):
        e1 = mu * V + site(co); e2 = mu * V + site(co + np.eye(4, dtype=int)[mu])
        rows.append((e1, e2))
    nC = 4 * Lc ** 4
    J = np.zeros((nC, 3, nL, 3)); I3 = np.eye(3); c = 0
    for e1, e2 in rows:
        idx = np.arange(c, c + len(e1))
        J[idx, :, e1, :] = I3
        J[idx, :, e2, :] = cv.rot(Uf[e1])
        c += len(e1)
    return J.reshape(3 * nC, 3 * nL)


def sec_sum(Pw, nL):
    """Quadratic form sum_j K_M(X, w_j) for the product of unit S^3's: per link tr(P_ee) I - P_ee (Euclidean units)."""
    Pb = cv.blocks(Pw, nL); e = np.arange(nL); dg = Pb[e, e]
    C = np.zeros((nL, 3, nL, 3))
    C[e, :, e, :] = np.trace(dg, axis1=1, axis2=2)[:, None, None] * np.eye(3) - dg
    return C.reshape(3 * nL, 3 * nL)


def two_scale(Uf, beta, L, P, src, tgt, V):
    q = cv.quotient_terms(Uf, src, tgt, V); nL = len(Uf); n3 = 3 * nL
    Jp = decimation_jacobian(Uf, L)
    assert np.allclose(Jp @ Jp.T, 2 * np.eye(Jp.shape[0]), atol=1e-9)        # coarea factor constant
    Q = np.hstack([q['D'], Jp.T]); U, s, _ = np.linalg.svd(Q, full_matrices=False)
    U = U[:, s > 1e-8 * s[0]]; Pw = U @ U.T
    w, v = np.linalg.eigh(np.eye(n3) - Pw); Bf = v[:, w > 0.5]                 # H_fine basis
    HV = beta * cv.hess_S(Uf, P)
    base = 2 * np.eye(n3) + HV - 0.5 * q['HLD']
    r = lambda K, B: np.linalg.eigvalsh(B.T @ K @ B)[0] / 2
    Kfine = base - sec_sum(Pw, nL) + q['QA']
    Bh = cv.horiz_basis(q['PH'])
    KBFP = base - q['CV'] + q['QA']
    wv, vv = np.linalg.eigh(Bh.T @ KBFP @ Bh); x = Bh @ vv[:, 0]; x /= np.linalg.norm(x)
    xe = x.reshape(nL, 3); neff = 1.0 / (np.sum(xe ** 2, 1) ** 2).sum()
    fine_frac = float(np.linalg.norm(Bf.T @ x) ** 2)
    return dict(BFP=wv[0] / 2, fine=r(Kfine, Bf), fine_noQ=r(base - sec_sum(Pw, nL), Bf),
                ricfine=r(2 * np.eye(n3) - sec_sum(Pw, nL) + q['QA'], Bf), neff=neff, ffrac=fine_frac,
                dimH=Bh.shape[1], dimF=Bf.shape[1])


def budget():
    """Per-scale accounting (Sec. 4 of the .md): where the one-shot threshold is reached along the measured flow."""
    drop, thr = 0.198, 0.45                       # trackSS measured drop per doubling; trackCV one-shot threshold
    k1 = np.log(2) / drop; k2 = 3 * np.pi ** 2 / 11; kmax = 2 * k2
    print(f"# kappa_MS = ln2/{drop} = {k1:.2f}   one-loop kappa = 3pi^2/11 = {k2:.2f}   allowed 2x = {kmax:.2f}")
    for beta in [1.0, 1.5, 2.0, 2.3, 2.5, 3.0]:
        kstar = max(0.0, (beta - thr) / drop)
        sumbeta = sum(beta - drop * k for k in range(int(np.ceil(kstar))))   # sum of beta_eff over non-convex scales
        print(f"# beta={beta:.1f}: doublings to threshold k*={kstar:.1f}, n*=2^k*={2**kstar:.0f}, "
              f"sum_k beta_eff(k)={sumbeta:.1f}  (Holley-Stroock budget 192*sum = e^{192*sumbeta:.0f}; allowed e^{kmax*beta:.1f})")


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    nconf = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    betas = [float(b) for b in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5]
    rng = np.random.default_rng(1729)
    V, src, tgt, P = cv.geometry(L); par = np.indices((L,) * 4).sum(0) % 2
    if L == 2: budget()
    print(f"# L={L} nconf={nconf}; min (mean) over configs of lowest eigenvalue, SZZ units; neff/ffrac of the BFP killer vector", flush=True)
    t0 = time.time()
    for beta in betas:
        U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
        for _ in range(100): hb.heatbath(U, beta, rng, par)
        rows = []
        for c in range(nconf):
            for _ in range(10): hb.heatbath(U, beta, rng, par)
            rows.append(two_scale(cv.flat(U).copy(), beta, L, P, src, tgt, V))
        a = {k: np.array([r[k] for r in rows]) for k in rows[0]}
        print(f"beta={beta:.2f} P={hb.plaq(U):.3f} dimH={a['dimH'][0]} dimFine={a['dimF'][0]}  "
              f"BFP={a['BFP'].min():+.3f}({a['BFP'].mean():+.3f})  fine={a['fine'].min():+.3f}({a['fine'].mean():+.3f})  "
              f"fine_noQ={a['fine_noQ'].min():+.3f}  ricfine={a['ricfine'].min():+.3f}  "
              f"fracfine>0={(a['fine'] > 0).mean():.2f}  neff={a['neff'].mean():.1f}(max {a['neff'].max():.1f})  "
              f"ffrac={a['ffrac'].mean():.2f}(min {a['ffrac'].min():.2f})  [{time.time()-t0:.0f}s]", flush=True)
