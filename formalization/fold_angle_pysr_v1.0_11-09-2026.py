"""PySR check: which fold-line angles give 135 deg at Q=7, and what law does each follow (v1.0, 11-09-2026).

Data: Q = 3..200. a = last fraction below 1, b = first above 1 (b = 1/a always).
Odd Q=2m+1: a = m/(m+1).  Even Q=2m: a = (m-1)/(m+1) (1 itself is the balance, skipped here).
Features: Q, a, b, p = Q mod 2.  Targets (degrees):
  T0 hyperbola transverse axis of (F+1)(n-Q) = -Q   (derived from the fold line)
  T1 atan(a)                                         (derived)
  T2 atan(b) - atan(a)                               (derived: angle between the pair as vectors)
  T3 graph slope angle at n = Q/2: atan(4/Q)          (derived)
  T4 180*a                                           (the doc's reading: fraction times pi, not derived)
Run: /opt/miniconda3/bin/python3 fold_angle_pysr_v1.0_11-09-2026.py
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def data():
    rows, ys = [], []
    for Q in range(3, 201):
        m = Q // 2
        a = m / (m + 1) if Q % 2 else (m - 1) / (m + 1)
        b = 1 / a
        rows.append([Q, a, b, Q % 2])
        ys.append([
            math.degrees(math.atan2(math.sqrt(Q), -math.sqrt(Q))),
            math.degrees(math.atan(a)),
            math.degrees(math.atan(b) - math.atan(a)),
            math.degrees(math.atan(4 / Q)),
            180 * a,
        ])
    return np.array(rows, float), np.array(ys, float)


def selfcheck(X, Y):
    i7 = list(X[:, 0]).index(7)
    assert abs(Y[i7, 0] - 135) < 1e-9 and abs(Y[i7, 4] - 135) < 1e-9
    assert all(abs(Y[i, 0] - 135) < 1e-9 for i in range(len(X)))        # generic
    hits4 = [int(X[i, 0]) for i in range(len(X)) if abs(Y[i, 4] - 135) < 1e-9]
    assert hits4 == [7, 14], hits4   # 3/4 is last-below-1 at Q=7 (odd) and Q=14 (even, 6/8)
    assert not any(abs(Y[i7, k] - 135) < 1e-6 for k in (1, 2, 3))
    assert np.allclose(X[:, 1] * X[:, 2], 1)


if __name__ == "__main__":
    X, Y = data()
    selfcheck(X, Y)
    from pysr import PySRRegressor
    model = PySRRegressor(
        niterations=100, timeout_in_seconds=600, populations=24, maxsize=20,
        binary_operators=["+", "-", "*", "/"], unary_operators=["atan", "sqrt"],
        deterministic=True, parallelism="serial", random_state=1729, progress=False, verbosity=0,
        temp_equation_file=True,
    )
    model.fit(X, Y, variable_names=["Qo", "a", "b", "p"])
    names = ["T0 hyperbola axis", "T1 atan(a)", "T2 atan(b)-atan(a)", "T3 atan(4/Q)", "T4 doc 180*a"]
    out = {}
    i7 = list(X[:, 0]).index(7)
    for k, eqs in enumerate(model.equations_):
        front = [{"complexity": int(r.complexity), "loss": float(r.loss), "eq": str(r.equation)} for r in eqs.itertuples()]
        best = model.get_best()[k]
        pred7 = float(model.predict(X[i7:i7 + 1])[0, k])
        out[names[k]] = {"best": str(best.equation), "best_loss": float(best.loss), "pred_Q7": pred7, "front": front}
        print(f"\n== {names[k]}  best: {best.equation}  loss={best.loss:.3g}  Q7->{pred7:.6f}")
        for f in front:
            print(f"   c={f['complexity']:2d} loss={f['loss']:.3g}  {f['eq']}")
    with open(os.path.join(HERE, "fold_angle_pysr_results_v1.0_11-09-2026.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("SELF-CHECK PASSED; PySR done")
