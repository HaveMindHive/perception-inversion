"""trackDR4: numerical check of the 4D finite-volume criterion (box recursion) on an exactly
solvable reflection-positive model: the massive free scalar on the d-torus (d = 2, 3, 4).

  log Z(B) = -(1/2) sum_k log(m^2 + sum_mu 4 sin^2(k_mu/2)) + (V/2) log(2 pi)
  (the volume term cancels in every p_i and in Delta_d).

Transfer matrix in any axis is positive and trace class (Gaussian/Mehler kernel), so
  p_i(B) = 2 log Z(B) - log Z(2_i B) >= 0,
  Delta_d(n) = 2^d log Z(n^d) - log Z((2n)^d) = sum_i 2^(d-i) p_i(...) >= 0,
and the recursion Delta_d(2n) <= C_d Delta_d(n)^2 must hold whenever Delta_d(n) <= 2^-10.
Lean constants (BoxRecursion.lean): C4 = 512, eta4 = 2^-10; leading order 480.
2D paper constant: 44 (leading 24). 3D by the same algebra: leading 112.

The lowest excitation above the vacuum on the spatial torus is the zero-momentum one-particle
state, lambda2/lambda1 = exp(-w0), cosh(w0) = 1 + m^2/2.  The criterion predicts
exp(-w0) <= exp(-log2/n) whenever Delta_d(n) <= eta.

Run: python3 -I trackDR4_gaussian-check_v1.0_11-21-2026.py
"""
import itertools, math
import numpy as np

def logZ(sides, m):
    """-(1/2) sum_k log(m^2 + sum 4 sin^2(k/2)) over the lattice torus, no volume constant."""
    grids = np.meshgrid(*[4 * np.sin(np.pi * np.arange(L) / L) ** 2 for L in sides], indexing="ij", sparse=True)
    om = m * m
    for g in grids:
        om = om + g
    return -0.5 * np.log(om).sum()

def p(sides, i, m):
    d = list(sides); d[i] *= 2
    return 2 * logZ(sides, m) - logZ(d, m)

def delta(n, d, m):
    return 2 ** d * logZ([n] * d, m) - logZ([2 * n] * d, m)

def decomp(n, d, m):
    """sum_i 2^(d-i) p_i(box with 2n in axes < i, n in axes >= i)."""
    tot = 0.0
    for i in range(d):
        box = [2 * n] * i + [n] * (d - i)
        tot += 2 ** (d - 1 - i) * p(box, i, m)
    return tot

LEAD = {2: 24, 3: 112, 4: 480}
LEAN_C = {2: 44, 3: None, 4: 512}
ETA = 2 ** -10

if __name__ == "__main__":
    rng = np.random.default_rng(1729)
    # 1. identities and nonnegativity on random boxes
    worst = 0.0
    for _ in range(40):
        d = int(rng.integers(2, 5)); n = int(rng.integers(1, 5)); m = float(rng.uniform(0.05, 3))
        sides = [int(x) for x in rng.integers(1, 6, size=d)]
        for i in range(d):
            assert p(sides, i, m) >= -1e-9, (sides, i, m)
        worst = max(worst, abs(delta(n, d, m) - decomp(n, d, m)))
    print(f"identity Delta_d = sum 2^(d-i) p_i holds, max |diff| = {worst:.2e}; all p_i >= 0 (asserted)")

    # 2. recursion ratio and the eigenvalue bound
    for d in (2, 3, 4):
        print(f"\n--- d = {d}: leading C = {LEAD[d]}, proved C = {LEAN_C[d]} ---")
        print(f"{'m':>5} {'n':>3} {'Delta(n)':>11} {'Delta(2n)':>11} {'ratio D(2n)/D(n)^2':>19} {'small?':>6} {'e^-w0':>8} {'e^-log2/n':>9} {'bound ok':>8}")
        for m in (0.5, 1.0, 1.5, 2.0, 3.0):
            w0 = math.acosh(1 + m * m / 2)
            for n in (1, 2, 3, 4, 6, 8):
                if (4 * n) ** d > 2_000_000:
                    continue
                D1 = delta(n, d, m); D2 = delta(2 * n, d, m)
                assert D1 >= -1e-9 and D2 >= -1e-9
                small = D1 <= ETA
                ratio = D2 / D1 ** 2 if D1 > 1e-300 else float("nan")
                ok = (math.exp(-w0) <= math.exp(-math.log(2) / n)) if small else None
                if small and LEAN_C[d] is not None:
                    assert ratio <= LEAN_C[d], (d, m, n, ratio)
                if small:
                    assert ok, (d, m, n)
                print(f"{m:5.2f} {n:3d} {D1:11.3e} {D2:11.3e} {ratio:19.3f} {'yes' if small else 'no':>6} "
                      f"{math.exp(-w0):8.4f} {math.exp(-math.log(2)/n):9.4f} {str(ok):>8}")
    print("\nAsserted: whenever Delta_d(n) <= 2^-10, Delta_d(2n)/Delta_d(n)^2 <= proved C (d=2: 44, d=4: 512)"
          " and lambda2/lambda1 = e^-w0 <= e^-(log 2)/n.")
