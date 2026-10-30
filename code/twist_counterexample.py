"""Counterexample to Lemma Y* (paper, Section 7) on the periodic 2^4 box, in exact rational arithmetic.
Run: python3 twist_counterexample.py        (about a minute; all asserts must pass)

Lemma Y*: on a periodic box with an 't Hooft twist, W1, W2 > 0 positive definite and W2/W1 nondecreasing in theta
imply Z^-(W2)/Z(W2) >= Z^-(W1)/Z(W1).  Weights (b_n = coefficient of chi_{n/2}, eps = 1e-20):
    W1 = 1 + eps h1,  h1 = 10.1 chi_1/2 + chi_1 + 80 chi_3/2 + 0.5 chi_2 + 0.1 chi_5/2 + 0.01 chi_3
    W2 = W1 g,        g  = 1 + eps q,  q = -10 chi_1/2 + chi_3/2   (q' = -24 + 24 x^2 <= 0 in x = cos theta)

Enclosure lemma (proof sketch in the paper, Section 7; the cycle structure is checked here by enumeration).  Write W = b_0 (1 + eps h)
with h free of the constant term; Z / b_0^96 = sum over plaquette sets S of eps^|S| I(S), and Z^- likewise.  A set S
contributes to D = Z - Z^- only if it contains a Z_2 plaquette cycle with odd pairing with the twist stack.  On the
2^4 box the smallest such cycles are exactly the 4 flat [12]-sheets of 4 plaquettes (enumerated below), so
    D = 2 eps^4 * 4 * Phi_4(h) + E,  Phi_4(h) = sum over half-integer spins j of (b_j(h)/(2j+1))^4,
    |E| <= 2 sum_{k > 4} C(96, k) (eps H)^k,  |Z/b_0^96 - 1| <= sum_{k >= 1} C(96, k) (eps H)^k,
with H = sum_n |b_n(h)| (n + 1) >= sup|h|.  All quantities are exact Fractions, so the enclosure is rigorous.
Validation: the same enclosure contains the exact value on the 2 x 2 torus (one sheet, 4 plaquettes).
"""
import itertools
import math
from fractions import Fraction as Fr


# SU(2) class functions as coefficient lists a[n] of chi_{n/2}
def mul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for p, x in enumerate(a):
        for q, y in enumerate(b):
            if x and y:
                for r in range(abs(p - q), p + q + 1, 2):       # chi_p chi_q = sum_{r = |p-q|, step 2}^{p+q} chi_r
                    out[r] += x * y
    return out


def twist(a):
    return [x if n % 2 == 0 else -x for n, x in enumerate(a)]


def ratio_surface(a, genus, N):
    """Z^-/Z on a closed orientable surface of genus g with N plaquettes and one central twist (exact)."""
    Z = Zm = Fr(0)
    for n, x in enumerate(a):
        d = n + 1
        t = Fr(d) ** (2 - 2 * genus) * (x / d) ** N
        Z += t
        Zm += t if n % 2 == 0 else -t
    return Zm / Z


def ratio_pillow(a, k):
    """Z^-/Z on the 'pillow': k plaquettes glued along one common boundary loop, one of them twisted (exact)."""
    P = a
    for _ in range(k - 2):
        P = mul(P, a)
    return mul(P, twist(a))[0] / mul(P, a)[0]


T_, S_ = Fr(10), Fr(1)
H1_ = [Fr(0), T_ + Fr(1, 10), Fr(1), Fr(80), Fr(1, 2), Fr(1, 10), Fr(1, 100)]
Q_ = [Fr(0), -T_, Fr(0), S_]


def pair_eps(eps):
    W1 = [Fr(1)] + [eps * x for x in H1_[1:]]
    g = [Fr(1)] + [eps * x for x in Q_[1:]]
    return W1, g, mul(W1, g)


def hnorm(W, eps):
    h = [Fr(0)] + [x / W[0] / eps for x in W[1:]]
    return h, sum(abs(x) * (n + 1) for n, x in enumerate(h))


def Phi(h, A):
    return sum((x / (n + 1)) ** A for n, x in enumerate(h) if n % 2 == 1)


def binom_tail(n, x, k0):
    return sum(Fr(math.comb(n, k)) * x ** k for k in range(k0, n + 1))


def ratio_bounds(h, H, eps, nplaq, nsheets, A):
    """Rigorous enclosure [lo, hi] of D/Z = 1 - Z^-/Z when the minimal twist-sensitive sets are nsheets flat sheets
    of A plaquettes among nplaq plaquettes."""
    x = eps * H
    lead = 2 * nsheets * eps ** A * Phi(h, A)
    E = 2 * binom_tail(nplaq, x, A + 1)
    V = binom_tail(nplaq, x, 1)
    assert V < 1
    return (lead - E) / (1 + V), (lead + E) / (1 - V)


