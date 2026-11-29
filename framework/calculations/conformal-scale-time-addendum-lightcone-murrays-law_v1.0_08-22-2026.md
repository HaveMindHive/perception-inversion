# Addendum — the light-cone conversion factor, and Murray's law as a candidate for Δ

**Source.** Follows directly from `conformal-algebra-commutator-result_v1.0_08-22-2026.md`, specifically its open item 2 ("pick Δ") and item 3 (real dataset for Branch-1-style checking). Two threads from the same conversation, both concrete enough to log.

---

## 1. Starlight — sound as stated, and it splits C7's "scale" into two different axes

**What's correct, cleanly, as raw structural fact (no SM-grading involved — this is just the light-cone).** Seeing a star is receiving a signal emitted at t_emit = t_now − d/c. Both things are true at once: reception is a single instant at the locus, and what's received encodes an earlier emission event. There's no tension to resolve — that's the ordinary structure of a light cone. This maps directly onto:

- **C1** — what arrives at a locus is never the substrate itself, only a transmitted signal.
- **C5** — "the star, now" is a re-instantiation, constructed locally, of a distant-in-time event. The observer never has the object; only ever the residue of it.
- **C3** — there is no single shared "now" between emitter and receiver; the emission event and the reception event sit on different time-slices with no invariant global one connecting them.

**The diurnal-motion point is sharper than incidental color.** Real stellar proper motion is small on human timescales; what dominates the *perceived* motion of the sky is overwhelmingly the observer's own motion (Earth's rotation and orbit), not the stars'. Mistaking locus-relative motion for substrate motion is not a new mistake PIF is pointing at — it's the original one. Geocentrism *is* this error, historically, at civilizational scale. Safe, correct, and a strong pedagogical anchor for C1 specifically.

**Where it needs a split, not a blanket "this proves C7."** Distance and light-delay obey Δt = d/c exactly — a fixed, already-known, non-adjustable conversion between a spatial scale (distance) and a temporal offset (light-travel delay). If that's what "scale" means in a given C7 argument, the conversion factor isn't an open question at all: it's c, already in hand, no calculation required. But `conformal-algebra-commutator-result_v1.0_08-22-2026.md` was about a *different* notion of scale — a system's own **intrinsic size** (R, the inversion radius; Δ, the scaling dimension of the tracked quantity) — not how far away it is. Both are legitimately "scale." They are not currently the same axis in C7 as stated, and evidence for one doesn't automatically transfer to the other. The starlight point is airtight for the *distance* flavor (large=pastward reads correctly: farther away literally does mean older light, exactly and quantitatively, via c). It says nothing yet, one way or the other, about the *intrinsic-size* flavor (the harder, non-mainstream half: why should something being small in itself, independent of distance, sit futureward).

**Actionable consequence.** C7 as currently written conflates these two. Before scoring against any dataset (Lewis & Brewer, Bothwell, or anything else), state explicitly which axis is being tested: distance-scale (already solved, conversion = c) or intrinsic-scale (open, needs R and Δ from the commutator calculation). Scoring evidence for one against the other's dataset is a category error of the same shape as the Bothwell dispute already live in the main session.

## 2. Murray's law — derived here, offered as a candidate for Δ, not a proof

**The derivation, worked directly (not quoted from memory).** A branching-vessel segment carrying flow Q at radius r, length L, viscosity η, has two competing costs: viscous dissipation (Poiseuille) and metabolic maintenance, assumed proportional to vessel volume:

```
C(r) = 8ηLQ²/(πr⁴) + bπr²L
```

Minimizing over r at fixed Q, L:

```
dC/dr = -32ηLQ²/(πr⁵) + 2bπrL = 0
⟹ Q² = (bπ²r⁶)/(16η)
⟹ Q = k·r³,  k = π√(b/16η)
```

