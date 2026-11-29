"""PySR checker for the angle chain (11-09-2026). Reads the CSVs written by
angle-chain-check_v1.0_11-09-2026.py. Pre-registered pass bar for a "law": best
non-constant expression beats the constant baseline by >=10% MSE on HELD-OUT data.
Run: /opt/miniconda3/bin/python3 angle-chain-pysr_v1.0_11-09-2026.py
"""
import os, json
import numpy as np, pandas as pd, mpmath as mp
from pysr import PySRRegressor

HERE = os.path.dirname(os.path.abspath(__file__))
OPS = dict(binary_operators=["+", "-", "*", "/"], unary_operators=["log", "sin", "cos"])


def run(name, X, y, split, **kw):
    Xtr, ytr, Xte, yte = X[:split], y[:split], X[split:], y[split:]
    m = PySRRegressor(niterations=60, timeout_in_seconds=300, maxsize=25, populations=24,
                      random_state=0, deterministic=True, parallelism="serial", verbosity=0,
                      progress=False, temp_equation_file=True, **OPS, **kw)
    m.fit(Xtr, ytr)
    base = float(np.mean((yte - ytr.mean()) ** 2))
    eqs = m.equations_[["complexity", "loss", "equation"]]
    best = None
    for i in range(len(eqs)):
        pred = m.predict(Xte, index=i)
        mse = float(np.mean((yte - pred) ** 2)) if np.all(np.isfinite(pred)) else float("inf")
        if best is None or mse < best[0]:
            best = (mse, eqs.iloc[i]["equation"], int(eqs.iloc[i]["complexity"]))
    out = dict(name=name, n_train=split, n_test=len(y) - split, const_test_mse=base,
               best_test_mse=best[0], best_eq=best[1], best_complexity=best[2],
               ratio=best[0] / base if base else None,
               pareto=[(int(r.complexity), float(r.loss), str(r.equation)) for r in eqs.itertuples()])
    print(json.dumps(out, indent=1))
    return out


def main():
    tw = pd.read_csv(os.path.join(HERE, "angle-chain-twins_v1.0_11-09-2026.csv"))
    me = pd.read_csv(os.path.join(HERE, "angle-chain-mersenne_v1.0_11-09-2026.csv"))
    res = {}
    # positive control: unwrapped theta(t) on twins p<3000 -- the checker must recover t/2 ln(t/2pi) - t/2
    sm = tw[tw.p < 3000]
    t = sm.t.values.astype(float)
    yth = np.array([float(mp.siegeltheta(x)) for x in t])
    idx = np.random.RandomState(0).permutation(len(t))
    res["control"] = run("control_unwrapped_theta_vs_t", t[idx, None], yth[idx], int(0.7 * len(t)))
    # (a) wrapped theta (rad) vs p: train p < 50000, test p >= 50000
    p = tw.p.values.astype(float)
    y = np.deg2rad(tw.theta_deg_mod360.values)
    res["a"] = run("a_wrapped_theta_vs_p", p[:, None], y, int((p < 50000).sum()))
    # (b) Mersenne ladder theta/pi vs k (random 70/30 split; only 28 points)
    k = me.k.values.astype(float)
    r = me.theta_over_pi.values
    idx = np.random.RandomState(1).permutation(len(k))
    res["b"] = run("b_mersenne_theta_over_pi_vs_k", k[idx, None], r[idx], 20)
    st = me.step_over_pi.values[1:]; ks = k[1:]
    idx = np.random.RandomState(2).permutation(len(ks))
    res["b_steps"] = run("b_mersenne_step_vs_k", ks[idx, None], st[idx], 19)
    with open(os.path.join(HERE, "angle-chain-pysr-results_v1.0_11-09-2026.json"), "w") as f:
        json.dump(res, f, indent=1)
    # self-check: control must be recovered (test MSE << baseline); wrapped must not pass the bar
    assert res["control"]["ratio"] < 1e-4, "PySR failed the positive control"
    print("PASS-BAR (ratio<=0.9):", {k_: v["ratio"] <= 0.9 for k_, v in res.items()})
    print("self-check OK")


if __name__ == "__main__":
    main()
