# 14. PIF map and one-way-c literature map (10-21-2026)

Research map, not a verdict. The two-mirror model (sections 1-9) is set beside its parent, the Perception-Inversion Framework (PIF, repo `HaveMindMedia/perception-inversion-framework`, read-only clone, nothing pushed), and beside the literature on one-way light speed. The literature is raw material: what it has worked out about admissible synchrony is recorded as terrain (constraints, precedents), not as a ruling on the model. Polarity (which end is past/future, what the negative side means) stays with tUrUq.

Every new number below was checked in a scratch script (sympy + numeric, Q = 7, 30, 1729). Items marked **[unverified]** could not be confirmed this pass.

---

## 14.1 PIF sources read

- `README.md`, `whitepaper/pif-working-whitepaper_v1.0_08-22-2026.md` (C1-C8, §1.5, §1.6, §1.26-1.28, §1.38, §3.2, §3.3, §3.7).
- `calculations/conformal-algebra-commutator-result_v1.0_08-22-2026.md` ([D,P^μ] = iP^μ; I∘D_λ∘I = D_{1/λ}; C1 inversion is conformal, null cones preserved).
- `calculations/conformal-scale-time-addendum-lightcone-murrays-law_v1.0_08-22-2026.md` (R = √(r_locus·r_object); Δ one fixed universal value).
- `calculations/future-past-horizon-identification_v1.0_08-23-2026.md` (i⁺ = i⁻ on S¹×S³).
- `calculations/c6-locality-and-mutual-contribution-clarification_v1.0_09-28-2026.md` (C6 recast as epistemic).
- `research/section-06-c-constancy.md` (A2, L4, Q4), `research/section-07-time-experience.md`, `research/00-SYNTHESIS_v1.0_08-22-2026.md` (Theme D).

PIF commitments, as headed in the whitepaper: **C1** perception-as-inversion, **C2** light-gravity phase identity, **C3** temporal pluralism, **C4** coherence-from-order, **C5** event re-instantiation, **C6** c as operation-rate (recast 09-28-2026 as "sameness of now/c across disconnected loci is unproven"), **C7** scale-time coupling ("smaller sits futureward, larger sits pastward"), **C8** finite map of infinite substrate.

---

## 14.2 Three new exact results that tie the two works together

**R-a. The two-mirror flow is PIF's dilatation, with λ = Q.** Put the dipole ends at 0 and ∞ with w = z/(z − (Q−1)). Then w(S⁺(z)) = w(z)/Q exactly (symbolic check). In that chart, perceiving is a pure dilatation D_{1/Q}. Read from the other end, the inversion that swaps 0 and ∞ turns it into D_Q. That is PIF's commutator-file result I∘D_λ∘I = D_{1/λ}, met from the other side. The model's "rates Q and 1/Q at the two ends" and PIF's "inversion inverts the dilatation parameter" are the same fact. **Q is PIF's dilatation factor per step.**

**R-b. Each mirror's radius is PIF's geometric mean.** The two inversion circles (Apollonius circles of 0 and Q−1, λ = Q^∓1/4) have centres at −(√Q+1) and Q+√Q and **equal** radii r = Q^{1/4}(√Q+1). For each, r² = |centre − 0| · |centre − (Q−1)| (Q=7: 5.9301 both ways; Q=30: 15.159; Q=1729: 274.579). So **r = √(r_near · r_far)**, the same form as PIF's R = √(r_locus·r_object). The far/near ratio is exactly √Q. This is where the model's "√Q" lives: it is the ratio of the two distances whose geometric mean sets each mirror. (Note for the main doc: "ratio √Q" refers to the Apollonius ratios Q^∓1/4 and the far/near distances. The two radii themselves are equal.)

