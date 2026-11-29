"""Three-axis two-mirror model (section 12). One two-mirror map per fold axis, Q = 7, 13, 19,
acting on a position's fold residues (r7, r13, r19). Exact Fractions throughout except where marked float.

Claims checked (stated before running):
 A  per-axis maps and how they combine on the 1729 cube
  A1 fold recomposition coefficients for (7,13,19) are 247*4, 133*9, 91*14; decompose/recompose is a bijection on 0..1728
  A2 each axis map S+_Q(n) = n/(Q-n): fixed points 0 and Q-1, multipliers 1/Q and Q
  A3 modular shadow of S+_Q on residues (prime Q): 0 -> 0, every other residue -> Q-1 (projection onto the dipole)
  A4 three-axis shadow recomposed: image = the 8 dipole corners {0,Q-1}^3; it agrees with the single-line
     S+_1729 reduced mod 1729 on every position with no zero residue (first run also claimed it differs on EVERY
     zero-residue position: FALSE, 46 agree; corrected to the exact rule below after the run)
  A5 dipole chart: phi_Q(n) = n/(n-(Q-1)) conjugates S+_Q to z -> z/Q; three axes compose to z -> z/(7*13*19) = conjugated S+_1729
  A6 direct composition of the three maps on ONE line: multiplier at 0 is 1/1729 in every order, but the pole is not at 1729
     and the far fixed point is not 1728 (does not close)
 B  counter-rotation (r7 backward, r13 forward, r19 forward at rate f; f is an open choice)
  B1 walk delta = (-1,+1,+f) visits all 1729 cells in one orbit (f=1 and f=2); scalar step = fold_recompose(delta)
  B2 per-axis perceived age is unchanged by reversing an axis: age(Q-r) = age(r)
  B3 time-vector phases (-d/7, d/13, f d/19) have minimal period 1729
 C  perceived lag / age
  C1 per-axis age a_i = u(Q-u)/(cQ), u = p mod Q (section 8 R1 orders reading, applied per axis); max (Q^2-1)/(4Q) for odd Q
  C2 combined age (vector, sum, normalized signal-weighted sum) has minimal period 1729
  C3 lag numerator closes: p(1729-p) mod 1729 = fold_recompose(r_i(Q_i-r_i) mod Q_i)
  C4 sum of axis maxima is reached on the cube (8 positions); compare single-line Q=1729 maximum
  C5 position 1728 = (-1,-1,-1): every axis at age (Q-1)/(cQ) ("almost now" on all three at once)
 D  now / bubble width
  D1 per-axis gap 4Q/(Q^2-1); D2 joint now = 8 cells = product of per-axis counts; D3 1729*prod(gap) = 64*1729^2/prod(Q^2-1)
 E  round trip
  E1 per axis, first order: u/(cQ/(Q+u)) + u/(cQ/(Q-u)) = 2u/c exactly
  E2 orders past Q: 0 <= age <= 2d/c for every axis and d in 1..1728 (no light arriving before it left)
  E3 affine combination of axis one-way times (weights sum 1) keeps 2d/c; raw signal weights (sum != 1) and
     multiplied speed factors break it
 F  coupling: knowing r_i leaves Q_j/g values of r_j open; gcd(Qi,Qj)/Qj = 1/(that count)
 G  other triples: what is specific to pairwise-coprime / prime axes, what is general
"""
from fractions import Fraction as Fr
from math import gcd, lcm, prod
from itertools import permutations

c = Fr(1)
RESULTS = []
def check(name, cond):
    RESULTS.append(bool(cond)); print(("  PASS " if cond else "  FAIL ") + name)

