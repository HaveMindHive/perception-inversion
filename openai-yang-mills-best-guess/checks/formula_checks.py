"""Independent checks of every number in the running-coupling block (running_coupling.py), plus the GUT facts in
OpenAI's 10-26 post. Re-imports running_coupling.py functions only to compare them against closed forms written here.

Conventions: beta(g) = dg/dln(mu) = -b0 g^3 - b1 g^5, x = 1/g^2, so dx/dln(mu) = 2 b0 + 2 b1/x.
"""
import importlib.util
from fractions import Fraction as Fr
from math import pi, log

spec = importlib.util.spec_from_file_location("oa", __file__.replace("formula_checks.py",
                                                                      "running_coupling.py"))
oa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oa)
K = 16 * pi ** 2


def doublings_exact(g2s, g2e, b0, b1, L=2):
    """Two-loop closed form: integral of dx/(2 b0 + 2 b1/x) = [x - (b1/b0) ln(b0 x + b1)] / (2 b0)."""
    xs, xe = 1 / g2s, 1 / g2e
    dlnmu = (xs - xe - (b1 / b0) * log((b0 * xs + b1) / (b0 * xe + b1))) / (2 * b0)
    return dlnmu / log(L)


def b0_weyl(CA, T_weyl, T_cscalar=0):
    """16 pi^2 b0 with Weyl fermions and complex scalars: 11/3 CA - 2/3 sum T(Weyl) - 1/3 sum T(complex scalar)."""
    return Fr(11, 3) * CA - Fr(2, 3) * T_weyl - Fr(1, 3) * T_cscalar


if __name__ == "__main__":
    # 1. coefficients against textbook closed numbers (16 pi^2 b0 = 11 for SU(3), (16 pi^2)^2 b1 = 102)
    assert abs(oa.b0(3) * K - 11) < 1e-12 and abs(oa.b1(3) * K ** 2 - 102) < 1e-9
    assert abs(oa.b0(3, 6) * K - 7) < 1e-12 and abs(oa.b1(3, 6) * K ** 2 - 26) < 1e-9  # Nf = 6: 7 and 26
    # Dirac quark = 2 Weyl with T = 1/2: Weyl formula must reproduce 11 - 2/3 Nf
    assert b0_weyl(3, Fr(1, 2) * 2 * 6) == 7

    # 2. drift of beta_W = 2N/g^2 per doubling, one loop: 2N * 2 b0 ln 2
    d = 2 * 2 * 2 * oa.b0(2) * log(2)
    assert abs(d - 0.25745) < 1e-4
    # Dobrushin edge: 4/g^2 < 2/9 <=> g^2 > 18
    assert abs(4 / 18 - 2 / 9) < 1e-15

    # 3. step-count table of the draft, Euler (running_coupling.py) vs exact closed forms (here)
    print("g2_start  one-loop(closed)  one-loop(OA)  two-loop(closed)  two-loop(OA)")
    for gs, want1, want2 in ((0.1, 155, 152), (0.5, 31, 29), (1.0, 15, 14), (2.0, 7, 6)):
        c1 = (1 / gs - 1 / 18) / (2 * oa.b0(2) * log(2))
        c2 = doublings_exact(gs, 18, oa.b0(2), oa.b1(2))
        n1, n2 = oa.steps(gs, 18, 2, loops=1), oa.steps(gs, 18, 2)
        print(f"{gs:7}  {c1:16.2f}  {n1:12d}  {c2:16.2f}  {n2:12d}")
        # running_coupling.py counts the step that crosses g^2 = 18, i.e. ceil of the closed form
        assert n1 == -(-c1 // 1) == want1 and n2 == -(-c2 // 1) == want2, (gs, c1, n1, c2, n2)

    # 4. line of constant physics: exact two-loop x(mu) vs 2 b0 l + (b1/b0) ln l, l = ln(mu/Lambda).
    #    Exact: x = 2 b0 l + (b1/b0) ln(b0 x + b1) (Lambda chosen to absorb the integration constant).
    #    Then x - [2 b0 l + (b1/b0) ln l] -> (b1/b0) ln(2 b0^2), a constant, so the "+ o(1)" needs
    #    "+ const + o(1)" or a Lambda in this convention.
    b0, b1 = oa.b0(2), oa.b1(2)
    const = (b1 / b0) * log(2 * b0 ** 2)
    prev = None
    for l in (1e2, 1e4, 1e6, 1e8):
        x = 2 * b0 * l
        for _ in range(200):
            x = 2 * b0 * l + (b1 / b0) * log(b0 * x + b1)
        r = x - 2 * b0 * l - (b1 / b0) * log(l) - const
        if prev is not None:
            assert abs(r) < abs(prev)
        prev = r
    assert abs(prev) < 1e-6
    print(f"LCP: residual after removing const {const:.4f}: {prev:.2e} at ln(mu/Lambda) = 1e8")

    # 5. OpenAI O4: SM not asymptotically free, simplest GUT (our reading: SU(5), 3 x (5bar + 10)) is.
    #    U(1)_Y, GUT normalization (3/5) Y^2, per generation of Weyl fields (Q, u^c, d^c, L, e^c):
    Y2 = 6 * Fr(1, 6) ** 2 + 3 * Fr(2, 3) ** 2 + 3 * Fr(1, 3) ** 2 + 2 * Fr(1, 2) ** 2 + 1
    T1_f = Fr(3, 5) * 3 * Y2
    T1_h = Fr(3, 5) * 2 * Fr(1, 2) ** 2
    bY = -b0_weyl(0, T1_f, T1_h)  # usual sign: b > 0 means Landau pole
    assert bY == Fr(41, 10) and -b0_weyl(0, T1_f) == 4  # not AF with or without the Higgs
    assert b0_weyl(3, 3 * 4 * Fr(1, 2)) == 7  # SU(3) with 3 gens (12 Weyl triplets/antitriplets): AF
    assert b0_weyl(2, 3 * 4 * Fr(1, 2), Fr(1, 2)) == Fr(19, 6)  # SU(2)_L with Higgs: AF
    su5 = b0_weyl(5, 3 * (Fr(1, 2) + Fr(3, 2)))  # T(5bar) = 1/2, T(10) = 3/2
    assert su5 == Fr(43, 3) and su5 > 0
    #    gauge anomaly of 5bar + 10 vanishes: sum q^3 over a traceless Cartan generator q = (2,2,2,-3,-3)
    q = (2, 2, 2, -3, -3)
    a5bar = -sum(t ** 3 for t in q)
    a10 = sum((q[i] + q[j]) ** 3 for i in range(5) for j in range(i + 1, 5))
    assert a5bar + a10 == 0 and a5bar == 30
    #    chiral: 10 x 10 -> 5bar (antisym) and 5bar x 10 -> 5 contain no singlet, so no gauge-invariant mass term;
    #    5bar x 5bar has no singlet either. Check by U(1) charges under q: a mass term needs total charge 0 for all
    #    weight pairs, impossible when the multiset of charges is not symmetric under q -> -q.
    w10 = sorted(q[i] + q[j] for i in range(5) for j in range(i + 1, 5))
    w5b = sorted(-t for t in q)
    for w in (w10, w5b):
        assert sorted(-t for t in w) != w  # not self-conjugate, so no Majorana mass within the rep
    assert sorted(-t for t in w10) != w5b  # 10 is not the conjugate of 5bar, so no Dirac pairing
    print(f"SU(5) GUT 16pi^2 b0 = {su5} > 0 (AF); U(1)_Y b = {bY} (Landau pole); 5bar+10 anomaly-free, chiral")
    print("ok")
