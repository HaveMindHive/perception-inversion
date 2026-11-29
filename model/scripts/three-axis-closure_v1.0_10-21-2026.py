"""Three-axis closure (section 16). Follows section 12 (scripts/three-axis_v1.0_10-21-2026.py).
Exact Fractions unless marked float. Light only. Q free: (7,13,19) is the main case, other triples tested.

Claims checked (stated before running):
 P1 combining per-axis ages into the single-line age L(p) = p(M-p)/M
  P1a the per-axis age triple (a_7, a_13, a_19) fixes p only up to p -> e*p, e in the 8 square roots of 1 mod M
      (e = fold_recompose(+-1, +-1, +-1)); L is invariant only under e = +-1. So NO function of the age triple
      (sum, weighted sum, harmonic, geometric, product, 247/133/91 weights, coupling weights, anything) closes.
  P1b additively separable rules g7(r7)+g13(r13)+g19(r19) on SIGNED residues cannot close (mixed difference != 0);
      multiplicatively separable rules cannot close (zero set of L is one point, not a union of axis planes)
  P1c the fractional part of L closes exactly from the unsigned ages: frac L(p) = fold_recompose(Q_i a_i mod Q_i)/M
  P1d L closes exactly from ages + the two RELATIVE axis directions (sign of r7 vs r13, r19 vs r13): rebuild
      p up to +-1 by fold recomposition of signed half-residues, then L. Global direction is invisible, relative is needed.
  P1e dipole-chart flow closes (z/7/13/19 = z/1729, passage heights ln Q_i add to ln 1729); the chart value of a
      POSITION does not (prod phi_Qi(r_i) != phi_M(p))
  P1f the closing rule is the single-line age, so round trip 2d/c holds exactly for every d in 1..M-1
  P1g P1a, P1c hold on other coprime triples; P1a fibers carry 2^(odd axes) elements
 P2 bubble width
  P2a leading order Delta_i = 4/Q_i: prod Delta_i = 4^3/M = (4/cbrt M)^3 exactly (cube of a 1D now at side cbrt M),
      and 4 * prod(Delta_i/4) = 4/M exactly: Delta_i/4 = 1/Q_i = signal strength, and signal strengths multiply
  P2b exact gaps 4Q/(Q^2-1) do NOT close: 4*prod(g_i/4) != g_M; ratio = (M^2-1)/prod(Q_i^2-1)
  P2c now-cell counts close the same way: 2 * prod(|now_i|/2) = 2 = single-line now count (864, 865)
  P2d coupled triples: 4*prod(1/Q_i) = 4/product, never 4/lcm (the horizon); the volume reads the rate, not the horizon
 P3 rate vs phase for r7 backward and r19 fast
  P3a backward as reflection (S- side, n/(n+Q) = -S+(-n)): fixed points 0, 1-Q, multiplier 1/Q, chart z -> z/Q (phase)
  P3b backward as inverse map S+^-1(n) = Qn/(1+n): multiplier Q, chart z -> Qz (rate)
  P3c fast as iterate S+oS+: same dipole (0, Q-1), chart z -> z/Q^2 (rate); fast as step f: orbit only (phase)
  P3d only phase/phase gives chart rate = lcm horizon = 1729 (and 4*prod(lambda_i) = 4/1729); every rate reading splits
      rate from horizon; brute force e in {-2,-1,1,2}^3: only e = (1,1,1) closes on coprime triples
      (first run also claimed no rate reading closes a coupled triple: FALSE for (7,14,21) and (4,6,9), corrected)
 P4 zero residue (single line reads "one order deeper")
  P4a S+_M(Qk) = S+_{M/Q}(k) exactly: on a zero axis the single line is the quotient-completion line M/Q at k = p/Q
  P4b mod Q this is k/(c - k) with c = (M/Q) mod Q = inverse of the fold recomposition multiplier (4, 9, 14 -> 2, 3, 15)
  P4c RAMTORQ order closing points: on the axis line, kQ over (k-1)Q reduces to k/(k-1) (Q self-vanishes); k is the order index
  P4d an order-aware three-axis map (Q-1 on non-zero axes, S_c(k mod Q) on zero axes) agrees with the single line at
      EVERY position, and is undefined at exactly the same 49 positions (deeper digit k = c: the quotient line's singularity)
  P4e P4d holds on other prime triples
"""
from fractions import Fraction as Fr
from math import gcd, lcm, prod, log
from itertools import product as cart

