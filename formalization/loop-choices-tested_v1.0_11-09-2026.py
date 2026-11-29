"""Loop choices tested: A L(9,2), B L(8,q) all q, C L(1729,12), D L(13832,q)   (v1.0, 11-09-2026).

tUrUq asked to test every loop choice for the vessel ("walk a closed loop in equal steps; what do you
meet halfway?"). Same machinery as two-observer-lens_v1.0_11-09-2026.py:
  deck move g(z1,z2) = (zeta z1, zeta^q z2), zeta = e^{2 pi i/p};
  [1=-1] map = c(z1,z2) = (conj z1, conj z2) (09-27 lift), c g c = g^-1; its fixed circles
  C_k = Fix(g^k c) = {(t1 e^{i pi k/p}, t2 e^{i pi k q/p})}.
Fold coordinates (r7, r13, r19) only. No winners picked: every option gets the same rows.
Run: /opt/miniconda3/bin/python3 loop-choices-tested_v1.0_11-09-2026.py
"""
import math
from math import gcd
import numpy as np
import mpmath as mp
from sympy import isprime, nextprime

fold = lambda k: (k % 7, k % 13, k % 19)
DEG = lambda x: math.degrees(x)


# ---------------------------------------------------------------- group arithmetic (exact, integers)
def order(q, p):
    k, x = 1, q % p
    while x != 1: x, k = x * q % p, k + 1
    return k


def minus_one_power(q, p):
    """smallest k with q^k = -1 mod p, or None"""
    x = 1
    for k in range(1, order(q, p) + 1):
        x = x * q % p
        if x == p - 1: return k
    return None


def homeo_class(q, p):
    qi = pow(q, -1, p)
    return sorted({q % p, -q % p, qi, -qi % p})


def squares(p): return {n * n % p for n in range(p)}


def chirality(q, p):
    """[cited] Reidemeister/Brody: L(p,q) has an orientation-reversing self-homeomorphism iff q^2 = -1 mod p.
    [cited] Whitehead: orientation-preserving homotopy equivalence L(p,q) -> L(p,q') iff q q' = n^2 mod p.
    L(p,-q) is L(p,q) with orientation reversed, so 'homotopy-amphichiral' iff -q^2 is a square, i.e. -1 is."""
    homeo_amph = (q * q) % p == p - 1
    homot_amph = (-q * q) % p in squares(p)
    return homeo_amph, homot_amph


def involution_classes(p):
    """orbits of k -> k+2 on Z_p = number of [1=-1] fixed circles (09-27 derivation)."""
    seen, orbits = set(), 0
    for k in range(p):
        if k in seen: continue
        orbits += 1; j = k
        while j not in seen: seen.add(j); j = (j + 2) % p
    return orbits


# ---------------------------------------------------------------- geometry on S^3
def g_pow(p, q, k, z):
    return np.c_[z[:, 0] * np.exp(2j * np.pi * k / p), z[:, 1] * np.exp(2j * np.pi * (k * q % p) / p)]


def circle_dist(p, q, z, ks):
    """angle from unit z (M,2) to the nearest fixed circle C_k, k in ks"""
    ks = np.asarray(list(ks))
    a = (np.outer(z[:, 0], np.exp(-1j * np.pi * ks / p))).imag      # off-plane components (exact residual)
    b = (np.outer(z[:, 1], np.exp(-1j * np.pi * (ks * q % (2 * p)) / p))).imag
    return np.arcsin(np.sqrt(np.clip((a * a + b * b).min(axis=1), 0, 1)))


