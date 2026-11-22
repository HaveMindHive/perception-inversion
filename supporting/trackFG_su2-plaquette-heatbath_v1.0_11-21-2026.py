"""SU(2) Wilson heatbath (Creutz/Kennedy-Pendleton) on L^4, quaternion links; returns <P> = <(1/2) Tr U_p>.
Used for G09 (energy coupling beta_E = beta <P>) and G11 (E = 1 - P). Checkerboard by site parity per direction."""
import sys, numpy as np

def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]; b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0], -1)

def qdag(a): return a * np.array([1, -1, -1, -1])
def sh(x, mu, s): return np.roll(x, -s, axis=mu)

def staple(U, mu):
    S = 0
    for nu in range(4):
        if nu == mu: continue
        S = S + qmul(qmul(sh(U[nu], mu, 1), qdag(sh(U[mu], nu, 1))), qdag(U[nu]))
        d = sh(U[nu], nu, -1)
        S = S + qmul(qmul(qdag(sh(d, mu, 1)), qdag(sh(U[mu], nu, -1))), d)
    return S   # U_mu * S summed is the action term; heatbath on W = S^dag direction

def heatbath(U, beta, rng, par):
    L = U.shape[1]
    for mu in range(4):
        for p in (0, 1):
            V = staple(U, mu)                           # weight exp(beta Re Tr-part(U S)); U = X (S/k)^dag
            k = np.linalg.norm(V, axis=-1); Vh = V / k[..., None]
            n = k.size; a0 = np.empty(n); todo = np.arange(n); kk = (beta * k).ravel()
            while todo.size:
                r1, r2, r3 = rng.random((3, todo.size))
                lam2 = -(np.log(1 - r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(1 - r3)) / (2 * kk[todo])
                ok = rng.random(todo.size) ** 2 <= 1 - lam2
                a0[todo[ok]] = 1 - 2 * lam2[ok]; todo = todo[~ok]
            a0 = a0.reshape(k.shape)
            v = rng.normal(size=k.shape + (3,)); v /= np.linalg.norm(v, axis=-1, keepdims=True)
            X = np.concatenate([a0[..., None], np.sqrt(1 - a0 ** 2)[..., None] * v], -1)
            new = qmul(X, qdag(Vh))                     # U = X Vh^dag maximises weight exp(beta k a0)
            m = par == p
            U[mu][m] = new[m]

def plaq(U):
    s = 0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s += np.mean(qmul(qmul(U[mu], sh(U[nu], mu, 1)), qmul(qdag(sh(U[mu], nu, 1)), qdag(U[nu])))[..., 0])
    return s / 6

if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rng = np.random.default_rng(1729)
    g = np.indices((L,) * 4).sum(0) % 2
    for beta in [float(b) for b in sys.argv[2].split(",")]:
        U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1
        ps = []
        for it in range(260):
            heatbath(U, beta, rng, g)
            if it >= 60: ps.append(plaq(U))
        ps = np.array(ps); blk = ps.reshape(10, -1).mean(1)
        print(f"{beta:.3f} {ps.mean():.5f} {blk.std(ddof=1)/np.sqrt(10):.5f}", flush=True)