**R-c. The model's bowl now is a synchronization gauge of exactly the kind the literature allows, and the literature's bound lands on the mirror plane.** Minguzzi (2002) proves that if the round-trip (L/c) law holds for every observer, the most general one-way speed is v = c·v̂ / (1 + c·v̂·∇φ(x)) with the time shift t = η + φ(x), where η is Einstein time, and **|∇φ| < 1/c**. The model's bowl T = t + d²/(cQ) is φ = r²/(cQ). Plugging in gives out = cQ/(Q+2r) and in = cQ/(Q−2r), which are the model's §6 local speeds, exactly. The bound |∇φ| = 2r/(cQ) < 1/c is **r < Q/2**: the model's mirror plane, where inbound light goes instantaneous. The model said its chart is "clean out to the mirror plane". The literature's own admissibility condition draws the same line at the same place.

---

## 14.3 PIF ↔ two-mirror model, commitment by commitment

### C1, perception-as-inversion: extends, and conflicts on one structural point
- **Agree.** Both use sphere inversion as the operation, and both stay inside the conformal (Möbius) group. Two inversions composed are still a Möbius map, so the model answers PIF's Theme D1 ("is it conformal?") with yes. Liouville rigidity is respected.
- **Extend.** PIF takes the bare inversion I_p (one mirror) as each locus's primitive. The model says one mirror is static (applied twice it is the identity, and travel time is unchanged under it, 39.000000 vs 39.000000), and that perceiving is the orientation-preserving two-mirror element, a hyperbolic Möbius map ≅ dilatation (R-a). This also settles PIF §3.3 move (c), "make the dilatation factor, not the null structure, the locus-dependent piece." In the model, the locus-dependent piece is Q, and Q is the dilatation factor.
- **Conflict (where the perceiver sits).** PIF's inversion is about the locus: the locus is the centre, and the centre is the "image of infinity" (whitepaper §4.1, "an image of infinity at the origin"). Under PIF the perceiver and infinity swap. In the model the perceiver is a **fixed point** of the perceiving map (S⁺(0) = 0, multiplier 1/Q), and infinity goes to −1. In Abdelkader's own geometry the observer sits **on** the mirror sphere (d' = a·d/(a+d) is measured from the shell), not at its centre. **Deciding arithmetic:** the image of d = 0 and of d = ∞ under the operation each framework uses. PIF single inversion about the locus gives 0 ↔ ∞. Model S⁺ gives 0 → 0 and ∞ → −1. Model S⁻ gives ∞ → Q (the horizon). Only one of these can be "what perceiving does to the perceiver's own point."

### C3, temporal pluralism: agrees, sharpened
- Each perceiver's gauge φ_A = r_A²/(cQ_A) is admissible by itself (R-c). Two perceivers cannot share one global gauge: for the ray A→B, A's chart gives the outbound speed cQ/(Q+d), and B's chart gives the inbound speed cQ/(Q−d). One ray gets two one-way speeds. So there is no single time function for both, only a family of charts with the same round trips. That is C3's "plural charts, indexed by locus" in literal form, and it matches the PIF corpus's no-global-chart scaffolding (whitepaper §1.3).
- The shared now (lag(d) = lag(Q−d)) compares numbers read in two different charts. It is a coincidence of values, not one common chart. Worth stating that way so it is not read as a global simultaneity.

### C6, c as operation-rate / locality: extends past the 09-28 recast, and sits in tension with its wording
- **Agree.** PIF Section 6 Q4 set the fork: "if PIF's inversion determines ε as a function of locus properties, that is a testable prediction... if it does not, C1 is a re-description of an existing conventionality." The model derives the split from the perceiver's own Q: Reichenbach ε_R(d) = (Q+d)/(2Q) as the outbound fraction. (The model's e(d) = (Q−d)/2Q is the inbound fraction, 1 − ε_R. Same split, opposite label; worth stating so readers with Reichenbach's notation are not crossed.) That is the derive-ε move PIF asked for.
- **Agree.** Round trips are untouched (t_out + t_in = 2d/c, symbolic), so the 10⁻¹⁸ isotropy bounds (whitepaper §3.7) and every two-way result are silent on it. PIF's L4 ("formally, nothing constrains the one-way speed") applies in full.
- **Agree (null cones).** PIF's commutator file says a conformal map cannot rescale the light cone, so locus-dependent c cannot come from the inversion itself. The model's local c does not come from a rescaling. It comes from a choice of time function (R-c), which tilts the coordinate cones but keeps the causal structure Minkowskian for r < Q/2 (Minguzzi part c). So the model sits on PIF move (b)/(c) without hitting Constraint B.
- **Tension.** The 09-28 recast states C6 as epistemic: "we can't prove sameness," explicitly "not ontological," not a predicted deviation. The model's §6 states a definite per-perceiver split and a definite perceived lag d(Q−d)/(cQ). That is a positive claim about perception-space, with instrument-space untouched. It fits tUrUq's two-coexisting-realities thesis (`project-perception-axis-thesis`): instruments get the textbook, perception gets the bowl. But it is a stronger statement than C6-as-recast. **Deciding question (not arithmetic):** does perceived age belong to the C6 "unknowable" bin, or to a perception-space observable (judged simultaneity at distance)? If the latter, the model has turned C6 from epistemic into testable in perception data. That would be exactly what PIF Section 6 said would make it "publishable," and it should be said in writing.
- **Conflict with C6's operation-rate wording.** PIF C6 has c as one substrate operation-rate with co-scaling. The model's c is locally c at every point (the local round trip is c everywhere), and only the one-way split varies. Nothing in the model co-scales clocks or rulers. These are different mechanisms for "local c". The model's is the gauge one (PIF §3.2 move (a)), not the co-scaling one (move (c)).

### C7, scale-time coupling: conflicts in perception-space on the distance axis
- PIF's distance flavour of C7 ("farther = older light", conversion = c) is monotone in distance. In the model, instrument time is still d/c, which is monotone, so that part agrees. But perceived age d(Q−d)/(cQ) has slope (Q−2d)/(cQ). It rises to Q/4c at Q/2, falls to 0 at Q, and goes negative past Q (§7C, §9). **Deciding arithmetic:** the sign of (Q−2d). For d > Q/2, farther is perceived as **less** past. So in perception-space the model contradicts "larger/farther sits pastward" past the mirror plane, while agreeing with it inside Q/2.
- PIF's intrinsic-size flavour (R from r_locus, r_object; Δ one universal value) has no counterpart in the model yet. Q is the only scale. See 14.4.

### C8, finite map of infinite substrate: agrees, and the model gives a sharper instance
- The model's circle (§9) maps the whole infinite distance line onto a finite circle. Perceived age is bounded above by Q/4c at every distance. That is a finite map of an infinite range, worked in coordinates, the kind of instance PIF's horizon file says C8 should cite.
- PIF already names Abdelkader as C8's exact precedent (§1.38), and PIF's distinction ("one shell per locus, not one privileged shell") is the model's "Q is local, each perceiver has their own."

### C2, C4, C5: not touched
- The model has no gravity (C2), no order-to-coherence mechanism (C4), and no re-instantiation (C5). One loose thread for C5: the model's "two mirrors = flow" could carry PIF's mutual-contribution note (09-28: each locus writes into the light) as composition of perceivers' dipoles (README "Open: shared perception"). Not built.

---

## 14.4 The three named collisions, stated exactly

### (i) PIF "i⁺ = i⁻, one point" vs the model's circle with ∞ at −1 opposite +1
What PIF derived: in the Penrose construction p = arctan(t+r), q = arctan(t−r), a worldline at fixed r goes to T = ±π, R = 0. Closing T ~ T + 2π identifies them. That is a gluing of the **two ends of one coordinate line** at a single point, approached with **opposite signs** (T → +π, T → −π).

What the model does: φ = 2·arctan(S), S = d/(Q−d).
| distance d | S | φ | perceived age d(Q−d)/(cQ), Q=30, c=1 |
|---|---|---|---|
| 0 (perceiver) | 0 | 0° | 0 |
| Q/2 | +1 | +90° | 7.5 (max) |
| Q⁻ / Q⁺ | +∞ / −∞ | +180° / −180° (one point) | +0.001 / −0.001 (through 0) |
| 2Q | −2 | −126.87° | −60 |
| +∞ and −∞ | −1 | −90° (one point) | → −∞ from **both** sides |

Read off the table:
1. **The PIF-type gluing is present in the model, but at d = Q, not at infinite distance.** S → +∞ and S → −∞ are glued at φ = ±180°. Perceived age passes through zero there and changes sign, positive (past side) to negative (ahead side). Structurally this is PIF's i⁺ = i⁻: two opposite-signed ends of a line made one point, here with the sign change made visible. **So PIF's identified point corresponds to the model's singularity Q, the antipode of the perceiver.**
2. **Infinite distance (−1) is not a glued pair in S.** S = −1 is an ordinary finite value. The d-line's two ends (+∞, −∞) meet there because a Möbius map sends the one point at infinity of the projective d-line to a finite point. And perceived age diverges to −∞ from both sides, with the **same sign**. So −1 is not "future infinity = past infinity" in perceived age. It is one-signed, an infinitely-ahead point. In perceived age the model has **no past infinity at all**: the past is capped at Q/4c (at +1), and only the ahead side is unbounded.
3. In **instrument** time t = d/c, the two ends d → ±∞ are t → ±∞, and the circle glues them at −1. In instrument time, −1 is a PIF-style gluing of +∞ and −∞.

**Conflict, stated plainly.** If PIF's "future and past timelike infinity are one point" is read as the model's "infinite distance at −1", the two frameworks disagree in perceived age (one-signed pole vs opposite-signed gluing). They agree only in instrument time. If it is read as the model's singularity Q, they agree, and the model adds that the identified point is at finite distance Q, local to the perceiver. **Deciding arithmetic:** the one-sided limits of perceived age at each candidate point. At Q: 0⁺ and 0⁻ (opposite-signed approach, glued). At −1: −∞ and −∞ (same sign). Only Q reproduces the i⁺/i⁻ structure.

Two further mismatches to keep explicit:
- PIF's i± are **timelike** infinity, reached by waiting forever at a fixed place (R = 0). Light rays go to **null** infinity 𝓘± instead. The model's d is distance along light. Its natural PIF counterpart is 𝓘, not i±. PIF's horizon file does not treat 𝓘⁺ = 𝓘⁻.
- PIF's derivation only closes T ~ T + 2π. The standard compactified Minkowski space is (S¹×S³)/ℤ₂, in which i⁺, i⁰, i⁻ are one point and 𝓘⁺ is glued to 𝓘⁻ (Penrose & Rindler) **[standard result, not re-verified this pass]**. In that fuller version, spatial and timelike infinity coincide, which is closer to the model's single point −1 for all infinite distance.

### (ii) PIF R = √(r_locus·r_object) vs the model's Q and √Q
- **Same form (R-b).** Each of the model's mirrors has radius √(r_near·r_far), with far/near = √Q.
- **Three differences, each decidable:**
  1. *Variables.* PIF's r_locus and r_object are **intrinsic sizes** (the addendum's "intrinsic-size scale", explicitly not distance). The model's are **separations** of the mirror centre from the dipole ends. Deciding: whether the dipole separation Q−1 (in units of the line) equals a ratio of intrinsic scales, i.e. whether Q = f(r_object/r_locus).
  2. *Object-dependence.* PIF: R ∝ √r_object, so each object gets its own inversion. Model: r = Q^{1/4}(√Q+1) depends on Q only, the same for every object at every d. Deciding: compute R for one (locus, object) pair, which is PIF's own open item 5, and ask whether that R is ever Q^{1/4}(√Q+1) for the locus's Q. If Q is the perceiver's alone, the model's mirrors cannot carry PIF's object-dependence. If Q is relational (set by the pair), they can.
  3. *Number of mirrors.* PIF has one R. The model has two equal radii on two centres symmetric about (Q−1)/2. PIF's self-fixed sphere (r = R maps to itself) corresponds to the model's **mirror plane** at (Q−1)/2, the "λ = 1" member of the pencil, which is where the model puts the now. Candidate identification, not checked against PIF's intent: PIF's R-sphere ↔ the model's now-plane.

