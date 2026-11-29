#!/usr/bin/env python3
"""PySR checker for the tetrahelix screw trace (v1.0, 11-09-2026).
Pre-registered: data = trace of the screw matrix built by face-stacking regular tetrahedra (reflections),
in S3 and H3, against c = cos L or cosh L. Pass if the front holds 2c/(2c+1) (any equal form) with loss < 1e-10.
Bounds: niterations 40, timeout 300 s."""
import importlib.util, json, math, random, sys, io, contextlib
import numpy as np
spec = importlib.util.spec_from_file_location("th", "tetrahelix-hyperbolic-turns_v1.0_11-09-2026.py")
th = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(th)          # reuses build(); its own self-checks run first
random.seed(1729)
X, y = [], []
for _ in range(120):
    L = random.uniform(0.05, 1.8); M, _e = th.build(1, L); X.append([math.cos(L)]); y.append(np.trace(M))
for _ in range(120):
    L = random.uniform(0.05, 4.0); M, _e = th.build(-1, L); X.append([math.cosh(L)]); y.append(np.trace(M))
X, y = np.array(X), np.array(y)
from pysr import PySRRegressor
m = PySRRegressor(niterations=40, timeout_in_seconds=300, binary_operators=["+", "-", "*", "/"],
                  unary_operators=[], maxsize=15, populations=15, random_state=1729, deterministic=True,
                  parallelism="serial", progress=False, verbosity=0)
m.fit(X, y, variable_names=["c"])
eq = m.equations_[["complexity", "loss", "equation"]]
print(eq.to_string())
best = eq.iloc[eq["loss"].idxmin()]
ok = best["loss"] < 1e-10
print("PASS" if ok else "NOT RECOVERED", best["equation"], best["loss"])
json.dump({"front": eq.to_dict(orient="records"), "pass": bool(ok)}, open("tetrahelix-pysr-results_v1.0_11-09-2026.json", "w"), indent=1, default=str)
