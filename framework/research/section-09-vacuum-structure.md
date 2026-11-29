# Section 9 - Vacuum Structure: What "Nothing" Is Made Of

**Perception-Inversion Framework (PIF) evidence map**
Version 1.0 | 08-22-2026
Primary commitments served: **8** (finite map of infinite substrate), **6** (c as operation-rate), **2** (light-gravity phase identity), **1** (perception-as-inversion), **5** (event re-instantiation)

---

## 0. Methodological note (tool substitution)

The assignment specified alphaXiv / Elicit / Consensus / Scholar Gateway. **None were available in this session.** Substitutions used:

| Intended tool | Substitute actually used | What it gave |
|---|---|---|
| Scholar Gateway / Semantic Scholar | **INSPIRE-HEP REST API** (`inspirehep.net/api/literature`) via scripted queries | Verified titles, author lists, journal refs, DOIs, arXiv IDs, **citation counts** for every hep/gr-qc source below |
| alphaXiv | **arXiv Atom API** (`export.arxiv.org/api/query`) | Verified abstracts, IDs, journal refs |
| Elicit / Consensus | **WebSearch** (budget exhausted at 200 calls mid-task) + **WebFetch** | Field-state framing, recent (2024-2026) results |

Citation counts are INSPIRE-HEP counts as of 2026-08-22 and are hep-literature-weighted (they undercount philosophy-of-physics and condensed-matter citations). Semantic Scholar returned HTTP 429 and was not usable. **Every numbered source below was verified in-session against INSPIRE or arXiv unless explicitly marked `[UNVERIFIED]`.**

---

## (i) State of the Field

### 9.1 The consensus picture, stated fairly

The mainstream account of the vacuum has four layers, and it is important for PIF's purposes that they be kept distinct, because they have very different evidential standing.

**Layer 1 - The vacuum is a state, not an absence. [CONSENSUS, extremely secure]**
In QFT the vacuum `|0>` is the lowest-energy state of the field system. It has zero particle number but non-vanishing field correlators. It is not "nothing"; it is a specific, highly structured state. Two theorems make this sharp:

- **Reeh-Schlieder (1961):** the set of states obtained by acting on `|0>` with operators localized in *any* open spacetime region is dense in the whole Hilbert space. The vacuum is, in a precise sense, non-local: every possible state is reachable from it by local operations anywhere. [Standard result in algebraic QFT; see Haag, *Local Quantum Physics*, 2nd ed., Springer 1996. Original: H. Reeh & S. Schlieder, *Nuovo Cimento* 22, 1051 (1961).] *Verified by textbook standing, not by in-session database lookup - flagged accordingly.*
- **Vacuum entanglement area law:** the entanglement entropy of a region of the vacuum scales with the *area* of its boundary, with a UV-divergent coefficient. Bombelli, Koul, Lee & Sorkin (1986); Srednicki (1993).

So: the vacuum's defining property, empirically and formally, is **correlation structure**, not stuff-content.

**Layer 2 - Vacuum fluctuations have measurable consequences. [CONSENSUS, secure]**
Lamb shift, electron g-2, Casimir force, dynamical Casimir effect, light-by-light scattering, Schwinger pair production (predicted, not yet directly observed). These are among the best-confirmed numbers in physics.

**Layer 3 - Whether these effects prove "zero-point energy is real energy." [CONTESTED]**
This is the crux for PIF and it is genuinely open. See §9.3 below.

**Layer 4 - What the vacuum weighs. [BROKEN. This is the cosmological constant problem.]**
Every honest reviewer agrees the field has no accepted solution. See §9.4.

### 9.2 The empirical anchors, with numbers

| Observable | Status | Number | Source |
|---|---|---|---|
| Static Casimir force, plate-sphere | Measured | Agreement with Lifshitz theory at ~1% (idealized), few-% with real-metal corrections | Lamoreaux 1997; Mohideen & Roy 1998 |
| Dynamical Casimir effect | **Observed 2011** | Real photons from a vacuum with a time-varying boundary; two-mode squeezing confirmed quantum origin | Wilson et al., *Nature* 479, 376 |
| Light-by-light scattering | **Observed 2019, 8.2σ** | 59 candidate events, σ ≈ 70 nb, matches QED | ATLAS, *PRL* 123, 052001 |
| Higgs VEV | Measured | v = (√2 G_F)^(-1/2) ≈ **246.22 GeV** | PDG; Higgs discovery ATLAS/CMS 2012 |
| Higgs mass | Measured | m_h ≈ 125.2 GeV | PDG 2024 |
| EW vacuum stability | **Metastable**, near-critical | λ(μ) crosses zero at μ_I ~ 10^10-10^11 GeV | Degrassi et al. 2012; Buttazzo et al. 2013 |
| Observed vacuum energy density | Measured | ρ_Λ ≈ **5.3 × 10^-10 J/m³ = 2.55 × 10^-47 GeV⁴**, i.e. ρ_Λ^(1/4) ≈ **2.2 meV** | Planck 2018 / DESI DR2 |
| Isotropy of c | Measured | Lorentz violation in the photon sector bounded at **10^-18** | Nagel et al. 2015 |
| Is Λ actually constant? | **NEWLY CONTESTED (2024-2026)** | DESI DR2 disfavours w = -1 at **2.8σ / 3.8σ / 4.2σ** depending on the SN sample; 3.1σ from DESI+CMB alone | DESI DR2 II, *PRD* 112 (2025) |

### 9.3 The live dispute: does the Casimir effect prove zero-point energy?

**Strongest form of the sceptical case (Jaffe 2005, 281 cites).** Casimir forces can be computed entirely as relativistic van der Waals forces between the charges and currents in the plates, with no reference to zero-point energy at all. The decisive tell: the Casimir force per unit area **vanishes as α → 0**. A force sourced by the free-field zero-point energy would not care about the fine-structure constant. Jaffe's conclusion is that the Casimir effect is evidence for QED, not evidence that the vacuum has a real energy density that should gravitate.

**Strongest form of the standard case.** The zero-point-energy derivation is faster, gets the right answer, generalizes to arbitrary geometries via Lifshitz theory, and predicted the *dynamical* Casimir effect, which was then observed with the correct quantum signature (two-mode squeezing). The `α → 0` argument shows the *coupling* matters, not that the vacuum mode structure is fictitious.

