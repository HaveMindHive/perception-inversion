"""Track CV: Bakry-Emery curvature of the gauge-orbit space SU(2)^links / SU(2)^sites, 4D lattice, Wilson action
beta_W * sum_p (1 - (1/2) Re tr U_p).  Coordinates: link tangent x_e (pure quaternion) <-> delta U_e = x_e U_e,
Euclidean quaternion metric (unit S^3, Ric = 2).  All reported eigenvalues are divided by 2 = SZZ normalization
(metric -Tr(XY), Ric_SU(2) = 1).

Tensors (quadratic forms in x):
  Ric_M       = 2 I
  Hess V      = beta * sum_p [u0 |sum Y|^2 + 2 sum_{i<j} u.(Y_i x Y_j)],  Y_i = c_i Ad(...) x_i   (exact)
  quotient    : Ric_B(X,X) = Ric_M(X,X) - sum_{vertical ON} K_M(X,U_j) + 3 sum_{horizontal ON} |A_X e_i|^2  (O'Neill)
                <A_X Y, W_w> = -<nabla_X W_w, Y> = -w.E^T(x cross y),  so |A_X Y|^2 = b^T M^-1 b, b = E^T(x cross y)
                D w = w_s - R_e w_t (gauge tangent), E w = w_s + R_e w_t, M = D^T D (Faddeev-Popov-like)
  orbit volume: V_B = beta S - (1/2) log det M   (Haar pushforward, stabilizer = center on generic stratum)
Usage: python3 this.py [L] [nconf] [beta,beta,...]   (run with -W ignore: macOS Accelerate emits spurious matmul warnings)
"""
import sys, time, importlib.util, numpy as np

_here = __file__.rsplit("/", 1)[0]
_sp = importlib.util.spec_from_file_location("hb", _here + "/trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py")
hb = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(hb)
qmul, qdag = hb.qmul, hb.qdag

J = np.zeros((3, 3, 3))                       # J[a] y = e_a cross y
for a in range(3):
    for b in range(3):
        for c in range(3):
            J[a, c, b] = np.cross(np.eye(3)[a], np.eye(3)[b])[c]

def cross_mat(v): return np.einsum('...a,acb->...cb', v, J)

def rot(q):  # Ad(q) on pure quaternions: y -> q y qbar
    w, v = q[..., 0], q[..., 1:]
    I = np.eye(3)
    return ((w**2 - (v**2).sum(-1))[..., None, None] * I + 2 * v[..., :, None] * v[..., None, :]
            + 2 * w[..., None, None] * cross_mat(v))

def geometry(L):
    V = L**4
    co = np.array(np.unravel_index(np.arange(V), (L,) * 4)).T
    def site(c): return np.ravel_multi_index(tuple((c % L).T), (L,) * 4)
    src = np.tile(np.arange(V), 4)
    tgt = np.concatenate([site(co + np.eye(4, dtype=int)[mu]) for mu in range(4)])
    lid = lambda mu, s: mu * V + s
    plaqs = []
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s = np.arange(V); smu = site(co + np.eye(4, dtype=int)[mu]); snu = site(co + np.eye(4, dtype=int)[nu])
            plaqs.append(np.stack([lid(mu, s), lid(nu, smu), lid(mu, snu), lid(nu, s)], 1))
    return V, src, tgt, np.concatenate(plaqs)

def flat(U): return U.reshape(4, -1, 4).reshape(-1, 4)

def action(Uf, P):
    Up = qmul(qmul(Uf[P[:, 0]], Uf[P[:, 1]]), qmul(qdag(Uf[P[:, 2]]), qdag(Uf[P[:, 3]])))
    return (1 - Up[:, 0]).sum()