### (iii) PIF C6 locality vs the model's local-c derivation
Covered in 14.3 C6. In one line: PIF asked for ε as a function of locus properties. The model supplies ε_R(d) = (Q+d)/(2Q) from Q. The model goes further than C6-as-recast (epistemic) by giving a definite perceived lag, and uses the gauge route rather than PIF's co-scaling operation-rate route.

---

## 14.5 One-way-c literature: what it establishes about ε(d) = (Q−d)/(2Q) per perceiver

### What has been shown unmeasurable
- Every light-speed measurement is two-way, or becomes one-way only through an assumed synchrony. Reichenbach's ε is the free split. Standard references: SEP "Conventionality of Simultaneity" (https://plato.stanford.edu/entries/spacetime-convensimul/). Anderson, Vetharaniam & Stedman, "Conventionality of synchronisation, gauge dependence and test theories of relativity," *Physics Reports* 295 (1998) 93-180 (citation confirmed via SEP bibliography and arXiv gr-qc/0409105. **Abstract not fetched this pass; publisher returned 403.** Their claim that Malament's proof is erroneous is carried from the PIF corpus §6.2.4 **[not re-verified]**.)
- Minguzzi, "On the conventionality of simultaneity," *Found. Phys. Lett.* 15 (2002) 153-169, arXiv gr-qc/0103049 (read in full). He proves that "anisotropic and inhomogenous conventions" are consistent. If the L/c law holds for every observer, the whole freedom is one scalar field φ(x) with v = c·v̂/(1 + c·v̂·∇φ) and **|∇φ| < 1/c**, and "all conventions lead to the same physical theory." SEP summarises this as "the choice of an arbitrary scalar field."