**Where this leaves us.** Both accounts fit all data. The dispute is about *ontology*, not about any measurement. **This is directly load-bearing for PIF:** the strongest single objection a physicist will raise to a substrate ontology is "the vacuum already has a well-tested field-theoretic description." Jaffe's paper shows the community's own best-confirmed vacuum evidence does *not* uniquely pick out the "sea of energy" reading. That is a genuine opening, and PIF should cite it.

### 9.4 The cosmological constant problem, done arithmetically

The "120 orders of magnitude" is quoted loosely. Here is the actual ladder, computed from ρ_Λ = 2.55 × 10^-47 GeV⁴:

| Cutoff scale | Predicted ρ_vac | Ratio to observed | Confidence that the scale is physically real |
|---|---|---|---|
| Planck mass M_Pl = 1.22 × 10^19 GeV | 2.2 × 10^76 GeV⁴ | **~10^123** | Speculative (assumes QFT to M_Pl) |
| Reduced Planck mass 2.4 × 10^18 GeV | 3.3 × 10^73 GeV⁴ | **~10^120** | (this is where the "10^120" figure comes from) |
| Electroweak, Higgs potential minimum: -m_h²v²/8 | -1.2 × 10^8 GeV⁴ | ~10^55 | **Confirmed physics** |
| QCD condensate, Λ_QCD ≈ 0.3 GeV | ~8 × 10^-3 GeV⁴ | ~10^45 | **Confirmed physics** |
| Electron mass, m_e⁴ | 6.8 × 10^-14 GeV⁴ | ~10^33 | **The least controversial scale in all of physics** |

**This table is the single most useful thing in this section.** Note the last row. Even if you refuse every speculative extrapolation and cut off at the electron mass, the discrepancy is still **33 orders of magnitude**. The problem does not depend on trusting QFT to the Planck scale. Any framework that claims to dissolve it must dissolve *this* version.

**The critical nuance most popular accounts get wrong (Martin 2012, 999 cites).** The naive 10^122 number comes from a hard momentum cutoff, which is not Lorentz-invariant and therefore produces a stress tensor of the wrong form (it does not have the p = -ρ equation of state a cosmological constant requires). Martin shows that properly renormalized, the free-field zero-point contribution goes like m⁴ ln(m/μ), and "the properly renormalized value of the zero-point energy density today, for a free theory, is far from being 122 orders of magnitude larger than the critical energy density." The real problem is therefore not a single huge number. It is:

1. **Radiative instability / fine-tuning:** each order in perturbation theory, and each phase transition (EW, QCD), shifts the vacuum energy by an amount vastly larger than the observed total. The bare value must be retuned to ~55 decimal places at every order. This is the version Padilla (2015) calls the real problem, and it is immune to clever regularization.
2. **The coincidence problem:** ρ_Λ ≈ 2.2 × ρ_matter *right now*, in a universe where their ratio scales as a³.

Weinberg's 1989 *Rev. Mod. Phys.* review (7,478 cites) surveyed five classes of solution and endorsed none; the anthropic bound he derived in 1987 (1,159 cites) remains, uncomfortably, the only approach that predicted the observed magnitude before it was measured.

### 9.5 The dissolution strategies already in the mainstream

This matters enormously for PIF's positioning: **the move "vacuum energy does not gravitate the way you think" is already respectable mainstream territory.** PIF is not opening a new door; it is walking through one several groups have already opened.

- **Λ as an integration constant.** In unimodular gravity, and in Padmanabhan's emergent-gravity derivation, the field equations are invariant under adding a constant to the matter Lagrangian. Λ then enters as a constant of integration fixed by boundary/initial conditions, *not* as a computed vacuum expectation value. The CC problem is not solved but is converted from a calculation problem into an initial-condition problem. Padmanabhan 2016; Padmanabhan 2010 (*Rept. Prog. Phys.*, 986 cites).
- **Sequestering.** Kaloper & Padilla (*PRL* 112, 091304, 2014, 183 cites) add global (not local) variables whose constraint equations cancel the Standard Model vacuum energy from the gravitational source, order by order, radiatively stably. A manifestly local formulation followed (1505.01492).
- **"There is no problem."** Bianchi & Rovelli (1002.3966, 134 cites) argue Λ is simply a constant in the Einstein equations, like G or the electron mass, and the demand that it be computed from vacuum energy is a category error. **This is the closest mainstream position to PIF's "baseline operation-rate" reframing, and PIF should engage it directly - including the point where Bianchi and Rovelli concede that a *shift* in vacuum energy does gravitate.** That concession is the constraint any substrate account must satisfy.
- **The vacuum energy is huge but gravitates differently.** Wang, Zhu & Unruh (*PRD* 95, 103504, 2017, 95 cites): take the huge QFT vacuum energy seriously and let it gravitate, but note it is a wildly fluctuating quantity in space and time; the resulting spacetime oscillates violently at microscopic scales while the *net macroscopic* expansion rate is tiny and approaches the observed value. Contested: Mazzitelli & Trombetta comment (*PRD* 97, 068301), Wang & Unruh reply (*PRD* 97, 068302); the validity depends on the cutoff scheme.
- **Vacuum energy contributes zero.** Mainland & Mulligan (2005.07017, 2020): argues the QFT vacuum energy cannot exert forces on matter and therefore does not source gravity. `[LOW CITATION COUNT / NOT PEER-REVIEWED AT TIME OF CHECK - treat as minority.]`

### 9.6 The vacuum as a medium: superfluid and emergent programs

**Volovik's superfluid vacuum (the single most useful body of work for PIF in this section).** Volovik takes superfluid ³He-A as a working laboratory model of the quantum vacuum. In the T → 0 limit ³He-A develops emergent Lorentz invariance, emergent gauge fields, emergent chiral fermions, and effective gravity, none of which are present in the underlying non-relativistic Hamiltonian. The *quasiparticle* lives in an effective Lorentzian spacetime; the *liquid* does not.

