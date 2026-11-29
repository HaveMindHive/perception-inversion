"""PySR checker for the two-observer model (v1.0, 11-09-2026).

PRE-REGISTERED (copied from two-observer-model_v1.0_11-09-2026.md section 1, written before running):
 Data come from GEOMETRY (real inversions, finite-difference Jacobians, numerical loop integrals), not the formulas.
 P1: leak_A/(2pi) from (F, c=cos theta).  PASS if 1 + (F-1)/sqrt(F^2 - 2Fc + 1) (any equal form), loss < 1e-10.
 P2: F_AB from (Omega_A, Omega_B).        PASS if Omega_B/Omega_A.
 P3: CONTROL Omega_A from (F, c).         Not a function off-antipodal. Control holds if best loss > 1e-3 * var.
 P4: 1-D composed two-mirror map from (x, Q), dipole 0 and Q-1, ratios Q^(1/4), Q^(-1/4).  PASS if x/(Q-x).
 Bounds: niterations=100, timeout 300 s per target.
Run: /opt/miniconda3/bin/python3 <this file>
"""
import importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('tt', os.path.join(HERE, 'two-observer-theorems_v1.0_11-09-2026.py'))
tt = importlib.util.module_from_spec(spec); spec.loader.exec_module(tt)


def inv(X, C, R2): V = X - C; return C + R2 * V / np.dot(V, V)


def unitv(rng): v = rng.normal(size=3); return v / np.linalg.norm(v)


def data(rng):
    P1 = []
    for _ in range(300):
        th = rng.uniform(0.2, math.pi); F = math.exp(rng.uniform(math.log(0.05), math.log(20)))
        I, _, _ = tt._loop_integral(F, th, 'A', None, N=4000)
        P1.append([F, math.cos(th), abs(I) / (2 * math.pi)])
    P2 = []
    for _ in range(300):
        Q = float(rng.integers(5, 2002)); a = Q / 2; O = np.array([0, 0, a])
        A, B, X = (O + a * unitv(rng) for _ in range(3))
        D2 = np.dot(A - B, A - B); th = math.acos(np.clip(np.dot(A - O, B - O) / a / a, -1, 1))
        def scale(C):
            Y = inv(X, C, D2); n = (C - O) / a; e = np.cross(n, [0.3, 0.5, 0.8]); e /= np.linalg.norm(e); h = 1e-7 * Q
            return np.linalg.norm(inv(Y + h * e, C, D2) - X) / h
        F = np.dot(X - A, X - A) / np.dot(X - B, X - B)
        P2.append([scale(B), scale(A), F, math.cos(th)])
    P4 = []
    for _ in range(300):
        Q = float(rng.integers(5, 2002)); L = Q - 1; x = rng.uniform(0, 0.8 * Q)
        def circle(lam): c = (0 - lam ** 2 * L) / (1 - lam ** 2); r = lam * L / abs(1 - lam ** 2); return c, r
        z = complex(x, 0)
        for lam in (Q ** 0.25, Q ** -0.25):
            c, r = circle(lam); z = c + r * r / np.conj(z - c)
        P4.append([x, Q, z.real])
    return np.array(P1), np.array(P2), np.array(P4)


def selfcheck(P1, P2, P4):
    F, c, y = P1.T; assert np.allclose(y, 1 + (F - 1) / np.sqrt(F * F - 2 * F * c + 1), rtol=1e-9)
    OA, OB, F2, _ = P2.T; assert np.allclose(F2, OB / OA, rtol=1e-5)
    x, Q, z = P4.T; assert np.allclose(z, x / (Q - x), rtol=1e-8)


def run(P1, P2, P4):
    from pysr import PySRRegressor
    jobs = {'P1': (P1[:, :2], P1[:, 2], ['F', 'c']), 'P2': (P2[:, :2], P2[:, 2], ['oma', 'omb']),
            'P3': (P2[:, 2:4], P2[:, 0], ['F', 'c']), 'P4': (P4[:, :2], P4[:, 2], ['x', 'q'])}
    out = {}
    for k, (X, y, names) in jobs.items():
        m = PySRRegressor(niterations=100, timeout_in_seconds=300, binary_operators=['+', '-', '*', '/'],
                          unary_operators=['square', 'sqrt'], maxsize=25, random_state=0, deterministic=True,
                          parallelism='serial', progress=False, verbosity=0, temp_equation_file=True)
        m.fit(X, y, variable_names=names)
        out[k] = {'var_y': float(np.var(y)),
                  'front': [{'complexity': int(r.complexity), 'loss': float(r.loss), 'eq': str(r.equation)}
                            for _, r in m.equations_.iterrows()]}
        print(k, 'var(y) =', out[k]['var_y']); [print('  ', e) for e in out[k]['front']]
        json.dump(out, open(os.path.join(HERE, 'two-observer-pysr-results_v1.0_11-09-2026.json'), 'w'), indent=1)
    return out


if __name__ == '__main__':
    P = data(np.random.default_rng(9)); selfcheck(*P); print('data self-check PASS (geometry == closed forms)')
    run(*P)
