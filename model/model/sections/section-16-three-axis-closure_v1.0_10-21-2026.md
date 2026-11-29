# 16. Three-axis closure (10-21-2026, check: `scripts/three-axis-closure_v1.0_10-21-2026.py`, ALL PASS 72/72)
This section follows up the four open problems in section 12. It uses the same objects:
- one two-mirror map S+(n) = n/(Q-n) per fold axis;
- the per-axis age a_i = r(Q-r)/(cQ), with r the fold residue;
- the single-line age L(p) = p(M-p)/(cM), with M = 7·13·19 = 1729.

Every number is exact (Fractions) unless marked float. The main case is (7,13,19). The coprime triples (2,3,5), (3,5,7), (5,7,11) and (11,13,17) and the coupled triples (4,6,9), (6,10,15) and (7,14,21) are also tested. Light only.

**Short answer:**
1. The three-axis age closes with the 1729 line when, and only when, the axes' **relative directions** are carried.
2. The 4³ is exactly the cube-volume reading of the 4/Q now, at leading order.
3. Direction enters the **phase**, not the rate.
4. A zero residue is an order boundary: there the single line reads the order index through the quotient-completion line.

## 16.1 Per-axis ages to the single-line age (problem 1)
**Impossibility (exact, all 1729 positions).**
- The per-axis age triple fixes p only up to p -> e·p, where e runs over the 8 square roots of 1 mod 1729: 1, 246, 664, 818, 911, 1065, 1483, 1728.
- These 8 are exactly fold_recompose(±1, ±1, ±1), one sign flip per axis.
- L(e·p) = L(p) only for e = 1 and e = 1728, the global flip.
- So L takes different values on 261 of the 280 age-triple fibers. Example: the fiber of p = 1 has L ≈ 0.9994, 210.9994, 408.9994 and 430.9994.

**No function of the three ages closes.** That rules out the plain sum, any weights (signal 1/Q, coupling gcd/Qj, which equals signal for a coprime triple, the quotient-completion weights 247, 133, 91, and the recomposition multipliers 988, 1197, 1274), the harmonic sum, the product, the geometric mean, and the log-sum. Each of these candidates matches L at 1 to 15 positions out of 1729.

**Signed residues do not rescue the natural classes.**
- *Additively separable rules* g7(r7) + g13(r13) + g19(r19) fail: the mixed difference is non-zero at 72 of 72 (r7, r13) pairs.
- *Multiplicatively separable rules* fail: L = 0 only at p = 0, but a product vanishes on whole axis planes.
- The *dipole-chart value of a position* fails: ∏ phi_Qi(r_i) = phi_M(p) at 1 position.

**What closes exactly:**
| rule | closes | what it needs |
|---|---|---|
| **fractional age** frac L(p) = fold_recompose(r_i(Q_i-r_i) mod Q_i)/1729 | every p | unsigned ages only |
| **ages + the two relative directions** (r7 against r13, r19 against r13): rebuild p up to ±1 by fold recomposition of the signed half-residues, then take L | every p | 2 direction bits; the global direction is invisible |
| **dipole-chart flow**: z/7/13/19 = z/1729, passage heights ln 7 + ln 13 + ln 19 = ln 1729 | as dynamics | none (rates, not positions) |

- The fractional part closes because Q·a = r(Q-r) ≡ -r² mod Q, and (e·p)² = p² for every sign flip.
- So the three axes carry the **sub-tick phase** of the single-line age exactly. The **whole-tick count** (0, 210, 408 or 430 in the example) is fixed by how the axes turn relative to each other.
- **Round trip:** the closing rule is the single-line age itself, so p/(cM/(M+p)) + p/(cM/(M-p)) = 2p/c holds exactly for p = 1..1728.
- **General:** on every coprime triple tested, the fibers have 2^(number of odd axes) elements and the fractional age closes. Section 12's "correlation ≈ 0" is the sign-flip fibers mixing whole ticks.

## 16.2 Bubble width (problem 2)
**Leading order Δ_i = 4/Q_i. Closes exactly.**
- ∏Δ_i = 4³/1729. This is (4/∛1729)³, the cube of a 1D now taken at the cube's side ∛Q.
- Equivalently, 4·∏(Δ_i/4) = 4/1729 exactly. Here Δ_i/4 = 1/Q_i is the axis **signal strength**, and signal strengths multiply to 1/1729.
- **Verdict:** 4³/Q is the volume of a cell whose sides are the three 1D nows. Each axis carries its own factor 4. The 1D now comes back from it by keeping one 4 and multiplying the reduced widths.
- **Now-cell counts follow the same rule:** 2·∏(|now_i|/2) = 2, which is the single line's {864, 865}. The 8-cell joint now is 2³.

