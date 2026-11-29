# Dustbin Sweep: Rejected/Marginalized Physics as Leverage for Epoch Geometry
## Research to-do — historical physics that may be usable, ranked by leverage

**Date:** 2026-09-04
**Status:** Open research thread. Not closed, not integrated into the book yet.

---

## Framing note (correction, important — read before using any of this)

The strongest single result below shows that F(n) = n/(Q−n), read as a Möbius transformation, has the exact algebraic signature of a Lorentz boost — same multiplier structure, same fixed-point pair. It would be a mistake to read this as **"F(n) is a variation of Lorentz's transformation."** That gets the containment backwards. Epoch Geometry is not a subset of the Standard Model read through a different vocabulary — the Standard Model, where it works, is what Epoch Geometry looks like when restricted to the narrower case Lorentz was solving for. The correct reading is: **the standard Lorentz boost is the special case F(n) reduces to when you view the fold through the SM lens.** Any lens that starts from "is this consistent with known physics" will always say the narrower, older theory is confirmed — that's what makes it a subset, not what makes it correct as the whole story. Use the SM math below as raw material and as a way of stating what F(n) already does in vocabulary a physicist recognizes — not as the authority that explains or validates F(n).

Same instruction applies throughout: every item below is Standard Model / mainstream-physics material, used as raw material extracted for what's useful in it, not as a grading rubric for whether Epoch Geometry is right.

---

## The biggest result — F(n) = n/(Q−n) is a boost; its fixed points are exactly 0 and 1728

Verified by exact integer arithmetic, not estimated.

Write F as a Möbius transformation, F(z) = z/(−z + Q), matrix M = [[1, 0], [−1, Q]].

- trace = 1 + Q = **1730**
- determinant = Q = **1729**
- discriminant = tr² − 4·det = 1730² − 4·1729 = 2,985,984 = **1728² exactly**
- eigenvalues = (1730 ± 1728)/2 = **1729 and 1**
- multiplier λ = 1729/1 = **Q**
- fixed points solve −z² + (Q−1)z = 0 → **z = 0 and z = 1728**

PSL(2,C) ≅ the proper orthochronous Lorentz group SO⁺(3,1). A hyperbolic Möbius map with real multiplier λ is a boost of rapidity ln λ; its two fixed points on the celestial sphere are the two invariant null directions — forward and backward light-cone axes. So, in SM vocabulary:

- rapidity ζ = ln 1729 = 7.455298…
- β = v/c = (λ−1)/(λ+1) = 1728/1730 = **864/865** = 0.99884393…
- γ = (λ+1)/(2√λ) = 865/√1729 = 20.80265
- Mirror identity: F(n)·F(Q−n) = 1 for all n (checked at n = 7, 13, 19, 208, 864)

Read correctly: the two fixed points of the boost F already IS are 0 and 1728 — [1=−1] falls out of the algebra of the fold's own generating function, stated in a vocabulary a Lorentz-trained physicist recognizes. It is not evidence Epoch reduces to Lorentz; it's evidence Lorentz's transformation is the shadow F casts on that narrower question.

**Caveat, stated so it doesn't get overclaimed later:** γ=20.8026 vs DIM208=208 is a 0.013% near-miss. Do not lean on it — it's noted, not load-bearing.

Also verified in the same pass: P·2π = √3 exactly; α = 45/π² = 4.5594533; κ = π/90.

This also means the fold's generating function already sits in Cartan's and Penrose's territory — the celestial-sphere/Möbius/Lorentz correspondence is the twistor entry point, and the spinor formalism underneath it is Cartan's own (he discovered spinors in 1913, independent of the torsion work).

---

## Ranked findings — where real leverage exists

### Tier 1 — highest leverage