His result on Λ is the important one: for a **self-sustained** quantum liquid in full equilibrium at T = 0 with no external pressure, the Gibbs-Duhem thermodynamic identity forces the relevant vacuum energy density to be **exactly zero**, with no fine-tuning. Nonzero Λ arises only from *deviations* from equilibrium: matter content, expansion, finite temperature. Λ is then determined by "classical macroscopic parameters of the Universe dynamics" rather than by summing zero-point modes (Volovik, *JETP Lett.* 82, 319, 2005).

**Historical precedent:** Sudarshan, Sinha & Sivaram, "The Superfluid Vacuum State, Time Varying Cosmological Constant and Nonsingular Cosmological Models," *Found. Phys.* 6, 717 (1976), DOI 10.1007/BF00708950. **VERIFIED, 18 INSPIRE citations.** This is a real, early, and almost entirely uncited paper proposing exactly the substrate-with-time-varying-Λ picture. Note the low citation count honestly: it had essentially no influence.
*Search note:* no arXiv-era Sinha/Sivaram superfluid-vacuum paper was found; Sivaram's arXiv output on vacuum energy (0912.3049, 0710.4993, 1205.4624) is about Mach's principle and dark energy, not superfluid vacuum.

**Analogue gravity** (Barceló, Liberati & Visser, *Living Rev. Rel.* 8:12, 2005, 1,500 cites) is the general framework: acoustic/optical/condensed-matter systems reproduce Lorentzian geometry, horizons, and Hawking radiation for their excitations. This is the mathematically mature version of "the chart is not the substrate."

**Emergent gravity.**
- Sakharov 1968 (*Sov. Phys. Dokl.* 12, 1040, 1,005 cites): induced gravity, the Einstein-Hilbert term arises from vacuum fluctuations of matter fields.
- Jacobson 1995 (*PRL* 75, 1260, 2,497 cites): the Einstein equation derived as an equation of state from `δQ = T dS` on local Rindler horizons. If GR is thermodynamics, asking QFT for the vacuum's microscopic energy is like asking for the "molecular energy" of a fluid to predict its pressure - a category slippage.
- Verlinde 2011 (*JHEP* 04, 029, 1,354 cites): gravity as an entropic force.
- Verlinde 2017 (*SciPost Phys.* 2, 016, 508 cites): emergent gravity in de Sitter, with dark-matter phenomenology tied to a positive Λ. **Empirically mixed:** Brouwer et al. 2017 (*MNRAS* 466, 2547) found weak-lensing agreement without free parameters; other tests (early-type galaxies, dwarf spheroidals, clusters, Solar System perihelia) found contrasting results, and Milgrom & Sanders raised structural objections.

**Spacetime from entanglement.**
- Van Raamsdonk 2010 (*Gen. Rel. Grav.* 42, 2323, 1,322 cites): disentangling two regions of the boundary theory causes the corresponding bulk regions to pull apart and pinch off. Geometry is entanglement.
- Maldacena & Susskind 2013 (*Fortsch. Phys.* 61, 781, 1,613 cites): ER = EPR, entanglement and geometric connection are the same thing.

**Aether-adjacent hidden-variable programs.**
- Bohm 1952 (*Phys. Rev.* 85, 166 and 180; 2,826 + 1,242 cites): pilot wave. Empirically equivalent to standard QM for all current experiments, explicitly non-local, and requires a preferred foliation to define its dynamics - which is exactly the structure PIF's substrate would need.
- Stochastic electrodynamics (Boyer; de la Peña & Cetto, *The Quantum Dice*, Kluwer 1996): treats the zero-point field as a real classical random field. **Status honestly stated: minority, and partially falsified.** SED reproduces the harmonic oscillator, blackbody spectrum, and Casimir effect, but has never successfully reproduced the hydrogen spectrum, and fails for nonlinear systems and for genuinely entangled states. It is not a live competitor to QED; it is a source of intuitions.

---

## (ii) Source Table with Relevance Mapping

Citation counts: INSPIRE-HEP, 2026-08-22. All verified in-session unless noted.

### Core vacuum theory and the CC problem

| # | Source | ID | Cites | Relevance to PIF |
|---|---|---|---|---|
| 1 | Weinberg, "The Cosmological Constant Problem," *Rev. Mod. Phys.* 61, 1 (1989). DOI 10.1103/RevModPhys.61.1 | - | **7,478** | **C8, C6.** The canonical statement of the problem PIF must address. Consensus framing. |
| 2 | Weinberg, "Anthropic Bound on the Cosmological Constant," *PRL* 59, 2607 (1987) | - | 1,159 | **C1, C8.** The only pre-measurement prediction of Λ's magnitude; observer-indexed. PIF should treat this as its nearest rival, not its ally. |
| 3 | Martin, "Everything You Always Wanted To Know About The Cosmological Constant Problem (But Were Afraid To Ask)," *C. R. Physique* 13, 566 (2012) | arXiv:1205.3365 | **999** | **C8.** Definitive technical review. Shows the 10^122 figure is a regularization artifact and the real problem is radiative instability. Essential. |
| 4 | Padilla, "Lectures on the Cosmological Constant Problem" (2015) | arXiv:1502.05296 | 324 | **C8.** Best pedagogical treatment of *why* the problem survives clever regularization. |
| 5 | Rugh & Zinkernagel, "The Quantum Vacuum and the Cosmological Constant Problem," *Stud. Hist. Phil. Sci. B* 33, 663 (2002) | hep-th/0012253 | 156 | **C8, C1.** Philosophy-of-physics analysis of what "vacuum" even denotes. Closest existing literature to PIF's ontological move. |
| 6 | Bianchi & Rovelli, "Why all these prejudices against a constant?" (2010) | arXiv:1002.3966 | 134 | **C8.** Minority position. Λ is a constant of nature, not a computed quantity. Structurally the same reframing PIF proposes. |
| 7 | Kaloper & Padilla, "Sequestering the Standard Model Vacuum Energy," *PRL* 112, 091304 (2014) | arXiv:1309.6562 | 183 | **C8.** Existence proof that vacuum energy can be removed from the gravitational source by a *global* constraint. Formalism PIF can borrow. |
| 8 | Wang, Zhu & Unruh, *PRD* 95, 103504 (2017) | arXiv:1703.00543 | 95 | **C8, C3, C6.** Vacuum energy is huge but wildly fluctuating; only the net rate is observed. Nearest existing formalism to "baseline operation-rate." Contested (see *PRD* 97, 068301/068302). |
| 9 | Mainland & Mulligan, "The contribution of the quantum vacuum to the cosmological constant is zero" (2020) | arXiv:2005.07017 | low | **C8.** Minority. `[NOT PEER-REVIEWED AT TIME OF CHECK]` |

