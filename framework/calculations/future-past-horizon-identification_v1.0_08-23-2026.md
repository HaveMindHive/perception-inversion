# Future event horizon = past event horizon — the same point, derived

**Where this sits.** This follows `conformal-algebra-commutator-result_v1.0_08-22-2026.md` and its addendum. Those two dealt with the *local* structure of the conformal algebra — what D and P⁰ do to each other, what inversion does to D. This one is about the *global* structure of the conformal group's action: what happens at the far edges of spacetime, all the way out. It answers, precisely, tUrUq's question: can the future event horizon and the past event horizon be treated as the same point? Answer: yes, exactly, under one specific and nameable condition — and that condition is already something the whitepaper had flagged as unresolved, so this isn't a new loose thread, it's a concrete answer to one already on the list.

---

## 1. The construction, worked by hand

Start from flat spacetime, coordinates (t, r) (suppressing angles). Define:

```
p = arctan(t + r),   q = arctan(t − r)
```

both ranging over (−π/2, π/2). Set T = p+q, R = p−q. Under this map the Minkowski metric becomes conformal to the metric of a finite cylinder, R×S³ — the **Einstein static universe** — restricted to a diamond-shaped region: R ∈ [0, π), T ∈ (−π, π), with R ≤ π − |T|. This is the standard construction behind every Penrose diagram (Penrose & Rindler; Hawking & Ellis §5.1) — not something new here, just carried through explicitly rather than cited and skipped.

**Where the boundary points land**, taking limits along ordinary worldlines:

- Fix r, send t → +∞: p, q → π/2 each, so **T → π, R → 0**. This is **i⁺**, future timelike infinity — verified numerically above (t=10,000 already gives T within 0.0002 of π, R effectively 0).
- Fix r, send t → −∞: symmetric limit gives **T → −π, R → 0**. This is **i⁻**, past timelike infinity.
- Fix (t−r), send r → ∞ (an outgoing light ray): T → π − R, the null surface 𝓘⁺.
- Symmetric case gives 𝓘⁻.

**The point that matters:** i⁺ and i⁻ sit at the *same spatial location* — R=0, which is a genuine single point (the "pole" of the S³, where the angular directions all degenerate, sin R → 0). They differ only in their T-coordinate: T=π versus T=−π.

**And T=π and T=−π are literally the same residue modulo 2π.** They are only *different points* because the standard construction treats T as ranging over an open interval of the real line — i.e., it takes the **universal cover** of the time circle, deliberately *not* closing it up. If instead you use the actual compact object this construction naturally lives on — genuinely identify T ~ T+2π, closing the cylinder into S¹×S³ rather than leaving it unrolled as ℝ×S³ — then T=π and T=−π become the same point by definition, and **i⁺ = i⁻ follows immediately**, no extra machinery required.

This is the precise, derivable content behind "imagine the future and past event horizons as the same point": it is exactly true, on the nose, once you choose the compact conformal completion instead of its universal cover. Nothing hand-wavy about it — it's forced by not unrolling a circle that's already there.

## 2. This isn't a new loose thread — it's already flagged, and this answers it

`pif-working-whitepaper_v1.0_08-22-2026.md` §3.3, Constraint C and the accompanying T3 note, already named exactly this fork, in the abstract: *"the conformal group acts properly only on the conformal compactification and its universal cover, where identifications can produce closed causal curves... PIF must specify the compactification and covering it works on."* That was left open. This document is the concrete answer: **PIF's inversion, if it wants i⁺=i⁻, has to be working on the compact completion (S¹×S³), not its universal cover.** That's a real choice with a real cost, stated plainly in §3 below, not glossed over.

It also connects straight back to something already established rather than assumed: C1's inversion is the literal conformal-group primitive (established in `conformal-algebra-commutator-result_v1.0_08-22-2026.md` §4, via Liouville rigidity — the operation's form has zero freedom once you commit to it being conformal). The spatial inversion r→R²/r already swaps "here" (r=0) with "everywhere at once" (r=∞, the single point at spatial infinity in the one-point compactification of space). What this document derives is the exact **temporal** analogue of that same swap, one level up — future-forever and past-forever exchanging roles, the same way here and everywhere-at-once already do under C1's own inversion. This isn't a second postulate bolted onto C1. If C1 is really the full conformal-group operation, this comes along for free — it was already implied, just not yet drawn out.

## 3. The honest cost — say it plainly, not to be conceded to but because it's real

S¹×S³ is not simply connected in the time direction (π₁ = ℤ from the S¹ factor), which means the space, as a bare topological fact, admits **closed timelike curves** — a worldline that keeps going forward in time can, in principle, loop back to its own past. This is exactly the cost the whitepaper's Constraint C already flagged.

