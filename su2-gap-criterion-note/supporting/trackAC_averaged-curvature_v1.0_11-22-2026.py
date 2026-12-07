"""Track AC (v1.0, second run adds gauge-orbit Metropolis moves against the tilt, and the tangent plane-wave direction; Sec. 0b): covariance of the Wilson measure under Eldan stochastic localization (Gaussian channel y_t = tX + B_t),
4D lattice SU(2) (quaternion embedding S^3 in R^4) and U(1) control (circle embedding in R^2).
Pre-registration: trackAC_averaged-curvature_v1.0_11-22-2026.md Sec. 0 (written before running).

nu_t(dx) ~ exp(-beta S(x)) exp(<y_t, x>) Haar(dx)   (|x_e| = 1, so the Gaussian factor is constant).
SU(2) single-link weight exp(beta (U S)_0) = exp(<U, beta conj(S)>): the tilt adds to the staple exactly,
w_e = beta conj(S_e) + y_e, heatbath (Kennedy-Pendleton) on exp(<U, w_e>).
Usage: python3 -W ignore this.py su2|u1|su2tree|u1tree L nsamp beta,beta,... t,t,...   (tree = maximal-tree gauge fixed, Sec. 0c)
       python3 -W ignore this.py u1  L nsamp beta,beta,... t,t,...
"""
import sys, time, importlib.util, numpy as np

_here = __file__.rsplit("/", 1)[0]
_sp = importlib.util.spec_from_file_location("hb", _here + "/trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py")
hb = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(hb)
qmul, qdag, sh, staple = hb.qmul, hb.qdag, hb.sh, hb.staple


def haar(shape, rng):
    q = rng.normal(size=shape + (4,)); return q / np.linalg.norm(q, axis=-1, keepdims=True)