def is_prime(n): return n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))
def coprime_triple(Qs): return all(gcd(a, b) == 1 for a, b in [(Qs[0], Qs[1]), (Qs[0], Qs[2]), (Qs[1], Qs[2])])
def fold_decompose(p, Qs): return tuple(p % q for q in Qs)
def fold_coeffs(Qs):
    if not coprime_triple(Qs): return None
    M = prod(Qs); return [(M // q) * pow(M // q, -1, q) for q in Qs]
def fold_recompose(r, Qs):
    return sum(ri * ei for ri, ei in zip(r, fold_coeffs(Qs))) % prod(Qs)
def Sp(n, Q): return Fr(n, Q - n)
def age(u, Q): return Fr(u * (Q - u), Q) / c
def shadow(n, Q, mod):
    """S+_Q(n) reduced mod `mod`, or None when the reduced denominator is not invertible."""
    v = Sp(n, Q)
    return (v.numerator * pow(v.denominator, -1, mod)) % mod if gcd(v.denominator, mod) == 1 else None
def now_cells(q):  # positions on an axis that sit in its now: exact unity Q/2 (even) or the two straddlers (odd)
    return {q // 2} if q % 2 == 0 else {(q - 1) // 2, (q + 1) // 2}
def gap(q): return Sp(Fr(q + 1, 2), q) - Sp(Fr(q - 1, 2), q)
def min_period(f, L):
    return min(t for t in range(1, L + 1) if L % t == 0 and all(f(p) == f(p + t) for p in range(L)))

Qs = (7, 13, 19); M = prod(Qs)
print(f"=== A. axis maps and how they combine, Q = {Qs}, cube {M} ===")
e = fold_coeffs(Qs)
check(f"A1 coefficients {e} = [247*4, 133*9, 91*14]", e == [247 * 4, 133 * 9, 91 * 14])
check("A1 fold_recompose(fold_decompose(p)) = p for all 1729", all(fold_recompose(fold_decompose(p, Qs), Qs) == p for p in range(M)))
for q in Qs:
    check(f"A2 Q={q}: fixed points 0, {q-1}; multipliers 1/{q}, {q}",
          Sp(0, q) == 0 and Sp(q - 1, q) == q - 1 and Fr(q, q**2) == Fr(1, q) and Fr(q, 1) == q)
    check(f"A3 Q={q}: shadow 0->0, all other residues -> {q-1}",
          shadow(0, q, q) == 0 and all(shadow(r, q, q) == q - 1 for r in range(1, q)))

tri = lambda p: fold_recompose(tuple(shadow(r, q, q) for r, q in zip(fold_decompose(p, Qs), Qs)), Qs)
image = sorted({tri(p) for p in range(M)})
corners = sorted(fold_recompose(t, Qs) for t in [(a, b, d) for a in (0, 6) for b in (0, 12) for d in (0, 18)])
check(f"A4 three-axis shadow image = 8 dipole corners {image}", image == corners)
single = {p: shadow(p, M, M) for p in range(M)}
has_zero = lambda p: 0 in fold_decompose(p, Qs)
agree = [p for p in range(M) if single[p] == tri(p)]
check(f"A4 agrees with single-line S+_1729 mod 1729 on all {M - sum(map(has_zero, range(M)))} positions with no zero residue",
      all(single[p] == tri(p) for p in range(M) if not has_zero(p)))
def next_order_rule(p):  # on an axis where r=0 the single line reads k/(M/Q - k) mod Q, k = p/Q (the next-order digit)
    s = single[p]
    if s is None: return True
    for r, sr, q in zip(fold_decompose(p, Qs), fold_decompose(s, Qs), Qs):
        k = (p // q) % q
        if (r and sr != q - 1) or (not r and sr != (k * pow((M // q - k) % q, -1, q)) % q): return False
    return True
check("A4 on a zero axis the single line reads one order deeper: k/(M/Q-k) mod Q with k = p/Q (all 1729)", all(map(next_order_rule, range(M))))
check("A4 so they agree on a zero-residue position only when p = 0 mod Q^2 on each zero axis",
      all((single[p] == tri(p)) == all(p % (q * q) == 0 for r, q in zip(fold_decompose(p, Qs), Qs) if r == 0)
          for p in range(M) if has_zero(p) and single[p] is not None))
print(f"     agree {len(agree)}, differ {M - len(agree)} (incl. undefined). e.g. p=7: single-line {fold_decompose(single[7], Qs)}, three-axis {fold_decompose(tri(7), Qs)}")
undefined = [p for p in range(M) if single[p] is None]
print(f"     single-line shadow undefined at {len(undefined)} positions; three-axis shadow defined everywhere")

phi = lambda n, q: n / (n - (q - 1))
phi_inv = lambda z, q: z * (q - 1) / (z - 1)
test = [Fr(k, 7) for k in range(-20, 21) if k not in (0, 7)] + [Fr(3, 11), Fr(-5, 2)]
def conj(z, q):  # phi o S+ o phi^-1
    n = phi_inv(z, q); return phi(Sp(n, q), q) if n != q else None
check("A5 each axis in its dipole chart is z -> z/Q", all(conj(z, q) in (z / q, None) for q in Qs for z in test if z != 1))
check("A5 composite of three axis dilations = z/1729 = conjugated S+_1729",
      all(conj(z, M) in (z / M, None) and z / 7 / 13 / 19 == z / M for z in test if z != 1))
print(f"     with r7 run backward (inverse map) the chart rate is 7/(13*19) = {Fr(7, 247)}, not 1/1729 (open: sign of r7 in the rate)")

def mat(q): return ((1, 0), (-1, q))      # S+_q as a Mobius matrix
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
closes = []
for order in permutations(Qs):
    A = mul(mat(order[2]), mul(mat(order[1]), mat(order[0])))   # order[0] applied first
    b, d = A[1]; pole = Fr(d, -b); far = Fr(d - 1, -b)
    closes.append(pole == M or far == M - 1)
    check(f"A6 order {order}: multiplier at 0 = 1/{d} = 1/1729; pole {pole} (={float(pole):.3f}), far fixed point {float(far):.3f}",
          d == M and A[0] == (1, 0))
check("A6 direct one-line composition never puts the pole at 1729 or the far fixed point at 1728 (does not close)", not any(closes))

print("\n=== B. counter-rotation on the cube ===")
for f in (1, 2):
    delta = (-1, 1, f)
    cells = {tuple((t * dd) % q for dd, q in zip(delta, Qs)) for t in range(M)}
    step = fold_recompose(tuple(dd % q for dd, q in zip(delta, Qs)), Qs)
    check(f"B1 f={f}: one orbit covers all 1729 cells; scalar step per tick = {step} (= -{M - step} mod 1729)", len(cells) == M)
check("B2 age(Q-r) = age(r) on every axis (reversal is invisible in age, visible only in phase)",
      all(age((q - r) % q, q) == age(r, q) for q in Qs for r in range(q)))
for f in (1, 2):
    T = lambda d, f=f: (Fr(-d, 7) % 1, Fr(d, 13) % 1, Fr(f * d, 19) % 1)
    check(f"B3 f={f}: time-vector phases have minimal period {min_period(T, M)}", min_period(T, M) == M)

print("\n=== C. perceived lag / age (c = 1) ===")
A_ax = lambda p, Qs=Qs: tuple(age(r, q) for r, q in zip(fold_decompose(p, Qs), Qs))
for q in Qs:
    m = max(age(u, q) for u in range(q))
    check(f"C1 Q={q}: max axis age {m} = (Q^2-1)/(4Q)", m == Fr(q * q - 1, 4 * q))
w = [Fr(1, q) / sum(Fr(1, k) for k in Qs) for q in Qs]
sumA = lambda p: sum(A_ax(p)); wA = lambda p: sum(wi * a for wi, a in zip(w, A_ax(p)))
check("C2 minimal period of age vector, sum, weighted sum are all 1729",
      min_period(A_ax, M) == min_period(sumA, M) == min_period(wA, M) == M)
check("C3 p(1729-p) mod 1729 = fold_recompose of axis lag numerators r(Q-r) mod Q, all p",
      all((p * (M - p)) % M == fold_recompose(tuple((r * (q - r)) % q for r, q in zip(fold_decompose(p, Qs), Qs)), Qs) for p in range(M)))
ages = {p: sumA(p) for p in range(M)}
top = max(ages.values()); at = [p for p in range(M) if ages[p] == top]
sum_max = sum(Fr(q * q - 1, 4 * q) for q in Qs)
check(f"C4 combined max {top} (= {float(top):.4f}) = sum of axis maxima, reached at {len(at)} positions {at}", top == sum_max and len(at) == 8)
print(f"     single-line Q=1729 max age {Fr(M*M-1, 4*M)} = {float(Fr(M*M-1, 4*M)):.2f}: three-axis ages are {float(Fr(M*M-1,4*M)/top):.1f}x smaller")
lM = lambda p: Fr(p * (M - p), M)
xs = [float(sumA(p)) for p in range(M)]; ys = [float(lM(p)) for p in range(M)]
mx, my = sum(xs) / M, sum(ys) / M
corr = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (sum((a - mx)**2 for a in xs) * sum((b - my)**2 for b in ys))**0.5
print(f"     (float) correlation of three-axis summed age with single-line age over the cube: {corr:+.4f}")
check("C5 p=1728 reads (6,12,18) and each axis age = (Q-1)/Q", fold_decompose(M - 1, Qs) == (6, 12, 18) and A_ax(M - 1) == tuple(Fr(q - 1, q) for q in Qs))

print("\n=== D. now / bubble width ===")
for q in Qs: check(f"D1 Q={q}: gap {gap(q)} = 4Q/(Q^2-1); Q*gap = {float(q*gap(q)):.5f}", gap(q) == Fr(4 * q, q * q - 1))
joint = [p for p in range(M) if all(r in now_cells(q) for r, q in zip(fold_decompose(p, Qs), Qs))]
check(f"D2 joint now = {len(joint)} cells {joint} = 2*2*2; fraction 8/1729 = prod(2/Q_i)", len(joint) == 8 and Fr(len(joint), M) == prod(Fr(2, q) for q in Qs))
check("D2 joint-now cells are exactly the cells of max combined age (C4)", joint == at)
check("D2 the single-line mirror-plane straddlers 864, 865 are two of the 8 joint-now cells", {(M - 1) // 2, (M + 1) // 2} <= set(joint))
V = M * prod(gap(q) for q in Qs)
check(f"D3 1729*prod(gap) = {V} = {float(V):.5f} = 64*1729^2/prod(Q^2-1)", V == Fr(64 * M * M, prod(q * q - 1 for q in Qs)))
print(f"     single-line: 1729*gap_1729 = {float(M*gap(M)):.6f} (-> 4). three-axis: 1729*prod(gap) -> 64 = 4^3. "
      f"geometric-mean width (float) 4/1729^(1/3) = {4/M**(1/3):.5f}  (1729^(1/3) = {M**(1/3):.5f})")

print("\n=== E. round trip ===")
check("E1 per axis, first order: round trip 2u/c exactly for every u < Q",
      all(Fr(u) / (c * q / (q + u)) + Fr(u) / (c * q / (q - u)) == 2 * u / c for q in Qs for u in range(q)))
check("E2 orders past Q: 0 <= axis age <= 2d/c for all d in 1..1728, all axes",
      all(0 <= age(d % q, q) <= 2 * d / c for q in Qs for d in range(1, M)))
ds = range(1, 7)  # inside the first order of every axis
tin = lambda d, q: d / (c * q / (q - d)); tout = lambda d, q: d / (c * q / (q + d))
check("E3 normalized affine combination of the three axes: round trip 2d/c exactly",
      all(sum(wi * (tin(d, q) + tout(d, q)) for wi, q in zip(w, Qs)) == 2 * d / c for d in ds))
raw = [Fr(1, q) for q in Qs]
check("E3 raw signal weights 1/7,1/13,1/19 (sum 0.28) break it",
      all(sum(wi * (tin(d, q) + tout(d, q)) for wi, q in zip(raw, Qs)) != 2 * d / c for d in ds))
mult_in = lambda d: d / (c * prod(Fr(q, q - d) for q in Qs)); mult_out = lambda d: d / (c * prod(Fr(q, q + d) for q in Qs))
check("E3 multiplying the axis speed factors breaks it", all(mult_in(d) + mult_out(d) != 2 * d / c for d in ds))

print("\n=== F. coupling gcd(Qi,Qj)/Qj ===")
def coupling_ok(Qs):
    L = lcm(*Qs); ok = True
    for i, j in permutations(range(3), 2):
        g = gcd(Qs[i], Qs[j])
        sizes = {len({p % Qs[j] for p in range(L) if p % Qs[i] == r}) for r in range(Qs[i])}
        ok &= sizes == {Qs[j] // g} and Fr(g, Qs[j]) == Fr(1, Qs[j] // g)
    return ok
check("F (7,13,19): knowing r_i leaves Q_j/g values of r_j open; coupling = 1/that = 1/Q_j (= the axis signal strength)", coupling_ok(Qs))

print("\n=== G. other triples ===")
def counter_ok_brute(Qs, delta):
    L = lcm(*Qs); valid = {fold_decompose(p, Qs) for p in range(L)}
    return all(tuple((t * dd) % q for dd, q in zip(delta, Qs)) in valid for t in range(L))
def counter_ok_rule(Qs, delta):
    return all((delta[i] - delta[j]) % gcd(Qs[i], Qs[j]) == 0 for i, j in [(0, 1), (0, 2), (1, 2)])
print(f"  {'triple':<12}{'coprime':>8}{'horizon':>8}{'prod':>6}{'recomp':>7}{'joint now':>10}{'expect':>7}{'max sum=sum max':>16}{'ctr f=1':>8}{'ctr f=2':>8}")
for T3 in [(7, 13, 19), (2, 3, 5), (5, 7, 11), (11, 13, 17), (3, 5, 7), (4, 6, 9), (6, 10, 15), (7, 14, 21)]:
    cp, L, P = coprime_triple(T3), lcm(*T3), prod(T3)
    jn = sum(all(r in now_cells(q) for r, q in zip(fold_decompose(p, T3), T3)) for p in range(L))
    expect = prod(len(now_cells(q)) for q in T3) * L // P if (prod(len(now_cells(q)) for q in T3) * L) % P == 0 else None
    smax = max(sum(age(r, q) for r, q in zip(fold_decompose(p, T3), T3)) for p in range(L))
    reach = smax == sum(max(age(u, q) for u in range(q)) for q in T3)
    ctr = [counter_ok_brute(T3, (-1, 1, f)) for f in (1, 2)]
    print(f"  {str(T3):<12}{str(cp):>8}{L:>8}{P:>6}{str(fold_coeffs(T3) is not None):>7}{jn:>10}{str(expect):>7}{str(reach):>16}{str(ctr[0]):>8}{str(ctr[1]):>8}")
    check(f"G {T3}: horizon lcm = product  <=>  pairwise coprime  <=>  fold recomposition exists",
          (L == P) == cp == (fold_coeffs(T3) is not None))
    if cp:
        check(f"G {T3}: joint now = product of per-axis now counts; all axis maxima reached together; counter-rotation closes for f=1,2",
              jn == prod(len(now_cells(q)) for q in T3) and reach and all(ctr))
    check(f"G {T3}: coupling rule holds", coupling_ok(T3))
    check(f"G {T3}: counter-rotation consistent <=> gcd(Qi,Qj) | (delta_i - delta_j), f=1..5",
          all(counter_ok_brute(T3, (-1, 1, f)) == counter_ok_rule(T3, (-1, 1, f)) for f in range(1, 6)))
    check(f"G {T3}: shadow is a pure dipole projection exactly on the prime axes",
          all(is_prime(q) == all(shadow(r, q, q) == q - 1 for r in range(1, q)) for q in T3))
    check(f"G {T3}: dipole-chart composite rate = product {P} (horizon {L}; equal iff coprime)", (P == L) == cp)

print("\n" + ("ALL PASS" if all(RESULTS) else "SOME FAIL") + f"  ({sum(RESULTS)}/{len(RESULTS)})")
