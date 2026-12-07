# Null check for the secondary estimator: iid coordinates (true ||Cov||_op = sigma2 exactly), AR(1) in sample index.
import numpy as np, sys
rng = np.random.default_rng(0); sig2 = 0.15; n = 120
for rho in (0.0, 0.85):
    for d in (65536, 331776, 1048576):
        x = np.empty((n, d), np.float32); x[0] = rng.normal(size=d) * np.sqrt(sig2)
        for i in range(1, n): x[i] = rho * x[i-1] + np.sqrt(1 - rho**2) * np.sqrt(sig2) * rng.normal(size=d)
        A, B = x[:60], x[60:]; v = np.linalg.svd(A - A.mean(0), full_matrices=False)[2][0]
        print(f"rho={rho} d={d} split-half K={np.var(B @ v, ddof=1):.3f} (true {sig2})", flush=True)
