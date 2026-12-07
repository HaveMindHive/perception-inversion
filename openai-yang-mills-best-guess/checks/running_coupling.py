"""Running-coupling step counts for a Balaban-type RG (block factor L), pure SU(N) and with N_f quarks.

Convention: beta(g) = -b0 g^3 - b1 g^5, b0 = (11N - 2Nf)/(48 pi^2), b1 = (34N^2/3 - (10N/3 + (N^2-1)/N) Nf)/(16 pi^2)^2.
One block step by L (towards the IR): 1/g'^2 = 1/g^2 - 2 b0 ln L - 2 b1 g^2 ln L (two-loop, Euler step).
Wilson SU(N): beta_W = 2N/g^2 (SU(2): 4/g^2). Dobrushin strong-coupling edge (Bhattacharjee-Bhattacharya bound beta_W < 2/9): SU(2) beta_W < 2/9 <=> g^2 > 18.
"""
from math import pi, log, exp


def b0(N, Nf=0):
    return (11 * N - 2 * Nf) / (48 * pi ** 2)


def b1(N, Nf=0):
    return (34 * N ** 2 / 3 - (10 * N / 3 + (N ** 2 - 1) / N) * Nf) / (16 * pi ** 2) ** 2


def steps(g2_start, g2_end, N, Nf=0, L=2, loops=2, sub=64):
    """Number of L-blockings to run from g2_start (UV) to g2_end (IR); fine Euler substeps."""
    x, k, dl = 1 / g2_start, 0, log(L) / sub
    while 1 / x < g2_end:
        for _ in range(sub):
            x -= 2 * b0(N, Nf) * dl + (2 * b1(N, Nf) * dl / x if loops == 2 else 0)
            if x <= 0:
                return k + 1
        k += 1
    return k


if __name__ == "__main__":
    # one-loop beta_W drift per doubling, SU(2): one-loop value 0.257
    d = 4 * 2 * b0(2) * log(2)
    assert abs(d - 0.2574) < 1e-3, d
    # asymptotic-freedom bound on flavours: b0 > 0 iff Nf < 11N/2
    assert b0(3, 16) > 0 and b0(3, 17) < 0
    # one-loop closed form vs iteration
    g0, g1 = 1.0, 18.0
    closed = (1 / g0 - 1 / g1) / (2 * b0(2) * log(2))
    it = steps(g0, g1, 2, loops=1)
    assert abs(it - closed) <= 1, (it, closed)
    print(f"SU(2) one-loop dbeta_W per doubling = {d:.4f}")
    print("Window from Balaban-small g^2 to Dobrushin g^2 = 18 (SU(2), L = 2):")
    for gs in (0.1, 0.5, 1.0, 2.0):
        n1, n2 = steps(gs, 18, 2, loops=1), steps(gs, 18, 2)
        print(f"  g^2 = {gs:4}: one-loop {n1:4d} doublings (scale x{2.0 ** n1:.2e}), two-loop {n2:4d}")
        assert n2 <= n1  # b1 > 0 accelerates the IR growth
    print("SU(3) pure, Nf=2, Nf=3: b0 =", [round(b0(3, n), 5) for n in (0, 2, 3)])
    print("ok")
