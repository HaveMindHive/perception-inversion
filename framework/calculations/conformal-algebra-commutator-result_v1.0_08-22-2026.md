# Calculation 1 done — `[D, P⁰] = i P⁰` and what it actually gives C7

**Source task.** `conformal-algebra-scale-time-calculation_v1.0_08-22-2026.md`, itself item 3 out of `pif-working-whitepaper_v1.0_08-22-2026.md` §4.1. This is the completed derivation, not another framing document.

**Ground rule followed throughout.** Per tUrUq's standing correction (08-22-2026): the conformal algebra is used here as raw mathematical material, not as a judge of whether PIF is right. Nothing below is scored against standard-model expectations — it's scored only against internal consistency (does the claimed inversion actually satisfy the definitions it's being compared to) and against PIF's own stated commitments (C1, C6, C7).

---

## 1. The commutator, derived directly

Working in the standard differential-operator representation on flat spacetime, D = -i x·∂ (dilatation), P_ρ = -i ∂_ρ (translation):

```
D(P_ρ f) = -i x^ν ∂_ν(-i ∂_ρ f) = -x^ν ∂_ν ∂_ρ f
P_ρ(D f) = -i ∂_ρ(-i x^ν ∂_ν f) = -∂_ρ f - x^ν ∂_ν ∂_ρ f
```

Subtract:

```
[D, P_ρ] f = (-x^ν∂_ν∂_ρf) - (-∂_ρf - x^ν∂_ν∂_ρf) = ∂_ρ f = i P_ρ f
```

**Result: [D, P^μ] = i P^μ for every μ = 0,1,2,3 — not a special property of time.** This confirms the whitepaper's stated relation, and it falls straight out of the Leibniz rule with no exotic assumptions. It is exactly as generic as it looked: this much requires no deformation of anything.

## 2. What inversion actually does to D — derived, not assumed

C1 claims perception performs r → R²/r. Check what this specific finite map does to a finite dilatation, at the level of the maps themselves (not generators), so there's no ambiguity about exponentiation conventions.

Let I(x) = x/x² (inversion, R=1 for clarity — R rescales trivially, restored below), D_λ(x) = λx.

```
I(D_λ(I(x))) = I(λx/x²) = (λx/x²) / (λx/x²)² = (λx/x²) · (x⁴/λ²x²) = x/λ
```

**Result: I ∘ D_λ ∘ I = D_{1/λ}.** Inversion exactly inverts the dilatation parameter. At the infinitesimal level (λ = e^α) this is I D I = -D. This is a clean, derived confirmation of the "small ↔ large swap" structure C7's polarity wants — it comes for free once you accept that C1's operation is literally the conformal-group inversion primitive, which the whitepaper has already flagged (§1.5) as found independently by two sections.

## 3. The verdict — neither stated branch cleanly, and that's the actual finding

**Branch 2 (deformation needed) is ruled out.** §1 required nothing but the ordinary, undeformed conformal algebra. There is no Coleman-Mandula obstruction to invoke because nothing was deformed.

**Branch 1 ("no free parameter, quantitative overnight") overclaims.** The commutator fixes a *functional form*: D and P^0 fail to commute, with a universal, fixed weight of exactly 1, the same weight for all four P^μ. But the dilatation parameter α is dimensionless (λ = e^α is a pure ratio) — there is no length, time, or rate encoded in the bare "1." Nothing in [D,P^0]=iP^0 alone hands you a checkable number.

What actually produces a number is the whitepaper's own side-note (§4.1, "the scale-time conversion factor may simply *be* R"): once you fix **R** (the locus's inversion radius) and **Δ** (the scaling dimension — the D-eigenvalue — of whatever physical quantity is being tracked), the algebra forces the *rate* at which that quantity responds to a P^0 translation to scale as a fixed power law, (L/R)^Δ, under a change of the system's own length scale L relative to R. That's a **derived form with two required, per-system empirical inputs**, not a free-floating fit function and not a bare universal constant. Call this the actual result: stronger than "PIF gets to pick a number," weaker than "the number falls out of pure algebra."

**This is the honest scorecard entry for C7**, and it resolves the required side-question along the way.

## 4. Side effect delivered: is C1's inversion conformal? Yes, in writing.

x/x² *is* the literal inversion primitive of the conformal group — there's no second candidate in this algebra to check it against; this is definitional, not something that needed verifying further. Consequence, per §3.3 of the whitepaper:

- **Liouville rigidity applies.** The map's form is canonical and has zero freedom (Constraint A) — consistent with what's used above; nothing here was invented.
- **Null cones are preserved exactly** (Constraint B). This calculation does **not** dissolve the C1↔C6 collision the whitepaper already flagged — it sharpens it. C6's locus-dependent c cannot be sourced from the inversion operation itself, because a strictly conformal map cannot rescale the light cone by construction.
- **This makes §3.3's move (c) the load-bearing one, not a live alternative among several.** "Make the dilatation factor — not the null structure — the locus-dependent piece" is exactly the R/Δ mechanism in §3 above. The inversion result and the C7 commutator result turn out to be the same finding approached from two directions, which is worth having: it means C1 and C7 are now mutually consistent by construction (inversion preserves nulls, all the locus-dependence lives on D), rather than two separate claims that happen not to contradict each other yet.

## 5. A gap this surfaces that wasn't in the original framing

§1's result treats all four P^μ identically — [D,P^0]=iP^0 has exactly the same form and the same weight as [D,P^i]=iP^i for each spatial i. The bare algebra does not privilege time. If C7 wants a claim specifically about *time* dilation (not an isotropic 4-volume rescaling), that asymmetry has to be supplied from outside this commutator — most plausibly by the fact that a physical clock measures proper time along its own worldline (picking out one direction operationally), not by anything in the D–P^μ algebra itself. This should be stated explicitly wherever C7 gets written up next; right now it's an assumption riding along unmarked.

## 6. Bothwell — an independent reason the pairing is likely wrong, from dimensional grounds

Separately from tUrUq's flagged concern (height-in-a-gravity-well vs. intrinsic-system-scale being different physical quantities), §3 above derives a relation that is a function of **L/R — a ratio of the system's own intrinsic length scale to the locus's inversion radius.** It is not a function of position in a gravitational potential. These are different independent variables on dimensional grounds alone, independent of the conceptual argument already under dispute in the main session. A genuine test of this specific derived relation needs a dataset that varies a system's own intrinsic scale (e.g. comparing systems of different characteristic size or wavelength) at *fixed* position in a gravity well — not position varied at fixed system type, which is what Bothwell measured. **Do not score this result against Bothwell without resolving that mismatch first** — it's currently a category mismatch on two independent grounds, not one.

## 7. What's still open, concretely

1. **Pick R.** No candidate has been chosen yet for any actual locus (atomic, cosmological, or otherwise). Until R is chosen, §3's power law has no numbers to output.
2. **Pick Δ.** Needs a specific physical quantity nominated as "the thing C7 tracks," with its scaling dimension identified. Not done here — this document derives the *form* the answer must take, not the answer.
3. **Find the real dataset for Branch-1-style checking**, per §6 — something that varies intrinsic system scale at fixed gravitational position. Lewis & Brewer ((1+z) quasar dilation, whitepaper §3.10) is worth checking against this specific requirement before assuming it fits either.
4. **Write the §3.3 Q1 yes/no formally into the main C1 commitment text**: "PIF's inversion is conformal in the strict Liouville sense" — this document is that answer; it should get copied into wherever C1 is authoritatively stated, not just live here.