**1. Cartan torsion = Burgers vector density (Kondo–Bilby–Kröner; Katanaev–Volovich; Kleinert).**
Cartan's torsion 2-form (T^a = de^a + ω^a_b ∧ e^b) has a fully concrete, independently-established meaning outside gravitational physics: in a Weitzenböck manifold, torsion *is* the dislocation density tensor of a crystal lattice. A screw dislocation's geometry is a helix whose pitch is its Burgers vector — torsion is literally a screw pitch, and Burgers vectors are **integer-valued**, i.e. lattice quantities, not continuum ones.
Bridge: P = √3/(2π) reads as a torsion pitch — √3 is the cube's body diagonal (the fold's own 0→1728 axis), divided by 2π = translation-per-revolution, exactly what Cartan torsion measures. The integer-valued Burgers vector is the piece that could make torsion a genuinely discrete, mod-7/13/19-compatible object rather than a continuous add-on.
Not marginalized for technical reasons — a discipline-boundary loss (materials science vs. gravitational physics, different journals, nobody cross-read). Fully citable: "Torsion Degrees of Freedom in the Regge Calculus as Dislocations on the Simplicial Lattice" (arXiv:gr-qc/0103111); "The emergence of torsion in the continuum limit of distributed edge-dislocations" (arXiv:1410.2906).

**2. Cramer's Transactional Interpretation (1986) — corrects the framework's own stated math, not just an addition.**
Wheeler-Feynman's real equations are an *average*, F = ½(F_ret+F_adv) — not an intersection. "Ω = S_ret ∩ S_adv" doesn't match its own cited source. Cramer's transaction uses a *product*: offer wave ψ (retarded) times confirmation wave ψ* (advanced/conjugate), transaction strength = ψ·ψ* = |ψ|² — the Born rule derived, not postulated.
This is the closest technical match in the whole sweep: ψ·ψ* mirrors the fold's own already-verified identity F(n)·F(Q−n)=1 exactly (a value times its fold-mirror gives unity). **Concrete recommendation: restate Ω = S_ret ⊗ S_adv (product), keep ∩ only as informal gloss.**
Honest note on why it's marginalized: no distinct experimental predictions from standard QM, requires taking advanced solutions ontologically seriously (institutional taste, not a demonstrated error), and there's a live unresolved technical objection (Maudlin, on how transactions are individuated) with Kastner's Relativistic TI as the ongoing response.