### Casimir and vacuum-fluctuation experiments

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 10 | Lamoreaux, "Demonstration of the Casimir force in the 0.6 to 6 μm range," *PRL* 78, 5 (1997) | - | **1,271** | **C8.** First modern precision measurement. |
| 11 | Mohideen & Roy, "Precision measurement of the Casimir force from 0.1 to 0.9 μm," *PRL* 81, 4549 (1998) | physics/9805038 | 879 | **C8.** ~1% agreement (idealized). |
| 12 | Harris, Chen & Mohideen, *PRA* 62, 052109 (2000) | quant-ph/0005088 | 279 | **C8.** Gold surfaces, real-metal corrections. |
| 13 | **Jaffe, "The Casimir effect and the quantum vacuum," *PRD* 72, 021301(R) (2005)** | hep-th/0503158 | **281** | **C8. HIGHEST-VALUE SOURCE IN THIS SECTION FOR PIF.** Casimir forces derivable with no reference to zero-point energy; force vanishes as α → 0. Undercuts the standard "the vacuum is obviously full of energy" reply to substrate ontologies. |
| 14 | Wilson et al., "Observation of the dynamical Casimir effect in a superconducting circuit," *Nature* 479, 376 (2011) | arXiv:1105.4714 | **708** | **C2, C6.** Real photons produced by a *time-varying boundary condition* on the vacuum. Directly relevant to light-as-future-cusp and to c-as-operation-rate. |
| 15 | ATLAS, "Observation of light-by-light scattering in ultraperipheral Pb+Pb collisions," *PRL* 123, 052001 (2019) | arXiv:1904.03536 | 268 | **C2.** 8.2σ. The vacuum is a nonlinear optical medium. |
| 16 | Bordag et al. / recent precision Casimir review, *Physics* (MDPI) 6(2), 55 (2024) | - | - | **C8.** `[VERIFIED AS EXISTING VIA WEBSEARCH; full bibliographic detail and author list not confirmed in-session.]` |

### Higgs vacuum

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 17 | Degrassi et al., "Higgs mass and vacuum stability in the Standard Model at NNLO," *JHEP* 08, 098 (2012) | arXiv:1205.6497 | **1,909** | **C8.** First complete NNLO analysis. Instability scale μ_I ~ 10^10 GeV. |
| 18 | Buttazzo et al., "Investigating the near-criticality of the Higgs boson," *JHEP* 12, 089 (2013) | arXiv:1307.3536 | **1,624** | **C8.** The measured Higgs and top masses sit almost exactly on the stability/metastability boundary. Unexplained. |
| 19 | ATLAS, *Phys. Lett. B* 716, 1 (2012) | arXiv:1207.7214 | 17,608 | **C8.** Higgs discovery. |
| 20 | CMS, *Phys. Lett. B* 716, 30 (2012) | arXiv:1207.7235 | 16,993 | **C8.** Higgs discovery. |

### Superfluid vacuum, analogue gravity, emergent gravity

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 21 | **Volovik, *The Universe in a Helium Droplet*, Oxford Univ. Press (2003; pbk 2009), ISBN 9780199564842** | - | - | **C8, C6, C1. HIGHEST-VALUE SOURCE FOR COMMITMENT 8.** Worked example of a substrate whose excitations perceive an emergent Lorentzian chart the substrate itself does not possess. |
| 22 | Volovik, "Vacuum energy: quantum hydrodynamics vs quantum gravity," *JETP Lett.* 82, 319 (2005) | gr-qc/0505104 | - | **C8. The key formal result:** a self-sustained equilibrium quantum liquid has *exactly zero* vacuum energy with no fine-tuning; Λ measures only departure from equilibrium. |
| 23 | Barceló, Liberati & Visser, "Analogue Gravity," *Living Rev. Rel.* 8:12 (2005) | gr-qc/0505065 | **1,500** | **C1, C6, C8.** The mature general framework for substrate-vs-chart. >1,000 refs. |
| 24 | Sudarshan, Sinha & Sivaram, "The Superfluid Vacuum State, Time Varying Cosmological Constant and Nonsingular Cosmological Models," *Found. Phys.* 6, 717 (1976). DOI 10.1007/BF00708950 | - | **18** | **C8, C3.** Direct historical precedent for substrate + time-varying Λ. Cite honestly: near-zero influence. |
| 25 | Sakharov, "Vacuum quantum fluctuations in curved space and the theory of gravitation," *Sov. Phys. Dokl.* 12, 1040 (1968) | - | 1,005 | **C2.** Induced gravity. Gravity *from* the vacuum. |
| 26 | Jacobson, "Thermodynamics of spacetime: the Einstein equation of state," *PRL* 75, 1260 (1995) | gr-qc/9504004 | **2,497** | **C2, C4, C8.** GR as an equation of state. If gravity is thermodynamics, the vacuum-energy question is misposed. |
| 27 | Padmanabhan, "Thermodynamical Aspects of Gravity: New Insights," *Rept. Prog. Phys.* 73, 046901 (2010) | arXiv:0911.5004 | **986** | **C2, C4.** Comprehensive emergent-gravity review. |
| 28 | Padmanabhan, "The Atoms of Space, Gravity and the Cosmological Constant," *IJMPD* 25, 1630020 (2016) | arXiv:1603.08658 | 52 | **C8, C4.** Λ as an integration constant; field equations from maximizing density of states. |
| 29 | Verlinde, "On the Origin of Gravity and the Laws of Newton," *JHEP* 04, 029 (2011) | arXiv:1001.0785 | **1,354** | **C2, C4.** Entropic gravity. |
| 30 | Verlinde, "Emergent Gravity and the Dark Universe," *SciPost Phys.* 2, 016 (2017) | arXiv:1611.02269 | 508 | **C2, C7, C8.** Ties dark-sector phenomenology to positive Λ and de Sitter. |
| 31 | Brouwer et al., "First test of Verlinde's theory of Emergent Gravity using Weak Gravitational Lensing," *MNRAS* 466, 2547 (2017) | arXiv:1612.03034 | 78 | **C2.** Empirical test. Mixed literature verdict overall. |