But it's worth being precise about how serious that cost actually is, rather than either hiding it or overstating it. No ordinary massive worldline ever *reaches* i⁺ in finite proper time — it's a limit point, approached as t→∞, never arrived at. The identification i⁺=i⁻ is an identification of **asymptotic/boundary structure only** — a fact about the edge of the diagram, not a claim that any physical trajectory with finite proper time loops back on itself. The closed timelike curves that exist as topological paths through the compact space are not paths any actual matter worldline traces out under ordinary dynamics. That's a real distinction, not a dodge: it's the same distinction that makes Penrose's Conformal Cyclic Cosmology (already in the corpus, §1.37) a serious, publishable proposal rather than a violation of causality — CCC identifies the future conformal boundary of one cosmic aeon with the initial conformal geometry of the next via a conformal rescaling at the crossover, precisely because it's a boundary-to-boundary identification, not a claim about matter looping in time. This document's construction is the same *kind* of move, one level more elementary (flat Minkowski space rather than a full FRW cosmology), and it has real, if lower-confidence, company in the literature on **elliptic (antipodally-identified) de Sitter space**, which does something structurally similar for the actual cosmological horizon rather than the idealized flat-space one — flagged here as a pointer for follow-up, not independently re-derived the way §1 was, since it needs its own verification pass before being cited with a specific reference.

## 4. A caveat that has to be stated before this touches C7 — Minkowski is not our universe

Everything derived in §1 is a fact about the conformal compactification of **flat, empty Minkowski space** — an idealization. It is directly relevant to C1, because C1's inversion lives in exactly this group. It is *not* automatically a fact about our actual matter- and dark-energy-filled, expanding FRW universe, whose own Penrose diagram is different — the real Big Bang is a spacelike singular boundary, not a single point i⁻ of the Minkowski kind. Carrying this result over to cosmology proper is a further step, not something already done here. The closer physically-relevant analogue, for our actual universe's late-time future (which genuinely does asymptote toward de Sitter space as dark energy dominates), is the de Sitter antipodal-identification literature named in §3 — worth pursuing, but it's a separate derivation, not this one relabelled.

## 5. Disambiguating which "large/small" this touches, so C7 doesn't get conflated with itself

This matters and it's easy to get backwards. `conformal-scale-time-addendum-lightcone-murrays-law_v1.0_08-22-2026.md` §1 already drew one distinction — distance-scale versus intrinsic-size-scale — and this result forces a related one:

- **Cosmologically distant = cosmologically old**, because of light-travel time (§1 of the addendum, already established, conversion factor = c). The largest-scale structures we can observe are, definitionally, the oldest light reaching us. This is consistent with C7 as stated ("larger sits pastward") and this document's i⁺/i⁻ result doesn't change that reading.
- **The universe's own historical size** runs the *other* way: it was small (hot, dense, compact) in the deep past and grows large as it ages into the future. Read naively, that's the *opposite* polarity from C7 as quoted. This document's result is not license to equate "large" with "past" via cosmic expansion history — that would produce a direct contradiction with the distance-based reading above, inside the same commitment. **C7 needs to state, explicitly, which of these two "large" it means**, because they point in opposite directions if conflated. This document doesn't resolve that choice; it makes clear that the choice has to be made, in writing, before either the distance-scale reading or this horizon-identification result gets cited as support for the other.

## 6. Where this actually strengthens something — C8, cleanly

`pif-working-whitepaper_v1.0_08-22-2026.md`'s C8 claims a finite map of an infinite substrate. Compactifying temporal infinity into a closed loop — i⁺=i⁻, an unbounded future folded back onto an unbounded past at a single point — is a literal, concrete instance of exactly that claim, worked out in coordinates rather than asserted in prose. This is a cleaner home for the idea than C7: C8 is about finiteness of the map itself, which is precisely what compactifying ℝ (the T-coordinate, an infinite range) down to S¹ (finite, closed) *is*. Worth stating C8's connection to this result explicitly wherever C8 next gets written up — it's a stronger, more direct fit than the C7 connection, which needs §5's disambiguation resolved first.

## 7. What's open, concretely

1. **State which "large" C7 means** (§5) — distance-scale or cosmic-historical-size — before scoring this document, or the earlier addendum, against any dataset.
2. **Do the de Sitter version properly** (§3, §4) — the antipodal-identification literature is the right target, needs its own verification pass with real citations, not carried over from this Minkowski derivation by analogy alone.
3. **State explicitly whether PIF wants the compact completion or the universal cover** — this document shows what's bought and what's paid for in the compact choice (i⁺=i⁻, at the cost of topologically-permitted closed timelike curves that ordinary finite-time matter never actually traces). That's now a real, informed choice rather than an open flag.
4. **Write the C8 connection (§6) into wherever C8 is next drafted** — it's ready to use as stated.