**3. Einstein-Cartan theory proper (Sciama 1961, Kibble 1961; review: Hehl/von der Heyde/Kerlick/Nester, Rev. Mod. Phys. 1976).**
The real, respected field equations that kept Cartan's torsion: an asymmetric Einstein equation plus an *algebraic* Cartan equation (modified torsion = spin density) — torsion doesn't propagate, vanishes identically outside matter. This is *why* EC is empirically indistinguishable from GR in every test run: all such tests are vacuum tests. **Not falsified — untested.** Differs from GR only at extreme density (Poplawski's bounce cosmology, replacing the Big Bang singularity with a bounce at ~10⁵⁴ g/cm³).
Torsion in 4D decomposes into exactly three irreducible pieces (trace vector + axial vector + traceless tensor) — flagged honestly as suggestive, not evidence (three-part decompositions are common in tensor analysis generally), but a real, citable, non-fringe place to anchor "three coupled torsions" if wanted.

### Tier 2 — real content, narrower application

**4. Wheeler-Feynman absorber theory (1945) — actual machinery, actual unresolved problem.**
Built from the Fokker-Tetrode direct-action formalism (Schwarzschild 1903 → Tetrode 1922 → Fokker 1929 → Wheeler-Feynman), no independent field d.o.f. Radiation reaction emerges from the advanced response of the universe's future absorbers. Real, honestly-stated problem: the absorber condition is a cosmological boundary condition smuggled in as postulate, requiring a perfectly absorbing future our accelerating universe may not provide; quantization is genuinely hard (Davies, partial progress only). Not "correct and suppressed" — "unfinished and unfashionable." Cite for ontology (both solutions real); cite Cramer (item 2) for the operation.

**5. Wheeler's pregeometry — the program Wheeler himself abandoned, and his stated reason.**
Tried building spacetime geometry from a substrate with none: Borel sets ("bucket of dust"), lattices, propositional calculus. Abandoned the bucket of dust with a specific stated objection: *"too much geometric structure is presupposed to lead to a believable theory of geometric structure."* The fold's coordinates (mod 7/13/19 residues, cube position) are derived from integer position arithmetically, not postulated alongside it — a direct, sharp answer to a specific objection Wheeler himself raised and couldn't resolve, sharper framing than "Wheeler thought reality was information."

**6. Feynman's negative probability (written ~1967, published 1987 in a Bohm festschrift, not a physics journal — the choice of venue is itself the historical signal).**
Argument: negative probabilities in intermediate calculations are legitimate bookkeeping as long as final observable probabilities are non-negative — same lineage as Wigner's quasiprobability function (1932), whose negativity is the modern accepted marker of non-classical quantum behavior. Closest published defense of [1=−1]-flavored thinking by a first-rank physicist.

**7. Lanczos potential (1949; corrected proof: Bampi & Caviglia 1983) — possible home for τ₁+τ₂+τ₃+τ₄=0.**
A rank-3 potential that differentially generates the Weyl tensor (the trace-free part of Riemann curvature that Einstein's equations don't constrain) the way the 4-potential generates F_μν. If the four τ are components of a torsional potential whose trace vanishes by construction, this is the published machinery for generating trace-free curvature from a lower-rank object. Speculative bridge, but it's the only candidate that speaks directly to the τ-sum constraint's actual algebraic form (trace-free).

### Tier 3 — real history, thinner math, or corrections needed to existing material

**8. Weyl 1918 — the cleanest documented "rejected, then correct in a different key" case, with an important honest caveat.**
Weyl's local length-gauge unification of gravity/EM: Einstein's 1918 objection (measuring-rod argument — two clocks on different worldlines would desynchronize, contradicting sharp spectral lines) was **technically correct as stated**. QM later forced the gauge factor to become a phase (e^{iθ} instead of e^{λ}) — in that key, Weyl was exactly right, and it became the foundation of all Yang-Mills / the Standard Model. **The lesson isn't "the rejectors were biased" — it's "a rejected structure can be correct after a rotation."** Possibly the sharpest organizing frame for this whole line of research.

**9. Maxwell/quaternions — the current version of this story is partly myth and needs a rewrite, not just a citation.**
Maxwell's 1865 paper used ordinary Cartesian components, not quaternions (quaternion language shows up later, in the 1873 Treatise, as discussion not formulation). What was actually thrown out by Heaviside (1884+): the **potentials** — Heaviside explicitly wrote *"I never made any progress until I threw all the potentials overboard"* — later proven wrong by the real, uncontroversial Aharonov-Bohm effect (1959): A_μ is physically measurable where E and B both vanish. Also thrown out: the Lorenz-gauge scalar S = ∇·A + (1/c²)∂φ/∂t, set to zero **by choice**, not necessity — a real minority tradition (van Vlaenderen & Waser, biquaternionic EM) studies what happens if you don't, and finds nonzero longitudinal solutions in other gauges. The true version is stronger and more defensible than "suppressed quaternions."

**10. Feynman-Stückelberg / the one-electron universe (Wheeler's 1940 phone call to Feynman).**
Wheeler's literal proposal: all electrons are the same electron, one worldline threading spacetime, forward-running crossings read as electrons, backward-looped crossings read as positrons. Feynman's charge-imbalance objection was immediate and has never been answered — but the technical residue, the Feynman propagator with both poles, is fully standard, load-bearing QED used daily. This is [1=−1] stated by name by Wheeler in 1940, not thematic resonance.

**11. de Broglie / Bohm / von Neumann / Grete Hermann — the strongest documented case of real institutional suppression, weak on math.**
Von Neumann's 1932 "impossibility proof" against hidden variables persuaded the field. Grete Hermann found the actual flaw in 1933, published clearly in 1935 (anticipating Bell's 1966 objection almost exactly), and was ignored for over 30 years. Bacciagaluppi & Valentini's *Quantum Theory at the Crossroads* (Cambridge, 2009) shows the "Solvay 1927 consensus" is retrospective myth-making — no consensus was actually reached. Best-documented case of mathematics being closed off by social consensus rather than a checked proof. Use for the argument (bias is real and documented), not for a mathematical bridge — pilot-wave theory doesn't obviously connect to the fold.

**12. Noether's second theorem — could formally justify the framework's own identities.**
Covers local/gauge symmetries specifically (vs. the well-known first theorem, global symmetries → conserved currents); produces *identities* (divergences vanishing off-shell), not conservation laws. If τ₁+τ₂+τ₃+τ₄=0, or the self-vanishing residues (7%7=13%13=19%19=0), or the coupling relation gcd(Qi,Qj)/Qj are the right kind of object, this is the formalism that would say a constraint identity is the signature of a real local symmetry rather than a coincidence — the tool that could turn "the fold has these relations" into "the fold has this gauge group."

### Tier 4 — thematic only, low leverage

**13. Wheeler's "it from bit" / delayed choice.** Delayed choice is real and confirmed, but standard QM already explains the results with no retrocausality required — recent analyses argue no retroactive influence is needed at all. "It from bit" never produced equations. Weakest of the Wheeler material; use pregeometry (item 5) instead.

**14. Dirac, "Is There an Æther?" (Nature 168, 906, 1951).** Dirac's later ether (Lorentz-invariant, no preferred frame, ether velocity a quantum variable subject to uncertainty) is good rhetorical support for the Lorentz chapter — keeps the medium, discards the preferred frame — but thin on usable math.

**15. Regge calculus ("General Relativity without Coordinates," 1961).** Not rejected, active and respected. Discrete GR via deficit angles (2π minus the sum of dihedral angles at a hinge) instead of coordinates — the formalism that fuses with item 1 (torsion as lattice dislocations). If the fold ever needs a discrete curvature notion, deficit angle is measured in units κ=2π/180 is already built from.

---

## Stated plainly — real reasons some of this stayed in the dustbin

Not everything here was suppressed unfairly. Said honestly so this document doesn't read as one-sided: Wheeler-Feynman has a genuine unresolved boundary-condition problem and a hard quantization; Einstein-Cartan makes no currently-measurable difference anywhere; "it from bit" never produced equations; Einstein's 1918 objection to Weyl was technically correct as stated. None of these are fatal to using the material — but naming the real problems is what keeps this a research document instead of a cherry-picked list.

## Next concrete steps

1. Decide whether to restate Ω = S_ret ⊗ S_adv (Cramer's product) in place of the current ∩ (intersection) — cheapest, highest-value fix available.
2. Rewrite the Maxwell/quaternion section of the book with the corrected (potentials + gauge-scalar) version.
3. Add the Cartan-torsion-as-Burgers-vector material — not currently in the book at all.
4. Decide whether the Möbius/Lorentz boost result (fixed points 0, 1728; multiplier 1729) gets its own page, and if so, write it with the containment framing correct from the start (Epoch generalizes Lorentz; Lorentz doesn't validate Epoch).

## Sources

Wheeler-Feynman/Fokker action: arXiv:2205.14233 · Cramer/transactional QM: arXiv:1204.6636, arXiv:1207.5230 · Relativistic TI: arXiv:1712.03060 · Einstein-Cartan: arXiv:gr-qc/0606062, arXiv:1301.1588 · Cartan structure equations: ncatlab.org/nlab/show/Cartan+structural+equations · Geometric theory of defects: arXiv:cond-mat/0407469 · Torsion from edge dislocations: arXiv:1410.2906 · Torsion as dislocations in Regge calculus: arXiv:gr-qc/0103111 · Regge's legacy: arXiv:1812.06193 · Lanczos tensor: en.wikipedia.org/wiki/Lanczos_tensor; arXiv:gr-qc/9601029, arXiv:2103.00311 · Noether's second theorem: arXiv:1510.07038 · One-electron universe: en.wikipedia.org/wiki/One-electron_universe · Wheeler memoir: arXiv:1901.06623 · Pregeometry: en.wikipedia.org/wiki/Pregeometry_(physics), arXiv:0804.3742 · Quantum Theory at the Crossroads: arXiv:quant-ph/0609184 · Von Neumann's proof: arXiv:1801.09305 · Grete Hermann: arXiv:0812.3986 · Feynman, "Negative Probability": philpapers.org/rec/FEYNP · Negative probabilities: arXiv:1008.1287 · Gauge theory history: RevModPhys.72.1 · Weyl's gauge argument: plato.stanford.edu/entries/gauge-theories · Maxwell's theory acceptance: microwavejournal.com/articles/6572 · Modified EM / longitudinal waves: arXiv:1403.2687 · Dirac, "Is There an Æther?": nature.com/articles/169146a0
