"""Exit condition and chain bookkeeping for the SU(2) Migdal-Kadanoff curvature-drift theorem.
Run: python3 exit_condition.py        (seconds; mpmath interval arithmetic, all asserts must pass)

 1. The chain ends in the cone D_T', T' = 4 sigma* = 5.7046198 (sigma* = rung k = 0 of the ladder).
    The pd exit bound sup|W - 1| <= K_T'(0) - 1 needs K_T'(0) - 1 < 1/18, i.e. T' >= T_D := root of K_T(0) - 1 = 1/18.
    Certified here: T_D in [5.70461982, 5.70461983], so T' = 5.7046198 lies just BELOW T_D and that bound misses by
    about 2e-8 (18 (K_T'(0) - 1) = 1 + 2.1e-8). The chain therefore uses the ratio form of the exit lemma:
 2. Ratio-form exit. For W in D_T (W nonincreasing in theta, W/K_T nondecreasing) and K_T nonincreasing,
    inf W / sup W >= K_T(pi)/K_T(0) =: rho(T). The single-link conditional density of the plaquette model changes by a
    factor in [rho, 1/rho] when one of the 18 partner links changes, so each Dobrushin influence coefficient (total
    variation distance, ||mu - nu|| = sup_A |mu(A) - nu(A)|) is at most (1 - rho)/(1 + rho); Dobrushin's condition
    (sup over links of the row sum < 1) holds if 18 (1 - rho)/(1 + rho) < 1, i.e. rho > 17/19.
    Certified here: rho(T') > 17/19 with 18 (1 - rho)/(1 + rho) <= 0.99811.
 3. Ladder bookkeeping: sigma*, t*, rungs, per-step drift >= 0.02448, step bound N(beta) from the Wilson start.
 4. The closed-form step bound of Corollary 2 uses 0.29529 <= 1/t* (rounded down, so it can only overcount); checked
    against the exact count on the grid beta = k/10^5 in (0, 3.67] in exact rational arithmetic.
"""
import math
from fractions import Fraction

from mpmath import iv, mp

iv.dps = 50
mp.dps = 50
LO = lambda x: mp.mpf(x.a)      # lower / upper endpoints as plain mpf
HI = lambda x: mp.mpf(x.b)


def heat_sums(T, N=40):
    """enclosures of K_T(0) = sum (n+1)^2 e^{-n(n+2)T/4} and K_T(pi) = sum (-1)^n (n+1)^2 e^{-n(n+2)T/4}, with an
    explicit geometric tail bound for n > N (term ratios decrease)"""
    T = iv.mpf(T)
    S0, Sp = iv.mpf(0), iv.mpf(0)
    for n in range(N + 1):
        e = iv.mpf((n + 1) ** 2) * iv.exp(-iv.mpf(n * (n + 2)) * T / 4)
        S0 += e
        Sp += e if n % 2 == 0 else -e
    k = N + 1
    first = iv.mpf((k + 1) ** 2) * iv.exp(-iv.mpf(k * (k + 2)) * T / 4)
    q = (iv.mpf(k + 2) / (k + 1)) ** 2 * iv.exp(-iv.mpf(2 * k + 3) * T / 4)
    assert q.b < 1
    tail = first / (1 - q)
    pad = iv.mpf([-tail.b, tail.b])
    return S0 + iv.mpf([0, tail.b]), Sp + pad