def hess_S(Uf, P):
    """Exact Hessian of sum_p (1 - u0_p) along geodesics, (3L x 3L)."""
    nL = len(Uf); H = np.zeros((nL, 3, nL, 3))
    U1, U2, U3, U4 = (Uf[P[:, k]] for k in range(4))
    A12 = qmul(U1, U2); Up = qmul(qmul(A12, qdag(U3)), qdag(U4))
    A = [np.broadcast_to(np.eye(3), (len(P), 3, 3)), rot(U1), -rot(qmul(A12, qdag(U3))), -rot(Up)]
    u0, um = Up[:, 0], cross_mat(Up[:, 1:])
    for i in range(4):
        for j in range(4):
            blk = u0[:, None, None] * np.einsum('pki,pkj->pij', A[i], A[j])
            if i < j: blk = blk - np.einsum('pki,pkl,plj->pij', A[i], um, A[j])
            if i > j: blk = blk + np.einsum('pki,pkl,plj->pij', A[i], um, A[j])
            np.add.at(H, (P[:, i], slice(None), P[:, j], slice(None)), blk)
    return H.reshape(3 * nL, 3 * nL)

def DE(Uf, src, tgt, V):
    nL = len(Uf); R = rot(Uf)
    D = np.zeros((nL, 3, V, 3)); E = np.zeros_like(D); I = np.eye(3); e = np.arange(nL)
    D[e, :, src, :] += I; E[e, :, src, :] += I
    D[e, :, tgt, :] -= R; E[e, :, tgt, :] += R
    return D.reshape(3 * nL, 3 * V), E.reshape(3 * nL, 3 * V), R

def blocks(Z, n):  # (3n x 3n) -> (n, n, 3, 3)
    return Z.reshape(n, 3, n, 3).transpose(0, 2, 1, 3)

def quotient_terms(Uf, src, tgt, V):
    nL = len(Uf); D, E, R = DE(Uf, src, tgt, V)
    M = D.T @ D; mev = np.linalg.eigvalsh(M)[0]
    Mi = np.linalg.inv(M)
    PV = D @ Mi @ D.T; PH = np.eye(3 * nL) - PV
    # vertical sectional sum: per link block tr(PV_ee) I - PV_ee
    PVb = blocks(PV, nL); e = np.arange(nL)
    dg = PVb[e, e]; CV = np.zeros((nL, 3, nL, 3))
    CV[e, :, e, :] = np.trace(dg, axis1=1, axis2=2)[:, None, None] * np.eye(3) - dg
    # O'Neill: 3 tr(PH[f,e] J_a^T G[e,f] J_b)
    G = blocks(E @ Mi @ E.T, nL); PHb = blocks(PH, nL)
    QA = 3 * np.einsum('feij,akj,efkl,bli->eafb', PHb, J, G, J, optimize=True)  # J_a^T[j,k] = J[a,k,j]
    QA = QA.reshape(3 * nL, 3 * nL); QA = 0.5 * (QA + QA.T)
    # Hess log det M: tr(Mi Mdd) - tr(Mi Md Mi Md)
    Z = blocks(Mi, V)
    Nn = np.einsum('eij,ejk->eik', R, Z[tgt, src])                         # R_e Z[t,s]
    H1 = np.zeros((nL, 3, nL, 3))
    H1[e, :, e, :] = -8 * (0.5 * (Nn + Nn.transpose(0, 2, 1)) - np.trace(Nn, axis1=1, axis2=2)[:, None, None] * np.eye(3))
    S = -2 * np.einsum('aij,ejk->eaik', J, R)                                # dM/dx_e^a, (s,t) block
    St = S.transpose(0, 1, 3, 2)
    T = lambda Z1, A_, Z2, B_: np.einsum('efij,eajk,efkl,fbli->eafb', Z1, A_, Z2, B_, optimize=True)
    zz = lambda A_, B_: Z[np.ix_(A_, B_)]                                   # [e,f] = Z[A_e, B_f]
    zT = lambda A_, B_: Z[np.ix_(A_, B_)].transpose(1, 0, 2, 3)             # [e,f] = Z[A_f, B_e]
    H2 = (T(zT(tgt, src), S, zz(tgt, src), S)         # Z[t_f,s_e] S Z[t_e,s_f] S'
          + T(zT(src, src), S, zz(tgt, tgt), St)      # Z[s_f,s_e] S Z[t_e,t_f] S'^T
          + T(zT(tgt, tgt), St, zz(src, src), S)      # Z[t_f,t_e] S^T Z[s_e,s_f] S'
          + T(zT(src, tgt), St, zz(src, tgt), St))    # Z[s_f,t_e] S^T Z[s_e,t_f] S'^T
    HLD = H1.reshape(3 * nL, 3 * nL) - H2.reshape(3 * nL, 3 * nL); HLD = 0.5 * (HLD + HLD.T)
    return dict(D=D, E=E, Mi=Mi, PH=PH, CV=CV.reshape(3 * nL, 3 * nL), QA=QA, HLD=HLD, mev=mev)