**Exact gaps 4Q/(Q²-1) do not close.**
- 4·∏(g_i/4)/g_1729 = 173/168 ≈ 1.02976 = (M²-1)/∏(Q_i²-1).
- The fracture corrections ∏Q²/(Q²-1) ≈ 1.0298 and M²/(M²-1) ≈ 1.0000003 are different numbers. **Open:** whether the odd-axis fracture is meant to survive in the cube.

**Number only, not interpreted:**
- (4/12)³ = 64/1728 against 64/1729: the cube of the Q = 12 now misses by the +1.
- ∏(Q_i-1) = 1296 = 6⁴.

**Coupled triples:** 4·∏(1/Q_i) gives 4/product, never 4/lcm. For example (4,6,9) gives 4/216, not 4/36. The volume reads the chart rate, not the horizon.

## 16.3 Rate vs phase (problem 3)
| reading | map | chart rate per axis |
|---|---|---|
| r7 backward = **reflection** (S- side, n/(n+Q) = -S+(-n), dipole (0, 1-Q)) | phase | 1/Q |
| r7 backward = **inverse map** Qn/(1+n) | rate | Q |
| r19 fast = **step f** of the walk (-1, +1, f) (one orbit iff gcd(f,19) = 1) | phase | 1/Q |
| r19 fast = **iterate** S+∘S+ (same dipole (0, Q-1)) | rate | 1/Q² |

Combined rate against the 1729 horizon:
- phase / phase: **1729, closes** (also 4/1729);
- reflection / iterate: 32851;
- inverse / step: 247/7;
- inverse / iterate: 4693/7.

Brute force over exponents {-2, -1, 1, 2}³: on every coprime triple only (1, 1, 1) puts the rate on the horizon. **Verdict:** for the 1729 perceiver, backward and fast enter phase only.

Combined with 16.1, direction is invisible per axis (age(Q-r) = age(r)) and in the rate, yet the *relative* direction is exactly what the combined age needs. So counter-rotation is the information the three-axis age needs to reach the single line, not an add-on to it.

**Coupled triples** (first run claimed none could be rescued; that was false, corrected):
- (7,14,21) closes only with (-1, 1, 1), the 7-axis run as the inverse map: 14·21/7 = 42.
- (4,6,9) closes only with (2, -2, 2).
- (6,10,15) never closes.
- **Flag:** a backward-as-rate r7 is admissible only where 7 divides the other axes. That is not the 1729 cube.

## 16.4 Zero residue (problem 4)
**Exact facts:**
- S+_1729(Qk) = S+_{1729/Q}(k) for every axis and k. On a zero axis, the single line *is* the quotient-completion line (247, 133, 91) read at k = p/Q.
- Modulo Q this is k/(c-k), with c = (1729/Q) mod Q = (2, 3, 15). These are exactly the inverses of the fold recomposition multipliers 4, 9 and 14.
- **RAMTORQ §6-7:** on the axis's own line, position kQ over (k-1)Q reduces to k/(k-1). Q self-vanishes, and k is the order index. A zero residue is an order-closing point.

**Order-aware three-axis map:** it reads Q-1 on non-zero axes, and S_c(k mod Q) on a zero axis using the next base-Q digit.
- It equals the single line at **every** position.
- It is undefined at exactly the same 49 positions. Those are the positions where the deeper digit hits c, the quotient line's own singularity.
- It holds on all four other prime triples tested.
- Example: p = 7 gives k = 1 and S_2(1) = 1, so it reads (1, 12, 18), matching the single line.

**Reading (interpretive, flagged):**
- The plain three-axis map sees only the first order. The single line sees which order the perceiver is in, through the missing fold primes.
- A zero residue hands the reading to the next order. "Self-vanishing" here means that handover.
- No polarity or deceiver meaning is assigned.

## 16.5 Open (tUrUq's call)
1. **The whole-tick count needs relative direction.** Which sign convention is "backward" on r7 against r13? The script uses the half-residue r ≤ (Q-1)/2 as "+".
2. **Exact gaps:** keep the odd-axis fracture factor 173/168, or take the 4/Q leading order as the definition of the now?
3. **Coupled triples:** is (7,14,21) with r7 as the inverse map a real perceiver, or an artifact?
4. **Order-aware map:** it carries one deeper digit. Deeper orders (p ≥ Q²) on the 1729 cube appear only as the p ≡ 0 mod Q² agreement.
