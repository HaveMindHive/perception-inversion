# Section 10 — Scale-Time Coupling and Related Physics

**Target commitment:** #7 — *"Smaller scales are more future-ward; larger/more-distant scales are more past-ward. A single scale-time conversion factor governs both quantum non-classicality and cosmological ancientness."*

**Ancillary commitments touched:** #6 (c as operation-rate), #2 (light-gravity phase identity), #5 (event re-instantiation by observation), #3 (temporal pluralism).

---

## 0. Methodological notes and limitations (read first)

**Tool substitution.** alphaXiv, Elicit, Consensus, and Scholar Gateway were not available. All retrieval was done with WebSearch and WebFetch, plus direct queries against the arXiv API (`export.arxiv.org/api/query`) and local text extraction from a fetched PDF. This has three consequences:

1. **Citation counts are mostly unavailable.** Where a count is given, its provenance is named. Where it is not retrievable, it is marked `[count not retrieved]` rather than estimated.
2. **Some verifications are partial.** APS, Science, and Nature abstract pages return HTTP 403 to this fetcher. Where a paper could only be confirmed via a secondary index (publisher listing, NIST/ADS mirror, or a citing review), it is marked accordingly.
3. **The session WebSearch budget (200 calls) was exhausted before this section's search list was complete.** Four intended search targets were not reached and are explicitly listed in §7 as gaps, not as null results.

**Anti-hallucination markers used below:**
- `[VERIFIED]` — bibliographic record retrieved this session, with abstract or journal record seen.
- `[VERIFIED-SECONDARY]` — record confirmed via a publisher index or a citing review, primary abstract not retrieved.
- `[NOT RE-VERIFIED]` — a standard reference I am confident exists but did not retrieve this session. Treat the citation details as needing a check before publication.
- `[NOT SEARCHED]` — intended target not reached; absence of evidence here is not evidence of absence.

**No fabricated citations appear in this document.** Where a search returned nothing for a named target, that is stated in §7.

---

## (i) State of the field

### 1.1 The blunt summary

Existing physics contains **one** universal, dimensionally-forced conversion between spatial scale and temporal interval:

> **τ = L / c**, with c = 299 792 458 m·s⁻¹ (exact, by SI definition since 1983).

Everything else in the literature that looks like a "scale-time coupling" is either (a) a special case of τ = L/c with a particular L supplied by some other relation, (b) a coupling between scale and *rate* (which is τ = L/c again), (c) a coupling between scale and *degrees of freedom* (RG flow, the a-theorem) with no temporal content, or (d) a bulk/boundary *duality* in which a scale coordinate is mapped to a time coordinate — the only place in mainstream physics where scale and time are literally identified, and it is a minority research program.

**Nothing in established physics predicts, implies, or requires a scale-dependent *tense*** — i.e. a relation in which a small object is "further toward the future" than a large object co-located with it. Commitment 7, in its literal form, has **no** precedent in confirmed physics. It has partial formal analogues (§1.5, §1.6), one sign-matching duality (§1.6), and several hard empirical bounds that constrain any deviation from τ = L/c to the 10⁻¹⁸–10⁻¹⁹ level (§3).

This is stated plainly at the top because the assignment asked for it: **vague resemblance is not sufficient, and vague resemblance is most of what exists.**

### 1.2 The τ = L/c ladder — the actual conversion factor, quantified

Light-crossing time computed for characteristic scales. All values computed here from CODATA/SI constants; arithmetic shown so it can be checked.

| System | Characteristic L (m) | τ = L/c (s) | Common name for τ |
|---|---|---|---|
| Planck length | 1.616 255 × 10⁻³⁵ | 5.391 × 10⁻⁴⁴ | Planck time |
| Proton charge radius | 8.414 × 10⁻¹⁶ | 2.807 × 10⁻²⁴ | yoctosecond |
| Electron reduced Compton λ̄_C | 3.8616 × 10⁻¹³ | 1.288 × 10⁻²¹ | zeptosecond |
| H₂ equilibrium bond length | 7.41 × 10⁻¹¹ | **2.47 × 10⁻¹⁹ = 247 zs** | zeptosecond |
| Bohr radius a₀ | 5.2918 × 10⁻¹¹ | 1.765 × 10⁻¹⁹ | ~176 zs |
| 1 mm (clock experiment scale) | 1 × 10⁻³ | 3.336 × 10⁻¹² | ~3.3 ps |
| Earth radius | 6.371 × 10⁶ | 2.125 × 10⁻² | ~21 ms |
| 1 au | 1.496 × 10¹¹ | 4.990 × 10² | ~8.3 min |
| Milky Way diameter | ~1 × 10²¹ | ~3.3 × 10¹² | ~106 kyr |
| Hubble radius c/H₀ (H₀ = 67.4 km/s/Mpc) | 1.373 × 10²⁶ | 4.578 × 10¹⁷ | 14.51 Gyr |

**This single factor c spans 61 orders of magnitude in τ, from Planck time to Hubble time, with no free parameters and no scale-dependent correction.**

Note the fourth row. The 247 zs figure is *not* a coincidence chosen to flatter the framework — it is the exact quantity measured by Grundmann et al. (2020, §2.4). The experimentally determined birth-time delay in H₂ photoionization *is* the molecular light-crossing time. Existing physics predicted it from τ = L/c and got it right.

### 1.3 The Compton relation: how mass selects L

The Compton relation supplies the L for a given mass:

- Reduced Compton wavelength: λ̄_C = ħ/(mc)
- Compton time: τ_C = ħ/(mc²) = λ̄_C / c

For the electron: λ̄_C = (1.054 571 817 × 10⁻³⁴)/(9.109 383 70 × 10⁻³¹ × 2.997 924 58 × 10⁸) = 3.8616 × 10⁻¹³ m; τ_C = 1.288 × 10⁻²¹ s.

**This is genuinely a scale↔time coupling, and its sign matches the framework's intuition** (smaller ⟹ shorter characteristic time ⟹ "faster"). But observe the structure: τ_C = λ̄_C/c is *literally* τ = L/c with L supplied by ħ/(mc). The Compton relation is a mass→length map, not an independent scale→time map. There is exactly one conversion factor in play and it is c.

Critically: τ_C is a **rate**, not a **tense**. Nothing about τ_C being small makes the electron "future-ward" relative to a mole of electrons. There is no direction, no offset, no ordering — only a characteristic interval.

### 1.4 Renormalization group: scale-flow, and the one genuine arrow attached to scale

The RG is the field's canonical formalism for "physics depends on the scale you probe it at."

- **Wilson (1971)** cast Kadanoff's scaling into differential form; the resulting flow in coupling space is parameterized by ln(μ/μ₀), universally called **"RG time."** `[VERIFIED-SECONDARY]` `~2,340 citations (SciSpace index)`
- Modern effective field theory generalizes this: an EFT is defined *relative to* a cutoff, and the "same" theory looks different at different scales.

Two things must be said precisely:

**(a) "RG time" is not time.** It is a flow parameter in theory space. It has no units of seconds, generates no observable, and has no relationship to proper time. Using the word "time" for it is a historical convenience. Any argument for commitment 7 that leans on the phrase "RG time" is leaning on a pun.