### Is a distance-dependent ε(d) per observer admissible, in the literature's own terms?
1. **Position-dependent: yes.** Minguzzi's theorem covers inhomogeneous conventions. The model's bowl is exactly φ = r²/(cQ) (R-c). Its average over a leg gives ε_R(d) = (Q+d)/(2Q), and its pointwise form gives the model's local speeds.
2. **Range constraint: 0 < ε < 1** (Reichenbach; SEP: values outside would violate the light-speed causality limit). Pointwise this is Minguzzi's |∇φ| < 1/c. For the model:
   - pointwise admissible for **r < Q/2** (mirror plane). At r = Q/2, ∇φ = 1/c and the simultaneity surfaces go null. Past it the local inbound speed cQ/(Q−2r) is negative.
   - leg-averaged ε_R(d) = (Q+d)/(2Q) lies in [½, 1) for 0 ≤ d < Q. It equals 1 at d = Q (inbound instantaneous), and exceeds 1 for d > Q.
   - So the regions of §8-9 past Q (negative perceived age) lie **outside** the range the conventionality literature admits for a synchrony of the one Minkowski chart. In the literature's terms they reverse coordinate order between emission and reception. The model has already placed them in perception-space only. The literature does not treat that case. It is a constraint on where the model can claim "just a synchrony choice", not a ruling on perception-space.