def horiz_basis(PH):
    w, v = np.linalg.eigh(PH); return v[:, w > 0.5]

def evolve(Uf, x, t):  # U_e -> exp(t x_e) U_e
    x = x.reshape(-1, 3) * t; n = np.linalg.norm(x, axis=1)
    ex = np.concatenate([np.cos(n)[:, None], (np.sinc(n / np.pi))[:, None] * x], 1)
    return qmul(ex, Uf)

def logdetM(Uf, src, tgt, V):
    D = DE(Uf, src, tgt, V)[0]; return np.linalg.slogdet(D.T @ D)[1]

def selfcheck(Uf, src, tgt, V, P, q, rng):
    """Finite-difference checks of Hess S, Hess log det M, and the O'Neill A tensor (independent route)."""
    h = 1e-4; Bh = horiz_basis(q['PH'])
    v = Bh @ rng.normal(size=Bh.shape[1]); w = Bh @ rng.normal(size=Bh.shape[1])
    f = lambda F: (F(h) - 2 * F(0) + F(-h)) / h**2
    HS = hess_S(Uf, P)
    e1 = abs(f(lambda t: action(evolve(Uf, v, t), P)) - v @ HS @ v) / abs(v @ HS @ v)
    h = 1e-3                                  # log det ~ 1e3 in size: larger step beats roundoff
    e2 = abs(f(lambda t: logdetM(evolve(Uf, v, t), src, tgt, V)) - v @ q['HLD'] @ v) / abs(v @ q['HLD'] @ v)
    # A_X Y via horizontal extension Y~ = PH(U) y: nabla_X Y~ = d/dt[PH y] - x cross y ; A = PV of that
    h = 1e-4
    def PHy(t):
        Ut = evolve(Uf, v, t); D = DE(Ut, src, tgt, V)[0]
        return w - D @ np.linalg.solve(D.T @ D, D.T @ w)
    nab = (PHy(h) - PHy(-h)) / (2 * h) - np.cross(v.reshape(-1, 3), w.reshape(-1, 3)).ravel()
    A_fd = nab - q['PH'] @ nab
    b = q['E'].T @ np.cross(v.reshape(-1, 3), w.reshape(-1, 3)).ravel()
    A_k = -q['D'] @ (q['Mi'] @ b)
    e3 = np.linalg.norm(A_fd - A_k) / np.linalg.norm(A_k)
    bs = [q['E'].T @ np.cross(v.reshape(-1, 3), Bh[:, i].reshape(-1, 3)).ravel() for i in range(Bh.shape[1])]
    tot = 3 * sum(b @ q['Mi'] @ b for b in bs)                     # 3 sum_i |A_X e_i|^2 by explicit basis
    e4 = abs(tot - v @ q['QA'] @ v) / tot
    return e1, e2, e3, e4

def measure(Uf, beta, P, src, tgt, V):
    q = quotient_terms(Uf, src, tgt, V); n3 = 3 * len(Uf)
    HV = beta * hess_S(Uf, P)
    full = 2 * np.eye(n3) + HV
    B = horiz_basis(q['PH']); r = lambda K: np.linalg.eigvalsh(B.T @ K @ B)[0] / 2
    KB = full - q['CV'] + q['QA']
    out = dict(full=np.linalg.eigvalsh(full)[0] / 2, Hnaive=r(full), B=r(KB), BFP=r(KB - 0.5 * q['HLD']),
               ricB=r(2 * np.eye(n3) - q['CV'] + q['QA']), oneill_min=r(q['QA']), vert_max=-r(-q['CV']),
               fp_min=r(-0.5 * q['HLD']), mev=q['mev'])
    return out, q

