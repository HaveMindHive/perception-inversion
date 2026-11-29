"""Two-observer model on the substrate: L(9,2), L(1729,12), L(8,q)  (v1.0, 11-09-2026).

Lens space L(p,q) = S^3 / Z_p, deck move g(z1,z2) = (zeta z1, zeta^q z2), zeta = e^{2 pi i/p}.
An observer x0 with |z1|^2 = s (s=1 core, s=1/2 Clifford torus; the torus action makes s the only parameter).
 L1  an observer's image g^k x0 is its antipode only for even p (k = p/2); never for p = 9, 1729.
 L2  diameter = pi/2 exactly (mean-over-images proof + core circles); sampled check. No two observers are antipodal.
 L3  cell walls of x0 (Dirichlet domain) = shared mirrors F = 1 between x0 and its images g^k x0;
     wall deck elements listed (fold coordinates for 1729), with the pair separation theta_k and the pair
     leak at F = 1/2 and F = 2 (leak law 2pi[1+(F-1)/sqrt(F^2-2F cos theta+1)], W9).
Run: /opt/miniconda3/bin/python3 <this file>
"""
import math
from collections import Counter
import numpy as np

LENSES = [(9, 2), (1729, 12), (8, 1), (8, 3)]


def leak(F, th): return 2 * math.pi * (1 + (F - 1) / math.sqrt(F * F - 2 * F * math.cos(th) + 1))


def images_cos(p, q, s, y):
    """cos of angle between x0=(sqrt s, sqrt(1-s)) and g^k y for all k; y: (M,2) complex -> (M,p)."""
    k = np.arange(p)
    z1 = np.exp(2j * np.pi * k / p); z2 = np.exp(2j * np.pi * (k * q % p) / p)
    return (math.sqrt(s) * np.outer(y[:, 0], z1) + math.sqrt(1 - s) * np.outer(y[:, 1], z2)).real


def theta_k(p, q, s):
    k = np.arange(p)
    return np.arccos(np.clip(s * np.cos(2 * np.pi * k / p) + (1 - s) * np.cos(2 * np.pi * k * q / p), -1, 1))


def rand_S3(M, rng):
    v = rng.normal(size=(M, 4)); v /= np.linalg.norm(v, axis=1)[:, None]
    return np.c_[v[:, 0] + 1j * v[:, 1], v[:, 2] + 1j * v[:, 3]]


def fold(k): k = int(k); return (k % 7, k % 13, k % 19)


def L1_antipodes():
    res = {}
    for p, q in LENSES:
        ks = [k for k in range(1, p) if (2 * k) % (2 * p) == p and (2 * k * q) % (2 * p) == p]  # k/p = kq/p = 1/2 mod 1
        res[(p, q)] = ks
        th = theta_k(p, q, 0.5)
        if p % 2: assert ks == [] and th.max() < math.pi - 1e-6
        else: assert ks == [p // 2] and abs(th[p // 2] - math.pi) < 1e-12
    return res


def L2_diameter(rng):
    out = {}
    for p, q in LENSES:
        best = 0
        for s in (1.0, 0.75, 0.5, 0.25, 0.0):
            for _ in range(10 if p < 100 else 8):
                y = rand_S3(4000 if p < 100 else 2000, rng)
                c = images_cos(p, q, s, y).max(axis=1)        # nearest lift of y to x0
                best = max(best, float(np.arccos(np.clip(c, -1, 1)).max()))
        # exact bound: the mean over k of cos(angle(x, g^k y)) is 0 (sum of p-th roots of unity), so the
        # nearest lift is always within pi/2; the two core circles (|z1|=1 and |z2|=1) are exactly pi/2 apart.
        y = rand_S3(50, rng)
        assert np.abs(images_cos(p, q, 0.3, y).mean(axis=1)).max() < 1e-12
        assert best <= math.pi / 2 + 1e-9
        core = images_cos(p, q, 1.0, np.array([[0, 1]], dtype=complex))
        assert np.abs(core).max() < 1e-12                     # core-to-core separation exactly pi/2 for every k
        out[(p, q)] = best
    return out


def L3_walls(rng, s=0.5, M=200000):
    out = {}
    for p, q in LENSES:
        cnt = Counter(); gaps = []
        ch = 20000 if p < 100 else 4000
        for _ in range(M // ch):
            y = rand_S3(ch, rng)
            c = images_cos(p, q, s, y)
            idx = np.argsort(-c, axis=1)[:, :2]                   # nearest two images
            i, j = idx[:, 0], idx[:, 1]
            for a, b in zip(i, j):
                k = (b - a) % p; cnt[min(k, p - k)] += 1
            # points near a wall are equidistant from the two images (on the bisector, F = 1)
            ci, cj = c[np.arange(len(y)), i], c[np.arange(len(y)), j]
            near = np.abs(ci - cj) < 1e-4
            gaps.append(np.abs(np.arccos(np.clip(ci[near], -1, 1)) - np.arccos(np.clip(cj[near], -1, 1))).max() if near.any() else 0)
        th = theta_k(p, q, s)
        walls = [(k, n, float(th[k])) for k, n in cnt.most_common() if n >= 0.0005 * M]
        assert max(gaps) < 1e-2
        out[(p, q)] = walls
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(1729)
    A = L1_antipodes()
    print('L1 PASS: antipodal self-images:', {f'L{pq}': v for pq, v in A.items()},
          '| max image angle on Clifford torus:', {f'L{pq}': round(math.degrees(theta_k(*pq, 0.5).max()), 4) for pq in LENSES})
    for pq in LENSES:
        th = theta_k(*pq, 1.0)
        print(f'   core s=1 L{pq}: nearest image angle {math.degrees(th[1:].min()):.5f} deg, farthest {math.degrees(th.max()):.5f} deg')
    D = L2_diameter(rng)
    print('L2 PASS: sampled diameter (deg):', {f'L{pq}': round(math.degrees(v), 3) for pq, v in D.items()})
    W = L3_walls(rng)
    print('L3 PASS: Clifford-torus observer, wall deck elements (k, hits, theta_k deg, pair leak/pi at F=1/2 and F=2):')
    for pq, walls in W.items():
        print(f'   L{pq}:')
        for k, n, th in walls:
            fc = f' fold{fold(k)} / -k fold{fold(-k % pq[0])}' if pq[0] == 1729 else ''
            print(f'      k=+-{k:5d} hits {n:6d} theta {math.degrees(th):9.4f}  leak(1/2) {leak(.5, th)/math.pi:.4f}  leak(2) {leak(2, th)/math.pi:.4f}{fc}')
    print('   reference: antipodal pair (round 1) leak/pi at F=1/2, 2 =', round(leak(.5, math.pi) / math.pi, 4), round(leak(2, math.pi) / math.pi, 4))
    print('ALL PASS')