### Vacuum entanglement, observer-dependence

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 32 | **Unruh, "Notes on black hole evaporation," *PRD* 14, 870 (1976)** | - | **5,036** | **C1, C3, C6. HIGHEST-VALUE SOURCE FOR COMMITMENT 1.** The particle content of the vacuum is *observer-dependent*: an accelerated locus registers the Minkowski vacuum as a thermal bath at T = ħa/(2πck_B). Mainstream physics already says what is "in" the vacuum depends on the state of the perceiving locus. |
| 33 | Bombelli, Koul, Lee & Sorkin, "A Quantum Source of Entropy for Black Holes," *PRD* 34, 373 (1986) | - | **1,591** | **C5, C8.** Vacuum entanglement entropy, area law. |
| 34 | Srednicki, "Entropy and Area," *PRL* 71, 666 (1993) | hep-th/9303048 | **1,969** | **C5, C8.** Independent derivation of the area law. |
| 35 | Van Raamsdonk, "Building up spacetime with quantum entanglement," *Gen. Rel. Grav.* 42, 2323 (2010) | arXiv:1005.3035 | **1,322** | **C5, C8.** Geometry emerges from entanglement structure. Gravity Research Foundation first prize 2010. |
| 36 | Maldacena & Susskind, "Cool horizons for entangled black holes," *Fortsch. Phys.* 61, 781 (2013) | arXiv:1306.0533 | **1,613** | **C5, C1.** ER = EPR. Mutual relation *is* geometric connection. |
| 37 | Reeh & Schlieder, *Nuovo Cimento* 22, 1051 (1961) | - | - | **C5, C8.** Vacuum is cyclic and separating for every local algebra. `[Verified by textbook standing only; not confirmed against a database in-session.]` |

### Aether-adjacent

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 38 | Bohm, *Phys. Rev.* 85, 166 and 85, 180 (1952) | - | 2,826 / 1,242 | **C1, C6.** Pilot wave. Explicitly requires a preferred foliation - the same structure a substrate needs. |
| 39 | de la Peña & Cetto, *The Quantum Dice: An Introduction to Stochastic Electrodynamics*, Kluwer (1996) | - | - | **C8.** Real-zero-point-field program. Minority and partially falsified (see §9.6). |
| 40 | Boyer, "Connecting blackbody radiation and zero-point radiation within classical physics" (2002) | physics/0206033 | - | **C8.** `[Verified as existing on arXiv; citation count not retrieved.]` |

### Constraints PIF must survive

| # | Source | ID | Cites | Relevance |
|---|---|---|---|---|
| 41 | **Nagel et al., "Direct Terrestrial Test of Lorentz Symmetry in Electrodynamics to 10^-18," *Nature Commun.* 6, 8174 (2015)** | arXiv:1412.6954 | 79 | **C6. THE HARDEST CONSTRAINT ON PIF IN THIS SECTION.** |
| 42 | Mattingly, "Modern Tests of Lorentz Invariance," *Living Rev. Rel.* 8:5 (2005) | gr-qc/0502097 | **1,059** | **C6.** Comprehensive constraint catalogue across the SME. |
| 43 | DESI Collaboration, "DESI DR2 results II: BAO and cosmological constraints," *PRD* 112 (2025) | arXiv:2503.14738 | **1,626** | **C8, C3, C7.** Λ may not be constant: 2.8-4.2σ against w = -1. |
| 44 | Perivolaropoulos & Skara, "Challenges for ΛCDM: An update," *New Astron. Rev.* 95, 101659 (2022) | arXiv:2105.05208 | **1,249** | **C7, C8.** Catalogue of ΛCDM tensions, including scale-dependent ones. |

---

## (iii) Alignment with the Framework

**A1. "The vacuum is a state with structure, not an absence" is consensus physics.** PIF's substrate ontology does not have to argue against a picture of empty space. It has to argue against a picture of *structured* space. The dialectical situation is far better than a substrate theorist might expect. `[C8]`

**A2. The Unruh effect is the strongest existing mainstream support for commitment 1.** Standard QFT already holds that the particle content of the vacuum is indexed to the perceiving locus's worldline. Two loci in the same global field state, in different states of motion, register genuinely different contents. This is not an interpretive gloss; it is a derivation, cited 5,036 times, and it is the closest thing in physics to "perception is an operation a locus performs on the substrate that generates its own local chart." **PIF should lead with this.** `[C1, C3, C6]`

**A3. Volovik's zero-vacuum-energy theorem is the best available formalism for commitment 8.** The result that a self-sustained equilibrium quantum liquid has *exactly* zero vacuum energy, forced by thermodynamics rather than by tuning, is precisely the structure PIF needs: the baseline is unobservable in principle, and only *departures* from baseline register in the chart. Volovik derived this in a system with a fully known microscopic Hamiltonian, which means it is not hand-waving. `[C8, C6]`

**A4. Analogue gravity is a rigorous, mainstream, 1,500-citation demonstration of the substrate/chart distinction.** In ³He-A the quasiparticle's Lorentz invariance, gauge symmetry, and effective metric are all *emergent*, none present in the substrate Hamiltonian. This is exactly commitment 8's "finite local chart of an unbounded substrate," realized concretely and tested in a laboratory. `[C8, C1]`

**A5. Jacobson and Padmanabhan make "asking QFT for the vacuum's energy" a plausible category error.** If the Einstein equation is an equation of state, then vacuum energy density is the wrong variable, in the way that "the energy of the molecules" is the wrong variable for deriving a fluid's pressure from first principles. PIF's reframing of Λ as an operation-rate baseline rather than a field expectation value is the same *kind* of move, made by people with 2,497 and 986 citations respectively. `[C2, C4, C8]`