# ---------------- U(1) control ----------------
def u1_lam(L, beta, rng, nconf):
    V, src, tgt, P = geometry(L); nL = 4 * V
    th = np.zeros(nL); out = []
    D = np.zeros((nL, V)); D[np.arange(nL), src] += 1; D[np.arange(nL), tgt] -= 1   # constant: orbit volume const, A = 0
    w, vv = np.linalg.eigh(np.eye(nL) - D @ np.linalg.pinv(D)); B = vv[:, w > 0.5]
    sg = np.array([1, 1, -1, -1])
    for sweep in range(100 + 10 * nconf):
        for e in rng.permutation(nL):                      # ponytail: scalar Metropolis, fine for 2^4
            pe = np.where((P == e).any(1))[0]
            old = (1 - np.cos((th[P[pe]] * sg).sum(1))).sum()
            d = rng.uniform(-1.5, 1.5); th[e] += d
            new = (1 - np.cos((th[P[pe]] * sg).sum(1))).sum()
            if rng.random() >= np.exp(-beta * (new - old)): th[e] -= d
        if sweep >= 100 and (sweep - 100) % 10 == 9:
            H = np.zeros((nL, nL))
            for k, p in enumerate(P):
                c = np.cos((th[p] * sg).sum()); H[np.ix_(p, p)] += c * np.outer(sg, sg)
            out.append(np.linalg.eigvalsh(B.T @ (beta * H) @ B)[0])
    return np.array(out)

if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    nconf = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    rng = np.random.default_rng(1729)
    V, src, tgt, P = geometry(L); par = np.indices((L,) * 4).sum(0) % 2
    betas = [float(b) for b in sys.argv[3].split(",")] if len(sys.argv) > 3 else \
        [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 1.0, 1.5, 2.0]
    keys = ['full', 'Hnaive', 'B', 'BFP', 'ricB', 'oneill_min', 'vert_max', 'fp_min', 'mev']
    print(f"# L={L} nconf={nconf}; columns = ensemble min (mean) of lowest eigenvalue, SZZ normalization", flush=True)
    t0 = time.time()
    for beta in betas:
        U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
        for _ in range(100): hb.heatbath(U, beta, rng, par)
        rows = []
        for c in range(nconf):
            for _ in range(10): hb.heatbath(U, beta, rng, par)
            Uf = flat(U).copy()
            o, q = measure(Uf, beta, P, src, tgt, V); rows.append([o[k] for k in keys])
            if c == 0:
                es = selfcheck(Uf, src, tgt, V, P, q, rng)
                print("# selfcheck rel.err: HessS %.1e  HessLogDet %.1e  A-tensor %.1e  O'Neill-sum %.1e" % es, flush=True)
                assert max(es) < 1e-3   # FD-limited (log det term); analytic pieces agree to ~1e-7
        a = np.array(rows)
        s = "  ".join(f"{k}={a[:, i].min():+.3f}({a[:, i].mean():+.3f})" for i, k in enumerate(keys))
        frac = (a[:, keys.index('BFP')] > 0).mean()
        print(f"beta={beta:.2f} P={hb.plaq(U):.3f} fracBFP>0={frac:.2f}  {s}  [{time.time()-t0:.0f}s]", flush=True)
    if L == 2:
        print("# U(1) control (Ric=0, A=0, orbit volume const): quotient BE min eig = beta Hess S on co-closed dirs")
        for beta in betas:
            a = u1_lam(2, beta, rng, 10)
            print(f"U1 beta={beta:.2f} min={a.min():+.3f} mean={a.mean():+.3f}", flush=True)