def heatbath_tilt(U, beta, Y, rng, par, free=None):
    """One sweep of exp(-beta S + <Y, U>); Y has U's shape (quaternion field, may be 0)."""
    for mu in range(4):
        for p in (0, 1):
            w = beta * qdag(staple(U, mu)) + Y[mu]                 # weight exp(<U, w>)
            k = np.linalg.norm(w, axis=-1)
            small = k < 0.02                                       # ponytail: |w|<0.02 -> Haar draw (weight within 2% of flat)
            kk = np.where(small, 1.0, k)
            Vh = qdag(w) / kk[..., None]
            n = k.size; a0 = np.empty(n); todo = np.arange(n); kkf = kk.ravel()
            while todo.size:
                r1, r2, r3 = rng.random((3, todo.size))
                lam2 = -(np.log(1 - r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(1 - r3)) / (2 * kkf[todo])
                ok = rng.random(todo.size) ** 2 <= 1 - lam2
                a0[todo[ok]] = 1 - 2 * lam2[ok]; todo = todo[~ok]
            a0 = a0.reshape(k.shape)
            v = rng.normal(size=k.shape + (3,)); v /= np.linalg.norm(v, axis=-1, keepdims=True)
            X = np.concatenate([a0[..., None], np.sqrt(np.clip(1 - a0 ** 2, 0, None))[..., None] * v], -1)
            new = qmul(X, qdag(Vh))                                # U = X w/|w| maximises <U, w>
            new[small] = haar(new[small].shape[:-1], rng)
            m = (par == p) if free is None else ((par == p) & free[mu])
            U[mu][m] = new[m]


def gauge_moves_su2(U, Y, rng, par, width):
    """Random gauge transformation at every site of one parity, Metropolis against the tilt <Y,U> only (S is invariant)."""
    for p in (0, 1):
        m = par == p
        ang = rng.uniform(0, width, size=m.shape) * m
        n = rng.normal(size=m.shape + (3,)); n /= np.linalg.norm(n, axis=-1, keepdims=True)
        g = np.concatenate([np.cos(ang)[..., None], np.sin(ang)[..., None] * n], -1)   # g = exp(ang n), identity off-parity
        new = []
        for mu in range(4):
            new.append(qmul(qmul(g, U[mu]), qdag(sh(g, mu, 1))))     # leaving x: g U ; arriving at x+mu: U g^dagger
        # NOTE: with one parity moving, every changed link touches exactly ONE moving site, so the per-site change is the plain
        # sum over its 8 links; dl at link (x,mu) belongs to site x if par(x)=p, else to site x+mu. Build it exactly:
        dsite = 0
        for mu in range(4):
            dl = ((new[mu] - U[mu]) * Y[mu]).sum(-1)
            dsite = dsite + np.where(m, dl, 0) + np.where(m, sh(dl, mu, -1), 0)
        acc = (rng.random(m.shape) < np.exp(np.minimum(dsite, 0))) & m
        gacc = np.where(acc[..., None], g, np.array([1.0, 0, 0, 0]))
        for mu in range(4):
            U[mu] = qmul(qmul(gacc, U[mu]), qdag(sh(gacc, mu, 1)))


def gauge_moves_u1(th, Yc, rng, par, width):
    for p in (0, 1):
        m = par == p
        F = rng.uniform(-width, width, size=m.shape) * m
        dsite = 0; newth = []
        for mu in range(4):
            nt = th[mu] + F - sh(F, mu, 1)
            dl = np.real(np.conj(Yc[mu]) * (np.exp(1j * nt) - np.exp(1j * th[mu])))
            dsite = dsite + np.where(m, dl, 0) + np.where(m, sh(dl, mu, -1), 0); newth.append(nt)
        acc = (rng.random(m.shape) < np.exp(np.minimum(dsite, 0))) & m
        Fa = F * acc
        for mu in range(4): th[mu] = th[mu] + Fa - sh(Fa, mu, 1)


def tree_mask(L):
    """Maximal tree on the torus: temporal gauge U_0 = 1 for x0 < L-1; on x0 = 0: U_1 = 1 for x1 < L-1; etc. True = free link."""
    co = np.indices((L,) * 4); free = np.ones((4,) + (L,) * 4, dtype=bool)
    free[0] = co[0] == L - 1
    free[1] = ~((co[0] == 0) & (co[1] < L - 1))
    free[2] = ~((co[0] == 0) & (co[1] == 0) & (co[2] < L - 1))
    free[3] = ~((co[0] == 0) & (co[1] == 0) & (co[2] == 0) & (co[3] < L - 1))
    return free


def su2_alignment(U, beta):
    """Per link: |w_e| and c_e = <U_e, w_e>/|w_e| (c<0: reversed staples, negative local Hessian)."""
    w = np.stack([beta * qdag(staple(U, mu)) for mu in range(4)])
    k = np.linalg.norm(w, axis=-1); c = (U * w).sum(-1) / np.where(k > 0, k, 1)
    return w, k, c


def split_half_norm(Xs):
    """Xs: (M, d) samples. Top direction from half A, variance of that direction on half B (unbiased), plus MP-biased top."""
    M = len(Xs); A, B = Xs[: M // 2], Xs[M // 2:]
    Ac = A - A.mean(0)
    _, s, vt = np.linalg.svd(Ac, full_matrices=False)
    v = vt[0]
    return float(np.var(B @ v, ddof=1)), float(s[0] ** 2 / (len(A) - 1)), v


def run_su2(L, nsamp, betas, ts, rng, tree=False):
    free = tree_mask(L) if tree else None
    V, src, tgt, P = None, None, None, None
    par = np.indices((L,) * 4).sum(0) % 2
    print(f"# SU(2) L={L} nsamp={nsamp}; columns: beta t  trace/d  K_lb  K_mp  |  defect links e*: c, |w|, Var_t(tau), free-sphere ref  | aligned ctrl", flush=True)
    t0 = time.time()
    for beta in betas:
        U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
        if beta == 0: U[:] = haar(U.shape[:-1], rng)
        if tree: U[~free] = np.array([1.0, 0, 0, 0])
        Z = np.zeros_like(U)
        dens = []
        for it in range(150):
            heatbath_tilt(U, beta, Z, rng, par, free)
            if it >= 50 and it % 5 == 0:
                _, k, c = su2_alignment(U, beta); dens.append(((c < 0).mean(), k.mean(), np.where(c < 0, k * (1 - c), 0).max()))
        dens = np.array(dens)
        X = U.copy(); w, k, c = su2_alignment(X, beta)
        flatidx = np.argsort(c.ravel()); defects = flatidx[:5]; ctrl = flatidx[-1]
        tau = np.zeros((6,) + X.shape)        # tangent at X_e toward w_e, for 5 defects + 1 control
        for j, e in enumerate(list(defects) + [ctrl]):
            idx = np.unravel_index(e, c.shape); we = w[idx]; xe = X[idx]
            tt = we - (we @ xe) * xe; nrm = np.linalg.norm(tt)
            tau[j][idx] = tt / nrm if nrm > 1e-9 else 0
        print(f"beta={beta:.2f} <P>={hb.plaq(X):.3f} defect density (c<0)={dens[:,0].mean():.4f} mean|w|={dens[:,1].mean():.2f} "
              f"max defect cost |w|(1-c)={dens[:,2].mean():.1f}; chosen defects c={np.round(c.ravel()[defects],3).tolist()} |w|={np.round(k.ravel()[defects],2).tolist()}; ctrl c={c.ravel()[ctrl]:.3f}", flush=True)
        for t in ts:
            G = rng.normal(size=X.shape)
            Y = t * X + np.sqrt(t) * G
            if tree: Y[~free] = 0
            Ut = X.copy(); gw = min(np.pi, 2.0 / np.sqrt(8 * t + 0.25))
            co = np.indices((L,) * 4); A = np.zeros((4,) + (L,) * 4); A[2] = np.cos(2 * np.pi * co[0] / L); A /= np.linalg.norm(A)
            vpw = A[..., None] * qmul(np.array([0, 1.0, 0, 0]), X)          # tangent plane wave at X (left generator)
            for _ in range(40):
                heatbath_tilt(Ut, beta, Y, rng, par, free)
                if not tree: gauge_moves_su2(Ut, Y, rng, par, gw)
            S = np.empty((nsamp, X.size)); D = np.empty((nsamp, 7))
            for s in range(nsamp):
                for _ in range(2):
                    heatbath_tilt(Ut, beta, Y, rng, par, free)
                    if not tree: gauge_moves_su2(Ut, Y, rng, par, gw)
                S[s] = Ut.ravel(); D[s, :6] = (tau * Ut).reshape(6, -1).sum(1); D[s, 6] = (vpw * Ut).sum()
            klb, kmp, _ = split_half_norm(S)
            trd = S.var(0, ddof=1).mean()
            dv = D.var(0, ddof=1)
            # free-sphere reference for one link pinned with the same |y_e| as the defect link: variance of a transverse component
            ye = np.linalg.norm(Y.reshape(-1, 4)[defects[0]])
            print(f"  t={t:5.2f} trace/d={trd:.4f} K_lb={klb:.4f} K_mp={kmp:.4f} | defVar={np.round(dv[:5],4).tolist()} |y_e*|={ye:.2f} | ctrlVar={dv[5]:.4f} | tangentPW={dv[6]:.4f}  [{time.time()-t0:.0f}s]", flush=True)


# ---------------- U(1) control ----------------
def u1_staple_phase(th, mu):
    """Sum over nu != mu of e^{i(angle of staple)}: U_mu * staple appears in 6 plaquettes; returns complex S with plaquette = th_mu + arg."""
    S = 0
    for nu in range(4):
        if nu == mu: continue
        S = S + np.exp(1j * (sh(th[nu], mu, 1) - sh(th[mu], nu, 1) - th[nu]))
        d = sh(th[nu], nu, -1)
        S = S + np.exp(1j * (-sh(d, mu, 1) - sh(th[mu], nu, -1) + d))
    return S


def u1_sweep(th, beta, Yc, rng, par, nhit=3, free=None):
    """Metropolis on exp(beta sum_p cos th_p + Re(conj(Yc) e^{i th})) ; Yc complex tilt field."""
    for mu in range(4):
        for p in (0, 1):
            S = u1_staple_phase(th, mu)
            wc = beta * S + Yc[mu]                                  # weight exp(Re(conj(wc) e^{i th}))? check: plaquette cos(th_mu + arg S)
            # weight for link angle a: exp(beta Re(e^{i a} S)) * exp(Re(e^{i a} conj(Yc)))  -> combine as Re(e^{i a} Wc), Wc = beta S + conj(Yc)
            Wc = beta * S + np.conj(Yc[mu])
            m = (par == p) if free is None else ((par == p) & free[mu])
            for _ in range(nhit):
                a = th[mu]; d = rng.uniform(-np.pi, np.pi, size=a.shape) * np.minimum(1, 2 / np.sqrt(np.abs(Wc) + 1e-9))
                new = a + d
                dE = np.real(np.exp(1j * new) * Wc) - np.real(np.exp(1j * a) * Wc)
                acc = (rng.random(a.shape) < np.exp(np.minimum(dE, 0))) & m
                th[mu][acc] = new[acc]


def run_u1(L, nsamp, betas, ts, rng, tree=False):
    free = tree_mask(L) if tree else None
    par = np.indices((L,) * 4).sum(0) % 2
    co = np.indices((L,) * 4)
    A = np.zeros((4,) + (L,) * 4); A[2] = np.cos(2 * np.pi * co[0] / L); A /= np.linalg.norm(A)   # transverse plane wave, k || x1, pol mu=2
    print(f"# U(1) L={L} nsamp={nsamp}; columns: beta t trace/d K_lb K_mp | photonVar(cos) photonVar(sin) (free circle: 0.5 each at t=0)", flush=True)
    t0 = time.time()
    for beta in betas:
        th = rng.uniform(-np.pi, np.pi, size=(4,) + (L,) * 4) if beta == 0 else np.zeros((4,) + (L,) * 4)
        if tree: th[~free] = 0
        Z = np.zeros((4,) + (L,) * 4, dtype=complex)
        for _ in range(200): u1_sweep(th, beta, Z, rng, par, free=free)
        X = th.copy(); xc = np.exp(1j * X)
        print(f"beta={beta:.2f} <cos th_p>={np.mean([np.cos(X[mu] + np.angle(u1_staple_phase(X, mu))).mean() for mu in range(4)]):.3f}", flush=True)
        for t in ts:
            G = rng.normal(size=X.shape) + 1j * rng.normal(size=X.shape)
            Yc = t * xc + np.sqrt(t) * G                              # complex tilt: Re(conj(Yc) e^{i th}) = <y, x>
            if tree: Yc[~free] = 0
            tht = X.copy(); gw = min(np.pi, 2.0 / np.sqrt(8 * t + 0.25))
            for _ in range(40):
                u1_sweep(tht, beta, Yc, rng, par, free=free)
                if not tree: gauge_moves_u1(tht, Yc, rng, par, gw)
            S = np.empty((nsamp, 2 * X.size)); Ph = np.empty((nsamp, 3))
            for s in range(nsamp):
                for _ in range(2):
                    u1_sweep(tht, beta, Yc, rng, par, free=free)
                    if not tree: gauge_moves_u1(tht, Yc, rng, par, gw)
                e = np.exp(1j * tht); S[s] = np.concatenate([e.real.ravel(), e.imag.ravel()])
                Ph[s] = [(A * e.real).sum(), (A * e.imag).sum(), (A * np.sin(tht - X)).sum()]
            klb, kmp, _ = split_half_norm(S)
            pv = Ph.var(0, ddof=1)
            print(f"  t={t:5.2f} trace/d={S.var(0, ddof=1).mean():.4f} K_lb={klb:.4f} K_mp={kmp:.4f} | photonVar={pv[0]:.4f} {pv[1]:.4f} tangentPW={pv[2]:.4f}  [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]; L = int(sys.argv[2]); nsamp = int(sys.argv[3])
    betas = [float(b) for b in sys.argv[4].split(",")]; ts = [float(b) for b in sys.argv[5].split(",")]
    rng = np.random.default_rng(1729)
    tree = mode.endswith("tree")
    (run_su2 if mode.startswith("su2") else run_u1)(L, nsamp, betas, ts, rng, tree=tree)
