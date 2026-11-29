# Loop choices tested: A, B, C, D side by side (v1.0, 11-09-2026)

tUrUq asked to test every loop choice for the vessel: walk a closed loop in equal steps, and see what you meet halfway. This file puts all four on the same rows. It does not pick one. He decides.

- Script: `loop-choices-tested_v1.0_11-09-2026.py` (runs clean, every row assert-checked, ends ALL PASS)
- Log: `loop-choices-tested-run_v1.0_11-09-2026.log`
- Builds on: `two-observer-lens_v1.0_11-09-2026.py` (same deck move, same observer), and the 09-27 lens work (the [1=-1] map and its fixed circles).

Labels: **[checked]** a script here verifies it. **[structure]** true for any lens space or any modulus, so it is the frame, not evidence. **[reading]** an interpretation. **[cited]** a standard result used, not re-proved. Every "hit" gets a null line: would a random comparable loop hit too?

## 0. The four loops

| | A | B | C | D |
|---|---|---|---|---|
| Loop | L(9,2) | L(8,q), q = 1, 3, 5, 7 | L(1729,12) | L(13832,5199) |
| Size | 9 = 2³ + 1 | 8 = 2³ | 1729 = 12³ + 1 | 13832 = 8 × 1729 = 2³ + 24³ |
| Odd or even | odd | even | odd | even |

**How D was chosen [checked].** 13832 = 8 × 1729, so its loop is an 8-loop and a 1729-loop held together: every step k carries the pair (k mod 8, k mod 1729). There are exactly 27 twists q with q³ = −1 (mod 13832). Of those, the ones that also sit in the 1729 twist class {12, 144, 1585, 1717} are 5199 and 11959, and these are one lens (11959 is the inverse of 5199). 5199 = 3 × 1729 + 12, so it is 12 on the 1729 axis and 7 (that is, −1) on the 8 axis. D covers nothing new by accident: L(13832,5199) is L(8,7) folded 1729 times, and also L(1729,12) folded 8 times **[checked, structure]**.

13832 = 2³ + 24³ = 18³ + 20³ is a sum of two cubes two ways, but that is forced: it is 8 × (1³ + 12³) and 8 × (9³ + 10³), and 8 is a cube **[structure]**. Unlike 1729, it is not q³ + 1; its presentation is 2³ + 24³.

**Which q matter for B [checked].** Mod 8, every q squares to +1. Only q = 7 has a power equal to −1 (7 itself is −1), so only L(8,7) has the "q³ = −1" type structure (7³ = −1). Up to equivalence there are two B loops: {1, 7} and {3, 5}.

## 1. The comparison table

| Row | A: L(9,2) | B: L(8,q) | C: L(1729,12) | D: L(13832,5199) |
|---|---|---|---|---|
| **What you meet halfway** [checked, structure] | Nothing. Halfway falls between steps 4 and 5 (a void at 4.5) | Yourself turned over: step 4 is the antipode, for every q | Nothing. Void between 864 and 865 | Yourself turned over: step 6916 = 4 × 1729 |
| **[1=−1] fixed set** (circles = gcd(2,p)) [checked] | 1 loop | 2 loops | 1 loop | 2 loops |
| **Antipode is a copy of the observer** [checked] | Never | Always (k = 4) | Never | Always (k = 6916; fold coords (0,0,0), 8-axis 4) |
| **Step angle, first axis** | 40° | 45° | 0.20821° | 0.026027° |
| **Step angle, second axis** | 80° | 45q°: 45, 135, 225, 315 | 2.49855° | 135.31232° = 135° + 12 small steps |
| **135° reachable?** [checked] | No. Nearest 120° (3 steps), 15° off | Yes, exactly, 3 steps | No. Nearest 134.92192° (648 steps), 0.078° off | Yes, exactly, 5187 steps |
| **135.1807° reachable?** (the Riemann-Siegel reading at 138) | Nearest 120°, 15.18° off | Nearest 135°, 0.18° off | Nearest 135.13013° (649 steps), 0.051° off | Nearest 135.18219° (5194 steps), 0.0015° off |
| *Null for closeness* | half-step 20° | half-step 22.5° | half-step 0.104°, any target lands this close | half-step 0.013°, any target lands this close |
| **Twist order; q^k = −1 at** [checked] | order 6; 2³ = −1 | q=1: order 1, never; q=3, 5: order 2, never; q=7: order 2, 7¹ = −1 | order 6; 12³ = −1 | order 6; 5199³ = −1 |
| **Twist class** | {2, 4, 5, 7} | {1, 7} and {3, 5} | {12, 144, 1585, 1717} | {1873, 5199, 8633, 11959} |
| **Chirality** [checked + cited] | Chiral, even up to homotopy | Chiral, even up to homotopy, every q | Chiral, even up to homotopy | Chiral, even up to homotopy |
| **Deck move that swaps a pair (F → 1/F)** [checked] | None | Step 4 swaps every observer with its turned-over self, and sends F_AB to 1/F_AB | None | Step 6916, same as B |
| **Shared hole H\*** [checked] | Observer on the [1=−1] loop: H\* with every image is on the loop (error 5e-16). Random observer: off it (0.139 rad) | Same, plus: for the turned-over pair H\* is not one point, the whole mirror qualifies | Same as A (on-loop error 1e-16; random 0.0004 rad) | Same as B |
| **Cell walls** (sampled, Clifford-torus observer) | ±1, ±2, ±3, ±4 (every step is a wall) | q=1, 7: ±1 only. q=3, 5: ±1, ±2, ±3 | ±1, ±143, ±144 | ±8, ±141, ±149 |
| **Fold point 138** lands on | 3 (120°): a wall | 2 (90°): a wall for q=3, 5; nothing special for q=1, 7 | 138 (28.73°), fold (5,8,5): nothing special | 138 (3.59°): nothing special |
| **Fold point 1728** lands on | 0: the observer itself | 0: the observer itself | 1728 = −1: the [1=−1] step, fold (6,12,18) | 1728 (44.974°): one step short of 1729, the pure eighth-turn |
| *Null for fold-point hits* (share of 2260 prime-gap midpoints below 20000 that land on a special element) | 100% (every element is special) | q=1, 7: 50%. q=3, 5: 100% | 0.49% | 0.04% |