**A6. Jaffe removes the strongest "obvious" objection.** The standard first response to any substrate theory is "the Casimir effect proves the vacuum has energy." Jaffe, in *Physical Review D*, shows it does not. `[C8]`

**A7. ER = EPR and Van Raamsdonk support commitment 5.** If geometric connection between regions *is* entanglement between them, then "events are constituted by mutual-inversion operations between loci" has a formal analogue: relation is not a property of pre-existing geometry, relation *generates* geometry. `[C5]`

**A8. The dynamical Casimir effect is an existence proof that changing the boundary conditions on the vacuum in *time* produces light.** This is suggestive for commitment 2 (light as future-cusp, matter as light-become-past) in a way that PIF should develop, cautiously: real photons emerged from a time-modulated vacuum, with a verified quantum signature. `[C2, C6]`

**A9. DESI 2024-2026 has reopened the question of whether Λ is constant.** A framework in which the vacuum term is an operation-rate that can in principle drift is now less exotic than it was in 2020. `[C3, C7, C8]`

---

## (iv) Tensions with the Framework

Stated as strongly as an informed critic would state them.

**T1. Lorentz invariance is the killing constraint, and it is measured to 10^-18.** Every substrate/medium ontology in history has predicted a preferred frame. Nagel et al. 2015 bound photon-sector Lorentz violation at 10^-18; Mattingly's review catalogues equally severe bounds across the SME. Volovik is admirably candid about this: Lorentz invariance in ³He-A is *emergent and approximate*, and breaks down at the liquid's own "Planck scale." **PIF inherits this problem in full.** If c is the operation-rate of a substrate, PIF owes an explicit mechanism for why the operation-rate is isotropic to one part in 10^18 in every frame, and it owes a *number*: at what scale does the isotropy fail? Silence here is fatal; a number here is a genuine falsifiable prediction. `[C6]`

**T2. The 33-orders-of-magnitude version of the CC problem cannot be dissolved by ontology alone.** Reframing vacuum energy as an operation-rate baseline may explain why the *absolute* value is unobservable. It does not explain why the *shifts* are unobservable. The electroweak phase transition genuinely changed the vacuum, by ~10^8 GeV⁴. The QCD transition genuinely changed it. Bianchi and Rovelli, who are otherwise PIF's closest allies here, explicitly concede that **a shift in vacuum energy does gravitate.** PIF must say what happens to those shifts. Kaloper-Padilla sequestering had to introduce global constraint variables to achieve this, and it was hard. `[C8]`

**T3. "Perception-indexed vacuum content" is already fully accounted for by Bogoliubov transformations.** The Unruh effect supports PIF's *intuition* but not its *necessity*: standard QFT derives observer-dependent particle content from the ordinary machinery of mode decomposition in different coordinate systems. A critic will say PIF adds ontological weight without adding predictive content. PIF must identify a case where the inversion operation gives a *different* answer from the Bogoliubov transformation. `[C1]`

**T4. Emergent-gravity programs are empirically wobbly.** Verlinde 2017 succeeded on weak lensing (Brouwer et al.) but has contrasting results on early-type galaxies, dwarf spheroidals, clusters, and Solar System perihelia, and faces structural criticism from Milgrom and Sanders. Aligning PIF with entropic gravity imports those liabilities. Jacobson 1995 and analogue gravity are the safer anchors: they are formal results, not phenomenological fits. `[C2, C4]`

**T5. Stochastic electrodynamics is a cautionary tale, not a precedent.** SED is the most serious historical attempt to treat the zero-point field as a real classical substrate. It reproduces the harmonic oscillator, blackbody, and Casimir results, and then fails: no hydrogen spectrum, no nonlinear systems, no entanglement. PIF should study *why* SED failed before adopting any of its intuitions. `[C8]`

**T6. The "120 orders of magnitude" is partly a strawman, and using it uncritically will cost credibility.** Martin (999 cites) shows the naive number comes from a non-covariant cutoff. If PIF advertises "we solve the 10^120 problem," specialists will immediately discount the framework. The problem PIF must actually claim is **radiative stability**: why does the vacuum term stay at 2.2 meV order by order and across phase transitions? `[C8]`

**T7. Commitment 7 (scale-time coupling) has no vacuum-structure support and one apparent conflict.** The vacuum entanglement area law and the Reeh-Schlieder theorem are both scale-*symmetric* statements. Nothing in the vacuum literature suggests smaller scales are systematically more future-ward. If PIF wants scale-time coupling, the vacuum sector is not where the evidence is; it will need to come from Section 7 material or from a new prediction. `[C7]`

**T8. Unimodular gravity does PIF's Λ move with zero new ontology.** In unimodular gravity, and in Padmanabhan's construction, Λ is an integration constant and the absolute vacuum energy simply drops out of the field equations. This achieves "the baseline does not gravitate, only departures do" using nothing but a determinant constraint on the metric. **PIF must state explicitly what it buys that unimodular gravity does not.** This is the sharpest single question a referee will ask about Section 9. `[C8]`

---

## (v) Open Questions

**Open in the field (where PIF has room to operate):**

1. **Does vacuum energy gravitate at all, and if so, which part?** No experimental test has ever directly measured the gravitational effect of zero-point energy. Martin (2012) surveys attempts to constrain it via universality-of-free-fall experiments. This is a genuine empirical gap. A framework that says "the baseline does not couple, the departures do" is making a testable claim, and the test does not currently exist.
2. **Why is the Higgs vacuum near-critical?** The measured Higgs and top masses put the electroweak vacuum almost exactly on the metastability boundary at μ_I ~ 10^10 GeV. No accepted explanation (Degrassi 2012; Buttazzo 2013). Any framework that predicts near-criticality as a structural consequence rather than a coincidence would score heavily.
3. **Is Λ actually constant?** DESI DR2 disfavours w = -1 at 2.8-4.2σ. Not yet 5σ, and the DES-SN5YR catalogue is under scrutiny. **This is the single highest-leverage near-term test for PIF.** A substrate-operation-rate account naturally accommodates drift; ΛCDM does not.
4. **Why the coincidence?** ρ_Λ ≈ 2.2 ρ_matter now, in a universe where the ratio scales as a³. Only the anthropic bound (Weinberg 1987) addresses this, and unsatisfyingly.
5. **What are the microscopic degrees of freedom whose entanglement is spacetime?** Van Raamsdonk and ER=EPR say geometry is entanglement, but of *what*? The programs are formulated in AdS, and our universe is de Sitter. This is a well-known and unresolved gap.
6. **At what scale does emergent Lorentz invariance fail?** In analogue systems it fails at the substrate's own microscopic scale. In our universe, no failure has been seen to 10^-18. This is the number PIF should be trying to predict.

