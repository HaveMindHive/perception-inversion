"""PySR checker for the continuous Omega / F slice (v1.0, 11-09-2026).

PRE-REGISTERED (written before running):
 Data come from GEOMETRY, not from the formulas: random points on a sphere of diameter Q (Q in 5..2001),
 observer at the bottom pole, hole at the top; perceiver chart = inversion centred at the hole, radius Q;
 Omega measured by finite-difference Jacobian.
 A: target |Y|^2/Q^2 from (n, Q)           PASS if best-accuracy front member is n/(Q-n) (or equal) with loss < 1e-12
 B: target Omega from (n, Q)               PASS if (Q-n)/Q, i.e. 1 - n/Q
 C: target Omega from (d=|Y|, Q)           PASS if Q^2/(Q^2+d^2) (any equal form)
 D: CONTROL target |Y|^2/Q^2 from (s = arc length, Q).  Truth is tan(s/Q)^2, NOT rational in s.
    PASS (= checker can fail) if no simple rational s/(Q-s)-type form fits; a sin/cos form should appear.
 Bounded: niterations=60, timeout 300 s per target.
Run: /opt/miniconda3/bin/python3 <this file>
"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def data(N=400, seed=3):
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(N):
        Q = float(rng.integers(5, 2002)); a = Q / 2
        th = rng.uniform(0.05, 2.9); ph = rng.uniform(0, 2 * np.pi)
        X = np.array([a * np.sin(th) * np.cos(ph), a * np.sin(th) * np.sin(ph), a - a * np.cos(th)])
        H = np.array([0, 0, Q])
        inv = lambda P: H + Q * Q * (P - H) / np.dot(P - H, P - H)
        Y = inv(X)
        h = 1e-6 * Q
        Om = np.linalg.norm(inv(Y + np.array([h, 0, 0])) - X) / h
        n, d, s = X[2], np.hypot(Y[0], Y[1]), a * th
        rows.append([n, Q, d, s, (d / Q) ** 2, Om])
    return np.array(rows)


def selfcheck(D):
    n, Q, d, s, F, Om = D.T
    assert np.allclose(F, n / (Q - n), rtol=1e-9)
    assert np.allclose(Om, (Q - n) / Q, rtol=1e-5)
    assert np.allclose(Om, Q ** 2 / (Q ** 2 + d ** 2), rtol=1e-5)
    assert np.allclose(F, np.tan(s / Q) ** 2, rtol=1e-9)


def run(D):
    from pysr import PySRRegressor
    n, Q, d, s, F, Om = D.T
    jobs = {'A': (np.c_[n, Q], F, ['n', 'q']), 'B': (np.c_[n, Q], Om, ['n', 'q']),
            'C': (np.c_[d, Q], Om, ['d', 'q']), 'D': (np.c_[s, Q], F, ['s', 'q'])}
    out = {}
    for k, (Xk, yk, names) in jobs.items():
        m = PySRRegressor(niterations=60, timeout_in_seconds=300, binary_operators=['+', '-', '*', '/'],
                          unary_operators=['square', 'sin', 'cos'], maxsize=20, random_state=0,
                          deterministic=True, parallelism='serial', progress=False, verbosity=0,
                          temp_equation_file=True)
        m.fit(Xk, yk, variable_names=names)
        eq = m.equations_
        out[k] = [{'complexity': int(r.complexity), 'loss': float(r.loss), 'eq': str(r.equation)} for _, r in eq.iterrows()]
        print(k, 'front:'); [print('  ', e) for e in out[k]]
    json.dump(out, open(os.path.join(HERE, 'map-failure-pysr-results_v1.0_11-09-2026.json'), 'w'), indent=1)
    return out


if __name__ == '__main__':
    D = data(); selfcheck(D); print('data self-check PASS (geometry == closed forms)')
    run(D)