**Result: at the cost-optimal radius, flow scales as the cube of radius — Q ∝ r³.** (The familiar branch rule r_parent³ = Σr_daughter³ is this relation plus flow conservation at each junction, nothing more.) West-Brown-Enquist run the same optimization over a whole self-similar fractal network and get metabolic rate B ∝ M^(3/4) — steeper than naive surface-area scaling (2/3) because a space-filling, dissipation-minimized network behaves as though it has one extra effective dimension. (Noted for completeness: the exact WBE exponent and its universality are contested in the biology literature — irrelevant here, since it's being used as structural raw material, not as a validated empirical target.)

**Where this actually plugs into the open calculation.** `conformal-algebra-commutator-result_v1.0_08-22-2026.md` §3 left Δ — the scaling dimension of whatever a locus is tracking under D — as an unspecified per-system input. Murray's law supplies a genuine, motivated candidate: **Δ = 3**, contingent on one real condition: whatever the locus is tracking behaves like a physical flow under a two-term cost functional structurally analogous to Poiseuille dissipation (falls steeply with scale) plus a maintenance term (rises with volume). That condition is not yet established for a perceiving locus — it's a real, checkable hypothesis, not a proof by analogy. What would move it from analogy to derivation: naming the two competing costs explicitly for a locus — what gets more expensive to sustain as the locus's scale grows, and what gets cheaper — the same two terms that force the cube law in a vessel. Until that pair is named, Δ=3 is a well-motivated guess, not a result.

## 3. Where scaling actually "gets funky" — anomalous dimensions and RG fixed points (native to the same algebra, not a separate borrowed system)

**The prompt.** Look at scaling as it's actually seen in nature, and specifically at what happens at extreme scale, because that's where it stops behaving simply. This has an exact answer inside the same conformal-algebra machinery already used in the main calculation — it doesn't need an outside system the way Murray's law does.

**The mechanism.** In free-field theory, Δ is fixed by naive dimensional counting on the fields. In any *interacting* theory it isn't the real answer: quantum corrections shift it, Δ = Δ_classical + γ(g), where γ is the **anomalous dimension** and the coupling g **runs** with scale according to the beta function, μ dg/dμ = β(g) (Callan-Symanzik equation). This running is exactly the statement that D fails to be an exact symmetry at a generic scale. [D,P^0]=iP^0 holds *cleanly*, with a genuine fixed Δ, only where β(g)=0 — a true **RG fixed point**. Away from a fixed point, Δ changes as you move through scales. That is not a defect in the calculation; it is the well-established generic structure of real interacting physics, and it is precisely the "gets funky" the prompt is pointing at. Only right at a fixed point — deep UV (small-distance limit) or deep IR (large-distance / late-time limit) — does the theory lock into exact conformal invariance with a genuine, fixed, calculable Δ. (This is literally what a critical exponent is: e.g. the Ising model's correlation-length exponent ν at its critical point.)

**Why this matters for C7 specifically.** PIF's own claim structure already privileges exactly two regimes: quantum weirdness (deep-UV / small-distance) and cosmological ancientness (deep-IR / large-distance, late-time). In RG language those are literally the two fixed points bookending a flow. That reframes the open Δ question correctly: not "find one universal Δ valid at every scale" — which was always going to fight the algebra, since generic intermediate scales are not conformal — but **find Δ*_UV at the small-scale fixed point and Δ*_IR at the large-scale fixed point separately, as two genuinely different numbers**, with ordinary non-conformal running filling the gap between them. That structure — clean at both extremes, funky in the middle — is the derived content, not an assumption, and it comes from the same D/P^0 algebra already in hand, not an imported analogy.

**A pre-QFT version of the same finding, for the record.** Galileo's square-cube law (*Two New Sciences*, 1638): mechanical strength scales with cross-sectional area (~r²), weight scales with volume (~r³), so weight/strength ~ r grows without bound — naive isometric (all-dimensions-together) scaling becomes structurally impossible past some size and forces a shape/exponent change. Same shape of result as the anomalous-dimension story (a single naive exponent fails specifically at extreme scale, in a derivable, non-arbitrary way), visible with no field theory at all. Worth keeping as the elementary anchor even though the RG version is the one that actually plugs into the algebra.

**Status relative to Murray's law (§2).** This outranks the Murray/WBE candidate for Δ: it's native to the conformal algebra already being used (D, P^0, and their commutator are literally RG/CFT objects), rather than an imported structural analogy from vascular biology. It doesn't invalidate Murray's law as a heuristic for *why* an exponent like 3 might show up in a cost-minimized network — but if PIF wants Δ to come from the same machinery as the rest of §4.1's calculation, the fixed-point route is the one to develop first.