**Open for PIF specifically (must be answered):**

7. **What is the isotropy mechanism?** (T1) What makes the operation-rate frame-independent to 10^-18, and where does that break?
8. **What happens to vacuum-energy shifts across phase transitions?** (T2)
9. **What does the inversion operation predict that a Bogoliubov transformation does not?** (T3)
10. **What does PIF buy over unimodular gravity?** (T8)
11. **What is "darkness" formally?** If the substrate between perceptual events is unbounded, what distinguishes PIF's substrate from the QFT vacuum state `|0>` plus a relabelling? The most defensible answer available from this literature: **the QFT vacuum is defined relative to a mode decomposition, which is chart-relative (Unruh), so `|0>` is already a chart-object, not a substrate-object.** That argument is available and PIF should make it, because it is correct and it is the only version of the claim that survives contact with a specialist.

---

## (vi) SECTION-SPECIFIC DELIVERABLE

### (a) What is the current best account of vacuum structure?

**There isn't one account. There are three, they disagree, and the disagreement is the finding.**

1. **The operational account [CONSENSUS, secure].** The vacuum is the lowest-energy state of the interacting quantum fields. It is characterized entirely by its correlation functions. It has an area-law entanglement entropy, it is cyclic for every local algebra (Reeh-Schlieder), it responds nonlinearly to strong fields (ATLAS light-by-light), it produces real quanta under time-dependent boundary conditions (Wilson et al.), and its particle content is observer-dependent (Unruh). **Every one of these is well-tested. None of them says the vacuum is a substance.**

2. **The energetic account [POPULAR, and weaker than its popularity suggests].** The vacuum contains a real zero-point energy density from summing ħω/2 over modes. This is what textbooks say and what fails by 33 to 123 orders of magnitude when weighed. Jaffe (2005) showed the Casimir evidence does not require it; Martin (2012) showed the big number is a regularization artifact; Bianchi & Rovelli (2010) argued the whole demand is a category error.

3. **The emergent/substrate account [MINORITY, but formally mature].** The vacuum is a state of some underlying medium whose excitations perceive an effective Lorentzian geometry the medium does not itself have. Volovik's ³He-A is the worked example. Barceló-Liberati-Visser is the general framework. Jacobson, Padmanabhan, Verlinde, Van Raamsdonk and Maldacena-Susskind are the gravity-side counterparts, arriving from thermodynamics and from entanglement rather than from condensed matter.

**Bottom line: the field's *secure* knowledge about the vacuum is knowledge about its correlation and response structure. Its *insecure* knowledge is everything about the vacuum's energetic content. PIF should build on the first and attack only the second.**

### (b) Where are the open questions the framework could naturally address?

Ranked by leverage:

| Rank | Question | Why PIF has natural traction | What PIF must produce |
|---|---|---|---|
| 1 | **Is Λ drifting?** (DESI, 2.8-4.2σ) | An operation-rate has no reason to be exactly constant; a fundamental constant of the Lagrangian does | A predicted w(z), or a predicted drift rate, before DESI reaches 5σ |
| 2 | **Why is the baseline unobservable?** | C8: the chart registers departures from baseline, not the baseline | A derivation, not an assertion. Volovik's thermodynamic identity is the template |
| 3 | **Why is the vacuum's content observer-dependent?** | C1: this is literally what perception-as-inversion asserts | A case where inversion ≠ Bogoliubov |
| 4 | **Why the coincidence ρ_Λ ~ ρ_m now?** | C1 + C8: "now" is chart-indexed in PIF, so a chart-indexed coincidence is expected rather than surprising | A version of this that is not merely anthropic |
| 5 | **Higgs near-criticality** | C4: coherence emerges at the boundary of order | Honest assessment: PIF currently has no mechanism here. Listed as a target, not a claim |

### (c) The 120-orders-of-magnitude problem from a substrate-operation perspective

**First, get the problem right.** As established in §9.4 and T6: the "120 orders" figure is soft. Do not lead with it. The hard version is a graded ladder that survives every attempt to regularize it away, and its most robust rung uses only the electron mass:

> Cut off at m_e, the least controversial scale in physics. Predicted ρ_vac / observed ρ_Λ ≈ **10^33**.
> And the deeper problem is not the size but the **radiative instability**: the bare value must be retuned at every loop order and after every phase transition, to hold 2.2 meV.

**Now the reframing, stated precisely.**

If vacuum energy is not "the energy density of a field residing in spacetime" but rather **the baseline rate at which the substrate performs its operation**, then three things change structurally.

**1. The question changes from a *magnitude* question to a *reference-level* question.**
Standard formulation: "compute Σ ħω/2, explain why it equals 2.55 × 10^-47 GeV⁴." That computation has never worked and there is a decent argument (Martin) that it is not even well-posed covariantly.
Substrate formulation: "the operation-rate has no absolute zero available to an internal observer, because the observer's own clock is constituted by that same operation." On this reading Λ_observed is not a magnitude at all. **It is a residual: the difference between the local operation-rate at the observing locus and the substrate's global baseline.** The number 10^-123 is then not a suppression factor requiring 123 decimal places of cancellation; it is the *ratio of a residual to a scale that never appears in any observable in the first place.*

**This move is not novel and PIF gains credibility, not loses it, by saying so.** It is structurally identical to:
- Unimodular gravity, where Λ is an integration constant and the absolute vacuum level drops out of the field equations;
- Padmanabhan (1603.08658), where the field equations are invariant under `L_matter → L_matter + constant`, so Λ enters as an integration constant;
- Kaloper-Padilla sequestering (1309.6562), where a global constraint removes the Standard Model vacuum energy from the gravitational source, radiatively stably;
- **Volovik (gr-qc/0505104), which is the cleanest analogue and the one PIF should adopt as its formal template:** a self-sustained equilibrium quantum liquid at T = 0 with no external pressure has *exactly zero* vacuum energy, forced by the Gibbs-Duhem identity, with no tuning. Λ is nonzero only to the extent the system departs from equilibrium.