3. **Endpoint precedent (ε = 0/1, light-cone simultaneity).** Sarkar & Stachel, "Did Malament prove the non-conventionality of simultaneity in the special theory of relativity?" *Phil. Sci.* 66 (1999) 208-220 (https://philsci-archive.pitt.edu/125). They show that if time-reflection invariance is dropped, Malament's other criteria are also met by simultaneity as the **backward (or forward) null cone** of points on the observer's worldline. That is exactly the model's "inbound light instantaneous" limit. SEP's supplement notes this relation is position-dependent, the feature Einstein rejected (https://plato.stanford.edu/entries/spacetime-convensimul/further-discussion.html). Ben-Yami, "Causality and temporal order in special relativity," *BJPS* 57 (2006) 459-479, extends ε to include 0 and 1. Einstein 1905 §1 explicitly considered and set aside assigning times by light arriving at one observer, because it is "not independent of the standpoint of the observer" (Norton's reset text, https://sites.pitt.edu/~jdnorton/teaching/Einstein_graduate/pdfs/Einstein_STR_1905_English_reset.pdf). **The model's horizon limit is the convention Einstein named and declined, and it has a defended place in the post-Malament literature.**
4. **Transitivity / equivalence relation.** Malament's uniqueness requires simultaneity to be an equivalence relation definable from causal connectibility relative to **one** inertial worldline (Malament, "Causal theories of time and the conventionality of simultaneity," *Noûs* 11 (1977) 293-300). Grünbaum (2010) and Redhead (1993) press on the equivalence-relation requirement (SEP). Giulini, "Uniqueness of simultaneity," *BJPS* 52 (2001) 651-670 (arXiv gr-qc/0011050), argues invariance under all causal automorphisms is too strong. **For the model:** within one perceiver's chart, "same T" is a level set of one function, so it is reflexive, symmetric and transitive. The model is admissible per perceiver. **Across** perceivers there is no single equivalence relation (14.3 C3: one ray, two one-way speeds). Malament's theorem does not bite on a per-perceiver bowl, because the bowl is not invariant under the causal automorphisms fixing that worldline (it is not invariant under time reflection, it is anchored at a point, and it is not a flat foliation). It is in the Sarkar-Stachel / Ben-Yami family of relations that drop one of Malament's conditions.
5. **What the literature says such a choice buys.** Minguzzi, and the majority view in PIF's own §6.2.4: every admissible convention gives the same physical theory. So in instrument-space the bowl has no observable consequence by construction (the model says this itself in §5). The literature is silent on perceived simultaneity, a perceiver's own assignment of time to distant events without a round trip. Nothing found there treats synchrony as fixed by a perceiver's structure. **[Search was not exhaustive. Not found ≠ absent.]** Related, unchecked: Rizzi, Ruggiero & Serafini, "Synchronization gauges and the principles of special relativity," *Found. Phys.* 34 (2004) 1835, arXiv gr-qc/0409105 (a hierarchy of gauges, Selleri to AVS; only the abstract was read). Rynasiewicz 2012 (*Stud. Hist. Phil. Mod. Phys.* 43, conventionality as gauge freedom, via SEP).

**Net.** In the literature's own terms, ε(d) per perceiver is an admissible inhomogeneous synchrony for 0 ≤ d < Q (pointwise r < Q/2). It is unmeasurable by any round-trip experiment, by theorem. It is not a single global simultaneity relation across perceivers. Its d → Q endpoint is the light-cone convention with a published defence (Sarkar-Stachel, Ben-Yami). Past Q it leaves the admissible range. What the model adds that the literature does not have: the split is derived from a structure (the two mirrors), not chosen. That is the move PIF's own Section 6 called the publishable one.

---

## 14.6 Abdelkader 1983: secondary-source facts confirmed (the paper is not reproduced here)
- **Omni**, October 1983, Games section p. 128, "The Hollow Earth: A Maddening Theory That Can't Be Disproved." Confirmed from a text mirror (https://mirror.cyberbits.eu/textfiles.com/ufo/F/theory.txt). Coxeter is quoted as unable to think of a disproof ("I can't think of any"). Light slows and everything shrinks toward the centre. Abdelkader's test is a tunnel through the Earth. Author not attributed in the mirror.
- **Gardner**, "Notes of a fringe-watcher: Occam's razor and the nutshell earth," *Skeptical Inquirer* 12 (Summer 1988) 355-358, reprinted with addendum in *On the Wild Side* (Prometheus, 1992). Confirmed via a library reference guide surfaced by search. Gardner's line that most mathematicians hold the inverted universe "empirically irrefutable" with adjusted laws, and his Occam's-razor rejection, are confirmed via secondary summaries (Wikipedia "Hollow Earth"). **[Gardner's text itself not read.]**
- **Griffin.** Duane Griffin (Bucknell, Geography) has a hollow-Earth chapter in Berressem, Bucher & Schwagmeier (eds.), *Between Science and Fiction: The Hollow Earth as Concept and Conceit* (Lit Verlag, 2012), confirmed via the publisher listing and a Bucknell blog (https://bitn.blogs.bucknell.edu/2014/07/25/fantastically-wrong-the-legendary-scientist-who-swore-our-planet-is-hollow/). **[Unverified: the chapter title "What Curiosity in the Structure", its Abdelkader section, and its use of eqs. 11-13 and p. 82. The PDF was not reachable this pass.]**
- **Bibliographic.** *Speculations in Science and Technology* 6(1): 81-89, 1983, as in the README and the PIF whitepaper §1.38. The OSTI record URL tried returned 404. The 1981/1982 dates in some secondary sources remain unresolved (source-notes brief).

---

## 14.7 Open, in order
1. tUrUq: which model point is PIF's i⁺ = i⁻, the singularity Q (matching gluing structure) or infinite distance −1 (matching the word "infinity")? See 14.4(i).
2. Is Q the perceiver's alone, or set by the (perceiver, object) pair? This decides whether R-b is PIF's R or only its form. See 14.4(ii).
3. Write C6's status in the model: epistemic (PIF 09-28) or perception-space observable. See 14.3 C6.
4. Name what is past Q in the literature's terms. It is outside admissible synchrony (14.5 item 2), so the §8-9 negative ages are a perception-space claim, not a convention.
5. Correct the main doc's "ratio √Q" wording to "Apollonius ratios Q^∓1/4, far/near √Q, radii equal" (R-b) in the next model pass. This section does not edit it.

## Sources (web, this pass)
- SEP, Conventionality of Simultaneity: https://plato.stanford.edu/entries/spacetime-convensimul/ and supplement https://plato.stanford.edu/entries/spacetime-convensimul/further-discussion.html
- Minguzzi 2002: https://arxiv.org/abs/gr-qc/0103049
- Sarkar & Stachel 1999: https://philsci-archive.pitt.edu/125 ; https://cambridge.org/core/journals/philosophy-of-science/article/abs/did-malament-prove-the-nonconventionality-of-simultaneity-in-the-special-theory-of-relativity/32C90ADCD6A9C3A1C070AF5EDAC4009B
- Giulini 2001: https://arxiv.org/abs/gr-qc/0011050
- Besnard 2012 (Found. Phys. 42(9), uniqueness-to-arbitrariness; abstract only): https://arxiv.org/abs/1104.1263
- Rizzi, Ruggiero & Serafini 2004: https://arxiv.org/abs/gr-qc/0409105
- Ben-Yami 2006: https://research.ceu.edu/en/publications/causality-and-temporal-order-in-special-relativity/
- Einstein 1905 (English reset, Norton): https://sites.pitt.edu/~jdnorton/teaching/Einstein_graduate/pdfs/Einstein_STR_1905_English_reset.pdf
- Omni Oct 1983 text: https://mirror.cyberbits.eu/textfiles.com/ufo/F/theory.txt
- Gardner listing (reference guide): https://corpora.tika.apache.org/base/docs/govdocs1/836/836017.html
- Griffin / Between Science and Fiction: https://lit-verlag.de/?p=46626 ; https://bitn.blogs.bucknell.edu/2014/07/25/fantastically-wrong-the-legendary-scientist-who-swore-our-planet-is-hollow/