def check_fixed_circles(p, q, rng):
    """C_k fixed pointwise by g^k c, pairwise disjoint, g maps C_k -> C_{k+2}."""
    t = rng.uniform(0, 2 * np.pi, 50)
    for k in range(p):
        z = np.c_[np.cos(t) * np.exp(1j * np.pi * k / p), np.sin(t) * np.exp(1j * np.pi * k * q / p)]
        h = g_pow(p, q, k, np.conj(z))
        assert np.abs(h - z).max() < 1e-12
        gz = g_pow(p, q, 1, z)
        assert circle_dist(p, q, gz, [(k + 2) % p]).max() < 1e-7
    # disjoint: principal angles between planes C_j, C_k are dist(pi(j-k)/p) and dist(pi(j-k)q/p) mod pi
    mins = []
    for d in range(1, p):
        a1 = abs(math.sin(math.pi * d / p)); a2 = abs(math.sin(math.pi * d * q / p))
        mins.append(min(a1, a2))
    assert min(mins) > 1e-12
    return True


def shared_hole(x, y):
    """far common hole H* = -(x+y)/|x+y| (R^4); None if y = -x (then every mirror point qualifies)."""
    s = x + y; n = np.linalg.norm(np.c_[s.real, s.imag], axis=1)
    return None if n.min() < 1e-12 else -s / n[:, None]


def F_pair(zz, x, y):
    return (np.abs(zz - x) ** 2).sum(1) / (np.abs(zz - y) ** 2).sum(1)


def rand_S3(M, rng):
    v = rng.normal(size=(M, 4)); v /= np.linalg.norm(v, axis=1)[:, None]
    return np.c_[v[:, 0] + 1j * v[:, 1], v[:, 2] + 1j * v[:, 3]]