Volovik's result is the existence proof that "baseline operation-rate is unobservable and only departures register" is a *derivable* statement in a system with a fully known microscopic Hamiltonian, not a philosophical dodge. **If PIF writes down nothing else from this section, it should write down Volovik's identity and ask what plays the role of the Gibbs-Duhem relation for the substrate.**

**2. The 10^123 discrepancy becomes a statement about the chart's resolution, not about physics failing.**
On the substrate reading, M_Pl⁴ is not a prediction that was wrong by 123 orders. It is the substrate's own operation scale, and the chart cannot register it *by construction*, because the chart's finest temporal grain is set by the same operation. The chart is a finite map (C8); the substrate scale is the map's grid spacing; asking the map to display its own grid spacing as a quantity is the category error. What the chart *can* register is the residual, and that residual is Λ.
**This is the strongest form of PIF's claim here, and it is also where the danger lies:** it is unfalsifiable as stated. It becomes physics only when it produces a relation. See point 4.

**3. Wang-Zhu-Unruh is the nearest existing quantitative attempt, and PIF should study it closely including its failure modes.**
They take the huge vacuum energy seriously, let it gravitate, and find that because it fluctuates wildly in space and time, the spacetime it produces oscillates violently at microscopic scales while the *net macroscopic expansion rate* is small and approaches zero as the cutoff goes to infinity. This is precisely a "the baseline operation is enormous but only its net residual is chart-visible" result, obtained inside standard GR + QFT. It is contested on cutoff-scheme grounds (Mazzitelli & Trombetta, *PRD* 97, 068301; reply 068302). PIF should cite it as a proof-of-concept and cite the objection alongside it.

**4. What the reframing must produce to be physics rather than rhetoric.**

The reframing is *cheap* until it produces at least one of these. Listed in order of increasing value:

- **(minimum)** An account of why *shifts* in vacuum energy (electroweak: ~10^8 GeV⁴; QCD: ~10^-2 GeV⁴) do not appear in Λ. This is T2 and it is not optional. Bianchi and Rovelli, from the friendliest possible position, concede that shifts gravitate. Sequestering needed global variables to handle this. **PIF needs an answer here or Section 9 does not stand.**
- **(better)** A relation of the form `Λ = f(H_0, c, ħ, G)` or `Λ = f(substrate operation rate, chart scale)` that produces 2.2 meV without a fitted parameter. Padmanabhan's CosMIn and Verlinde's `a_0 ~ cH_0/6` are the existing attempts of this type; both are contested but both are *real predictions*, which is what makes them respectable.
- **(best)** A prediction of **drift**: a specific w(z) or dΛ/dt. DESI DR2 currently prefers `w_0 > -1, w_a < 0` (weakening dark energy today, phantom crossing in the past) at 2.8-4.2σ. **If PIF can derive that signature from a decaying or relaxing substrate operation-rate, and derive it before the significance reaches 5σ, that is the single most valuable falsifiable output available to the framework in this entire section.** It is also symmetric: if DESI's preference evaporates back to w = -1, a drift-predicting PIF is falsified. That symmetry is exactly what the framework needs to demonstrate.

**5. Honest summary of where the reframing stands.**

The substrate-operation reframing of the cosmological constant is **structurally sound, not novel, and currently unquantified.**
- Sound, because four independent mainstream programs (unimodular, Padmanabhan, sequestering, Volovik) make the same structural move, and one of them (Volovik) derives it rigorously in a system with a known Hamiltonian.
- Not novel, and PIF should say so explicitly rather than be told so by a referee.
- Unquantified, because it does not yet produce 2.2 meV, does not yet handle phase-transition shifts, and does not yet predict a drift rate.

The reframing's real contribution, if it has one, is not to the cosmological constant problem at all. **It is that PIF supplies a reason *why* the "Λ is an integration constant" move should be true, which unimodular gravity does not.** In unimodular gravity, the absolute vacuum level drops out because of a determinant constraint imposed by hand. In PIF, it would drop out because an observer internal to the operation cannot register the operation's own baseline. That is a *derivation* of a constraint that the mainstream currently *postulates*. Making that argument rigorous, and connecting it to Volovik's thermodynamic identity, is the highest-value work available in this section.

---

## Appendix: Explicit Negative Results

Recorded per the anti-hallucination protocol.

- **No arXiv-era Sinha-Sivaram superfluid-vacuum paper exists.** Searched INSPIRE (`a Sivaram`) and arXiv API. The real precedent is the 1976 *Foundations of Physics* paper (source #24), which is pre-arXiv, verified by DOI, and has 18 citations. Sivaram's arXiv-era vacuum work (0912.3049, 0710.4993, 1205.4624) concerns Mach's principle and dark energy, not superfluid vacuum. **Do not cite a "Sinha & Sivaram superfluid vacuum arXiv paper" - it does not exist.**
- **No 2024-2026 comprehensive cosmological constant review** was located via INSPIRE title/date queries. Martin 2012 remains the standard technical review, 14 years on. Padilla 2015 is the standard lecture treatment.
- **Semantic Scholar API returned HTTP 429** and provided no data. All citation counts here are INSPIRE-HEP.
- **WebSearch budget (200 calls) was exhausted** partway through the assignment. Remaining verification was done via the INSPIRE and arXiv REST APIs, which is a stricter standard, not a looser one, for the bibliographic claims.
- **Sources #16, #37, #40 are partially verified** and are flagged inline. Source #16 (2024 MDPI precision-Casimir review) was confirmed to exist but its full author list was not retrieved.
- **Reeh-Schlieder (#37)** is asserted on textbook standing (Haag, *Local Quantum Physics*) rather than in-session database verification. The theorem itself is not in doubt; the specific 1961 *Nuovo Cimento* pagination was not independently confirmed here.