**Chirality notes [cited].** L(p,q) has a mirror-image self-map only when q² = −1 (mod p) (Reidemeister, Brody). It has an orientation-reversing homotopy self-equivalence only when −1 is a square mod p (Whitehead). Neither holds for 8, 9, 1729 or 13832 **[checked]**. *Null:* for 82% of moduli from 3 to 2000, every lens of that size is chiral even up to homotopy. Chirality is common, not a mark of these four.

## 2. What each row means, in plain words

**Halfway.** Walking p equal steps, halfway is step p/2. Odd p has no such step, so you meet a void. Even p has one, and that step is the move (z1, z2) → (−z1, −z2): you meet yourself turned over. This is exactly the mirror line's balance and void: even Q lands on F = 1, odd Q skips it (Q = 7: 3/4, void at 3.5, 4/3). The same parity rule, one level up **[structure]**.

**[1=−1] loops.** The number of [1=−1] circles is the number of fixed addresses of n → −n, which is gcd(2, p): one origin for odd, two for even **[checked; 09-27 derivation]**.

**135°.** A step of 360/p reaches 135° exactly when 8 divides p **[structure]**: only B and D. For C and D the near-misses are set by the step size, so closeness to 135.1807° says nothing: in D every angle is within 0.013° of some step.

One thing in D is forced and worth seeing: its second axis turns by **135° + 12 small steps** per step **[checked]**. That 135° comes from q = 7 on the 8 axis (the q³ = −1 choice). The other three ways to hold 12 on the 1729 axis give 45°, 225°, 315° instead. So in D, "q³ = −1 on both axes" and "135° on the second axis" are the same choice.

**The two-observer mirror under the deck moves.**
- Deck moves carry each pair mirror to another pair mirror, so in the vessel each mirror (F_AB = 1 between you and your k-th copy) is one surface **[structure]**.
- In B and D the halfway move itself swaps you and your turned-over copy, and sends F_AB → 1/F_AB **[checked]**. So the observer swap n → Q − n is one of the vessel's own steps. In A and C no step does this.
- In every option, if the observer sits on the [1=−1] loop, then the swap of that observer with each of its copies is a [1=−1]-type move, and the shared hole H\* lands back on the [1=−1] loop **[checked, all four, error below 1e-15]**. An observer off the loop does not get this (null: random observers miss the loop).

**Fold points.**
- 1728 = 12³ = 2⁶ × 3³, so it is 0 mod 8 and 0 mod 9. In A and B the fold point 1728 is the observer itself. *Null:* one cube in six does this (any cube of a multiple of 6) **[structure]**.
- In C, 1728 is the [1=−1] step only because 1728 = 1729 − 1. That holds for any loop of size n + 1 **[structure]**.
- In D, 1728 sits one step short of step 1729, which is the pure eighth-turn (45°) of the 8-loop inside D **[checked, structure]**. This is the same "one short" as in C, now seen from the nested loop.
- 138 lands on a wall in A and in B with q = 3, 5, but in those loops every element is a wall (null 100%), so the hit carries no information. In C and D, 138 lands on nothing special.

## 3. If the turns are hyperbolic (screw turns)