def enumerate_cycles_2444():
    """Z_2 plaquette cycles of size <= 4 on the periodic 2^4 box and their pairing with the twist stack."""
    L, d = 2, 4
    sites = list(itertools.product(range(L), repeat=d))
    lid = {(x, mu): i for i, (x, mu) in enumerate(itertools.product(sites, range(d)))}

    def sh(x, mu):
        y = list(x)
        y[mu] = (y[mu] + 1) % L
        return tuple(y)
    bmask, stack, info = [], set(), []
    for x in sites:
        for mu in range(d):
            for nu in range(mu + 1, d):
                m = 0
                for l in (lid[(x, mu)], lid[(sh(x, mu), nu)], lid[(sh(x, nu), mu)], lid[(x, nu)]):
                    m ^= 1 << l
                bmask.append(m)
                info.append((x, mu, nu))
                if (mu, nu) == (0, 1) and x[0] == 0 and x[1] == 0:
                    stack.add(len(bmask) - 1)
    n = len(bmask)
    assert n == 96 and len(stack) == 4
    small = []
    for k in (1, 2, 3):
        for c in itertools.combinations(range(n), k):
            m = 0
            for i in c:
                m ^= bmask[i]
            if m == 0:
                small.append(c)
    pairs = {}
    for i, j in itertools.combinations(range(n), 2):
        pairs.setdefault(bmask[i] ^ bmask[j], []).append((i, j))
    four = set()
    for lst in pairs.values():
        for (a, b), (c, e) in itertools.combinations(lst, 2):
            if len({a, b, c, e}) == 4:
                four.add(tuple(sorted((a, b, c, e))))
    odd_small = [c for c in small if len(set(c) & stack) % 2]
    odd4 = [c for c in four if len(set(c) & stack) % 2]
    flat = all(len({info[i][1:] for i in c}) == 1 and info[c[0]][1:] == (0, 1) and len({info[i][0][2:] for i in c}) == 1
               for c in odd4)
    return len(small), len(four), len(odd_small), len(odd4), flat


if __name__ == "__main__":
    assert -2 * T_ + 20 * S_ <= 0                     # q' <= -2T + 20S <= 0 on [-1, 1]: g nondecreasing in theta
    # validation: enclosure vs exact value on the 2 x 2 torus (genus 1, 4 plaquettes, one sheet)
    for eps in (Fr(1, 10 ** 4), Fr(1, 10 ** 6)):
        for W in pair_eps(eps)[0::2]:
            h, H = hnorm(W, eps)
            lo, hi = ratio_bounds(h, H, eps, 4, 1, 4)
            assert lo <= 1 - ratio_surface(W, 1, 4) <= hi
    print("enclosure contains the exact 2 x 2 torus value for W1 and W2 (eps = 1e-4, 1e-6)")
    # the same pair on 2D complexes (exact values, eps = 1e-6)
    W1, g, W2 = pair_eps(Fr(1, 10 ** 6))
    assert all(x >= 0 for x in W2)
    for gen in (0, 1, 2):
        for N in (4, 6, 10, 16):
            D = ratio_surface(W1, gen, N) - ratio_surface(W2, gen, N)
            assert D > 0
            print(f"  genus {gen}, N = {N}: R(W1) - R(W2) = {float(D):.3e} > 0")
    for k in range(2, 9):
        D = ratio_pillow(W1, k) - ratio_pillow(W2, k)
        print(f"  pillow k = {k}: R(W1) - R(W2) = {float(D):.3e}" + (" > 0" if D > 0 else " (no violation)"))
    nc, n4, nodd, nodd4, flat = enumerate_cycles_2444()
    print(f"2^4 box: Z2 plaquette cycles of size <= 3: {nc}, of size 4: {n4}; odd pairing with the twist stack:"
          f" size <= 3: {nodd}, size 4: {nodd4}, all flat [12]-sheets: {flat}")
    assert nodd == 0 and nodd4 == 4 and flat
    # the certificate on the 2^4 box
    eps = Fr(1, 10 ** 20)
    W1, g, W2 = pair_eps(eps)
    assert all(x >= 0 for x in W1) and all(x >= 0 for x in W2)                    # both positive definite
    h1, H1 = hnorm(W1, eps)
    h2, H2 = hnorm(W2, eps)
    assert eps * H1 < 1 and eps * H2 < 1 and eps * sum(abs(x) * (n + 1) for n, x in enumerate(Q_)) < 1   # W1, g > 0
    lo1, hi1 = ratio_bounds(h1, H1, eps, 96, 4, 4)
    lo2, hi2 = ratio_bounds(h2, H2, eps, 96, 4, 4)
    gap = lo2 - hi1          # Y* fails iff 1 - R(W2) > 1 - R(W1); certified if lo2 > hi1
    print(f"2^4 box, eps = 1e-20: Phi_4(h1) = {float(Phi(h1, 4)):.1f}, Phi_4(h2) = {float(Phi(h2, 4)):.1f};"
          f" 1 - R(W1) in [{float(lo1):.6e}, {float(hi1):.6e}], 1 - R(W2) in [{float(lo2):.6e}, {float(hi2):.6e}]")
    print(f"R(W1) - R(W2) >= {float(gap):.4e} > 0: Lemma Y* is false on the periodic 2^4 box")
    assert gap > 0
    print("all asserts pass")