c = Fr(1)
RESULTS = []
def check(name, cond):
    RESULTS.append(bool(cond)); print(("  PASS " if cond else "  FAIL ") + name)

def coprime(Qs): return all(gcd(a, b) == 1 for i, a in enumerate(Qs) for b in Qs[i + 1:])
def fold_decompose(p, Qs): return tuple(p % q for q in Qs)
def fold_coeffs(Qs):
    M = prod(Qs); return [(M // q) * pow(M // q, -1, q) for q in Qs]
def fold_recompose(r, Qs):
    return sum(ri * ei for ri, ei in zip(r, fold_coeffs(Qs))) % prod(Qs)
def Sp(n, Q): return Fr(n, Q - n)
def age(u, Q): return Fr(u * (Q - u), Q) / c
def L(p, M): return Fr(p * (M - p), M) / c
def modval(v, m):  # rational reduced mod m, None if denominator not invertible
    v = Fr(v); return (v.numerator * pow(v.denominator, -1, m)) % m if gcd(v.denominator, m) == 1 else None
def ages(p, Qs): return tuple(age(r, q) for r, q in zip(fold_decompose(p, Qs), Qs))

Qs = (7, 13, 19); M = prod(Qs)
OTHER = [(2, 3, 5), (3, 5, 7), (5, 7, 11), (11, 13, 17)]

# ---------------------------------------------------------------- P1
print(f"=== P1. combining per-axis ages into the single-line age, Q = {Qs}, M = {M} ===")
def fiber_report(Qs):
    M = prod(Qs); fib = {}
    for p in range(M): fib.setdefault(ages(p, Qs), []).append(p)
    roots = sorted(fold_recompose(tuple(s % q for s, q in zip(sg, Qs)), Qs) for sg in cart((1, -1), repeat=3))
    is_roots = sorted(x for x in range(M) if x * x % M == 1) == sorted(set(roots))
    orbit_ok = all(sorted(fib[ages(p, Qs)]) == sorted({e * p % M for e in roots}) for p in range(M))
    bad = sum(len({L(p, M) for p in f}) > 1 for f in fib.values())
    sizes = sorted({len(f) for f in fib.values() if all(r for r in fold_decompose(f[0], Qs))})
    return fib, sorted(set(roots)), is_roots, orbit_ok, bad, sizes
fib, roots, is_roots, orbit_ok, bad, sizes = fiber_report(Qs)
check(f"P1a the 8 sign flips fold_recompose(+-1,+-1,+-1) = {roots} are exactly the square roots of 1 mod {M}", is_roots and len(roots) == 8)
check("P1a every age-triple fiber is exactly the orbit {e*p}: ages see p only up to the 8 sign flips", orbit_ok)
check(f"P1a L is non-constant on {bad} of {len(fib)} fibers (L(e*p) = L(p) only for e = 1, 1728): no rule F(a7,a13,a19) closes",
      bad > 0 and all(L(p, M) == L(M - p, M) for p in range(M)))
print(f"     fibers with no zero axis have size {sizes}; e.g. p=1 fiber {fib[ages(1, Qs)]} has L values "
      f"{sorted(set(float(L(p, M)) for p in fib[ages(1, Qs)]))}")

pos = lambda r: fold_recompose(tuple(x % q for x, q in zip(r, Qs)), Qs)
f = lambda r: L(pos(r), M)
mixed = [(a, b) for a in range(1, 7) for b in range(1, 13) if f((a, b, 0)) - f((a, 0, 0)) - f((0, b, 0)) + f((0, 0, 0)) != 0]
check(f"P1b additively separable rules g7(r7)+g13(r13)+g19(r19) cannot close: mixed difference != 0 at {len(mixed)}/72 (r7,r13) pairs", len(mixed) > 0)
zeros = [p for p in range(M) if L(p, M) == 0]
check("P1b multiplicatively separable rules cannot close: L = 0 only at p = 0 (a product vanishes on whole axis planes)", zeros == [0])

check("P1c frac L(p) = fold_recompose(Q_i*a_i mod Q_i)/M for every p (fractional age closes from unsigned ages)",
      all(L(p, M) - (L(p, M).numerator // L(p, M).denominator) ==
          Fr(fold_recompose(tuple(int(q * a) % q for a, q in zip(ages(p, Qs), Qs)), Qs), M) for p in range(M)))
check("P1c reason: Q_i*a_i = r(Q-r) = -r^2 mod Q, and (e*p)^2 = p^2 for every sign flip e", all(e * e % M == 1 for e in roots))

def half_sign(r, q): return (r, 1) if r <= (q - 1) // 2 else (q - r, -1)
def rebuild(p, flip=False):
    """Use only: per-axis half-residue h_i (read off the age), and direction sign s_i relative to r13."""
    hs = [half_sign(r, q) for r, q in zip(fold_decompose(p, Qs), Qs)]
    s13 = hs[1][1] if hs[1][0] else 1
    rel = [s * s13 for _, s in hs]                        # only relative directions
    if flip: rel = [-s for s in rel]                      # global direction flipped
    return L(fold_recompose(tuple((h * s) % q for (h, _), s, q in zip(hs, rel, Qs)), Qs), M)
check("P1c half-residue h_i is read off the age: a_i determines h_i = min(r, Q-r) on every axis",
      all(len({half_sign(r, q)[0] for r in range(q) if age(r, q) == a}) == 1 for q in Qs for a in {age(r, q) for r in range(q)}))
check("P1d ages + the two RELATIVE directions rebuild L(p) exactly for every p", all(rebuild(p) == L(p, M) for p in range(M)))
check("P1d the global direction is invisible (flipping all three gives the same L)", all(rebuild(p, True) == L(p, M) for p in range(M)))

w_sig = [Fr(1, q) / sum(Fr(1, k) for k in Qs) for q in Qs]
cands = {
    "plain sum": lambda a, p: sum(a),
    "signal-weighted (1/Q normalized) = coupling-weighted for coprime": lambda a, p: sum(x * y for x, y in zip(w_sig, a)),
    "quotient-completion weights 247,133,91": lambda a, p: sum((M // q) * x for q, x in zip(Qs, a)),
    "247,133,91 weights / 3": lambda a, p: sum((M // q) * x for q, x in zip(Qs, a)) / 3,
    "recomposition multipliers 988,1197,1274 / M": lambda a, p: sum(e * x for e, x in zip(fold_coeffs(Qs), a)) / M,
    "product of ages": lambda a, p: prod(a),
    "harmonic sum 1/sum(1/a)": lambda a, p: (1 / sum(1 / x for x in a)) if all(a) else Fr(0),
    "unreduced recomposition of lag numerators / M": lambda a, p: Fr(sum(e * int(q * x) for e, q, x in zip(fold_coeffs(Qs), Qs, a)), M),
    "M * prod(a_i/Q_i)": lambda a, p: M * prod(x / q for x, q in zip(a, Qs)),
    "single-line lag of the recomposed shadow": lambda a, p: L(fold_recompose(tuple(modval(Sp(r, q), q) for r, q in zip(fold_decompose(p, Qs), Qs)), Qs), M),
}
print("     explicit candidates, exact matches with L(p) over 1729 positions:")
for name, F in cands.items():
    n = sum(F(ages(p, Qs), p) == L(p, M) for p in range(M)); print(f"       {n:5d}  {name}")
    check(f"P1 candidate '{name}' does not close", n < M)

chart = lambda n, q: Fr(n) / (n - (q - 1))
check("P1e dipole-chart flow closes: rates 1/7*1/13*1/19 = 1/1729 and ln7+ln13+ln19 = ln1729 (float)",
      Fr(1, 7) * Fr(1, 13) * Fr(1, 19) == Fr(1, M) and abs(sum(map(log, Qs)) - log(M)) < 1e-12)
pc = sum(1 for p in range(1, M) if (M - 1 - p) and all(r != q - 1 for r, q in zip(fold_decompose(p, Qs), Qs))
         and prod(chart(r, q) for r, q in zip(fold_decompose(p, Qs), Qs)) == chart(p, M))
check(f"P1e chart value of a POSITION does not close: prod phi_Qi(r_i) = phi_M(p) at {pc} positions", pc < M - 1)
check("P1f round trip of the closing rule (single-line age): p/(cM/(M+p)) + p/(cM/(M-p)) = 2p/c, p = 1..1728",
      all(Fr(p) / (c * M / (M + p)) + Fr(p) / (c * M / (M - p)) == 2 * p / c for p in range(1, M)))

for T in OTHER:
    MT = prod(T); fibT, rootsT, isrT, orbT, badT, szT = fiber_report(T)
    fracT = all(L(p, MT) - (L(p, MT).numerator // L(p, MT).denominator) ==
                Fr(fold_recompose(tuple(int(q * a) % q for a, q in zip(ages(p, T), T)), T), MT) for p in range(MT))
    odd = sum(q % 2 for q in T)
    check(f"P1g {T}: ages see p up to sign flips (fiber size {szT} = 2^{odd} odd axes), L non-constant on {badT} fibers, frac L closes",
          orbT and isrT and badT > 0 and fracT and szT == [2 ** odd])

# ---------------------------------------------------------------- P2
print("\n=== P2. bubble width ===")
D = [Fr(4, q) for q in Qs]
check(f"P2a prod(4/Q_i) = {prod(D)} = 4^3/1729", prod(D) == Fr(64, M))
check("P2a = (4/cbrt M)^3: (prod D)^(1/3) = 4/cbrt(1729) (float), cube of a 1D now at side cbrt M",
      abs(float(prod(D)) ** (1 / 3) - 4 / M ** (1 / 3)) < 1e-15)
check("P2a 4 * prod(Delta_i/4) = 4/1729 exactly; Delta_i/4 = 1/Q_i = signal strength; signal strengths multiply to 1/1729",
      4 * prod(d / 4 for d in D) == Fr(4, M) and [d / 4 for d in D] == [Fr(1, q) for q in Qs])
gap = lambda q: Sp(Fr(q + 1, 2), q) - Sp(Fr(q - 1, 2), q)
ratio = 4 * prod(gap(q) / 4 for q in Qs) / gap(M)
check(f"P2b exact gaps do not close: 4*prod(g_i/4) / g_1729 = {ratio} = {float(ratio):.6f} = (M^2-1)/prod(Q_i^2-1)",
      ratio != 1 and ratio == Fr(M * M - 1, prod(q * q - 1 for q in Qs)))
corr3 = prod(Fr(q * q, q * q - 1) for q in Qs); corr1 = Fr(M * M, M * M - 1)
print(f"     exact correction factors: three-axis prod Q^2/(Q^2-1) = {float(corr3):.6f}, single line M^2/(M^2-1) = {float(corr1):.9f}")
print(f"     prod(Q_i-1) = {prod(q - 1 for q in Qs)} = 6^4, prod(Q_i+1) = {prod(q + 1 for q in Qs)}, M-1 = 1728 = 12^3")
check("P2b number only: (4/12)^3 = 64/1728 vs prod(4/Q_i) = 64/1729 (the cube of the Q=12 now misses by the +1)",
      Fr(4, 12) ** 3 == Fr(64, M - 1))
now_cells = lambda q: {q // 2} if q % 2 == 0 else {(q - 1) // 2, (q + 1) // 2}
joint = [p for p in range(M) if all(r in now_cells(q) for r, q in zip(fold_decompose(p, Qs), Qs))]
check(f"P2c counts: joint now {len(joint)} = 2^3; 2*prod(|now_i|/2) = 2 = single-line now count {{864, 865}}",
      len(joint) == 8 and 2 * prod(Fr(len(now_cells(q)), 2) for q in Qs) == len(now_cells(M)) and now_cells(M) <= set(joint))
for T in [(4, 6, 9), (6, 10, 15), (7, 14, 21)]:
    check(f"P2d coupled {T}: 4*prod(1/Q) = 4/{prod(T)} (product), not 4/{lcm(*T)} (horizon)",
          4 * prod(Fr(1, q) for q in T) == Fr(4, prod(T)) != Fr(4, lcm(*T)))
for T in OTHER:
    check(f"P2a {T}: 4*prod(Delta_i/4) = 4/{prod(T)} = 4/horizon", 4 * prod(Fr(1, q) for q in T) == Fr(4, lcm(*T)))

# ---------------------------------------------------------------- P3
print("\n=== P3. rate vs phase ===")
def mob(A, z):
    (a, b), (cc, d) = A; den = cc * z + d
    return None if den == 0 else (a * z + b) / den
def conj_rate(A, near, far, zs):
    """chart psi(n) = (n-near)/(n-far) sends near -> 0, far -> inf; return the constant rate if psi o A o psi^-1 is z -> k z"""
    ks = set()
    for z in zs:
        n = (far * z - near) / (z - 1); w = mob(A, n)
        if w is None or w == far: continue
        ks.add(((w - near) / (w - far)) / z)
    return ks.pop() if len(ks) == 1 else None
zs = [Fr(k, 11) for k in range(-30, 31) if k not in (0, 11)]
for q in Qs:
    Splus, Sminus, Sinv = ((1, 0), (-1, q)), ((1, 0), (1, q)), ((q, 0), (1, 1))
    Siter = ((1, 0), (-1 - q, q * q))
    check(f"P3a Q={q}: S-(n) = n/(n+Q) = -S+(-n); fixed points 0, {1-q}; chart rate 1/{q} (reflection = phase)",
          all(mob(Sminus, Fr(n)) == -Sp(-n, q) for n in range(-3 * q, 3 * q) if n != -q)
          and mob(Sminus, Fr(1 - q)) == 1 - q and conj_rate(Sminus, 0, Fr(1 - q), zs) == Fr(1, q))
    check(f"P3b Q={q}: inverse S+^-1(n) = Qn/(1+n), chart rate {q} (inverse = rate)",
          all(mob(Sinv, Sp(n, q)) == n for n in range(-2 * q, 2 * q) if n != q) and conj_rate(Sinv, 0, Fr(q - 1), zs) == q)
    check(f"P3c Q={q}: S+oS+ keeps dipole (0,{q-1}), chart rate 1/{q*q} (iterate = rate)",
          all(mob(Siter, Fr(n)) == (Sp(Sp(n, q), q) if Sp(n, q) != q else None) for n in range(-2 * q, 2 * q) if n != q)
          and mob(Siter, Fr(q - 1)) == q - 1 and conj_rate(Siter, 0, Fr(q - 1), zs) == Fr(1, q * q))
for f in (1, 2, 3, 19):
    cells = {tuple((t * d) % q for d, q in zip((-1, 1, f), Qs)) for t in range(M)}
    check(f"P3c fast as step f={f}: walk (-1,+1,{f}) one orbit = {len(cells) == M} (iff gcd(f,19)=1); rate untouched",
          (len(cells) == M) == (gcd(f, 19) == 1))
print("     reading (r7 backward, r19 fast) -> combined chart rate, closes with 1729 line and with 4/1729?")
table = {("reflection (phase)", "step (phase)"): (1, 1), ("reflection (phase)", "iterate (rate)"): (1, 2),
         ("inverse (rate)", "step (phase)"): (-1, 1), ("inverse (rate)", "iterate (rate)"): (-1, 2)}
for (b, fz), (e7, e19) in table.items():
    R = Fr(7) ** e7 * 13 * Fr(19) ** e19; ok = R == M and 4 / R == Fr(4, M)
    print(f"       {b:20s} {fz:15s} rate Q_eff = {str(R):>10s}  closes: {ok}")
    check(f"P3d {b} + {fz}: closes iff both phase", ok == (e7 == 1 and e19 == 1))
def exps_closing(T):
    return [e for e in cart((-2, -1, 1, 2), repeat=3) if prod(Fr(q) ** k for q, k in zip(T, e)) == lcm(*T)]
for T in [Qs] + OTHER:
    check(f"P3d {T}: brute force e in {{-2,-1,1,2}}^3, chart rate = horizon only for e = (1,1,1)", exps_closing(T) == [(1, 1, 1)])
for T in [(4, 6, 9), (6, 10, 15), (7, 14, 21)]:
    print(f"     coupled {T}: exponent triples giving rate = horizon {lcm(*T)}: {exps_closing(T)}")
# first run claimed no rate reading rescues (6,10,15) or (7,14,21): FALSE for (7,14,21); corrected to what the run shows
check("P3d coupled: (6,10,15) none; (7,14,21) only (-1,1,1) = first axis as inverse map (14*21/7 = 42); (4,6,9) only (2,-2,2)",
      exps_closing((6, 10, 15)) == [] and exps_closing((7, 14, 21)) == [(-1, 1, 1)] and exps_closing((4, 6, 9)) == [(2, -2, 2)])

# ---------------------------------------------------------------- P4
print("\n=== P4. zero residue: the single line reads one order deeper ===")
cq = [(M // q) % q for q in Qs]
check(f"P4b c_i = (M/Q_i) mod Q_i = {cq}; c_i * (4, 9, 14) = 1 mod Q_i (inverse of the recomposition multipliers)",
      cq == [2, 3, 15] and all(ci * m % q == 1 for ci, m, q in zip(cq, (4, 9, 14), Qs)))
check("P4a S+_1729(Qk) = S+_{1729/Q}(k) exactly for every axis Q and k = 1..M/Q-1 (quotient-completion line 247, 133, 91)",
      all(Sp(q * k, M) == Sp(k, M // q) for q in Qs for k in range(1, M // q)))
check("P4c RAMTORQ order closing point: on axis line Q, kQ over (k-1)Q = k/(k-1) for k = 2..Q (Q self-vanishes)",
      all(Fr(k * q, (k - 1) * q) == Fr(k, k - 1) for q in Qs for k in range(2, q + 1)))
def order_aware(p, Qs):
    MT = prod(Qs); out = []
    for r, q in zip(fold_decompose(p, Qs), Qs):
        if r: out.append(q - 1); continue
        k = (p // q) % q; cc = (MT // q) % q
        if (cc - k) % q == 0: return None
        out.append(k * pow((cc - k) % q, -1, q) % q)
    return fold_recompose(tuple(out), Qs)
def p4(Qs):
    MT = prod(Qs); single = {p: modval(Sp(p, MT), MT) for p in range(MT)}
    agree = all(order_aware(p, Qs) == single[p] for p in range(MT))
    und = [p for p in range(MT) if single[p] is None]
    return agree, und
agree, und = p4(Qs)
check(f"P4d order-aware three-axis map = single line at all 1729 positions, undefined at the same {len(und)}", agree and len(und) == 49)
check("P4d the 49 undefined are exactly: some zero axis with deeper digit k = c_i (the quotient line's singularity)",
      und == [p for p in range(M) if any(r == 0 and (p // q) % q == ci for r, q, ci in zip(fold_decompose(p, Qs), Qs, cq))])
print(f"     e.g. p=7: k=1, S_2(1) = 1/(2-1) = 1 -> reads (1,12,18), the single line; plain three-axis read (0,12,18)")
for T in OTHER:
    a, u = p4(T); check(f"P4e {T}: order-aware map = single line everywhere ({len(u)} undefined, same set)", a)

print("\n" + ("ALL PASS" if all(RESULTS) else "SOME FAIL") + f"  ({sum(RESULTS)}/{len(RESULTS)})")