**Correction, from the same conversation, immediately after this section was written.** tUrUq's actual position: scale is not a reality the substrate has, it's a perception — nothing about the substrate changes as scale changes, only the perceiving locus's own position (its "bubble") slides in or out. That is a different claim than §3 assumed. RG flow with a running coupling and a genuine anomalous dimension describes physics that really is different at different scales (broken scale symmetry) — the opposite of "nothing changes." The correct analogy for what tUrUq actually means is **unbroken symmetry, not broken symmetry** — the same structural move as special relativity: nothing about an object changes under a boost, but what a given observer *measures* (length, elapsed time) changes because the observer's frame changed, not the object. Under that reading, D is an **exact, unbroken symmetry of the whole substrate**, and Δ is a single fixed number for everyone — a Casimir-type invariant, like rest mass staying fixed across all boosted observers even though energy and momentum don't. §3's fixed-point machinery isn't wrong as a piece of the conformal algebra, but it answers "why does the coupling change with scale," which is not tUrUq's claim. Leave §3 as a record of the wrong turn and the reason it was wrong, not as the live proposal. **The live proposal for Δ is now: one fixed, universal value, exact at every scale — never two different fixed-point values, never a running one.**

## 4. R is set relationally — the object and the perceiving locus together, not either alone

**The claim, in tUrUq's words.** What sets where a locus's R sits: "it's a relationship between the object being perceived and the perception of that object." Not a property of the locus by itself, not a property of the object by itself.

**Why the inversion map itself already points at the right form.** r → R²/r has exactly one point that maps to itself: set r=R, get R²/R=R. That single self-fixed point is the pivot the whole map swings around — everything inside R gets pushed out, everything outside gets pulled in. Since the map is multiplicative (a ratio operation, not an additive one), the natural way to measure "distance from the pivot" is by ratio, not by subtraction — in log-terms, ln(r'/R) = -ln(r/R): the inversion is exactly a mirror-flip around R, measured in log-space.

**The derived form.** If R has to be the balance point between the locus's own characteristic scale (r_locus) and the perceived object's own characteristic scale (r_object), and "balance" is measured the way the map itself measures distance (by ratio, i.e. in log-space), the unique symmetric midpoint is the geometric mean:

```
ln R = (ln r_locus + ln r_object) / 2   ⟺   R = √(r_locus · r_object)
```

This is forced by the self-fixed-point property already present in the definition of inversion — it is not an added assumption, and it is genuinely relational (swap locus and object, R is unchanged; neither one alone determines it).

**What falls out of it for free.**
- Perceiving something your own scale: r_locus = r_object ⟹ R = r_locus. The pivot sits right on both of them — no push, no pull, no distortion. That's the right degenerate case for "something my own size looks normal."
- Two loci of very different size looking at the *same* object get *different* R, hence a *different* inversion of the same object. Scale-relativity of perception, not just position-relativity — matches C1's core claim directly, and gives it a second axis (previously C1 examples have mostly been about position/motion, e.g. the starlight discussion in §1).

**Status.** This is now the primary candidate for R (open item 2 from the prior file), on the same footing as §3's correction: derived from the map's own definition plus tUrUq's relational claim, not imported from an outside system. Still needs: a concrete worked case (pick an actual locus and an actual object, compute R, see what the resulting (L/R)^Δ prediction says) to move from form to number.

## 5. Updated open items (supersedes §3's item and item 2 of the prior file)

1. ~~Pick Δ~~ — **live candidate: one fixed, universal value, exact at every scale** (§3's correction) — a Casimir-type invariant, the same for every locus, analogous to rest mass being frame-independent under boosts. §3's original two-fixed-point/running-coupling proposal is retired: it assumed real change at different scales, which tUrUq's correction rules out. Still needs an actual number, not yet derived — this document has only fixed its *type* (single constant) not its value.
2. ~~Pick R~~ — **live candidate: R = √(r_locus · r_object), the geometric mean of the perceiver's and the perceived object's own scales** (§4), derived from inversion's self-fixed-point property plus the relational claim. Needs a worked concrete case to produce an actual number.
3. Disambiguate C7's two scale-axes (distance vs. intrinsic size) in the master commitment text before further dataset scoring — raised by §1.
4. Before invoking the distance-flavor of C7 as "solved," write down explicitly that its conversion factor is c and that this is definitional (light-cone structure), not a new PIF result — otherwise it risks being counted as evidence for the framework when it's actually just relativity's null-cone structure, already agreed on all sides.
5. **Next concrete step:** pick one actual locus and one actual object, compute R = √(r_locus·r_object), and check whether the (L/R)^Δ form from the original commutator calculation (`conformal-algebra-commutator-result_v1.0_08-22-2026.md`, §3) produces a sane, checkable prediction once Δ's actual value is pinned down. That's the first real number this whole thread has produced a path to.