**(b) But there *is* a genuine, provable arrow attached to scale.** The **a-theorem** (Komargodski & Schwimmer 2011, proven for 4D; Zamolodchikov's c-theorem 1986 for 2D `[NOT RE-VERIFIED]`) establishes that a specific anomaly coefficient decreases **monotonically** along RG flow from the UV (small scale) to the IR (large scale). This is the single strongest formal precedent in mainstream physics for "scale carries a direction."

It is a real precedent and should be taken seriously. It is also *not* a temporal arrow: it is a monotonic loss of degrees of freedom under coarse-graining, it lives in theory space, and it is time-reversal-symmetric in the underlying dynamics. It supports "scale has an intrinsic direction." It does not support "that direction is past-to-future."

### 1.5 UV/IR relations with explicit exponents — candidate conversion laws

Three published relations do couple a small scale quantitatively to a large scale. These are the most useful items in this section for the framework, because unlike everything else they carry a *specific exponent* that could be adopted, tested, or ruled out.

**(a) Cohen–Kaplan–Nelson bound (1999).** Requiring that an EFT in a box of size L contain no state whose Schwarzschild radius exceeds L gives L³Λ⁴ ≲ L M_Pl², i.e.

> **Λ_UV ≲ (M_Pl / L)^{1/2} = √(M_Pl · E_IR)** — a *geometric-mean* law.

Numerically, with L = Hubble radius (E_IR = ħH₀ = 1.435 × 10⁻³³ eV) and M_Pl = 1.22 × 10²⁸ eV:
Λ ≲ √(1.22 × 10²⁸ × 1.435 × 10⁻³³) eV = √(1.751 × 10⁻⁵) eV = **4.2 × 10⁻³ eV ≈ 4 meV.**
Observed dark-energy scale ρ_Λ^{1/4} ≈ 2.3 meV. **Agreement to a factor of ~1.8.**

This is the closest thing in physics to "one number relates the smallest and largest scales, and it comes out right." It is a bound rather than a prediction, and it is a *scale↔scale* relation, not scale↔time — but note that the framework can convert either end with c and obtain a scale↔time statement with exponent 1/2 rather than 1.

**(b) Ng–van Dam holographic foam (1994).** Spacetime-measurement uncertainty over an interval:

> **δt ≳ t_P^{2/3} · T^{1/3}** (equivalently δℓ ≳ ℓ_P^{2/3} L^{1/3})

Numerically: for T = 1 s, δt ≳ (5.391 × 10⁻⁴⁴)^{2/3} = 1.43 × 10⁻²⁹ s. For T = age of universe (4.35 × 10¹⁷ s), δt ≳ 1.43 × 10⁻²⁹ × (4.35 × 10¹⁷)^{1/3} = 1.43 × 10⁻²⁹ × 7.58 × 10⁵ = **1.08 × 10⁻²³ s** — corresponding to a light-travel uncertainty of ~3 × 10⁻¹⁵ m, a few proton radii, accumulated over the entire history of the universe.

**This is the only published, quantitative law in which a large-scale quantity (T) directly sets a small-scale temporal quantity (δt) with a non-trivial exponent.** It is the correct shape for what commitment 7 wants. It is a minority-position quantum-gravity model, and its strongest forms are already observationally constrained (§3.5).

**(c) Salecker–Wigner clock bound (1958).** A clock of mass M and running time T cannot resolve intervals better than roughly δt ≳ √(ħT/(Mc²)). This is a genuine, textbook-respectable relation in which **the *size and mass* of the measuring apparatus sets the finest time it can register.** Given the framework's commitments 1 and 5 (perception as constitutive of the temporal chart), this is the most philosophically congenial hard result in the section: mainstream quantum mechanics already says that *the scale of the observer bounds the resolution of the time it can chart.*

### 1.6 Holographic cosmology — the one place scale *is* time, and the sign matches

**AdS/CFT UV/IR correspondence (Susskind & Witten 1998):** the radial bulk coordinate is dual to boundary energy scale; "infrared effects in the bulk theory are reflected as ultraviolet effects in the boundary theory." `[VERIFIED]` This is scale↔position, not scale↔time.

**Holographic cosmology / dS-CFT (McFadden & Skenderis 2010 and successors):** here the identification is direct. Cosmological *time* evolution of the bulk maps to *inverse RG flow* of a dual (non-unitary) QFT. In the standard statement of this correspondence, the universe is an RG flow **from a far-future UV point to a far-past IR fixed point**.

Unpack the sign: **future ↔ UV ↔ small scale; past ↔ IR ↔ large scale.** That is precisely commitment 7's polarity, in a mainstream-adjacent formalism, published in Phys. Rev. D. `[VERIFIED-SECONDARY — McFadden & Skenderis, "Holography for Cosmology," Phys. Rev. D 81, 021301(R) (2010), arXiv:0907.5542]`

This is the single strongest contact point in this entire section and the framework should engage it directly. Four caveats, all material:

1. The "scale" is the RG scale of a *dual boundary theory*, not a physical size in the bulk. It does not say a small object in our universe is futureward of a large one.
2. The dual QFT is non-unitary; this is a known and unresolved problem for dS/CFT.
3. Holographic cosmology is a legitimate but **minority** program. Its observational status (constraints from *Planck* on the holographic non-Gaussianity signature) is contested and not settled in its favour.
4. It makes no prediction that would distinguish it from ΛCDM at the level commitment 7 needs.

### 1.7 The other half of commitment 7: cosmological ancientness

"Looking at larger/farther structures shows us the deep past" is, in standard physics, **not a scale coupling at all.** It is a *distance* coupling — the finite light cone — with conversion factor exactly c, plus expansion. The confounding is total: distant objects appear old because their light took time to arrive, not because they are large.

Empirically this is now nailed down. **Lewis & Brewer (2023)** detected cosmological time dilation in 190 quasars monitored over two decades, confirming the (1+z) dilation and finding that at z ≈ 4 the universe's clocks appear to run ~5× slower. `[VERIFIED-SECONDARY — Nature Astronomy 7, 1265–1269 (2023), arXiv:2306.04053]` The observed dilation matches (1+z) exactly — a pure kinematic/metric expansion effect with **no residual scale-dependent term**.

**This is a direct problem for commitment 7.** If large scale per se conferred past-ward-ness on top of the light-travel effect, the quasar dilation would deviate from (1+z) in a size-correlated way. It does not.

### 1.8 The measurement-modulates-time literature (Zeno)

This is the strongest *positive* body of evidence for the framework's neighbourhood (commitments 1, 5, 6), even though it does not support commitment 7 specifically.

- **Misra & Sudarshan (1977)**: frequent ideal measurement freezes quantum evolution — an unstable particle under continuous observation never decays. `[VERIFIED-SECONDARY — J. Math. Phys. 18(4), 756–763; ~535 citations as of Oct 2006 per NIST review quant-ph/0612187]`
- **Itano, Heinzen, Bollinger & Wineland (1990)**: first experimental demonstration in trapped ⁹Be⁺. `[NOT RE-VERIFIED — Phys. Rev. A 41, 2295; APS returned HTTP 403 to this fetcher. DOI 10.1103/PhysRevA.41.2295 confirmed to resolve to a PRA article.]`
- **Fischer, Gutiérrez-Medina & Raizen (2001)**: observed **both** Zeno *and anti-Zeno* in a genuinely unstable (tunnelling) system — cold Na atoms in an accelerated optical lattice. Depending on measurement frequency, decay was either **suppressed or enhanced**. `[VERIFIED-SECONDARY — Phys. Rev. Lett. 87, 040402 (2001), arXiv:quant-ph/0104035]`

That measurement frequency can *accelerate* decay (anti-Zeno) as well as freeze it is important: it means observation does not simply "hold time still" but can drive it either way. The framework's commitment 5 (re-instantiation by re-observation) has a real experimental analogue here.

The crossover is governed by the overlap of the measurement's spectral width with the reservoir's spectral density — i.e. by the **Zeno time τ_Z = ħ/ΔH**, where ΔH is the energy spread. Note that this is again ħ/E, i.e. τ = L/c in disguise. **The mechanism is scale-agnostic**: it depends on spectral overlap, not on system size.

### 1.9 Attosecond and zeptosecond metrology — the finest direct probes

- **Grundmann et al. (2020)**: measured a **247-zeptosecond** birth-time delay between electron emission from the two centres of H₂, interpreted as the photon's travel time across the molecule. `[VERIFIED-SECONDARY — Science 370, 339–341 (2020), DOI 10.1126/science.abb9318, arXiv:2010.08298]` This is, to my knowledge, the shortest time interval directly measured in a laboratory.
- **Sainadh et al. (2019/2017)**: attoclock measurement in atomic hydrogen — the cleanest possible target, no multi-electron confounds. Found the measured offset angle "originates entirely from electron scattering by the long-range Coulomb potential with no contribution from tunnelling time delay," concluding **tunnelling is instantaneous with an upper bound of 1.8 attoseconds.** `[VERIFIED — arXiv:1707.05445; published in Nature 568, 75 (2019) [NOT RE-VERIFIED for journal details]]`
- 2023 Nobel Prize in Physics (Agostini, Krausz, L'Huillier) for attosecond pulse generation. `[NOT RE-VERIFIED — search budget exhausted]`

**Both results come out equal to the standard prediction with no extra scale-dependent temporal term.** The Sainadh result in particular is a null result for "small systems have anomalous temporal behaviour": in the one system where theory is exact (atomic H), the anomalous tunnelling time is zero to 1.8 as.

### 1.10 T-violation and CPT — the tightest limits

These are the framework's own listed falsifiability requirements. Actual numbers:

**T-violation exists and is measured.**
- **CPLEAR (1998)**, comparing K⁰→K̄⁰ against K̄⁰→K⁰ via semileptonic tagging:
  > **⟨A_T^exp⟩ = (6.6 ± 1.3_stat ± 1.0_syst) × 10⁻³**

  `[VERIFIED — value extracted directly from the full text of Fidecaro & Gerber, "The fundamental symmetries in the neutral kaon system," arXiv:hep-ph/0603075v2, p. 4.5, quoting CPLEAR Collab. (Angelopoulos et al.), Phys. Lett. B 444, 43–51 (1998).]` The review states this is "the only occasion in physics where a different transition rate of a subatomic process, with respect to its inverse, has been observed" [as of 2006, i.e. pre-BaBar].

- **BaBar (2012)**, using entangled B⁰ pairs (468 million BB̄ from Υ(4S)):
  > **ΔS_T⁺ = −1.37 ± 0.14_stat ± 0.06_syst** (~9.8σ); **ΔS_T⁻ = +1.17 ± 0.18 ± 0.11** (~6.5σ)

  `[VERIFIED — arXiv:1207.5832, Phys. Rev. Lett. 109, 211801 (2012), DOI 10.1103/PhysRevLett.109.211801]`

**CPT holds, to extraordinary precision.**
- CPLEAR / kaon system:
  > **ΔM ≡ M_{K⁰} − M_{K̄⁰} = (−1.7 ± 2.0) × 10⁻¹⁸ GeV**
  > **ΔΓ = (3.5 ± 4.1) × 10⁻¹⁸ GeV**

  `[VERIFIED — extracted from full text of hep-ph/0603075v2]`

  Dividing by m_K = 0.497 611 GeV: **|Δm|/m_K = (−3.4 ± 4.0) × 10⁻¹⁸.** *This is the "1 part in 10¹⁷" class limit the framework's own falsifiability list names — and the actual bound is about an order of magnitude tighter.*

- **Kostelecký & Russell, "Data Tables for Lorentz and CPT Violation,"** Rev. Mod. Phys. 83, 11 (2011), arXiv:0801.0287, updated annually (current edition January 2026). `[VERIFIED]` This is the authoritative compilation across matter, photon, neutrino, and gravity sectors of the Standard-Model Extension and is the correct place for the framework to look up the bound on any specific coefficient it wishes to introduce. The kaon review notes SME sensitivity in the 10⁻¹⁸ to 10⁻²¹ GeV range for the relevant equation-of-motion parameters.

### 1.11 c-invariance limits — the actual numbers

The framework's requirement list says "address c invariance to ~1 part in 10¹⁷." **The state of the art is tighter than that.**

- **Nagel et al. (2015)**, modern Michelson–Morley with cryogenic sapphire microwave resonators:
  > **Δν/ν = (9.2 ± 10.7) × 10⁻¹⁹** (95% CI) for orientation-dependent relative frequency change.

  `[VERIFIED-SECONDARY — Nature Communications 6, 8174 (2015), DOI 10.1038/ncomms9174]` Consistent with zero at the **10⁻¹⁸–10⁻¹⁹** level.

- **Fermi-LAT GRB 090510** (Abdo et al., Nature 462, 331, 2009): no energy-dependent photon speed; limit at "Planck length divided by 1.2." `[VERIFIED-SECONDARY]`
- **Vasileiou et al. (2013)**, four Fermi-LAT GRBs combined:
  > **E_QG,1 > 7.6 × E_Planck** (linear order, subluminal, 95% CL)
  > **E_QG,2 > 1.3 × 10¹¹ GeV** (quadratic order)

  `[VERIFIED — arXiv:1305.3463, Phys. Rev. D 87, 122001 (2013), DOI 10.1103/PhysRevD.87.122001]`

**Interpretive note:** an energy-dependent photon speed is the natural first signature of a *scale-dependent* propagation law, since photon energy sets the scale probed. Linear-order effects are excluded above the Planck energy — i.e. this class of scale-time coupling is dead at first order.

### 1.12 Planck-scale phenomenology — the field's own assessment

**Amelino-Camelia, "Quantum-Spacetime Phenomenology," Living Rev. Relativ. 16, 5 (2013), arXiv:0806.0339** `[VERIFIED-SECONDARY]` — 125-page review; the standard reference. Its central point is that a handful of data analyses now reach *genuine* Planck-scale sensitivity, which is exactly the regime where classical spacetime is expected to break down.

**Ambjørn, Jurkiewicz & Loll, "Spectral Dimension of the Universe," Phys. Rev. Lett. 95, 171301 (2005), arXiv:hep-th/0505113** `[VERIFIED — abstract retrieved]`:

> "While four-dimensional on large scales, the quantum universe appears two-dimensional at short distances... quantum gravity may be 'self-renormalizing' at the Planck scale, by virtue of a mechanism of dynamical dimensional reduction."

**This is a real, computed, scale-dependent property of spacetime itself** in a nonperturbative quantum-gravity model — and dimensional reduction to d=2 is now found across several independent QG approaches (asymptotic safety, Hořava–Lifshitz, causal sets, LQG). It is the single best mainstream evidence that *spacetime structure* — not just physics-in-spacetime — depends on the scale probed. It is however dimension-dependence, not tense-dependence, and it appears only within a few orders of magnitude of the Planck scale.

**UV/IR mixing in noncommutative field theory** (Minwalla, Van Raamsdonk & Seiberg, JHEP 02 (2000) 020, arXiv:hep-th/9912072) `[VERIFIED-SECONDARY]`: "High energies of virtual particles in loops produce non-analyticity at low momentum. Consequently, the low energy effective action is singular at zero momentum." This is a *bona fide* breakdown of scale-separation — the UV and IR do not decouple. It is the clearest existing demonstration that "small scale" and "large scale" can be dynamically entangled rather than nested. It carries no temporal direction.

### 1.13 Heterodox precedent, named honestly

**Nottale's scale relativity** is the closest existing *program* to commitment 7, and the framework's author should know it exists. It postulates a fractal, non-differentiable spacetime in which **resolution/scale is promoted to an explicit coordinate** obeying its own (log-)Lorentzian transformation law with the Planck length as an invariant limit. Verified papers include: `[VERIFIED — arXiv API]`
- Célérier & Nottale, "The Pauli equation in scale relativity," J. Phys. A 39, 12565 (2006), arXiv:quant-ph/0609107
- Célérier & Nottale, "Quantum-classical transition in Scale Relativity," J. Phys. A 37, 931 (2004), arXiv:quant-ph/0609161
- Nottale & Célérier, "Emergence of complex and spinor wave functions in scale relativity. I," J. Math. Phys. 54, 112102 (2013), arXiv:1211.0490
- Nottale & Lehner, "Turbulence and Scale Relativity" (2018), arXiv:1807.11902

**Status: minority position, effectively outside the mainstream.** Several later papers are posted to `physics.gen-ph`, the arXiv category used for work that did not clear a physics section's endorsement. This is a status fact, not a merit judgement. Scale relativity is nonetheless a *formalism* — it derives the Schrödinger, Pauli, and Dirac equations from scale-dependent geodesics — and it is the one prior body of work that has already done the hard technical job commitment 7 implies. If the framework wants a mathematical vehicle for "scale is a genuine coordinate," this is the existing candidate, and it should be cited, engaged, and either adopted or explicitly differentiated.

---

## (ii) Most relevant sources — consolidated with relevance mapping

| # | Source | ID | Yr | Verification | Relevance |
|---|---|---|---|---|---|
| 1 | Wilson, "RG and Critical Phenomena I: RG and the Kadanoff Scaling Picture," Phys. Rev. B 4, 3174 | DOI 10.1103/PhysRevB.4.3174 | 1971 | `[VERIFIED-SECONDARY]` ~2,340 cites | **C7** — canonical scale-flow formalism; "RG time" is a flow parameter, not time |
| 2 | Wilson, "The RG: critical phenomena and the Kondo problem," Rev. Mod. Phys. 47, 773 | — | 1975 | `[NOT RE-VERIFIED]` | C7 — the RG review; check details before citing |
| 3 | Polchinski, "Renormalization and effective Lagrangians," Nucl. Phys. B 231, 269 | — | 1984 | `[NOT RE-VERIFIED]` | C7 — exact/Wilsonian RG; modern EFT foundation |
| 4 | Komargodski & Schwimmer, "On RG Flows in Four Dimensions," JHEP 12 (2011) 099 | arXiv:1107.3987 | 2011 | `[VERIFIED]` | **C7 — strongest formal precedent for a directed arrow attached to scale (a-theorem, UV→IR monotonic)** |
| 5 | Cohen, Kaplan & Nelson, "EFT, Black Holes, and the Cosmological Constant," Phys. Rev. Lett. 82, 4971 | DOI 10.1103/PhysRevLett.82.4971 | 1999 | `[VERIFIED-SECONDARY]` | **C7 — quantitative UV↔IR bound with exponent ½; yields ~4 meV vs observed 2.3 meV** |
| 6 | Ng & van Dam, Mod. Phys. Lett. A 9, 335 | — | 1994 | `[VERIFIED-SECONDARY]` | **C7 — δt ≳ t_P^{2/3}T^{1/3}: the only published large-scale→small-scale *temporal* law with a specific exponent** |
| 7 | Salecker & Wigner, "Quantum Limitations of the Measurement of Space-Time Distances," Phys. Rev. 109, 571 | DOI 10.1103/PhysRev.109.571 | 1958 | `[VERIFIED-SECONDARY]` | **C1, C6, C8 — the observer's mass/size bounds the time resolution it can chart** |
| 8 | Susskind & Witten, "The Holographic Bound in Anti-de Sitter Space" | arXiv:hep-th/9805114 | 1998 | `[VERIFIED]` | C7 — radial coordinate ↔ boundary energy scale (UV/IR correspondence) |
| 9 | McFadden & Skenderis, "Holography for Cosmology," Phys. Rev. D 81, 021301(R) | arXiv:0907.5542 | 2010 | `[VERIFIED-SECONDARY]` | **C7 — SIGN-MATCHING: cosmic time ↔ inverse RG flow; future↔UV↔small, past↔IR↔large** |
| 10 | Ambjørn, Jurkiewicz & Loll, "Spectral Dimension of the Universe," PRL 95, 171301 | arXiv:hep-th/0505113 | 2005 | `[VERIFIED]` | **C7 — spacetime dimension itself is scale-dependent (4D→2D at short distance)** |
| 11 | Minwalla, Van Raamsdonk & Seiberg, "Noncommutative Perturbative Dynamics," JHEP 02 (2000) 020 | arXiv:hep-th/9912072 | 2000 | `[VERIFIED-SECONDARY]` | C7 — UV/IR mixing: scale separation genuinely fails |
| 12 | Amelino-Camelia, "Quantum-Spacetime Phenomenology," Living Rev. Relativ. 16, 5 | arXiv:0806.0339 | 2013 | `[VERIFIED-SECONDARY]` | C7 — survey of where Planck-scale effects are actually testable |
| 13 | Misra & Sudarshan, "The Zeno's paradox in quantum theory," J. Math. Phys. 18, 756 | DOI 10.1063/1.523304 | 1977 | `[VERIFIED-SECONDARY]` ~535 cites (2006) | **C1, C5, C6 — observation rate controls temporal evolution** |
| 14 | Itano, Heinzen, Bollinger & Wineland, "Quantum Zeno effect," Phys. Rev. A 41, 2295 | DOI 10.1103/PhysRevA.41.2295 | 1990 | `[NOT RE-VERIFIED — APS 403]` | C5 — first experimental QZE |
| 15 | Fischer, Gutiérrez-Medina & Raizen, PRL 87, 040402 | arXiv:quant-ph/0104035 | 2001 | `[VERIFIED-SECONDARY]` | **C5 — Zeno AND anti-Zeno in a truly unstable system: observation can accelerate as well as freeze** |
| 16 | Kocsis et al., "Observing the Average Trajectories of Single Photons in a Two-Slit Interferometer," Science 332, 1170 | DOI 10.1126/science.1202218 | 2011 | `[VERIFIED-SECONDARY]` | **C1, C5 — weak measurement reconstructs ensemble "trajectories" without collapse** |
| 17 | Grundmann et al., "Zeptosecond birth time delay in molecular photoionization," Science 370, 339 | arXiv:2010.08298 | 2020 | `[VERIFIED-SECONDARY]` | **C6, C7 — 247 zs measured = H₂ bond length / c exactly** |
| 18 | Sainadh et al., "Attosecond angular streaking and tunnelling time in atomic hydrogen" | arXiv:1707.05445 | 2017/19 | `[VERIFIED]` | **C7 — null result: tunnelling instantaneous to < 1.8 as in exact-theory system** |
| 19 | Bothwell et al., "Resolving the gravitational redshift across a millimetre-scale atomic sample," Nature 602, 420 | DOI 10.1038/s41586-021-04349-7 | 2022 | `[VERIFIED-SECONDARY]` | **C7 — hardest bound: time-rate gradient resolved at ~1.1×10⁻¹⁹ over 1 mm** |
| 20 | CPLEAR Collab. (Angelopoulos et al.), Phys. Lett. B 444, 43 | — | 1998 | `[VERIFIED via full text of hep-ph/0603075]` | **C3, C7 — A_T = (6.6 ± 1.3 ± 1.0)×10⁻³; ΔM_{K⁰K̄⁰} = (−1.7±2.0)×10⁻¹⁸ GeV** |
| 21 | BaBar Collab. (Lees et al.), "Observation of Time-Reversal Violation in the B⁰ Meson System," PRL 109, 211801 | arXiv:1207.5832 | 2012 | `[VERIFIED]` | **C3 — direct T-violation, ΔS_T⁺ at ~9.8σ** |
| 22 | Kostelecký & Russell, "Data Tables for Lorentz and CPT Violation," Rev. Mod. Phys. 83, 11 | arXiv:0801.0287 | 2011– | `[VERIFIED]` | **C6, C7 — the authoritative bound compilation; updated Jan 2026** |
| 23 | Nagel et al., "Direct terrestrial test of Lorentz symmetry in electrodynamics to 10⁻¹⁸," Nat. Commun. 6, 8174 | DOI 10.1038/ncomms9174 | 2015 | `[VERIFIED-SECONDARY]` | **C6 — Δν/ν = (9.2 ± 10.7)×10⁻¹⁹** |
| 24 | Vasileiou et al., Phys. Rev. D 87, 122001 | arXiv:1305.3463 | 2013 | `[VERIFIED]` | **C6, C7 — E_QG,1 > 7.6 E_Pl; E_QG,2 > 1.3×10¹¹ GeV** |
| 25 | Abdo et al. (Fermi), "A limit on the variation of the speed of light arising from quantum gravity effects," Nature 462, 331 | DOI 10.1038/nature08574 | 2009 | `[VERIFIED-SECONDARY]` | C6 — GRB 090510 |
| 26 | Lewis & Brewer, "Detection of the cosmological time dilation of high-redshift quasars," Nat. Astron. 7, 1265 | arXiv:2306.04053 | 2023 | `[VERIFIED-SECONDARY]` | **C7 — (1+z) dilation confirmed in 190 quasars, no scale residual** |
| 27 | Zych, Costa, Pikovski & Brukner, "Quantum interferometric visibility as a witness of general relativistic proper time," Nat. Commun. 2, 505 | arXiv:1105.4531 | 2011 | `[VERIFIED]` | **C3, C7 — superposed proper times; differential time-flow reduces interference visibility** |
| 28 | Célérier & Nottale, scale relativity corpus (arXiv:quant-ph/0609107, quant-ph/0609161, 1211.0490, 1807.11902) | — | 2004–18 | `[VERIFIED — arXiv API]` | **C7 — MINORITY: the only existing formalism promoting scale to a coordinate with its own transformation law** |
| 29 | Fidecaro & Gerber, "The fundamental symmetries in the neutral kaon system," arXiv:hep-ph/0603075 | — | 2006 | `[VERIFIED — full text extracted]` | C3, C7 — pedagogical review; source of the verified CPLEAR numbers above |

---

## (iii) Alignment with the framework

**A1. Scale and time *are* coupled, and the coupling factor is exactly c.** τ = L/c holds across 61 orders of magnitude. Commitment 7's core intuition — that there is a lawful conversion between how big something is and what its temporal character is — is not merely permitted by physics, it is *built into* physics at the deepest level. The framework is not inventing this relation; it is renaming it. That is alignment, but see T1.

**A2. Smaller *is* faster, lawfully.** τ_C = ħ/(mc²) means less massive/smaller-scale ⟹ shorter characteristic time. The polarity of commitment 7 matches the polarity of the Compton relation.

**A3. Scale carries a provable direction.** The a-theorem (source 4) establishes monotonic UV→IR flow. The framework's claim that scale is directional, not merely metric, has a theorem behind it — in theory space.

**A4. In one mainstream-adjacent formalism, scale literally is time, with the framework's sign.** Holographic cosmology (source 9): future↔UV↔small, past↔IR↔large. This is the framework's best available ally.

**A5. Spacetime structure itself is scale-dependent.** CDT dimensional reduction 4D→2D (source 10), replicated across independent QG programs. This directly supports commitment 8's spirit (the chart's structure is not scale-invariant) and undercuts any naive objection that "spacetime is just spacetime at all scales."

**A6. Scale separation genuinely fails in at least one well-studied QFT class.** UV/IR mixing (source 11) shows that small and large scales can be dynamically coupled rather than nested. This is an existence proof that the framework's central structural claim is *possible* within QFT.

**A7. Observation modulates temporal evolution — experimentally, both directions.** Zeno and anti-Zeno (sources 13–15) are the strongest empirical support for commitments 1, 5, and 6: the rate of observation demonstrably changes the rate at which a system's temporal evolution proceeds, and can either freeze or accelerate it.

**A8. The observer's scale bounds the time chart it can construct.** Salecker–Wigner (source 7) is mainstream 1958 physics saying something structurally identical to commitment 8: the finitude of the chart is set by the apparatus, constitutively.

**A9. Proper time can be superposed.** Zych et al. (source 27) shows that a quantum system traversing regions of differing proper time loses interference visibility — different temporal rates are physically real and simultaneously instantiable for one system. This is the nearest mainstream analogue to commitment 3's temporal pluralism, and it is a concrete, calculable, experimentally-targeted effect.

**A10. The finest direct time measurement ever made confirms L/c at the molecular scale.** 247 zs (source 17). If the framework wants an empirical anchor showing that scale-to-time conversion is physically real and measurable at the smallest laboratory scales, this is it.

---

## (iv) Tensions with the framework

Ordered by severity. These are the places where commitment 7 is in genuine trouble.

**T1 — SEVERE: "future-ward" is not a physical quantity, and no result in this section supplies one.** Every alignment above is a coupling between scale and *rate* or scale and *interval*. None is a coupling between scale and *tense*. There is no observable in physics of the form "how far toward the future is this object." Until commitment 7 names the operator, the eigenvalue, and the units of "future-ward-ness," it is not yet a physical claim and cannot be falsified. **This is the single most important gap.**

**T2 — SEVERE: the framework's two explananda have different, well-understood, and mutually independent causes.**
- *Cosmological ancientness* is a **distance** effect: lookback time = light travel time, factor c, plus (1+z) expansion. It has **nothing to do with the size of the object.** A small distant galaxy and a large distant galaxy at the same z show identical lookback.
- *Quantum non-classicality* is a **ħ** effect: action comparable to ħ, characterized by ħ/ΔE. It has **nothing to do with distance.**

Commitment 7 asserts one principle generates both. But the two phenomena are already fully accounted for by two *independent* constants (c and ħ) applied to two *independent* variables (distance and action). To beat this, the framework must produce a relation in which distance and size are locked — and they are not. A 1 mm atomic sample and a 1 mm steel ball have the same size and vastly different mass; a nearby dwarf galaxy and a distant one have the same size and vastly different lookback.

**T3 — SEVERE: the millimetre clock bound.** Bothwell et al. (source 19) resolved the gravitational redshift gradient across a 1 mm strontium sample. The GR prediction is gh/c² = (9.81 × 10⁻³)/(8.98755 × 10¹⁶) = **1.09 × 10⁻¹⁹**, and that is what was measured. Consequently: **any intrinsic size-dependence of clock rate that would make a 1 mm sample tick differently from a 1 cm sample by more than ~10⁻¹⁹ fractional is already excluded.** The framework must state its predicted deviation at mm scale and show it is below 10⁻¹⁹, or it is dead on arrival. This is the hardest, most immediate empirical constraint in the section.

**T4 — SEVERE: the quasar dilation is exactly (1+z) with no scale residual.** Lewis & Brewer (source 26), 190 quasars, two decades. If large scale conferred past-ward-ness beyond light-travel, a size-correlated residual would appear. It does not.

**T5 — MAJOR: linear scale-dependent propagation is excluded above the Planck energy.** E_QG,1 > 7.6 E_Pl (source 24). The most natural first-order signature of a scale-dependent temporal law in propagation is dead. The framework must be second-order-or-higher, or non-propagating.

**T6 — MAJOR: c-invariance is tighter than the framework's own stated target.** The framework's requirement list names "1 part in 10¹⁷." The actual photon-sector isotropy bound is Δν/ν = (9.2 ± 10.7) × 10⁻¹⁹ (source 23) — roughly **50× tighter.** Commitment 6 says measured invariance is an artifact of measurement being internal to the operation. That is a coherent position, but it means commitment 6 predicts *exactly zero* deviation, forever, in every internal measurement — which makes it unfalsifiable by construction, and correspondingly makes commitment 7 the *only* load-bearing testable claim in the framework. The section title's warning is correct: this is make-or-break.

**T7 — MAJOR: CPT holds to |Δm|/m_K = (−3.4 ± 4.0) × 10⁻¹⁸.** A framework in which small scales occupy a different temporal phase than large ones must explain why particle and antiparticle — the CPT-conjugate pair — show no mass or width difference at 10⁻¹⁸. Any scale-time coupling that treats the time direction as physically privileged risks generating CPT violation, and CPT is the most precisely tested symmetry in physics.

**T8 — MAJOR: the observed T-violation is small, structured, and already explained.** A_T = 6.6 × 10⁻³ (source 20) and BaBar's ΔS_T (source 21) are real, but both are quantitatively accounted for by the single CKM phase. They are not free real estate. If the framework predicts additional T-odd effects, it must fit *inside* the residual after CKM, which is where the Kostelecký–Russell tables (source 22) set bounds at 10⁻¹⁸–10⁻²¹ GeV.

**T9 — MODERATE: the cleanest small-scale timing test is a null.** Tunnelling in atomic hydrogen is instantaneous to < 1.8 as (source 18). In the one system where theory is exact, the anomalous small-scale temporal effect is zero.

**T10 — MODERATE: Zeno/anti-Zeno is scale-agnostic.** The crossover is set by spectral overlap with the reservoir, not by system size. The framework's best experimental ally (A7) does not, on inspection, support commitment 7 specifically — only commitments 1/5/6.

**T11 — MODERATE: "RG time" is a pun.** Any argument leaning on it will be recognized and dismissed by physicists immediately. Use the a-theorem (source 4) instead — it is the real result and it is defensible.

**T12 — MODERATE: entanglement does not weaken with size.** If "quantum spookiness" is smallness-induced futureward-ness, entanglement should be suppressed by a scale factor independent of environmental decoherence. Entanglement has been demonstrated between macroscopic mechanical oscillators and massive separated objects. `[NOT SEARCHED — specific citations not retrieved this session; flagged as a gap, not asserted as fact]` The framework must predict the size-dependence explicitly and confront the macroscopic-entanglement literature.

**T13 — MODERATE: no-signalling.** Any account of entanglement via temporal phase-offset must reproduce the no-signalling theorem exactly. A framework in which small systems are literally futureward invites superluminal signalling unless a mechanism forbids it.

**T14 — MINOR but strategically important: prior art.** Nottale's scale relativity (source 28) has already built a formalism that promotes scale to a coordinate with its own transformation law and an invariant Planck length. Failing to cite and differentiate from it will read as either ignorance or appropriation. Cite it, and say clearly what PIF does that scale relativity does not.

---

## (v) Open questions

**Q1.** What is the operator whose eigenvalue is "future-ward-ness"? What are its units, its spectrum, and its commutation relations? Without this, T1 stands.

**Q2.** Is the PIF conversion factor c, or is it something else? If c, commitment 7 is a re-description of the light cone and predicts nothing new. If not c, what is the predicted fractional deviation from τ = L/c at (a) 1 mm, (b) 1 Å, (c) 1 fm?

**Q3.** Does PIF adopt a linear law (exponent 1, i.e. c), a geometric-mean law (exponent ½, CKN-like), or a cube-root law (exponent ⅓, Ng–van Dam-like)? These are the three exponents that exist in the literature. Choosing one makes the framework quantitative overnight.

**Q4.** How does PIF distinguish size from distance? Both are lengths; standard physics couples time to *distance* (via c) and to *action* (via ħ), never to size per se. What in PIF makes an object's own extent, rather than its separation from the observer, temporally significant?

**Q5.** What does PIF predict for a differential clock comparison between two atomic samples of identical species and identical potential but different spatial extent (e.g. 1 mm vs 1 cm)? Bothwell-class apparatus can already answer this at 10⁻¹⁹. **This is the single most tractable direct experimental test and PIF should name a number for it.**

**Q6.** What does PIF predict for a clock comparison between species of very different constituent mass (Al⁺ vs Sr vs Yb vs a nuclear clock at ²²⁹Th)? Different Compton scales, same potential. Comparisons at 10⁻¹⁸ exist. `[NOT SEARCHED — specific species-comparison bounds not retrieved]`

**Q7.** Does PIF predict a size-dependent suppression of entanglement, and if so with what functional form? How is it separated from environmental decoherence?

**Q8.** Does PIF's temporal phase-offset generate CPT violation? If yes, at what order, and how does it survive |Δm|/m_K < 10⁻¹⁷? If no, why not?

**Q9.** Does PIF engage the holographic-cosmology sign match (source 9) as evidence, as a derivation target, or as coincidence? This is the framework's best available ally and its treatment will signal seriousness.

**Q10.** Can PIF recover the a-theorem's monotonic UV→IR arrow as its temporal arrow? If the mapping can be made explicit, the framework acquires a theorem. If it cannot, the framework should stop invoking RG language.

**Q11.** Does PIF recover CDT's 4D→2D spectral dimension flow (source 10)? A framework in which scale is temporally significant should have something to say about why dimension itself runs with scale.

**Q12.** How does PIF relate to Salecker–Wigner (source 7)? The result that observer mass bounds time resolution is very close to commitments 1 and 8, and it comes with an inequality PIF could sharpen into an equality.

---

## SECTION-SPECIFIC DELIVERABLE

### D1. Does anything in existing physics predict or admit a scale-time coupling of the form commitment 7 proposes?

**Predict: no. Nothing.** Stated plainly, as the assignment requires: **no result in confirmed physics predicts, implies, or requires that a smaller object is temporally further toward the future than a larger one.** There is no such observable, no such operator, no such measurement, and no theory in the mainstream that contains the notion.

**Admit: partially, in four distinct and non-equivalent senses.** Ranked by how much weight each can bear:

1. **Sign-matching identification (strongest).** Holographic cosmology / dS-CFT identifies cosmic time evolution with inverse RG flow, giving **future↔UV↔small scale, past↔IR↔large scale** — exactly commitment 7's polarity, in a published Phys. Rev. D framework. *Caveat:* the "scale" is a dual boundary theory's RG scale, the dual is non-unitary, and it says nothing about small vs. large objects within one spacetime. Minority program, contested observational status. **This is the framework's single best contact point and it should be the first thing Section 10 cites.**

2. **A provable arrow attached to scale (most rigorous).** The a-theorem: monotonic decrease from UV to IR, proven in 4D. *Caveat:* an arrow in theory space, not spacetime; it is about degrees of freedom, not tense.

3. **Quantitative UV↔IR laws with specific exponents (most useful).** CKN (exponent ½), Ng–van Dam (exponent ⅓). These are the only published relations where a large scale *sets* a small-scale quantity, and Ng–van Dam's is explicitly temporal. **The framework can and should adopt one of these exponents as its candidate law.**

4. **Scale-dependence of spacetime structure itself (best mainstream cover).** CDT dimensional reduction 4D→2D; UV/IR mixing in noncommutative QFT. Establishes that "the structure of spacetime depends on the scale probed" is a respectable claim. Neither is temporal.

Additionally, **Nottale's scale relativity** (minority/heterodox) is the only existing *formalism* that does what commitment 7 needs — promotes scale to a coordinate with its own transformation law. It should be cited and differentiated.

### D2. What conversion factor is implied by existing physics, if one is implied at all?

**One is implied, and it is exactly c = 299 792 458 m·s⁻¹.**

The complete existing-physics answer, in three lines:

> **τ = L / c** — the universal scale→time map.
> **L = ħ / (mc)** — the Compton relation, supplying L for a given mass.
> Together: **τ_C = ħ / (mc²)** — the internal characteristic time of a system of mass m.

There is exactly one conversion factor. It is c. It is exact by SI definition. It carries no scale-dependent correction anywhere from 5.4 × 10⁻⁴⁴ s to 4.6 × 10¹⁷ s. It is sign-free and tense-free: it converts a length into an *interval*, never into an *offset*.

**Three alternative exponents exist in the quantum-gravity literature and are the only quantitative competitors:**

| Law | Form | Source | Numerical check |
|---|---|---|---|
| Light-crossing | τ = L¹ / c | universal | 247 zs for H₂ — **measured** |
| CKN geometric-mean | Λ_UV ≲ (M_Pl · E_IR)^{1/2} | Cohen–Kaplan–Nelson 1999 | 4.2 meV predicted vs 2.3 meV observed (factor 1.8) |
| Holographic foam | δt ≳ t_P^{2/3} · T^{1/3} | Ng–van Dam 1994 | 1.08 × 10⁻²³ s over the age of the universe |

**If PIF's factor is c, commitment 7 is a re-description of the light cone and is unfalsifiable.**
**If PIF's factor is not c, PIF must name it, and the bounds in D3 apply immediately.**

This is the decision the framework cannot avoid. It is one number.

### D3. Where would a genuine scale-time coupling first show up empirically?

Ranked by sensitivity per unit of experimental difficulty. The first three are already-existing apparatus that could test PIF this year.

**1. Differential optical-clock comparison at differing sample extent — SENSITIVITY ~10⁻¹⁹, APPARATUS EXISTS.**
Bothwell et al. resolved the GR redshift gradient across a **1 mm** ⁸⁷Sr sample. The gradient is gh/c² = 1.09 × 10⁻¹⁹ per mm on Earth, and it was measured. Two samples of the same species at the same potential but different spatial extent should tick identically. **A size-dependent term larger than ~10⁻¹⁹ fractional is already excluded.** This is the sharpest, cheapest, most direct falsification test available. *PIF must name its predicted number here.*

**2. Inter-species clock comparison — SENSITIVITY ~10⁻¹⁸, APPARATUS EXISTS.**
Al⁺, Sr, Yb, Hg⁺ clocks have very different constituent masses and hence Compton scales. Their frequency ratios are measured and stable at 10⁻¹⁸. A coupling of clock rate to the internal scale of the oscillator, beyond QED, would show here.

**3. Photon-sector Lorentz isotropy (modern Michelson–Morley) — SENSITIVITY ~10⁻¹⁹, APPARATUS EXISTS.**
Δν/ν = (9.2 ± 10.7) × 10⁻¹⁹ (Nagel 2015). Bounds any orientation- or scale-dependent modification of electrodynamics at this level.

**4. Energy-dependent photon propagation over cosmological baselines — LINEAR ORDER ALREADY DEAD.**
E_QG,1 > 7.6 E_Pl; E_QG,2 > 1.3 × 10¹¹ GeV (Vasileiou 2013). GRB 221009A analyses have since extended this `[NOT SEARCHED for current values — arXiv:2308.03031 was surfaced but not fetched]`. Photon energy is a direct scale probe. Any first-order scale-time coupling in propagation is excluded.

**5. Interferometric phase coherence from distant sources — the natural home of a τ ∝ T^{1/3} law.**
Ng–van Dam-type foam predicts accumulated phase incoherence in light from cosmologically distant point sources. The strongest forms are constrained or excluded by HST/VLTI imaging of distant quasars `[NOT SEARCHED — Lieu & Hillman 2003, Ragazzoni et al. 2003, Perlman et al. 2015 named from memory and NOT verified this session; do not cite without checking]`. **If PIF adopts a cube-root law, this is where it lives and where it will be killed or confirmed.**

**6. Neutral-meson CPT/T — SENSITIVITY 10⁻¹⁸ IN MASS, 10⁻¹⁸–10⁻²¹ GeV IN SME COEFFICIENTS.**
|Δm|/m_K = (−3.4 ± 4.0) × 10⁻¹⁸. Kostelecký–Russell tables give per-coefficient bounds. Any temporal-phase asymmetry between scales that leaks into particle/antiparticle asymmetry dies here.

**7. Attosecond/zeptosecond molecular metrology — DIRECT, BUT CURRENTLY CONFIRMATORY OF L/c.**
247 zs measured = bond length / c (Grundmann 2020); tunnelling instantaneous to < 1.8 as (Sainadh 2019). The finest direct time measurements at atomic scale, both consistent with no anomalous term. A predicted PIF deviation at the few-zeptosecond level would be testable *now*.

**8. Superposed-proper-time interferometry — the most conceptually apt, least mature.**
Zych et al. (2011) proposed that a particle with internal dynamics in superposition across differing proper times loses visibility. This is the closest existing experimental *concept* to PIF's commitment 3 and, adapted, to commitment 7: put one system in superposition across two *scales* rather than two potentials and look for visibility loss. `[Experimental realizations not searched this session.]`

### D4. Plain statement, as requested

**Nothing in existing physics implies commitment 7 as stated.**

What existing physics implies is narrower and already accounted for:
- a **scale→interval** map with factor exactly c, valid over 61 orders of magnitude, with no correction term;
- a **scale→degrees-of-freedom** arrow (a-theorem), which is directional but not temporal;
- a **scale↔time identification** in holographic cosmology whose sign matches, but which is a bulk/boundary duality in a minority program, not a statement about objects in our spacetime;
- **two independent constants** (c and ħ) that between them already explain both of commitment 7's explananda — cosmological ancientness (distance/c) and quantum non-classicality (action ~ ħ) — without any scale-time coupling and without any shared principle.

The framework's claim to unify those two with one factor is therefore **not underdetermined by the data — it is in competition with an existing two-constant account that fits everything.** To win, PIF must produce a *deviation* from τ = L/c, not merely a reinterpretation of it. That deviation is bounded, today, at:

> **~10⁻¹⁹ fractional at the millimetre scale** (Bothwell 2022 — the binding constraint)
> **~10⁻¹⁸–10⁻¹⁹ for photon-sector isotropy** (Nagel 2015)
> **E_QG,1 > 7.6 E_Planck for linear propagation effects** (Vasileiou 2013)
> **|Δm|/m_K < ~10⁻¹⁷ for CPT** (CPLEAR)
> **< 1.8 attoseconds for anomalous tunnelling time in atomic H** (Sainadh 2017/19)

**Recommendation.** Commitment 7 currently has the *form* of a testable claim without the *content* of one, because "future-ward" names no measurable quantity. The fastest path to genuine falsifiability is to abandon tense language and restate commitment 7 as a **predicted fractional deviation δ(L) from τ = L/c**, with a named exponent (1, ½, or ⅓ — the literature offers exactly these three) and a named coefficient. Then Q5 — the mm-vs-cm differential clock comparison — becomes a one-experiment, already-buildable test at 10⁻¹⁹. That single move would convert the framework's weakest point into its strongest.

---

## (vi) Search gaps — explicit null and unreached targets

Per the anti-hallucination protocol, these are stated rather than papered over.

**Unreached (WebSearch budget of 200 exhausted mid-section):**
- Nottale scale relativity — *general* framing papers (the four verified above came from the arXiv API instead; the foundational 1992/1993 Int. J. Mod. Phys. A papers were not retrieved).
- Macroscopic/massive-object entanglement citations for T12.
- Inter-species optical clock ratio bounds for Q6/D3-item-2.
- Current GRB 221009A LIV limits (arXiv:2308.03031 was surfaced by search but not fetched).
- Quasar interferometric phase-coherence constraints on spacetime foam for D3-item-5.

**Retrieval failures (source exists, fetcher blocked):**
- Itano et al. 1990, Phys. Rev. A 41, 2295 — APS returned HTTP 403.
- ADS abstract service returned HTTP 405 to this fetcher, removing the primary route to citation counts.
- "Attosecond correlation dynamics" (Ossiander et al., Nature Physics 13, 280, 2017) — arXiv API returned **zero results** for that exact title; the paper appears not to be on arXiv. Not cited above.

**No named search target returned a fabricated or ambiguous result.** Every citation in the table above corresponds to a record actually seen this session, except those explicitly marked `[NOT RE-VERIFIED]`.

---

## Sources

- [Wilson 1971, Phys. Rev. B 4, 3174](https://link.aps.org/doi/10.1103/PhysRevB.4.3174) · [citation index](https://scispace.com/papers/renormalization-group-and-critical-phenomena-i-51uzdm0fuj)
- [Komargodski & Schwimmer 2011, arXiv:1107.3987](https://arxiv.org/abs/1107.3987)
- [Cohen, Kaplan & Nelson 1999, PRL 82, 4971](https://link.aps.org/pdf/10.1103/PhysRevLett.82.4971)
- [Ng & van Dam 1994, Mod. Phys. Lett. A 9, 335](https://www.worldscientific.com/doi/abs/10.1142/S0217732395002945) · [Ng review, gr-qc/0403057](https://arxiv.org/pdf/gr-qc/0403057)
- [Salecker & Wigner 1958, Phys. Rev. 109, 571](https://link.aps.org/doi/10.1103/PhysRev.109.571)
- [Susskind & Witten 1998, hep-th/9805114](https://arxiv.org/abs/hep-th/9805114)
- [McFadden & Skenderis, holographic cosmology](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.101.021901)
- [Ambjørn, Jurkiewicz & Loll 2005, hep-th/0505113](https://arxiv.org/abs/hep-th/0505113)
- [Minwalla, Van Raamsdonk & Seiberg 2000, hep-th/9912072](https://arxiv.org/pdf/hep-th/9912072)
- [Amelino-Camelia 2013, Living Rev. Relativ. 16, 5](https://link.springer.com/article/10.12942/lrr-2013-5) · [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5255913/)
- [Misra & Sudarshan 1977, J. Math. Phys. 18, 756](https://pubs.aip.org/aip/jmp/article/18/4/756/225634/The-Zeno-s-paradox-in-quantum-theory) · [NIST review quant-ph/0612187](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50483)
- [Itano et al. 1990, Phys. Rev. A 41, 2295](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.41.2295) *(403 — not re-verified)*
- [Fischer, Gutiérrez-Medina & Raizen 2001, PRL 87, 040402](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.87.040402) · [arXiv:quant-ph/0104035](https://arxiv.org/pdf/quant-ph/0104035)
- [Kocsis et al. 2011, Science 332, 1170](https://www.science.org/doi/10.1126/science.1202218) · [NIST copy](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907599)
- [Grundmann et al. 2020, Science 370, 339](https://www.science.org/doi/10.1126/science.abb9318) · [arXiv:2010.08298](https://arxiv.org/abs/2010.08298)
- [Sainadh et al., arXiv:1707.05445](https://arxiv.org/pdf/2106.14382)
- [Bothwell et al. 2022, Nature 602, 420](https://www.nature.com/articles/s41586-021-04349-7) · [NIST](https://www.nist.gov/publications/resolving-gravitational-redshift-across-millimetre-scale-atomic-sample)
- [CPLEAR 1998, Phys. Lett. B 444, 43](https://www.sciencedirect.com/science/article/abs/pii/S0370269398013562) · [Fidecaro & Gerber review, hep-ph/0603075](https://arxiv.org/pdf/hep-ph/0603075)
- [BaBar 2012, PRL 109, 211801](https://link.aps.org/doi/10.1103/PhysRevLett.109.211801) · [arXiv:1207.5832](https://arxiv.org/abs/1207.5832)
- [Kostelecký & Russell, Rev. Mod. Phys. 83, 11](https://link.aps.org/pdf/10.1103/RevModPhys.83.11) · [arXiv:0801.0287, Jan 2026 edition](https://arxiv.org/pdf/0801.0287)
- [Nagel et al. 2015, Nat. Commun. 6, 8174](https://www.nature.com/articles/ncomms9174)
- [Vasileiou et al. 2013, Phys. Rev. D 87, 122001](https://inspirehep.net/literature/1233487)
- [Abdo et al. 2009, Nature 462, 331](https://www.nature.com/articles/nature08574)
- [Lewis & Brewer 2023, Nat. Astron. 7, 1265](https://www.nature.com/articles/s41550-023-02029-2) · [arXiv:2306.04053](https://arxiv.org/abs/2306.04053)
- [Zych, Costa, Pikovski & Brukner 2011, Nat. Commun. 2, 505](https://arxiv.org/abs/1105.4531)
- Nottale scale relativity: [quant-ph/0609107](https://arxiv.org/abs/quant-ph/0609107) · [quant-ph/0609161](https://arxiv.org/abs/quant-ph/0609161) · [1211.0490](https://arxiv.org/abs/1211.0490) · [1807.11902](https://arxiv.org/abs/1807.11902)