def walls(p, q, rng, M=40000, s=0.5):
    """sampled Dirichlet walls of a Clifford-torus observer: deck pairs (+-k) of nearest two images."""
    k = np.arange(p)
    z1 = np.exp(2j * np.pi * k / p); z2 = np.exp(2j * np.pi * (k * q % p) / p)
    from collections import Counter
    cnt = Counter(); ch = max(200, min(20000, 4_000_000 // p))
    for _ in range(max(1, M // ch)):
        y = rand_S3(ch, rng)
        c = (math.sqrt(s) * np.outer(y[:, 0], z1) + math.sqrt(1 - s) * np.outer(y[:, 1], z2)).real
        idx = np.argpartition(-c, 2, axis=1)[:, :2]
        for a, b in idx:
            d = (b - a) % p; cnt[min(d, p - d)] += 1
    tot = sum(cnt.values())
    return sorted(int(d) for d, n in cnt.items() if n >= 0.002 * tot)


# ---------------------------------------------------------------- per-option row
def row(name, p, q, rng, wall_list=None):
    R = {'name': name, 'p': p, 'q': q}
    # [1=-1] fixed set
    R['fix_circles'] = involution_classes(p)
    assert R['fix_circles'] == gcd(2, p)
    R['fix_addresses'] = sum(1 for n in range(p) if (-n) % p == n)
    assert R['fix_addresses'] == gcd(2, p)
    # halfway / antipode as deck image
    R['antipode_k'] = [k for k in range(1, p) if 2 * k == p and (k * q) % p == p // 2]
    assert R['antipode_k'] == ([p // 2] if p % 2 == 0 else [])
    # step angles on the two axes
    R['step1'] = 360 / p; R['step2'] = 360 * (q % p) / p % 360
    # reachability of 135 and 135.18 (the Riemann-Siegel reading at 138)
    R['reach'] = {}
    for target in (135.0, TH138):
        k = round(target * p / 360); ang = k * 360 / p
        R['reach'][target] = (k, ang, ang - target, (k * q % p) * 360 / p)
    R['135_exact'] = (3 * p) % 8 == 0
    # twist
    R['ord'] = order(q, p); R['minus1'] = minus_one_power(q, p)
    R['class'] = homeo_class(q, p) if p < 20000 else None
    R['chiral'] = chirality(q, p)
    # deck swap of a pair (x, g^k x) exists only for 2k = 0 (k = p/2); check F -> 1/F under it numerically
    x = rand_S3(1, rng); zz = rand_S3(200, rng)
    if p % 2 == 0:
        y = g_pow(p, q, p // 2, x)
        assert np.abs(y + x).max() < 1e-12 and shared_hole(x, y) is None
        Fz = F_pair(zz, x, y); Fg = F_pair(g_pow(p, q, p // 2, zz), x, y)
        assert np.abs(Fg * Fz - 1).max() < 1e-9          # the deck element itself is the observer swap
    R['deck_swaps'] = [k for k in range(1, p) if (2 * k) % p == 0]
    # H* on the [1=-1] locus: observer ON the locus vs random observers (null)
    tt = rng.uniform(0, 2 * np.pi)
    x_on = np.array([[math.cos(tt) + 0j, math.sin(tt) + 0j]])          # on C_0
    test_k = list(range(1, min(p, 40))) + ([p // 2 - 1] if p > 80 else [])
    on_d, off_d = [], []
    xr = rand_S3(1, rng)
    for k in test_k:
        if 2 * k % p == 0: continue
        for xx, store in ((x_on, on_d), (xr, off_d)):
            H = shared_hole(xx, g_pow(p, q, k, xx))
            # H* fixed by h_k = g^k c  (x on C_0 => c x = x, h_k swaps x and g^k x) => on C_k
            store.append(float(circle_dist(p, q, H, [k % p] if store is on_d else range(p))[0]))
    R['Hstar_on_locus_maxdist'] = max(on_d); R['Hstar_random_min_dist'] = min(off_d)
    assert R['Hstar_on_locus_maxdist'] < 1e-9
    # walls
    R['walls'] = wall_list if wall_list is not None else walls(p, q, rng)
    # special elements and the fold points
    tw = {pow(q, j, p) for j in range(R['ord'])}; tw |= {(-t) % p for t in tw}
    special = {0: 'observer itself', p - 1: '[1=-1] step (-1)'}
    if p % 2 == 0: special[p // 2] = 'antipode (turned over)'
    for t in tw: special.setdefault(t, 'twist orbit +-q^j')
    for w in R['walls']:
        special.setdefault(w, 'cell wall'); special.setdefault(p - w, 'cell wall')
    R['special'] = special
    R['fold_points'] = {n: (n % p, special.get(n % p, '-'), (n % p) * 360 / p) for n in (138, 1728)}
    return R


def gap_midpoints(N):
    out, a = [], 3
    while True:
        b = nextprime(a)
        if b > N: return out
        out.append((a + b) // 2); a = b


def null_rates(R, mids):
    p, S = R['p'], R['special']
    return len(S) / p, sum(1 for m in mids if m % p in S) / len(mids)


# ---------------------------------------------------------------- hyperbolic (screw) turns
def hyperbolic_checks(p, lam=None):
    """u-chart of the two-observer sphere (A = 0, B = inf). Screw turn g(u) = lam*zeta*u.
    [1=-1] = c(u) = 1/u (orientation-preserving, as on the lens); c g c = g^-1; h_j = g^j c."""
    lam = lam or 1 + 0.5 / p                         # any lam > 1; kept near 1 so lam^(4p) stays finite
    zeta = complex(math.cos(2 * math.pi / p), math.sin(2 * math.pi / p))
    g = lambda u, n=1: (lam * zeta) ** n * u
    c = lambda u: 1 / u
    u = complex(0.37, -0.81)
    assert abs(c(g(c(u))) - g(u, -1)) < 1e-12
    # infinite order: |g^n u| = lam^n |u| never returns
    assert all(abs(abs(g(u, n)) - abs(u)) > 1e-9 for n in range(1, 4 * p + 1))
    # rotation part still closes after p steps (address n mod p survives)
    assert abs(g(u, p) / abs(g(u, p)) - u / abs(u)) < 1e-9
    # conjugation shifts h_j -> h_{j+2}: involution classes on Z = orbits of j -> j+2 = 2 for every p
    h = lambda j, v: (lam * zeta) ** j / v
    assert abs(g(h(0, g(u, -1))) - h(2, u)) < 1e-12
    # fixed points on the torus C*/<g>: h_0 -> +-1, h_1 -> +-sqrt(lam zeta); none G-equivalent
    pts = [1, -1, (lam * zeta) ** 0.5, -(lam * zeta) ** 0.5]
    def same(a, b):
        n = round(math.log(abs(b) / abs(a)) / math.log(lam))
        return abs(abs(b) / abs(a) - lam ** n) < 1e-9 and abs(g(a, n) - b) < 1e-9
    assert not any(same(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
    for j, P in ((0, pts[:2]), (1, pts[2:])):
        for v in P: assert abs(h(j, v) - v) < 1e-12
    # halfway (p even): rotation part -1 after p/2 steps, but scale lam^(p/2): turned over, one half-lap up
    half = g(u, p // 2) / u if p % 2 == 0 else None
    return {'torus_fixed_points': 4, 'involution_classes': 2, 'addresses_fixed_by_n->-n_on_Z': 1,
            'halfway_factor': half}


if __name__ == '__main__':
    rng = np.random.default_rng(1729)
    mp.mp.dps = 40
    t_alpha = 138 / mp.log(mp.mpf(139) / 137)
    TH138 = float(mp.degrees(mp.siegeltheta(t_alpha) % (2 * mp.pi)))
    assert abs(TH138 - 135.1807) < 1e-3
    print(f'Riemann-Siegel angle at 138: {TH138:.4f} deg')

    # --- D: which q hold B and C together
    P = 13832
    assert P == 8 * 1729 == 2 ** 3 + 24 ** 3 == 18 ** 3 + 20 ** 3          # [structure] 8*(1^3+12^3), 8*(9^3+10^3)
    cubeneg = [q for q in range(1, P) if gcd(q, P) == 1 and pow(q, 3, P) == P - 1]
    assert len(cubeneg) == 27                                              # 1 (mod 8: q=7) x 27 (mod 1729)
    hold = [q for q in cubeneg if q % 1729 in (12, 144, 1585, 1717)]
    assert len(hold) == 2 and hold[0] == 5199
    assert 5199 % 1729 == 12 and 5199 % 8 == 7 and homeo_class(5199, P) == sorted({5199, P - 5199, pow(5199, -1, P), P - pow(5199, -1, P)})
    assert pow(5199, -1, P) == hold[1]
    print('D: q with q^3 = -1 mod 13832:', len(cubeneg), '| also in the 1729 twist class {12,144,1585,1717}:', hold,
          '(one lens class)')
    print('D covers: L(13832,q) = L(8, q mod 8)/Z_1729 = L(1729, q mod 1729)/Z_8; for q=5199 -> L(8,7) and L(1729,12)')
    # the two sublenses: g^1729 = (e^{2pi i/8}, e^{2pi i 5199*1729/13832}) acts as L(8, 5199 mod 8)
    assert (5199 * 1729) % P == 1729 * (5199 % 8) % P and (5199 * 8) % P == 8 * (5199 % 1729) % P

    # --- B: all q mod 8
    print('B: q mod 8 with q^k = -1:', {q: minus_one_power(q, 8) for q in (1, 3, 5, 7)},
          '| q^3 = -1 only for q = 7:', [q for q in (1, 3, 5, 7) if pow(q, 3, 8) == 7])

    rows = [row('A', 9, 2, rng)] + [row('B', 8, q, rng) for q in (1, 3, 5, 7)] + \
           [row('C', 1729, 12, rng, wall_list=[1, 143, 144])] + [row('D', P, 5199, rng)]
    # C walls: reuse the 200 000-sample result from two-observer-lens (same observer); quick re-sample to confirm
    wc = walls(1729, 12, rng, M=60000)
    assert set(wc) >= {1} and set(wc) <= {1, 143, 144}, wc
    mids = [m for m in gap_midpoints(20000) if not isprime(m)]
    assert 138 in mids and 1728 in mids

    for R in rows:
        p, q = R['p'], R['q']
        print(f"\n== {R['name']}  L({p},{q})")
        print(f"  [1=-1] fixed circles {R['fix_circles']} | fixed addresses of n->-n {R['fix_addresses']}")
        print(f"  halfway: antipode is deck image k = {R['antipode_k'] or 'never (void between ' + str(p // 2) + ' and ' + str(p // 2 + 1) + ')'}"
              f" | deck elements swapping a pair: {R['deck_swaps']}")
        print(f"  step: axis1 {R['step1']:.6f} deg, axis2 {R['step2']:.6f} deg | 135 exact: {R['135_exact']}")
        for tgt, (k, ang, err, ax2) in R['reach'].items():
            print(f"    nearest to {tgt:.4f}: k={k} -> {ang:.5f} deg (off {err:+.5f}); second axis {ax2:.4f} deg")
        print(f"  twist order {R['ord']} | q^k = -1 at k = {R['minus1']} | class {R['class']}")
        print(f"  chirality: homeo-amphichiral {R['chiral'][0]}, homotopy-amphichiral {R['chiral'][1]}")
        print(f"  H*: observer on [1=-1] loop -> H* on loop (max dist {R['Hstar_on_locus_maxdist']:.1e});"
              f" random observer min dist {R['Hstar_random_min_dist']:.4f} rad")
        print(f"  walls (Clifford observer): +-{R['walls']}  (mod 8, fold coords): {[(w % 8, fold(w)) for w in R['walls']]}")
        print(f"  null for closeness: half a step = {R['step1'] / 2:.5f} deg, so any target lands within that")
        for n, (r, lab, ang) in R['fold_points'].items():
            print(f"  fold point {n}: residue {r} ({ang:.4f} deg) -> {lab}")
        sp, mp_rate = null_rates(R, mids)
        R['null'] = (sp, mp_rate)
        print(f"  null: special set share {sp:.4f}; share of {len(mids)} prime-gap midpoints < 20000 landing special {mp_rate:.4f}")

    # cube null: 1728 = 0 mod 8 and mod 9 because 12 = 2^2*3; share of cubes k^3 with both: 1/6
    share = sum(1 for k in range(1, 6001) if (k ** 3) % 72 == 0) / 6000
    assert abs(share - 1 / 6) < 1e-3
    print(f'\ncubes k^3 that are 0 mod 8 and mod 9: {share:.4f} (= 1/6, forced by 2|k and 3|k)')

    # D: where 1728 sits: one step short of g^1729, the pure eighth-turn (B generator)
    assert 1729 * 360 / P == 45.0 and (1729 % 8, 1729 % 1729) == (1, 0)
    print('D: element 1729 = eighth turn (45 deg) = generator of the B part; 1728 is one step short of it:',
          f'{1728 * 360 / P:.4f} deg')

    # D's generator turns the second axis by 3/8 turn + 12 small steps, forced by q = 7 mod 8 and q = 12 mod 1729
    assert 5199 == 3 * 1729 + 12
    a2 = {j: ((12 + 1729 * j) * 360 / P) % 360 for j in (1, 3, 5, 7)}
    assert abs(a2[3] - (135 + 12 * 360 / P)) < 1e-9
    print('D second-axis step for q = 12 + 1729 j (j odd):', {12 + 1729 * j: round(v, 4) for j, v in a2.items()},
          '| q^3 = -1 picks j = 3 -> 135 deg + 12 steps')

    print('\nHyperbolic (screw) turns:')
    for name, p in (('A', 9), ('B', 8), ('C', 1729), ('D', P)):
        H = hyperbolic_checks(p)
        print(f'  {name} p={p}: {H}')
    # chirality survey (null): share of p <= 2000 for which -1 is not a square (homotopy-chiral for every q)
    chir = sum(1 for p in range(3, 2001) if (p - 1) not in squares(p)) / 1998
    print(f'null: share of p in 3..2000 where every L(p,q) is chiral even up to homotopy: {chir:.3f}')
    print('\nALL PASS')