He said "hyperbolic turns in a tetrahelical representation like my shadow helix." A pure hyperbolic turn never comes back. A screw turn does two things per step: it turns by 360/p and it scales (or rises) by a fixed factor λ. The scale part has infinite order. The turn part still closes after p steps. Checked in the two-observer chart (observers at u = 0 and u = ∞, step u → λζu, [1=−1] = u → 1/u, which turns and does not mirror, as on the lens) **[checked]**:

| What | Circular turns | Screw turns (same for A, B, C, D) |
|---|---|---|
| Does the walk close? | Yes, after p steps | No: after p steps you are back on your own line of sight, λ^p further out |
| What the vessel is | the lens L(p,q) | an infinite helix, closed up into a circle over the lens: the lens is the base, the scale direction is the circle **[structure]** |
| Address n mod p | the whole loop group | survives as the turn part; the full loop group becomes the integers **[checked, structure]** |
| Step angles, 135° reachability, twist order, fold-point residues | as in §1 | unchanged (they are turn-part facts) |
| Halfway, even p (B, D) | yourself turned over | yourself turned over, half a lap up the helix: a different point upstairs, the same point on the base **[checked]** |
| Halfway, odd p (A, C) | void | void |
| [1=−1] origins at the address level (n → −n) | gcd(2,p): 1 or 2 | 1 for every option (only 0 on the integers) |
| [1=−1] fixed sets in the chart model | gcd(2,p) | 2 classes, 4 points, for every option **[checked]**: one pair on the mirror \|u\| = 1, one pair at half a step, \|u\| = √λ |
| Pair mirrors F_AB = 1 | one per copy, in a finite cell | a stack, one per step (\|u\| = λⁿ); [1=−1] reverses the stack **[structure]** |
| Chirality | all four chiral | only the lens base stays chiral; the closed-up whole is S³ × S¹, which has a mirror self-map **[structure]** |

So under screw turns the odd/even split between {A, C} and {B, D} survives in the turn part (halfway still meets a void or a turned-over self), and disappears in the [1=−1] count: the address count says one origin for all four, the chart count says two classes for all four. **[reading]** That looks like his round-3 point: a finite map (the lens base) of an infinite substrate (the helix), held together with a finite substrate seen through an infinite chart.

The tetrahelix itself (Boerdijk-Coxeter turn of about 131.81° per cell, which never closes) is being built by the other agent in `tetrahelix-hyperbolic-turns_v1.0_11-09-2026.*` (not present when this ran). Nothing here duplicates it. If its turn part is set to 360/p, every turn-part row above carries over.

## 4. What is now formal

1. Halfway on L(p,q): a deck step equals the antipode exactly when p is even (k = p/2, every q, every observer). Odd p: never **[checked]**.
2. [1=−1] fixed circles: gcd(2,p). A, C: one. B, D: two **[checked]**.
3. 135° is a step angle exactly when 8 | p: B and D **[structure]**.
4. In B and D, the halfway step is an observer swap and sends F_AB → 1/F_AB **[checked]**.
5. For an observer on the [1=−1] loop, the shared hole with every one of its copies lies on the [1=−1] loop, in all four options **[checked]**.
6. D = 8-loop and 1729-loop held together: L(13832,5199) is a quotient of both L(8,7) and L(1729,12); 5199 is the unique lens class with q³ = −1 that keeps the 1729 twist; its second axis turns 135° + 12 small steps **[checked]**.
7. All four are chiral, even up to homotopy **[checked + cited]**.
8. Screw turns keep every turn-part row and lose finite order and the parity of the [1=−1] count **[checked in the chart model, structure for the 3D vessel]**.

## 5. What stays a picture

- Which loop is the vessel. A and C give one origin and a void halfway. B and D give two origins and a turned-over self halfway (the literal [1=−1]). D holds both 8 and 1729. That choice is his.
- The 135.1807° reading at 138: in C and D it sits inside one step of a reachable angle, which any number would do. No loop "locks" it.
- The D walls ±141, ±149 have no reading yet.
- Whether the turns are circular, screw, or both (the paradox he described).

## 6. In his terms

"Walk the loop in equal steps. On an odd loop (9 or 1729), halfway you meet nothing: a gap, like the 3.5 void on the Q = 7 line, and there is one origin. On an even loop (8, or 8 × 1729), halfway you meet yourself turned over, there are two origins, and that halfway step is itself the swap between you and your mirror. 135° is a real step only on loops that 8 divides. The nested loop 13832 holds the 8 and the 1729 together, and its second axis turns 135° plus 12 small steps every step. 1728 is the observer itself on the 8 and 9 loops, the [1=−1] step on the 1729 loop, and one step short of the eighth-turn on the nested loop. If the turns are hyperbolic, the loop becomes a helix: the turn still closes, the climb never does, and the lens is what the helix looks like from above."