if __name__ == "__main__":
    # 1. T_D, root of K_T(0) - 1 = 1/18 (K_T(0) is decreasing in T)
    f = lambda T: heat_sums(T)[0] - 1 - iv.mpf(1) / 18
    lo, hi = mp.mpf("5.70461982"), mp.mpf("5.70461983")
    assert f(lo).a > 0 and f(hi).b < 0
    Tp = mp.mpf("5.7046198")
    v = f(Tp)
    assert v.a > 0          # T' < T_D: the plain pd exit bound does NOT reach strict inequality at T'
    print(f"1. T_D in [{lo}, {hi}]; at T' = {Tp}: 18 (K_T'(0) - 1) - 1 in [{mp.nstr(18 * LO(v), 4)}, {mp.nstr(18 * HI(v), 4)}] > 0,"
          f" so the exit uses the ratio form")

    # 2. ratio-form exit at T'
    K0, Kp = heat_sums(Tp)
    assert Kp.a > 0
    rho = Kp / K0
    infl = 18 * (1 - rho) / (1 + rho)
    assert rho.a > mp.mpf(17) / 19 and infl.b < 1
    print(f"2. rho(T') = K(pi)/K(0) in [{mp.nstr(LO(rho), 12)}, {mp.nstr(HI(rho), 12)}] > 17/19 = {mp.nstr(mp.mpf(17) / 19, 12)};"
          f" 18 (1 - rho)/(1 + rho) <= {mp.nstr(HI(infl), 6)} < 1: Dobrushin's condition holds on D_T'")

    # 3. ladder bookkeeping (bond-move loss Delta = 1/50, rungs a_k = sigma* 2^(-k/14), k = -14..48)
    Delta = iv.mpf(1) / 50
    sigstar = iv.mpf(Tp) / 4
    sig = lambda t: 1 / (4 / t - iv.mpf(1) / 2 + Delta)
    tstar = 4 / (1 / sigstar + iv.mpf(1) / 2 - Delta)        # sigma(t*) = sigma*
    assert tstar.b < mp.mpf("3.4034")                         # inside the certified bond-move range
    rungs = [sigstar * iv.mpf(2) ** (iv.mpf(-k) / 14) for k in range(-14, 49)]
    t0 = {b: 1 / (iv.mpf(b) / 2 + iv.mpf(1) / 6) for b in ("2.2", "3.67")}
    assert t0["3.67"].a > mp.mpf("0.48828125")                # inside the certified bond-move range
    assert rungs[-1].b <= sig(t0["3.67"]).a                   # smallest rung below the first sigma(t0)
    r = iv.mpf(2) ** (iv.mpf(1) / 14)
    invt_max = 1 / t0["3.67"]
    drift = (iv.mpf(1) / 8 - Delta / 4) * r - (r - 1) * invt_max
    assert drift.a > mp.mpf("0.02448")
    steps = {b: 1 + int(mp.ceil(HI(1 / t0[b] - 1 / tstar) / LO(drift))) for b in t0}
    print(f"3. sigma* = {mp.nstr(LO(sigstar), 9)}, t* = {mp.nstr(HI(tstar), 7)} < 3.4034, rungs a in "
          f"[{mp.nstr(LO(rungs[-1]), 6)}, {mp.nstr(HI(rungs[0]), 6)}], t0 in [{mp.nstr(LO(t0['3.67']), 6)}, {mp.nstr(HI(t0['2.2']), 6)}];"
          f" per-step drift in 1/t >= {mp.nstr(LO(drift), 6)}; MK steps until the iterate lies in D_T': at most "
          f"{steps['2.2']} (beta_W = 2.2), {steps['3.67']} (beta_W = 3.67)")

    # 4. Corollary 2 closed form vs the exact count (1/t* = 1/T' + 3/25 exactly, T' = 5.7046198)
    inv_tstar = Fraction(10 ** 7, 57046198) + Fraction(3, 25)
    q = iv.mpf(inv_tstar.numerator) / inv_tstar.denominator
    assert q.a <= (1 / tstar).b and (1 / tstar).a <= q.b      # same number as the interval t* above
    c, d = Fraction(29529, 10 ** 5), Fraction(2449, 10 ** 5)
    assert c <= inv_tstar
    N = lambda b, c: max(0, math.ceil((b / 2 + Fraction(1, 6) - c) / d)) + 1
    under = sum(N(Fraction(k, 10 ** 5), c) < N(Fraction(k, 10 ** 5), inv_tstar) for k in range(1, 367001))
    under_old = sum(N(Fraction(k, 10 ** 5), Fraction(2953, 10 ** 4)) < N(Fraction(k, 10 ** 5), inv_tstar)
                    for k in range(1, 367001))
    assert under == 0 and under_old > 0
    print(f"4. 1/t* = {mp.nstr(LO(q), 12)} >= 0.29529; on beta = k/10^5 in"
          f" (0, 3.67] the closed form with 0.29529 undercounts at 0 points (with 0.2953: {under_old} points)")
    print("all asserts pass")
