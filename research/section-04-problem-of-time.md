# Section 4: The Problem of Time in Quantum Gravity
## Timeless-Universe Programs and the Perception-Inversion Framework

**Document:** section-04-problem-of-time.md
**Version:** v1.0
**Date:** 08-22-2026
**Scope:** Executes the approved Supplement ("Timeless Universe Programs and the Perception-Inversion Framework"), which supersedes and extends the master brief's shorter Section 4 spec. All base-spec search targets are covered; supplement deliverables 5.1 through 5.5 are produced in full.

---

## 0. Method Note, Tool Substitution, and Epistemic Stance

**Tool substitution (required disclosure).** alphaXiv, Elicit, Consensus, and Scholar Gateway were not available for this pass. All retrieval was done with WebSearch and WebFetch, supplemented by direct queries to the Semantic Scholar Graph API (`api.semanticscholar.org/graph/v1`) for citation counts and DOI/arXiv cross-identification. Consequences:

- Citation counts are Semantic Scholar counts as of 2026-08-22, not Web of Science or Scopus. Semantic Scholar undercounts records that are split across preprint and journal entries. **Confirmed instance:** the S2 record for Jacques et al. 2007 (`10.1126/science.1136303`) returns `citationCount: 3`, which is a record-splitting artifact, not a real figure. Treat individual counts as order-of-magnitude signals only.
- The WebSearch budget for this session was exhausted (200/200) before two planned queries could run: (a) a direct query on Nagel et al. 2015 in *Nature Communications*, and (b) a query on CPT and T-violation precision bounds. Item (a) was recovered by WebFetch against the arXiv abstract and is fully verified. Item (b) was partially recovered via the Kostelecký-Russell *Data Tables*; the specific antihydrogen and neutral-kaon numbers are therefore marked `[UNVERIFIED - NOT RETRIEVED THIS PASS]` in §4.9 rather than quoted from memory.
- Three citation-count lookups returned HTTP 429 (rate limit) and are marked `[COUNT NOT RETRIEVED]`.

**Epistemic stance.** Sources are evaluated on argumentative and empirical merit. Consensus positions are labelled as consensus, minority positions as minority. Where a claim is contested, both sides are stated at their strongest. No judgment is offered on whether PIF is "correct"; the task is mapping alignment, divergence, empirical anchors, and productive formalisms.

**Terminology.** "PIF" = Perception-Inversion Framework. "C1" through "C8" refer to the eight core commitments as numbered in the brief. "PW" = Page-Wootters. "WDW" = Wheeler-DeWitt. "QRF" = quantum reference frame. "RQM" = relational quantum mechanics. "TTH" = thermal time hypothesis.

**Standard subsections.** The master brief's standard (i)-(v) subsections are rendered here as §4.10: (i) landscape, (ii) alignment, (iii) divergence, (iv) empirical anchors, (v) productive formalisms. If the master brief's (i)-(v) labels differ in wording, the content mapping should be trivial; flag if not.

---

## 1. Executive Summary

Six findings drive everything below.

**Finding 1. The problem of time is real, unsolved at the level of consensus, and its canonical statement is 30+ years old and still the reference point.** Isham 1993 (arXiv:gr-qc/9210011, 984 citations) and Kuchař 1992 remain the standard taxonomies; Anderson 2012 (arXiv:1009.2157) is the modern comprehensive update and explicitly organizes strategies as (I) time before quantization, (II) time after quantization, (III) timeless strategies. PIF is a type-III proposal with a type-I flavour, which is an unusual and potentially productive hybrid position.

**Finding 2. Page-Wootters is no longer a fringe curiosity; it is a technically mature programme with a proof of equivalence to two other formulations.** Höhn, Smith, and Lock's "trinity" result (arXiv:1912.00033; Phys. Rev. D 104, 066001 (2021); 184 citations) shows PW conditional probabilities, relational Dirac observables in clock-neutral Dirac quantization, and the relational Heisenberg picture are three faces of one dynamics. This matters enormously for PIF: it means a PIF-to-PW bridge automatically buys a bridge to Dirac observables and to the QRF programme.

**Finding 3. Kuchař's objections to PW have been answered, and the answers are constructive rather than merely defensive.** Gambini, Porto, Pullin, and Torterolo (Phys. Rev. D 79, 041501(R) (2009), 107 citations) answered the objections by rebuilding PW entirely in terms of Dirac observables. Höhn-Smith-Lock answered the propagator objection without approximation, ideal clocks, or ancillas. Marletto and Vedral (Phys. Rev. D 95, 043510 (2017), 84 citations) gave an ambiguity-free reformulation. The remaining live critique is interpretational, not technical: Adlam (*Found. Phys.* 52, 2022) argues the operational content of PW and QRF only appears in the large-reference-system limit.

**Finding 4. Wheeler's participatory universe is empirically anchored but formally undeveloped, and this is exactly the gap PIF is proposing to fill.** The delayed-choice programme is now overwhelmingly confirmed experimentally (Jacques 2007 photons; Manning 2015 single atom; Kim 1999 delayed-choice quantum eraser, 517 citations; plus atom-memory and nanophotonic-chip realizations through 2021 and a 2025 quantum-memory proposal). But the *formal* content of "the past is not really the past until registered" remains gestural. The most formalized descendant is QBism/participatory realism (Fuchs 2016, arXiv:1601.04360), which is deliberately anti-geometric about the agent. **Nobody has given the observer geometric interior structure.** That is PIF's distinctive move and, on the evidence gathered, it is genuinely unattempted rather than attempted-and-abandoned.

**Finding 5. One PIF commitment is in direct formal contradiction with the nearest-looking ally.** Barbour's shape dynamics obtains its relational configuration space by quotienting out translations, rotations, **and scalings**. Scale is deliberately eliminated. PIF's C7 (scale-time coupling) requires scale to be physically load-bearing and coupled to temporal phase. These cannot both hold. Barbour is therefore *not* the nearest ally despite surface resemblance; he is a nearest ally on C3/C4/C8 and an outright contradiction on C7.

**Finding 6. C6 (observer-dependent c) is the framework's tightest empirical corner and it is tighter than the brief's own target.** The brief asks for c invariance to ~1 part in 10^17. The current best direct terrestrial bound is better than that: Nagel et al., "Direct Terrestrial Test of Lorentz Symmetry in Electrodynamics to 10^-18," *Nature Communications* 6, 8174 (2015), constraining orientation-dependent relative frequency changes Δν/ν to (9.2 ± 10.7) × 10^-19 at 95% confidence, with simultaneous limits on nine boost and rotation anisotropies. PIF must therefore either (a) confine operational-rate variation to loci whose operational structure differs from ours by more than any laboratory apparatus can differ, which risks unfalsifiability, or (b) predict a specific functional form for the variation that vanishes in the relevant SME coefficient basis. Option (b) is the scientifically serious path and is spelled out in §5.4 and §5.5.

---

## 2. Program Maps

### 2.1 The Problem of Time in Quantum Gravity

**Origin and statement.** Quantizing general relativity canonically makes the spatial metric the dynamical variable and turns the Hamiltonian into a *constraint* rather than a generator of evolution. The result is the Wheeler-DeWitt equation, `Ĥψ = 0`: the wavefunction of the universe does not evolve with respect to any external parameter. This is the direct structural contrast with the Schrödinger equation `iℏ ∂ψ/∂t = Ĥψ`. The origin of the pathology is that in GR, time is part of the dynamical metric, so quantizing GR leaves no external clock to evolve against.

**Primary attribution.** The equation is standardly attributed to Bryce DeWitt's 1967 canonical-quantum-gravity papers with Wheeler's conceptual contributions in the late 1960s. `[PARTIALLY VERIFIED]` The 1967 DeWitt *Phys. Rev.* 160, 1113 citation ("Quantum Theory of Gravity. I. The Canonical Theory") is standard in the literature but was not independently retrieved in this pass; every review consulted (Isham, Anderson) treats it as the primary reference.

**Canonical reviews (all verified).**

| Review | Reference | Citations | Note |
|---|---|---|---|
| Kuchař 1992 | "Time and Interpretations of Quantum Gravity," *Proc. 4th Canadian Conf. on GR and Relativistic Astrophysics*, World Scientific, pp. 211-314. Reprinted *Int. J. Mod. Phys. D* 20 (2011) 3-86 | `[COUNT NOT RETRIEVED]` | The source of the standard objections to PW. Reprint in IJMPD confirms continued canonical status 19 years later. |
| Isham 1993 | "Canonical Quantum Gravity and the Problem of Time," arXiv:gr-qc/9210011; NATO Sci. Ser. C 409 (1993) 157; DOI 10.1007/978-94-011-1980-1_6 | 984 | Write-up of NATO Summer School lectures, Salamanca, June 1992. Reviews all major schemes. |
| Anderson 2012 | "The Problem of Time in Quantum Gravity," arXiv:1009.2157 (v3, revised 20 July 2012) | `[COUNT NOT RETRIEVED]` | Modern comprehensive review. Organizes strategies as I/II/III (see below). Comments on LQG, supergravity, string/M-theory from the problem-of-time perspective. |

**Anderson's taxonomy (verified from abstract).** Strategies divide into: **(I) time before quantization** (hidden time, matter time); **(II) time after quantization** (emergent semiclassical time); **(III) timeless strategies of type 1** (naive Schrödinger interpretation, conditional probabilities interpretation, records theories).

**Where PIF sits.** PIF is not cleanly any of these. C3 (time as the sequencing operation intrinsic to perception) is type III: there is no fundamental time. But C6 (c as substrate operation-rate) posits a *fundamental rate*, which is type-I-flavoured (a hidden structure prior to quantization that sets the scale). This hybrid is unusual. Anderson's review does not contain a category for "timeless but with a fundamental rate." That is either a gap PIF fills or a tension PIF must resolve. **This is the single most important structural question for PIF's placement in the existing literature and is not addressed anywhere in the retrieved corpus.**

Also verified in this space: Anderson has a later multi-part programme, "A Local Resolution of the Problem of Time. I. Introduction and Temporal Relationalism," arXiv:1905.06200, which extends the 2012 review.

### 2.2 The Page-Wootters Mechanism

**Primary source (verified).** Don N. Page and William K. Wootters, "Evolution without evolution: Dynamics described by stationary observables," *Phys. Rev. D* **27**, 2885 (15 June 1983). DOI 10.1103/PhysRevD.27.2885. **538 citations.**

**Argument as stated in the paper's own abstract:** because the time parameter in the Schrödinger equation is not observable, energy obeys a superselection rule in the same sense charge does; observables must all commute with the Hamiltonian and hence be stationary; it is therefore consistent with all observations to assume a closed system such as the Universe is in a stationary state; observed dynamical evolution is then described entirely in terms of stationary observables as a dependence on internal clock readings.

**Mechanism.** Partition the universe into clock `C` and rest `R`. The global state `|Ψ⟩` satisfies the constraint (`Ĥ|Ψ⟩ = 0`) and is stationary. Conditioning `R` on a clock-state `|t⟩_C` yields `|ψ_R(t)⟩ ∝ ⟨t|Ψ⟩`, which satisfies a Schrödinger equation in `t`. Time is thereby an artefact of C-R entanglement.

**Kuchař's three objections (verified, from multiple independent secondary sources).** In the 1992 review, Kuchař raised:
1. **Wrong localization probabilities.** For a relativistic particle in Minkowski space, the PW conditional probability for position as a function of Minkowski time differs from the accepted Klein-Gordon probability density.
2. **Violation of the Hamiltonian constraint.** The PW conditional probability applies the Born rule to an effect operator that does not commute with the constraint operator, so the "measurement" throws the physical state out of the physical Hilbert space.
3. **Wrong transition/propagation probabilities.** Two-time conditional probabilities do not reproduce correct propagators.

**Resolutions (all verified).**

- **Gambini, Porto, Pullin, Torterolo (2009).** "Conditional probabilities with Dirac observables and the problem of time in quantum gravity," *Phys. Rev. D* **79**, 041501(R); arXiv:0809.4235. **107 citations.** Combines Rovelli's "evolving constants"/relational Dirac observables with PW, formulating everything in terms of Dirac observables so that no quantity outside the physical Hilbert space is ever physically observed. Works the parameterized-particle example explicitly, including the propagator. Also predicts a fundamental decoherence mechanism (this becomes the "Montevideo interpretation"). This directly answers objections 2 and 3.
- **Marletto and Vedral (2017).** "Evolution without evolution and without ambiguities," *Phys. Rev. D* **95**, 043510; arXiv:1610.04773. **84 citations.** Removes the ambiguity in the conditioning procedure.
- **Höhn, Smith, Lock (2019/2021).** "Trinity of relational quantum dynamics," arXiv:1912.00033; *Phys. Rev. D* **104**, 066001. **184 citations.** Proves equivalence of (1) relational Dirac observables in the clock-neutral Dirac-quantization picture, (2) the PW Schrödinger picture, (3) the relational Heisenberg picture from symmetry reduction, for Hamiltonian-constraint models where the clock Hamiltonian has continuous non-degenerate spectrum. Quantizes relational Dirac observables using **covariant POVMs**, which accommodates non-ideal clocks and resolves the non-monotonicity problem of realistic quantum clocks noted by Unruh and Wald. Explicitly resolves Kuchař's propagator criticism "without invoking approximations, ideal clocks or ancilla systems."
- **Höhn, Smith, Lock (2021), relativistic extension.** "Equivalence of approaches to relational quantum dynamics in relativistic settings," arXiv:2007.00580; *Front. Phys.* 9, 587083. `[COUNT NOT RETRIEVED]` Shows the trinity holds in relativistic settings per frequency superselection sector, and extends to doubly degenerate clock Hamiltonians. This is the answer to objection 1.

**Consensus assessment:** the technical objections are answered. This is now the majority view among researchers working in relational quantum dynamics. It is *not* the majority view of the whole quantum-gravity community, most of which does not work on PW at all.

**Live critique (minority, interpretational, strongest form).** Emily Adlam, "Watching the Clocks: Interpreting the Page-Wootters Formalism and the Internal Quantum Reference Frame Programme," *Found. Phys.* **52**, Issue 5 (2022); arXiv:2203.06755. **15 citations.** Three claims, stated at their strongest: (a) one must adopt an interpretation *before* one can determine whether the "reference frames" invoked are operationally meaningful, and without that, such frames may be unsuitable for defining an equivalence principle; (b) the notion of superposition must take account of how an instantaneous state is embedded in ongoing dynamical evolution, yielding a more nuanced relativity of superposition; (c) **typically the operational content of these approaches appears only in the limit where at least one reference system becomes large.** Adlam offers a "final measurement" approach as a workable single-world realist reading.

Claim (c) is a direct and serious problem for PIF. If PW-type relational time only has operational content in the large-reference-system limit, then a framework in which *every locus* performs the operation, including small ones, is claiming operational content precisely where the existing formalism says there is none. PIF must either derive that content or explain the discrepancy. See §5.4, Bridge 1.

**Experimental analogue (verified).** E. Moreva, G. Brida, M. Gramegna, V. Giovannetti, L. Maccone, M. Genovese, "Time from quantum entanglement: an experimental illustration," *Phys. Rev. A* **89**, 052122 (20 May 2014); arXiv:1310.4691. **144 citations.** Uses the entangled polarization of two photons; one photon serves as clock gauging the evolution of the other. Demonstrates that a static entangled clock-plus-rest state is perceived as evolving by internal observers who test the C-R correlations, and is perceived as static by an external observer. Explicitly implements both Page-Wootters and Gambini et al.'s refinements.

**Subsequent PW developments (verified as existing).**
- Giovannetti, Lloyd, Maccone, "Quantum time," *Phys. Rev. D* 92, 045033 (2015). `[PARTIALLY VERIFIED - reference located in citing literature; DOI not independently retrieved this pass]`
- Relational dynamics and PW formalism in **group field theory**: *Quantum* 9, 1610 (2025-01-27). Verified as existing.
- "Parallel-in-time quantum simulation via Page and Wootters quantum time," *Phys. Rev. Research* (2026). Verified as existing. Notable as the first *applied* use of PW: the formalism is now a computational tool, not only a foundational proposal.
- "Measuring time in a timeless universe," *Phys. Rev. D* (2026). Verified as existing.

The last two matter for PIF's rhetorical position: PW has crossed from interpretation into calculational physics. A PIF-PW bridge would inherit that credibility.

### 2.3 Wheeler's Participatory Universe

**Primary sources.**
- J. A. Wheeler, "Information, Physics, Quantum: The Search for Links," in W. H. Zurek (ed.), *Complexity, Entropy, and the Physics of Information*, Addison-Wesley, Redwood City (1990). Delivered at the Third International Symposium on the Foundations of Quantum Mechanics, Tokyo, 1989. **Pagination warning:** secondary sources give three mutually inconsistent page ranges (354-368; 309-336; 3-28). Cite the volume and the Tokyo proceedings, not a page range, until a physical copy is checked. `[PAGINATION UNVERIFIED]`
- J. A. Wheeler, "Law without Law," in Wheeler & Zurek (eds.), *Quantum Theory and Measurement*, Princeton University Press (1983). `[PARTIALLY VERIFIED - volume confirmed in citing literature; exact pagination not retrieved]`

**Key claims (verified via multiple secondary sources quoting the primary).**
- *It from bit*: "every physical quantity, every 'it,' derives its ultimate significance from bits, binary yes-or-no indications."
- *Elementary quantum phenomenon*: no element of physics is closer to primordial than "the elementary device-intermediated act of posing a yes-no physical question and eliciting an answer," i.e. the elementary act of observer-participancy.
- *Participatory universe*: the observer is not a passive recorder of pre-existing reality but a participant in its constitution.
- *Self-excited circuit*: the universe develops through a closed loop that excludes reference to any pre-existent foundation outside the circuit. Wheeler's U-diagram shows the universe beginning simply, evolving complexity, giving rise to observer-participancy, which "reaches back to give tangible reality" to its entire history.
- *The brief's quoted claim* "The past is not really the past until it has been registered in the present" is standardly attributed to Wheeler and is consistent with everything retrieved, but the exact wording and source essay were **not** independently confirmed in this pass. `[QUOTE UNVERIFIED]`

**Important qualification (verified, and it cuts against a naive reading).** Wheeler ultimately backed away from any necessary role for *consciousness* in measurement. His observer-participancy is device-mediated question-asking, not mind. Any PIF text that recruits Wheeler for a consciousness-involving thesis is misrepresenting him and will be caught. PIF's C1 is fortunately not a consciousness thesis (it is a geometric-structure thesis about any locus), so PIF can recruit Wheeler cleanly *provided* it keeps that distinction sharp.

**Formalization status.** Substantial secondary literature exists on formalizing Wheeler's circuit: Gregg Jaeger, "On Wheeler's Quantum Circuit," in Springer (2022), DOI 10.1007/978-3-031-12986-5_2; and a critical treatment "A 'Participatory Universe' of J. A. Wheeler as an Intentional...", arXiv:1304.2277. The honest summary: **the U-diagram has never been converted into a calculational scheme.** The nearest thing to a formalized descendant is QBism.

**QBism / participatory realism (verified).** C. A. Fuchs, "On Participatory Realism," arXiv:1601.04360 (12 January 2016). `[COUNT NOT RETRIEVED]` Fuchs groups the Copenhagen views of Bohr, Heisenberg, and Pauli; Wheeler's observer-participator view; the Zeilinger-Brukner informational interpretation; Rovelli's relational interpretation; and QBism under the label **participatory realism**, defined by the thesis that "reality is more than any third-person perspective can capture," and insists all of them are *realist*. This is the single most useful reference for positioning PIF in the philosophy-of-physics literature: it establishes that a first-person-perspective-inserting realism is an existing, named, defended position with several distinguished variants. PIF is a new member of an existing family, not an isolate.

**Delayed-choice experimental landscape (research question 7, answered in full).**

| Experiment | Reference | Citations | What it establishes |
|---|---|---|---|
| Wheeler 1978 gedanken | In "The 'Past' and the 'Delayed-Choice' Double-Slit Experiment," and later in *Quantum Theory and Measurement* (1983) `[PARTIALLY VERIFIED]` | n/a | The proposal: choose interferometer configuration after the photon has entered. |
| Kim, Yu, Kulik, Shih, Scully 1999 | "Delayed 'Choice' Quantum Eraser," *Phys. Rev. Lett.* **84**, 1 (2000); arXiv:quant-ph/9903047 | **517** | First realization of the Scully-Drühl (1982) delayed-choice quantum eraser. |
| Jacques et al. 2007 | "Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment," *Science* **315**, 966-968; DOI 10.1126/science.1136303 | S2 count is a **record-splitting artifact** (`3`); real count is in the high hundreds `[COUNT UNRELIABLE]` | Single-photon pulse; interferometer closed or left open after the photon entered. |
| Ma et al. 2013 | "Quantum erasure with causally disconnected choice," *PNAS* 110 (2013) | `[COUNT NOT RETRIEVED]` | Erasure choice made at spacelike separation from the "which-path" detection. This is the strongest closure of the loophole that the choice could have influenced the earlier event by any subluminal signal. |
| Manning et al. 2015 | "Wheeler's delayed-choice gedanken experiment with a single atom," *Nature Physics* **11**, 539; DOI 10.1038/nphys3343 | **161** | Single ultracold metastable helium atom in a Mach-Zehnder interferometer. Extends the result from massless to **massive** particles. Authors' conclusion: it does not make sense to ascribe wave or particle behaviour to a massive particle before measurement. |
| Wang et al. 2020 | "Temporal Wheeler's delayed-choice experiment based on cold atomic quantum memory," *npj Quantum Information* (2020) | `[COUNT NOT RETRIEVED]` | Temporal-mode version using quantum memory. |
| 2021 nanophotonic chip | "A generalized multipath delayed-choice experiment on a large-scale quantum nanophotonic chip," *Nature Communications* 12 (2021) | `[COUNT NOT RETRIEVED]` | Generalizes beyond two paths to multipath. Important: it shows the effect is not an artifact of two-way complementarity. |
| 2023 coherent photons | "Observations of the delayed-choice quantum eraser using coherent photons," *Scientific Reports* 13 (2023), s41598-023-36590-7 | `[COUNT NOT RETRIEVED]` | Attenuated CW laser with polarization-basis control. Demonstrated across thermal light, entangled photons, atoms, neutrons, attenuated lasers, and antibunched single photons. |
| 2025 proposal | "operationally well-defined delayed-choice quantum-eraser" using a multimode quantum memory for controlled, verifiable delay | n/a | Addresses the standing complaint that many "delayed choice" implementations are not genuinely delayed. |

**Contested interpretation (both sides at strength).** *Minority-retrocausal reading:* the choice made after detection determines whether the earlier event was wave-like or particle-like, therefore the past is not fixed until registration. *Majority-deflationary reading:* Tabish Qureshi, "Demystifying the Delayed-Choice Quantum Eraser," *Eur. J. Phys.* (2020), arXiv:1908.03920, and "The Enigma of Delayed Choice Quantum Eraser," arXiv:2510.23539, argue that in the delayed mode **there is no which-way information present after the particle is registered**, contrary to the popular framing; the correlations are entirely accounted for by standard quantum mechanics with no retrocausal element, and the "erasure" is post-selection on an already-existing joint state.

**What this constrains for PIF (this is the sharp point).** The deflationary reading is the consensus among people who compute rather than narrate. **PIF's C5 (event re-instantiation) therefore cannot be supported by delayed-choice experiments in the naive way.** The experiments establish that *ascribing* a definite past property before measurement is unwarranted; they do not establish that the past is *changed* by later measurement. PIF's C5 must be stated in the weaker, defensible form (the past is not a fixed record independent of the mutual-inversion relation that constitutes it) and must not claim that experiment shows retro-influence. If PIF wants empirical support for C5 beyond this, it needs a *new* experiment, not a reinterpretation of an old one. See §5.5, Experiments E3 and E4.

### 2.4 Related Timeless-Universe Programs

**Barbour: shape dynamics and the Janus point.**
- *The End of Time* (1999) and *The Janus Point* (2020) are the trade books. `[BOOKS NOT INDEPENDENTLY VERIFIED THIS PASS - both are widely cited and uncontroversially attributed]`
- Technical core: **shape space** is the relational configuration space obtained by quotienting ordinary configuration space by the similarity group of total translations, rotations, **and scalings**. The dynamics is governed by a **complexity function C** measuring clustering.
- Barbour, Koslowski, Mercati, "A gravitational origin of the arrows of time," arXiv:1310.5167 (2013). `[COUNT NOT RETRIEVED]`
- Barbour, Koslowski, Mercati, "Identification of a Gravitational Arrow of Time," *Phys. Rev. Lett.* **113**, 181101 (2014); arXiv:1409.0917. **141 citations.**
- Barbour, Koslowski, "Janus Points and Arrows of Time," arXiv:1604.03956 (2016). **13 citations.** Arrows of time necessarily arise in unconfined systems, and this does not require an improbable selection principle.
- Mercati, "A Shape Dynamics Tutorial," arXiv:1409.0105 (2014). `[COUNT NOT RETRIEVED]`
- Current programme: "Pure Shape Dynamics" (arXiv:2503.00996, 2025) and "Pure shape dynamics, self-subsisting structures, and the nature of time" (arXiv:2407.21132, 2024). The programme is alive and active as of 2025.

**Rovelli: thermal time, partial observables, relational QM.**
- A. Connes and C. Rovelli, "Von Neumann algebra automorphisms and time-thermodynamics relation in generally covariant quantum theories," *Class. Quantum Grav.* **11**, 2899-2918 (1994); DOI 10.1088/0264-9381/11/12/007. **97 citations** (S2 count is low here; the paper's actual influence in the algebraic-QG community is far larger than this suggests, and there is a second S2 record for the same paper, so this is another split-record case). **Thesis:** in a generally covariant quantum theory the physical time flow is not a property of the mechanical theory but is determined by the **thermodynamical state** of the system. Implemented via the **Tomita-Takesaki theorem**: a generic thermal state on a von Neumann algebra determines a one-parameter modular automorphism group of the observable algebra, which *is* the time flow.
- Rovelli, "Partial observables," *Phys. Rev. D* **65**, 124013 (2002); arXiv:gr-qc/0110035. **344 citations.** Any variable can play the role of the independent one; mechanics is a theory of *relations between variables*, not evolution of variables in time.
- Rovelli, "Forget time," FQXi Nature-of-Time essay (2008); arXiv:0903.3832; *Found. Phys.* 41(9), 1475-1490 (2011). **172 citations.**
- Rovelli, "Relational Quantum Mechanics," *Int. J. Theor. Phys.* **35**, 1637-1678 (1996); arXiv:quant-ph/9609002; DOI 10.1007/BF02302261. **1286 citations.** The single most-cited item in this entire section. Thesis: quantum states and physical quantities are always relative to an observing system, and **any physical system counts as an observer**.
- Laudisa & Rovelli, "Relational Quantum Mechanics," *Stanford Encyclopedia of Philosophy* (2002, substantively revised 2019). Verified as existing.
- Critical literature: van Fraassen, "Rovelli's World," *Found. Phys.* (2010); Smerlak & Rovelli, "Relational EPR," *Found. Phys.* (2007); "An attempt to understand relational quantum mechanics," arXiv:2207.01380; "Relational Quantum Mechanics and Contextuality," arXiv:2308.08922.
- Thermal time and temperature: "Thermal time and the Tolman-Ehrenfest effect: temperature as the 'speed of time'," arXiv:1005.2985. **This is the single most directly relevant existing paper to PIF's C6** and is discussed in §4.6.

**Causal set theory.**
- L. Bombelli, J. Lee, D. Meyer, R. D. Sorkin, "Space-time as a causal set," *Phys. Rev. Lett.* **59**, 521 (3 August 1987). **949 citations.** Spacetime at the smallest scale is a **locally finite partially ordered set**; the partial order is the macroscopic past/future relation; a Lorentzian manifold approximates a causal set; an appropriate action recovers GR classically. Slogan: **order plus number equals geometry.**
- Rideout & Sorkin, "Classical sequential growth dynamics for causal sets," *Phys. Rev. D* **61**, 024002 (2000); arXiv:gr-qc/9904062. **329 citations.** A stochastic dynamics in which the causal set *grows*, element by element, in a way that is covariant (the "labels" are gauge).
- Sorkin, "Relativity Theory Does Not Imply that the Future Already Exists: A Counterexample," arXiv:gr-qc/0703098; in *Relativity and the Dimensionality of the World*, Springer FTP (2007). **54 citations.** Uses classical sequential growth as an explicit counterexample to the block-universe argument, defending **asynchronous becoming**.

**Penrose: conformal cyclic cosmology.**
- *Cycles of Time: An Extraordinary New View of the Universe* (2010). Verified. The far future of an aeon, dominated by massless particles, conformally rescales to the Big Bang of the next.
- Technical status is weak by the field's own account: "there isn't any exposition of the CCC in the form of a freely-available technical paper," and the choice of conformal factor is an unsolved problem with mutually inconsistent proposals from Newman, Tod, and Nurowski. See "Toward fixing a framework for conformal cyclic cosmology," *Gen. Relativ. Gravit.* (2023), DOI 10.1007/s10714-023-03142-3.
- Empirical claim: "Hawking points," anomalous circular raised-temperature spots in the CMB, interpreted as Hawking radiation from supermassive black holes of the prior aeon. **Contested.** Sean Carroll's public critique and the wider consensus reject the entropy premise: CCC requires black-hole evaporation to *reduce* entropy, which is contingent on Penrose being right and most of the community wrong about the information paradox. Minority position, honestly labelled.

**Bars: two-time physics (relevant to C3, not in the master brief's target list; added here).**
- I. Bars, "The Standard Model of Particles and Forces in the Framework of 2T-physics," arXiv:hep-th/0606045; "Gauge Symmetry in Phase Space, Consequences for Physics and Spacetime," arXiv:1004.0688. `[COUNTS NOT RETRIEVED]`
- Core: an Sp(2,R) gauge symmetry acting on phase space, under which position and momentum are locally indistinguishable at any instant, forces a target space of signature (d,2), i.e. **two times**. A given (d+2)-dimensional 2T theory descends by Sp(2,R) gauge-fixing to a *family* of "holographic 1T shadows" in (d-1)+1 dimensions. Connects to Dirac (1936) and Salam (1970s) on conformal symmetry SO(d,2).
- **Why this matters for PIF:** this is the closest existing thing to a multi-axis time programme, and, crucially, its structure is *exactly* "one substrate structure, many locally-generated 1T charts." That is C1 plus C3 in a mainstream-publishable formalism. It is not mainstream-accepted (minority position), but it is technically respectable and published in refereed venues.

**Nottale: scale relativity (relevant to C7; added here).**
- L. Nottale, "Scale relativity and fractal space-time: theory and applications," arXiv:0812.3857 (2008); and *Scale Relativity and Fractal Space-Time* (book). `[COUNT NOT RETRIEVED]`
- Core: generalize the principle of relativity to **scale transformations**; spacetime is continuous but non-differentiable, hence fractal, hence explicitly resolution-dependent. Asymptotic power-law resolution dependence at small or large scales, transitioning to scale-independence in the classical domain.
- **Status: minority, and the weakest-supported item in this section.** Searches returned essentially only supportive overviews authored by or close to Nottale, and no substantive independent critical assessment was retrieved. That absence is itself informative: the programme is not engaged with by the mainstream, which is a different situation from being refuted. Flag carefully in any PIF text. `[INDEPENDENT CRITICAL LITERATURE NOT RETRIEVED]`
- **Why it matters for PIF:** it is the only retrieved programme in which *scale itself* is a relativity-generating variable. C7 needs exactly this.

**Holographic RG (relevant to C7; added here).**
- Fukuma, Matsuura, Sakai, "Holographic Renormalization Group," *Prog. Theor. Phys.* **109**, 489 (2003); arXiv:hep-th/0212314. `[COUNT NOT RETRIEVED]`
- Core: the radial coordinate of an asymptotically-AdS spacetime is identified with the RG flow parameter of the boundary field theory. Iterating Wilsonian RG transformations makes the scale coordinate the radial direction of an emergent (d+1)-dimensional bulk.
- This is a **fully mainstream, heavily developed** technology for "scale is a geometric direction." It is the strongest available scaffold for C7, with the caveat that in AdS/CFT the emergent radial direction is *spacelike*, not timelike. Making it timelike is the dS/CFT problem and is much less settled.

---

## 3. Convergence and Divergence Analysis (Supplement §2)

### 3.1 The four structural convergences, assessed

**C3 (time as perception's sequencing operation) versus Page-Wootters (time as entanglement-emergent).**

Both reject time-as-container; that much is a genuine strong convergence, and PW gives PIF a fully worked technical precedent for it. The supplement asks whether perception-as-inversion is (a) a special case of entanglement-based emergence, (b) a distinct mechanism, or (c) the substrate-level operation of which entanglement is one manifestation.

The evidence favours **(c) as the only version that is not immediately redundant, and (a) as the only version that is currently derivable.** Reasoning: in PW, "the observer" has no structure beyond being a factor of the Hilbert space. The trinity theorem shows that whatever structure you give the clock, the resulting dynamics is fixed by the constraint plus the clock's spectrum, via covariant POVMs. So if PIF's inversion operation acts *within* a Hilbert-space factorization, the trinity theorem says it can add nothing new: it will be gauge-equivalent to a choice of relational Dirac observable. **PIF's inversion must therefore be a structure on the factorization itself, not within a factor**, if it is to be more than PW in different words. That is a precise, falsifiable technical requirement, and it is what makes option (c) the substantive reading. Formal handle: the factorization-dependence problem in QRF (Höhn-Vanrietvelde clock switching, and "Quantum Relativity of Subsystems," arXiv:2103.01232, which shows that subsystem decomposition is itself frame-dependent). **"Quantum Relativity of Subsystems" is the most important single technical target for PIF in this whole section**, because it is mainstream work saying exactly that what counts as a subsystem depends on the reference frame, which is the neighbourhood of "each locus generates its own chart including its own carving."

**C5 (event re-instantiation) versus Wheeler's participatory universe.**

Structurally similar, but the similarity is weaker than it looks, and PIF should not overclaim. Wheeler's claim is about *registration constituting phenomena*; PIF's is about *mutual inversion between loci constituting events, re-instantiable by re-observation*. Wheeler's programme has no formal machinery, so C5 cannot be *derived* from it; it can only be *aligned* with it rhetorically. Meanwhile the deflationary consensus on delayed-choice (Qureshi) removes the easiest empirical support. **Verdict: C5 requires additional machinery beyond Wheeler and cannot be reduced to him.** The additional machinery it needs is a formal account of what "re-instantiation" does that ordinary post-selection does not do, and that account must produce a different number somewhere. See §5.5 E3.

The one place in the retrieved literature where "the past is not fixed" is a *technical* rather than rhetorical claim is causal-set sequential growth (Rideout-Sorkin; Sorkin 2007): there, the future genuinely does not exist yet and becoming is asynchronous and covariant. But note that this is the opposite asymmetry from PIF: in causal sets the *past* is fixed once grown, and only the future is open. PIF's C5 says the past is *not* fixed. **This is a tension, arguably a contradiction, and PIF should confront it directly rather than cite causal sets as an ally.**

**C6 (c as operation-rate) versus thermal time / RQM.**

This is the strongest and most useful convergence in the section, and it comes with a quantitative handle. TTH makes the *time flow itself* state-dependent: different states give different modular flows, hence different time parameters, related by a rescaling. The Tolman-Ehrenfest paper (arXiv:1005.2985) makes this explicit by identifying **temperature as the "speed of time"**, i.e. the ratio between thermal time and proper time. That is precisely the structure C6 needs: a scalar field of local rate-conversion factors, determined by state rather than by geometry.

Does TTH admit observer-dependent *c* in PIF's sense? **Partially, and with a constraint PIF must accept.** TTH gives a state-dependent *rate of time*, not a state-dependent *ratio of space to time*. Rescaling the time parameter alone rescales all velocities uniformly and is unobservable to an internal observer using local rods and clocks, which is precisely why TTH does not conflict with the 10^-18 Lorentz bounds. **If PIF's C6 is to inherit TTH's respectability, C6 must be formulated as a rate that is unobservable-from-within by construction, and PIF must then explain how it can nonetheless be measured differently by a locus of different operational structure.** Those two requirements are in tension. Resolving that tension is the central theoretical task for C6. The honest options: (i) C6 is a statement about the *conversion between charts*, observable only in cross-locus comparisons (this is defensible and is the TTH-analogous route); or (ii) C6 predicts genuine local anisotropy or dispersion, in which case Nagel et al. 2015 and the Kostelecký-Russell tables already bound it hard.

**C1 (perception-as-inversion) versus Wheeler's "it from bit".**

Both make observation constitutive. But Wheeler's is informational and PIF's is geometric, and there is an existing bridge nobody in the retrieved corpus has walked: **the conformal group already contains inversion as a primitive.** Verified: a special conformal transformation is exactly inversion, then translation, then inversion (`x^μ → x^μ/x²`, `→ x^μ/x² - b^μ`, `→` invert again). The conformal group SO(2,4) in 4D is the largest group preserving null line elements, and Cunningham and Bateman showed in 1909 that Maxwell's equations are covariant under it. Dirac (1936) linearized the conformal group's action by working on a hypercone in d+2 dimensions ("Dirac's six-cone"). Massless field equations are conformally invariant.

**This is the most valuable single formal find in this section for PIF.** It gives C1 a mainstream mathematical home: if perception is an inversion, the natural group is the conformal group; the conformal group preserves the light cone; and massless fields are exactly the conformally invariant ones. That last fact is a non-trivial gift to **C2** as well: in a conformally-structured substrate, *light is the thing the inversion structure leaves invariant.* PIF has not, to my knowledge, exploited this. It should.

Bars's 2T-physics is the same observation at industrial scale (SO(d,2) is the conformal group; d+2 dimensions; many 1T shadows from one 2T parent). Penrose's CCC is the same observation in cosmology (conformal rescaling matching aeons, with only massless content surviving).

### 3.2 The four divergences, assessed

**Multi-axis time (C3 extended). Confirmed novel, with two partial precedents.** No retrieved programme treats multiple temporal axes as simultaneously genuine. Two partial precedents: (a) Höhn-Vanrietvelde clock switching (*NJP* 22, 123048 (2020); arXiv:1810.04153; **88 citations**) formalizes *transformations between* relational clocks, i.e. many possible times but one at a time; (b) Bars 2T literally has two time coordinates, but one is gauge-removed. Neither has *coexisting* axes with coupling relations. PIF is novel here. **The brief's falsifiability requirement to "specify temporal-axis coupling relations quantitatively" is therefore unmet by any prior art and cannot be borrowed; it must be constructed.** See §5.4 Bridge 2.

**Scale-time coupling (C7). Confirmed novel in the specific form; two adjacent programmes.** No retrieved timeless-universe programme proposes that smaller scales are more future-ward. Adjacent: Nottale (scale as a relativity variable) and holographic RG (scale as a geometric direction). Neither makes scale *temporal*. Also note the direct contradiction with Barbour: shape dynamics quotients scale out entirely.

**Light-gravity phase identity (C2). Confirmed novel.** No retrieved programme identifies light and gravity as substrate phases of one thing at different temporal phase. Nearest structural relatives: causal set theory (the causal order, i.e. the light-cone structure, *is* the geometry up to volume, by Malament-type results); conformal invariance of massless fields (light is what conformal structure preserves); CCC (in the far future only massless content remains and it becomes the next aeon's initial data, which is a *temporal* phase relation between massless content and cosmological structure). CCC is the closest existing thing to C2 in the entire corpus, which is uncomfortable given CCC's contested status.

**Perception with geometric structure (C1). Confirmed novel and correctly identified by the brief as the distinctive move.** Every retrieved programme treats the observer either as a Hilbert-space factor (PW, QRF), an algebra state (TTH), any physical system whatsoever (RQM), an agent with beliefs (QBism), or a "time capsule" configuration (Barbour). None gives the observer interior *geometric* structure that couples to the substrate geometry. See §4.7 for why.

---

## 4. Specific Research Questions (Supplement §3), Answered

**Q1. Formal relationship between PW entanglement and perception-as-inversion; what machinery could express it?**

Answered in §3.1 (C3). Short form: they are the same phenomenon *only if* the inversion acts within a fixed factorization, in which case PIF adds nothing by the trinity theorem. To be distinct, inversion must act on the factorization. Machinery, ranked by fit:
1. **Quantum reference frames / subsystem relativity** (arXiv:2103.01232; Höhn-Vanrietvelde arXiv:1810.04153). Best fit: already about frame-dependence of subsystem structure, already connected to PW by proof.
2. **Covariant POVMs on the conformal group.** Höhn-Smith-Lock quantize relational observables via covariant POVMs for the clock group. Replace the clock group with the conformal group and you have a candidate formal object for "inversion-based chart generation." Not attempted in the literature. This is the highest-value original technical move available.
3. **Operator-algebraic / Tomita-Takesaki.** Fits C6 and TTH; gives state-dependent flows natively.
4. **Sheaf theory.** Fits "many local charts glued over a substrate" and has existing physics uptake via Abramsky-Brandenburger contextuality sheaves. `[UNVERIFIED - the Abramsky-Brandenburger connection was not searched this pass; flagged as a lead, not a finding]`
5. **Tensor networks.** Weakest fit despite popularity: tensor networks presuppose a factorization, which is exactly what PIF needs to vary.
6. **Category theory.** Too unconstrained to be predictive at this stage; use only if a concrete functor between chart-categories can be written.

**Q2. Have Kuchař's objections been fully answered?** Yes, technically. See §2.2. Gambini et al. 2009 (Dirac observables), Marletto-Vedral 2017 (ambiguities), Höhn-Smith-Lock 2019/2021 (propagators, relativistic settings, non-ideal clocks). What remains is Adlam's interpretational critique, of which the operationally sharp part is: content appears only in the large-reference-system limit. **Implication for a perception-based extension:** PIF inherits a working formalism, but inherits Adlam's problem too, and Adlam's problem is *worse* for PIF than for PW, because PIF asserts that every locus, including small ones, performs the operation. PIF must produce operational content at small reference-system size. That is a hard requirement and also a genuine falsifiable prediction.

**Q3. Can the Moreva protocol be extended to perception-relevant variants?** Yes, and the extension path is well-defined. Moreva used two entangled photon polarizations, one as clock. The perception-relevant variants that the existing apparatus class can reach:
- **Two clocks, one system.** Prepare a tripartite state; condition on clock A and on clock B; measure whether the two conditioned histories are related by the transformation Höhn-Vanrietvelde predict. This tests multi-axis time at the level of "are the axes related as the formalism says," which is the weakest useful version of C3-extended.
- **Clock of varying dimension.** Sweep the clock's Hilbert-space dimension from small to large and measure how sharply the "evolution" emerges. This directly probes Adlam's large-reference-system claim and PIF's contrary claim. **This is the highest-value near-term experiment identified in this section.** See E1.
- **Re-conditioning.** Condition on clock reading t₁, then condition the *same* record on t₁ again after intervening operations, and test for any deviation from the standard-QM prediction. This is the only design retrieved or constructed here that touches C5 operationally. See E3.

**Q4. Wheeler's participatory universe: technical versus philosophical status?** Almost entirely philosophical. The empirical arm (delayed choice) is superb and settled; the theoretical arm was never formalized. What would be needed to convert it: (a) a definition of "registration" that is not "measurement in the Copenhagen sense," since Wheeler explicitly disavowed a consciousness role; (b) a rule saying which yes/no questions the universe's history is composed of, i.e. a preferred question-basis, which is the participatory-universe version of the preferred-basis problem; (c) a dynamics for the self-excited circuit, i.e. an actual equation for the U-diagram's closure. QBism supplies (a) by making the agent primitive and refusing (b) and (c) as category errors. **PIF's opportunity: supply (b) geometrically. If inversion about a locus picks out a distinguished set of null directions, that is a candidate preferred question-basis with a geometric derivation rather than a stipulation.** No one in the retrieved corpus has proposed this.

**Q5. Could perception-as-inversion be formulated on Barbour's Platonia?** Partly, and at a cost that is probably prohibitive. Gained: a genuinely timeless configuration space with a worked-out dynamics, an emergent arrow from the complexity function C, and a natural home for C8 (finitude of the chart) since Platonia's points are complete relational configurations. Lost: **scale.** Shape space is the quotient by similarity transformations *including dilatations*, so a framework in which scale carries temporal phase cannot live on shape space without un-quotienting the very group that defines it. Also lost: any natural place for C2, since shape dynamics is a theory of configurations, not of light. **Verdict: formulate C1/C3/C4/C8 on Platonia as a toy model if desired; do not attempt C7 or C2 there.**

**Q6. Does TTH admit observer-dependent c, and what are the bounds?** Answered in §3.1 (C6) and quantified in §4.9. TTH admits an observer-dependent *rate*, with temperature as its concrete realization ("temperature as the speed of time," arXiv:1005.2985). It does not by itself admit observer-dependent *c* as a locally measurable anisotropy. Bounds: Nagel et al. 2015, Δν/ν constrained to (9.2 ± 10.7) × 10^-19 at 95% CL, nine simultaneous boost and rotation anisotropy coefficients; the full coefficient landscape is tabulated in Kostelecký & Russell, "Data Tables for Lorentz and CPT Violation," *Rev. Mod. Phys.* **83**, 11 (2011), arXiv:0801.0287, currently at version 19 (February 2026).

**Q7. Delayed-choice: full landscape and what the most recent experiments constrain about the past-fixation moment.** Full table in §2.3. What the recent work constrains: (a) Ma et al. 2013 (causally disconnected choice) rules out any subluminal influence from the choice to the earlier registration; (b) Manning 2015 extends the result to massive particles, so it is not a photon peculiarity; (c) the 2021 multipath chip result rules out two-way-complementarity artifacts; (d) the 2023 coherent-photon result shows it survives with classical-like light sources; (e) the analytic consensus (Qureshi 2020, 2025) is that **no which-way information exists after registration**, so nothing is "unfixed and then fixed." **Net constraint on PIF: the past-fixation moment is not experimentally shown to be later than registration. PIF cannot claim it is. PIF can claim only that what is registered is relational.**

**Q8. Has anyone formalized PW with multiple entangled clocks?** Yes, partially, and this is the natural bridge the supplement suspected. Retrieved and verified:
- Höhn & Vanrietvelde, "How to switch between relational quantum clocks," *NJP* **22**, 123048 (2020); arXiv:1810.04153. **88 citations.** Systematic method for switching between clock choices; explicit worked example switching between evolution relative to non-relativistic time and relative to a particle's position.
- Vanrietvelde, Höhn, Giacomini, Castro-Ruiz, "A change of perspective: switching quantum reference frames via a perspective-neutral framework," *Quantum* 4, 225 (2020).
- Castro-Ruiz, Giacomini, Belenchia, Brukner, "Quantum clocks and the temporal localisability of events in the presence of gravitating quantum systems," *Nature Communications* (2020).
- Giacomini, Castro-Ruiz, Brukner, "Quantum mechanics and the covariance of physical laws in quantum reference frames," *Nature Communications* (2019).
- "Spacetime Quantum Reference Frames and superpositions of proper times," *Quantum* 5, 508 (2021); arXiv:2101.11628.
- "Quantum Relativity of Subsystems," arXiv:2103.01232.
- "Measurement events relative to temporal quantum reference frames," arXiv:2308.10967.
- "Algebraic properties of quantum reference frames: Does time fluctuate?", arXiv:2211.04520.

**Critical distinction PIF must honour: all of this is many clocks, one at a time, with transformations between them. It is not many simultaneous temporal axes.** The formalism is "change of perspective," not "several perspectives held at once with coupling." That gap is exactly where PIF's C3-extended lives, and it is a real, well-defined, currently-unoccupied technical position.

---

### 4.7 Disciplinary-Gap Investigation (Supplement §4)

**The meta-question:** why has "perception has geometric structure that couples to time/space/gravity/light" not been developed, given that observer-participation is well established in foundations of physics and perception is well studied in neuroscience and phenomenology?

**Attempt history: what was tried.**

- **Wheeler.** Went the furthest into observer-participancy of any first-rank physicist, and then deliberately stopped short of consciousness. His retreat is documented: "Wheeler was ultimately to back away from any necessary role for consciousness in measurement itself." The gap was not closed because *he chose not to close it*, on grounds that he could formalize device-mediated registration but not mind.
- **d'Espagnat.** *On Physics and Philosophy* (Princeton UP, 2006) and the "veiled reality" programme: an independent reality exists but is veiled, glimpsed only indirectly through mathematics and physics. His famous formulation: "The doctrine that the world is made up of objects whose existence is independent of human consciousness turns out to be in conflict with quantum mechanics and with facts established by experiment." This is an *epistemological* move, not a geometric one. It says the observer limits access; it does not give the observer structure.
- **Stapp.** *Mind, Matter and Quantum Mechanics* (Springer Frontiers Collection). Explicitly consciousness-causes-collapse. This is the version that got the whole area labelled disreputable.
- **Penrose (with Hameroff).** Orch-OR. Not retrieved in detail this pass and not needed: its reception is well documented and its problem is the decoherence-timescale objection. `[DETAILS UNVERIFIED THIS PASS]`

**Why the attempts did not take: three documented causes, in order of force.**

1. **The Putnam-Shimony critiques of the early 1960s.** Verified via secondary sources: after those critiques of "consciousness causes collapse," the concept became "definitely non grata" in mainstream philosophy of physics, and mention of consciousness alongside quantum physics migrated to New Age and Spiritual shelves. **This is the single most important historical fact in this subsection.** The gap is not empty because nobody thought of it. It is empty because a specific, well-aimed critique in the early 1960s made the whole neighbourhood professionally radioactive, and the taboo outlived the argument. Note carefully: the critique was aimed at *consciousness causing collapse*, which is **not** PIF's claim. PIF's C1 says any locus performs a geometric operation, with no mind required. PIF is being kept out of a room by a lock installed for a different burglar.
2. **The decoherence argument.** Mainstream physics and neuroscience hold that brains operate at temperatures and scales where quantum coherence decoheres far too fast to matter. This is a strong argument against quantum-brain theories and is **irrelevant to PIF**, which does not require brain-scale coherence. PIF should say so explicitly and early, because reviewers will apply this objection by reflex.
3. **Lack of empirical content.** Critics (Bourget, Georgiev cited in the retrieved material) argue such theories lack empirical support. This one is fair and applies to PIF with full force until §5.5 experiments exist.

**The philosophy-of-physics side: work that formalized the observer without the taboo.**

- **Jenann Ismael** is the most important name here and the most useful to PIF. Books: *The Situated Self* and *How Physics Makes Us Free*. Papers: "From Physical Time to Human Time" and "Passage, Flow, and the Logic of Temporal Perspectives" (both on jenanni.com). Her animating question is exactly PIF's: how do temporally embedded, situated beings fit into the world as physics describes it? Her method separates temporal *passage* (something we are immediately aware of in experience) from the question of a globally defined present (a question for physics), and defines an **internal time for the psychological history of embedded observers**. Her agent is "an information system in which indexical information, e.g. self-location, connects an information model with the environment." She was named the 2027 Patrick Romanell Lecturer at Johns Hopkins, i.e. she is fully inside the establishment. **PIF's C3 has a respectable philosophical parent in Ismael, and citing her is strictly better than citing anyone in the consciousness-and-quantum literature.**
- **Bas van Fraassen**, "Rovelli's World," *Found. Phys.* (2010): the standard careful treatment of what it means for physical facts to be relative to an observing system.
- **Richard Healey**: pragmatist quantum theory. `[NOT DIRECTLY RETRIEVED THIS PASS - included as a lead, per the supplement's target list]`

**The neurophenomenology side.**

- Varela, "Neurophenomenology: A Methodological Remedy for the Hard Problem," *Journal of Consciousness Studies* **3**(4), 330-349 (1996). Verified. Argument: first-person experience is an irreducible field of phenomena; there is **no theoretical fix**; what is needed is rigorous methodology and explicit pragmatics, articulated by *mutual constraints* between experiential phenomena and cognitive-science phenomena.
- Lutz & Thompson, "Neurophenomenology," *JCS* (2003); Varela & Thompson on neural synchrony. Verified.
- **Why it never penetrated physics.** The searches returned no source addressing this directly. `[NOT FOUND - explicitly searched, nothing retrieved]` The structural reason is visible in Varela's own thesis and is worth stating as an inference rather than a citation: neurophenomenology's core commitment is that the bridge is **methodological** (disciplined first-person reports mutually constraining third-person data), not **formal**. A methodological bridge has nothing for a physicist to compute with. Physics imports formalism, not method. This is an inference from the primary source, not a claim found in the literature; label it as such.

**Institutional and funding factors.**

- **Venues that have supported this work:** *Foundations of Physics* (published Adlam 2022, van Fraassen 2010, Smerlak-Rovelli 2007, Rovelli's "Forget time"); *Journal of Consciousness Studies* (Varela); the **FQXi essay contests** (Rovelli's "Forget time" was written for the FQXi Nature of Time contest and subsequently published in a refereed journal, which is a documented path from essay to citable paper: 172 citations); **QISS** (Quantum Information Structure of Spacetime, qiss.fr, which hosts Adlam's paper); *Quantum* and *PRX Quantum* for QRF work; Springer's Frontiers Collection (Stapp) and Fundamental Theories of Physics series (Sorkin's becoming paper).
- **Venues that have not:** *Physical Review Letters* and *Nature*/*Science* for anything framed as observer-and-consciousness; general-relativity venues for anything scale-relativity-flavoured (note the near-total absence of independent critical engagement with Nottale, which indicates non-engagement rather than refutation).
- **The productive pattern, extracted:** the successful heterodox entries into this space (Rovelli, Barbour, Sorkin, Höhn) all did the same thing. They published a *technical* paper with a computation in a mainstream venue first, and did the interpretation in *Foundations of Physics* or an essay contest second. Rovelli's "Partial observables" (*PRD* 65, 124013, 344 citations) preceded and licensed "Forget time." Barbour's PRL on the gravitational arrow of time (141 citations) licensed *The Janus Point*. **This is the single most actionable finding of the gap investigation for PIF: lead with a computation in a refereed physics venue, not with the framework.**

**Answer to the meta-question.** The gap-filling move PIF proposes appears **genuinely unattempted in its specific geometric form**, and the reasons are historical and sociological rather than evidential: (a) the 1960s Putnam-Shimony critiques made the adjacent territory taboo and the taboo generalized beyond its target; (b) the only groups with the technical means (QRF, algebraic QG) inherited a Hilbert-space or algebraic conception of "observer" in which a *geometric* interior is not expressible without leaving the formalism; (c) the phenomenology tradition offered method rather than formalism and so had nothing physics could import; (d) no funding venue rewards the crossing. Conditions that would support it now: the QRF programme has, since roughly 2019, made "what counts as a subsystem is frame-dependent" a publishable mainstream claim (arXiv:2103.01232), which is the first time the technical vocabulary needed for PIF's C1 has existed inside mainstream physics. **That is new, and it is the opening.**

---

### 4.8 Recovering GR, QED, and the CMB as Limiting Cases

The brief requires PIF to recover these or justify why not. Status from the mapped literature, stated as requirements rather than results:

- **GR.** The available route is the one causal sets and shape dynamics use: show that in the appropriate limit the inversion structure reproduces the conformal structure plus a volume element. This is not speculative: the standard result is that causal (i.e. conformal) structure plus volume determines the Lorentzian metric, which is precisely why "order plus number equals geometry" works for causal sets (Bombelli et al. 1987). **PIF's inversion operation, being conformal in character (§3.1, C1), naturally delivers the conformal half. PIF therefore needs a volume element, i.e. a measure on loci.** That is a well-posed and probably tractable problem, and it is the same problem causal set theory solved with discreteness.
- **QED.** The relevant existing fact is that massless field equations are conformally invariant and Maxwell's equations are covariant under the 15-parameter conformal group SO(2,4) (Cunningham and Bateman, 1909; Dirac's six-cone, 1936). A conformally-structured substrate is a natural home for the free-field sector. The hard part is mass, since mass breaks conformal invariance. **This is a real obstruction, not a detail: PIF's C2 makes light primary and matter derivative ("light-become-past"), and conformal symmetry breaking is exactly the mathematics of light-becoming-massive. PIF should treat conformal symmetry breaking as its candidate mechanism for C2 rather than inventing new machinery.** Existing scaffold: Bars's 2T-physics, which is built on SO(d,2) and has a published Standard Model realization (arXiv:hep-th/0606045).
- **CMB.** No route identified. The only mapped programme that makes CMB-level predictions from a timeless/phase premise is CCC (Hawking points), and its status is contested with the consensus against it. **Recommendation: PIF should not claim the CMB as a limiting case at this stage. Claiming it invites the CCC comparison, and the CCC comparison is currently a liability.**

### 4.9 Empirical Bounds PIF Must Respect

| Bound | Value | Source | Which commitment it constrains |
|---|---|---|---|
| Isotropy of c (direct terrestrial) | Orientation-dependent Δν/ν = (9.2 ± 10.7) × 10^-19, 95% CL; nine simultaneous boost/rotation anisotropy coefficients | Nagel, Parker, Kovalchuk, Stanwix, Hartnett, Ivanov, Peters, Tobar, "Direct Terrestrial Test of Lorentz Symmetry in Electrodynamics to 10^-18," *Nature Communications* **6**, 8174 (2015); arXiv:1412.6954 | **C6.** Tighter than the brief's 10^-17 target by an order of magnitude. |
| Rotating optical cavity | Δc/c = (0.6 ± 1.2) × 10^-17; SME parameters at 10^-17 | Herrmann et al., rotating optical cavity; located via search, DOI not independently retrieved `[PARTIALLY VERIFIED]` | C6 |
| Anisotropy of c in matter (sapphire) | Δc/c < 1 × 10^-16 | Nagel et al., matter-sector comparison | C6 |
| Full SME coefficient landscape (matter, photon, neutrino, gravity sectors) | Tabulated | Kostelecký & Russell, "Data Tables for Lorentz and CPT Violation," *Rev. Mod. Phys.* **83**, 11 (2011); arXiv:0801.0287, v19 (Feb 2026) | C6, C2, C7 |
| CPT and T-violation precision limits (antihydrogen spectroscopy, BASE proton/antiproton charge-to-mass, neutral-kaon direct T-violation) | `[UNVERIFIED - NOT RETRIEVED THIS PASS]` search budget exhausted before this query ran. **Do not quote numbers from memory.** The Kostelecký-Russell tables are the correct entry point and should be fetched in a follow-up pass. | Kostelecký & Russell (entry point) | C5, C6 |

**On CPT and T.** PIF's C5 (re-instantiation) and C2 (phase asymmetry between future-cusp light and past-become matter) both introduce temporal asymmetry at the substrate level. The CPT theorem holds for local, Lorentz-invariant QFT with a Hermitian Hamiltonian. PIF must state explicitly which of those three hypotheses it relaxes. If PIF relaxes locality, it is in the same class as many quantum-gravity proposals and is bounded by the SME tables. If it relaxes Lorentz invariance, Nagel et al. bounds apply directly. **If it relaxes neither and claims CPT is preserved because the asymmetry lives in the chart rather than the substrate, that is a coherent and defensible position and PIF should adopt it explicitly**, because it converts an apparent vulnerability into a prediction (namely: no CPT violation will be found, at any precision, which is a real risk PIF takes on).

### 4.10 Standard Subsections (i)-(v)

**(i) Landscape.** Thirteen programmes mapped: WDW canonical QG; PW conditional-probability interpretation; the Höhn-Smith-Lock trinity plus the internal-QRF programme; Wheeler's participatory universe; QBism/participatory realism; Rovelli's RQM; Connes-Rovelli thermal time; Barbour's shape dynamics/Platonia/Janus point; Sorkin's causal sets; Penrose's CCC; Bars's 2T-physics; Nottale's scale relativity; holographic RG. The field's own canonical reviews are Kuchař 1992, Isham 1993, Anderson 2012. Consensus: the problem of time is unsolved. Minority-but-technically-mature: relational quantum dynamics (PW/trinity/QRF). Minority-and-contested: CCC, 2T-physics. Minority-and-unengaged: scale relativity.

**(ii) Alignment.** Strongest alignments, in order: C3 with PW and partial observables (time as relational, not container); C1 with RQM ("any physical system is an observer") and with the conformal group's inversion primitive; C6 with thermal time and its temperature-as-speed-of-time realization; C8 with causal-set local finiteness and Barbour's Platonia; C4 with causal-set "order plus number equals geometry"; C5 with Wheeler's participatory universe and with Sorkin's asynchronous becoming (with the polarity caveat in §3.1).

**(iii) Divergence.** Four confirmed novelties (C2, C3-extended multi-axis, C7, C1's geometric interiority) and one confirmed contradiction (C7 versus shape dynamics' quotienting of scale). One polarity clash (C5's open past versus causal sets' fixed past). One inheritance liability (Adlam's large-reference-system limit, which is worse for PIF than for PW).

**(iv) Empirical anchors.** Moreva et al. 2014 (PW in the lab, 144 citations); the delayed-choice corpus 1999-2025 including the causally-disconnected-choice PNAS result and the single-atom Nature Physics result; Smith & Ahmadi 2020 quantum time dilation (*Nat. Commun.* 11, 5360; **108 citations**) plus the 2024-2025 proposals to detect it in optical clocks (arXiv:2509.09573; *Quantum* 9, 1827 (2025); IOP *Quantum Sci. Technol.* 2024-2025); the gravitationally-induced-entanglement programme; Nagel et al. 2015 and the Kostelecký-Russell tables as the binding constraints.

**(v) Productive formalisms, ranked by usefulness to PIF.** (1) Covariant POVMs for relational observables (Höhn-Smith-Lock). (2) Frame-dependence of subsystem decomposition (arXiv:2103.01232). (3) The conformal group and its inversion primitive, including Dirac's d+2 linearization. (4) Tomita-Takesaki modular flow as state-dependent time. (5) Clock-switching maps (Höhn-Vanrietvelde). (6) Holographic RG scale-as-coordinate. (7) Classical sequential growth as a model of covariant becoming. (8) Shape space and the complexity function C (for C4 and C8 only, never for C7).

---

## 5. Deliverables

### 5.1 Convergence Table

Legend: **S** strong convergence, **P** partial convergence, **N** neutral, **T** tension, **X** contradiction.

| Program | C1 perception-as-inversion | C2 light-gravity phase | C3 temporal pluralism | C4 coherence-from-order | C5 event re-instantiation | C6 c as operation-rate | C7 scale-time coupling | C8 finite map |
|---|---|---|---|---|---|---|---|---|
| **WDW canonical QG** (DeWitt 1967; Isham gr-qc/9210011) | N | N | **P** (no fundamental time) | N | N | N | N | N |
| **Page-Wootters** (PRD 27, 2885, 538 cit.) | **P** (clock is a structured subsystem, but structure is Hilbert-space not geometric) | N | **S** (time not a container; emergent from correlation) | **P** | **P** (conditioning constitutes the "moment") | N | N | **P** (chart is the conditioned branch) |
| **Trinity / internal QRF** (PRD 104, 066001, 184 cit.; arXiv:2103.01232) | **S** on frame-relative subsystem structure; **T** on it being *geometric* | N | **S** on many clocks; **T** on many *simultaneous* axes | **P** | **P** | **P** (clock-relative rates) | N | **P** |
| **Wheeler participatory** (1990 "It from bit") | **S** in spirit, **T** in form (informational not geometric) | N | **P** | N | **S** (registration constitutes) | N | N | **P** |
| **QBism / participatory realism** (Fuchs arXiv:1601.04360) | **S** on first-person constitutive; **X** on geometric interiority (deliberately anti-geometric) | N | **P** | N | **S** | N | N | **S** |
| **Rovelli RQM** (IJTP 35, 1637, 1286 cit.) | **S** ("any physical system is an observer"); **T** on interior structure | N | **S** (with partial observables, PRD 65, 124013) | **P** | **S** (facts are relative; no absolute past) | **P** | N | **S** |
| **Connes-Rovelli thermal time** (CQG 11, 2899) | **P** (state, not observer, carries it) | N | **P** | **T** (order from state, i.e. reversed direction) | N | **S** (state-dependent rate; temperature as speed of time, arXiv:1005.2985) | N | **P** |
| **Barbour shape dynamics** (PRL 113, 181101, 141 cit.) | **T** (observer = "time capsule" configuration) | N | **P** | **S** (order/complexity generates the arrow) | **T** (Platonia is fixed) | N | **X** (scale is quotiented out by construction) | **S** (Platonia; finite configurations) |
| **Causal sets** (PRL 59, 521, 949 cit.; PRD 61, 024002) | N | **P** (causal/light-cone order *is* the geometry up to volume) | **P** | **S** ("order plus number equals geometry") | **T** (becoming is real but the grown past is fixed: opposite polarity to C5) | N | N | **S** (local finiteness is definitional) |
| **Penrose CCC** (*Cycles of Time*, 2010) | **P** (conformal rescaling; inversion is in the conformal group) | **S** (massless content in the far future becomes the next aeon's initial data: a genuine temporal-phase relation) | N | N | N | N | **P** (conformal rescaling relates scales across aeons) | **T** |
| **Bars 2T-physics** (hep-th/0606045) | **S** (one parent structure, many locally-generated 1T shadows via gauge fixing; SO(d,2) contains inversion) | **P** (conformal SO(d,2) is the massless-field symmetry) | **P** (two literal time coordinates; **T** because one is gauge-removed) | N | N | N | **P** (scale is part of the conformal group) | **P** |
| **Nottale scale relativity** (arXiv:0812.3857) | N | N | N | N | N | **P** (invariant scale plays a c-like role) | **S** (scale is the relativity-generating variable; the only such programme retrieved) | **P** |
| **Holographic RG** (hep-th/0212314) | N | N | **P** | **P** | N | N | **S** (scale *is* a geometric direction) but **T** (that direction is spacelike in AdS/CFT, not timelike) | **P** (holographic bound) |

**Reading of the table.** Three columns are nearly empty: **C2, C7, and the "geometric interiority" half of C1.** Those are PIF's genuine terrain. C3, C4, C5, C6, C8 all have strong existing partners, which means PIF can be positioned as "the existing timeless-universe consensus, plus three new commitments," which is a far stronger rhetorical position than "a new framework."

### 5.2 Novel-Terrain Map

**C1 (geometric interiority of the observer).**
- *To formalize:* what the inversion acts on. Specifically: an inversion map `I_p` associated with each locus `p`, its group (conformal group SO(2,4) is the natural candidate), and a rule by which `I_p` induces a temporal-linear chart.
- *Existing scaffold:* the conformal group's inversion primitive (`x^μ → x^μ/x²`); Dirac's 1936 d+2 linearization; covariant POVMs on a group (Höhn-Smith-Lock) generalized from the clock group to the conformal group; frame-dependent subsystem decomposition (arXiv:2103.01232).
- *Empirical anchors:* conformal invariance of massless fields (Cunningham-Bateman 1909); the delayed-choice corpus for constitutive registration.
- *Hardest obstacle:* the trinity theorem. If `I_p` acts within a fixed factorization, it is gauge-equivalent to a relational Dirac observable and adds nothing.

**C2 (light-gravity phase identity).**
- *To formalize:* "phase." A one-parameter family of substrate states with light at one end and matter/gravity at the other, plus a transition rule at "now."
- *Existing scaffold:* **conformal symmetry breaking.** Massless fields are conformally invariant; mass breaks it. If "phase" is the conformal-symmetry-breaking parameter, C2 becomes a standard piece of field theory rather than a new postulate. Also: causal-set "order determines geometry up to volume" (light-cone structure is the geometry); CCC's massless-far-future-to-next-aeon-initial-data relation.
- *Empirical anchors:* gravitationally-induced entanglement (Bose-Marletto-Vedral programme). If gravity and light are one substrate phenomenon at different phase, gravity should mediate entanglement in the way a quantum field does. Note the 2025 complications: Aziz & Howl argue in *Nature* that classical theories of gravity also produce entanglement `[SECONDARY-SOURCE ATTRIBUTION - primary not retrieved]`, and arXiv:2510.20991 shows certain semi-classical theories do not. arXiv:2511.07348 argues classical gravity cannot mediate entanglement. **The field is actively contested; do not present this anchor as settled.**
- *Hardest obstacle:* the CMB. See §4.8.

**C3-extended (multiple simultaneous temporal axes with coupling relations).**
- *To formalize:* a coupling tensor between axes. This does not exist anywhere and cannot be borrowed.
- *Existing scaffold:* clock-switching maps (Höhn-Vanrietvelde) give the transformation between two axes when only one is active. Generalizing "switch between" to "hold both, with coupling" is the well-defined next technical step. Bars's Sp(2,R) gauge structure is a template for how two time-like directions can coexist with a constraint relating them.
- *Empirical anchors:* the two-clock Moreva variant (E1/E2 below).
- *Hardest obstacle:* the brief's own requirement to specify coupling quantitatively. Until a coupling relation with a number in it exists, C3-extended is not a physical proposal.

**C6 (c as operation-rate).**
- *To formalize:* the precise sense in which the rate is unobservable from within but different between loci.
- *Existing scaffold:* Tomita-Takesaki modular flow; temperature-as-speed-of-time (arXiv:1005.2985); Smith-Ahmadi quantum time dilation (*Nat. Commun.* 11, 5360, 108 cit.).
- *Empirical anchors:* Nagel et al. 2015; Kostelecký-Russell tables; the 2024-2025 optical-clock proper-time-superposition proposals.
- *Hardest obstacle:* §3.1's tension. Unobservable-from-within and differently-measured-by-different-loci are in tension.

**C7 (scale-time coupling).**
- *To formalize:* the scale-time conversion factor. The brief requires it quantitatively. Nothing in the retrieved literature supplies it.
- *Existing scaffold:* holographic RG (scale as a geometric coordinate, with the caveat that it is spacelike in AdS/CFT); Nottale's scale relativity (scale as a relativity variable, with an invariant scale playing a c-like role); the dilatation generator of the conformal group, which is where scale already lives in the same algebra as inversion and translation. **That last point is the cleanest available route: if C1's inversion and C7's scale are both generators of the same conformal algebra, then a commutation relation between them *is* the scale-time coupling, and it is computable rather than postulated.** This is the single highest-value formal suggestion in this document.
- *Empirical anchors:* none identified that are specific to C7. This is the commitment with the weakest empirical footing.
- *Hardest obstacle:* direct contradiction with shape dynamics; and the fact that making the RG direction timelike is the unsolved dS/CFT problem.

### 5.3 Nearest-Ally Ranking

**1. The internal-QRF / trinity programme (Höhn, Smith, Lock, Vanrietvelde, Giacomini, Castro-Ruiz, Brukner).**
*Proximity:* highest. It is technically mature, actively published in *PRD*, *Quantum*, *NJP*, and *Nature Communications*, proven equivalent to PW and to Dirac observables, and it has already conceded the two theses PIF most needs: that dynamics is frame-relative, and that *what counts as a subsystem* is frame-relative.
*Borrow:* covariant POVMs for relational observables; clock-switching maps; perspective-neutral framework; the subsystem-relativity result.
*Resistance:* they will insist that any "geometric interior" be expressible as a POVM or a group action, and if it is, they will show by the trinity theorem that it is not new. **PIF's entire technical viability rests on whether it can produce a structure that survives this objection.**

**2. Rovelli's programme as a whole (RQM + partial observables + thermal time).**
*Proximity:* very high conceptually, moderate technically. RQM's "any physical system is an observer" is C1 minus the geometry. Partial observables is C3 minus the pluralism. Thermal time is C6 minus the c.
*Borrow:* the ontological licence (1286 citations makes "observer-relative facts" a citable mainstream position, not a fringe claim); modular flow; the partial-observable reformulation of mechanics as relations between variables.
*Resistance:* Rovelli is militantly anti-substrate. "Forget time" argues for no fundamental time *and* no underlying stuff. PIF posits a substrate. That is a genuine ontological clash, not a misunderstanding.

**3. Wheeler / participatory realism (Wheeler, Fuchs, Zeilinger-Brukner).**
*Proximity:* high in spirit, low in formalism.
*Borrow:* the name and the family membership. Fuchs's "participatory realism" gives PIF a pre-existing, defended, named category to join. The delayed-choice experimental corpus.
*Resistance:* QBism will reject geometric interiority as reifying the agent, which is the exact move QBism exists to refuse. Wheeler is dead and his programme was never formalized, so there is no live community to resist or adopt.

**4. Causal set theory (Sorkin, Dowker, Bombelli).**
*Proximity:* moderate, and higher than it looks on C4 and C8.
*Borrow:* "order plus number equals geometry" (the cleanest existing statement of C4); local finiteness (C8); classical sequential growth as a *covariant* model of becoming, which is the only technically respectable "becoming" in the corpus; Sorkin's counterexample to the block-universe argument.
*Resistance:* polarity clash on C5 (grown past is fixed); no place for C2 or C7; a strong methodological commitment to discreteness that PIF does not obviously share.

**5. Bars's 2T-physics.**
*Proximity:* structurally very high, sociologically low.
*Borrow:* the whole architecture: one (d,2) parent, many 1T holographic shadows from different gauge fixings. That is C1-plus-C3 in refereed form, with a Standard Model realization.
*Resistance:* minority programme with limited uptake; associating with it carries reputational cost without conferring credibility.

**6. Barbour's shape dynamics.**
*Proximity:* high on C3/C4/C8, **contradictory on C7.**
*Borrow:* Platonia; the complexity function C; the Janus-point derivation of arrows from unconfined dynamics without a selection principle; the PRL-first-then-book publication strategy.
*Resistance:* scale-quotienting is constitutive of the programme. There is no version of shape dynamics in which C7 holds.

**7. Holographic RG.** *Proximity:* narrow but deep on C7 only. *Borrow:* scale-as-coordinate. *Resistance:* it is a technology, not a programme, and it lives inside AdS/CFT with a spacelike radial direction.

**8. Nottale's scale relativity.** *Proximity:* the only programme that makes scale relativity-generating, so uniquely relevant to C7. *Borrow:* the resolution-dependence formalism. *Resistance:* essentially unengaged by the mainstream; citing it as an authority will cost more than it gains. Cite it as prior art, not as support.

**9. Penrose's CCC.** *Proximity:* closest existing thing to C2, which is unfortunate. *Borrow:* the conformal-rescaling-across-phases idea. *Resistance:* contested premise (entropy reduction in black-hole evaporation), no freely available technical exposition, unresolved conformal-factor ambiguity. **Recommendation: acknowledge as prior art on C2, do not lean on it.**

### 5.4 Formal Bridge Proposals

**Bridge 1: Perception-as-inversion reducing to Page-Wootters in the appropriate limit.**

*Construction.* Let the substrate carry an action of the conformal group `G = SO(2,4)`. To each locus `p` associate the inversion `I_p ∈ G` centred on `p`. Following Höhn-Smith-Lock, define the chart generated by `p` via a **covariant POVM for `G` centred on `I_p`**, rather than for the clock group `U(1)` or `ℝ`. Conditioning the global constraint-satisfying state on outcomes of this POVM defines `p`'s local chart.

*Reduction claim to be proved.* When the POVM is restricted to the one-parameter subgroup generated by the time-translation generator `P⁰` alone (i.e. when the conformal degrees of freedom other than time translation are suppressed), the construction must reduce exactly to the PW conditional state `|ψ_R(t)⟩ ∝ ⟨t|Ψ⟩`, and by the trinity theorem thereby to relational Dirac observables and to the relational Heisenberg picture.

*Extension claim.* The conformal generators *not* in that subgroup (dilatation `D`, special conformal `K^μ`, and the inversion itself) carry the content that PW does not have. Specifically: `D` carries C7 and `K^μ` carries the chart's finitude (C8), since special conformal transformations are exactly what map infinity to finite points.

*Why this is the right bridge.* It is the only construction identified that (a) reduces to a proven-equivalent mainstream formalism, (b) is expressed in machinery the target community already accepts, and (c) has non-trivial content in the extension, so the trinity theorem does not annihilate it. The extension content is not "within a factor," it is a larger group, which is exactly the escape route §3.1 identified as necessary.

*First deliverable to write:* the parameterized-particle example, done in this formalism, compared line by line against Gambini et al. 2009's worked parameterized particle and against Höhn-Smith-Lock's. If the propagator comes out right, PIF has a paper for *Physical Review D*.

**Bridge 2: Multi-axis time as an extension of single emergent time.**

*Construction.* Take Höhn-Vanrietvelde's clock-switching map `S_{AB}` between clocks A and B. Currently it is used to *change perspective*: you are in A's frame, or in B's. Instead, define the **perspective-neutral state** (which Vanrietvelde et al. already construct) and read off *both* conditioned charts simultaneously. The two charts are not independent: they are related by `S_{AB}`. Define the **temporal coupling tensor** `κ_{AB}` as the generator of `S_{AB}`, i.e. `S_{AB} = exp(κ_{AB})` in the appropriate parameterization.

*This is the quantitative coupling relation the brief demands, and it is computable from existing published formalism.* For the parameterized particle worked explicitly by Höhn-Vanrietvelde (switching between non-relativistic time and particle position as clock), `κ` can be computed today from their paper. That is a concrete, finite, checkable first calculation.

*What it buys:* PIF's twelve axes (PSR, TPAR, mnemonic, anticipatory, retentive, coupled/ecological, developmental, narrative, ritual/cyclic, dream, historical/cultural, deep/geological) become twelve choices of clock subsystem, and the coupling relations become twelve-choose-two coupling generators. **PIF should not attempt all twelve. It should do two, quantitatively, and show the method generalizes.** The obvious two: PSR (coordinate time) and TPAR (felt duration), because those are the two the framework most needs to relate and the two for which an operational distinction can be defined.

*Caveat to state honestly:* on the standard reading, `κ_{AB}` is a change of description, not a physical coupling. PIF's claim that the axes coexist rather than alternate is an *additional* postulate that this construction does not supply. It supplies the mathematics; PIF must supply the argument for reading it as coexistence, and that argument must have observable consequences or it is empty.

**Bridge 3: Scale-time coupling as an extension of RG scale-flow.**

*Construction, route A (preferred).* Use the conformal algebra directly. The dilatation generator `D` and the time-translation generator `P⁰` satisfy `[D, P⁰] = i P⁰` (standard conformal algebra). If PIF's scale-time conversion factor is to be more than a slogan, it should be readable off this commutator or a deformation of it. **The prediction structure: `[D, P⁰] = i P⁰` in the unbroken case means scale and time are already coupled with a fixed, non-adjustable relation, and the "scale-time conversion factor" is not a free parameter but is fixed by the algebra.** If PIF wants a free conversion factor, it must deform the algebra, and deformations of the conformal algebra are heavily constrained (Coleman-Mandula and its generalizations). **This is either PIF's cleanest derivation or its sharpest no-go, and it is a finite calculation that can be done in an afternoon.** It should be done before anything else in this section.

*Construction, route B.* Follow the holographic RG identification of RG scale with a bulk coordinate (hep-th/0212314; arXiv:2605.17209), then ask what it takes for that coordinate to be timelike rather than spacelike. Answer from the literature: that is the dS/CFT setting, which is much less well understood. Route B is honest but harder and less likely to yield a number soon.

*Empirical target either way:* a scale-dependent effect on time comparison. The 2024-2025 optical-clock proposals (superposed proper times; arXiv:2509.09573; *Quantum* 9, 1827 (2025)) provide the apparatus class in which a scale-time conversion factor of any plausible magnitude would show up as a systematic deviation, because those experiments compare clocks whose spatial delocalization scale is a controlled variable.

### 5.5 Experimental Program

Ranked by (discriminating power) × (feasibility). "Discriminates against" names the specific rival that would be ruled out.

**E1. Clock-dimension sweep in the Moreva apparatus. [Highest priority.]**
*Design:* replicate Moreva et al. 2014 with a clock subsystem of controllable Hilbert-space dimension `d_C` (e.g. by using `n` photon polarization qubits, or a photonic qudit with tunable dimension), and measure the fidelity of the emergent Schrödinger evolution as a function of `d_C`.
*Discriminates against:* Adlam's claim that operational content appears only in the large-reference-system limit. PW as standardly interpreted predicts degradation at small `d_C`. PIF, which asserts every locus performs the operation, predicts operational content persists at small `d_C`.
*Feasibility:* high. The apparatus exists; the modification is incremental; the 2014 paper is 12 years old and the photonics is far better now.
*Discriminating power:* high, and it is the only design identified that tests a PIF-versus-mainstream difference with current technology.
*Failure mode for PIF:* if the content degrades exactly as PW predicts, C1's "every locus" claim is in trouble.

**E2. Two-clock Moreva variant with measured coupling.**
*Design:* tripartite entangled state; two independent clock subsystems A and B; condition on each; measure whether the relation between the two conditioned histories matches the Höhn-Vanrietvelde `S_{AB}`, and extract `κ_{AB}` experimentally.
*Discriminates against:* nothing yet, on the first pass. Its value is that it produces the *first measured value* of a temporal-axis coupling generator, which converts C3-extended from a claim into a measured quantity.
*Feasibility:* high-moderate. Three-photon entanglement with two polarization clocks is routine.
*Priority:* second, because it is foundational infrastructure for C3 rather than a discriminating test.

**E3. Re-instantiation test (C5).**
*Design:* prepare a PW-type clock-plus-system state; condition on clock reading `t₁` and record; apply a unitary to the *clock* only; re-condition on `t₁`. Standard QM predicts the second conditioning returns the same conditional state (up to the known clock unitary). PIF's C5, if it means anything operationally, must predict a deviation, or must explicitly predict no deviation and thereby give up empirical content for C5.
*Discriminates against:* the deflationary reading of delayed choice, if a deviation is found.
*Feasibility:* high.
*Discriminating power:* potentially decisive, but **only if PIF first commits to a predicted deviation**. As written, C5 does not predict one. **This experiment cannot be run until PIF's theorists make C5 quantitative. That is a task, not an experiment.**

**E4. Genuinely-delayed delayed-choice with quantum memory.**
*Design:* the 2025 proposal for an operationally well-defined delayed-choice quantum eraser using a multimode quantum memory to supply a controlled and verifiable delay.
*Discriminates against:* the objection that existing delayed-choice implementations are not genuinely delayed.
*Feasibility:* moderate; the proposal exists and the memory technology is maturing.
*Note:* this is not a PIF experiment; it is an experiment PIF should watch, because it sharpens the empirical base PIF wants to build C5 on. PIF gains nothing if the deflationary reading is confirmed again, and gains a great deal if it is not.

**E5. Optical-clock proper-time superposition with controlled delocalization scale (C7).**
*Design:* the existing 2024-2025 proposals (trapped-atom superposition of heights reading a superposition of proper times; atom interferometer as freely falling clock, implementable at MAGIS-100 with no additional requirements; optical-ion-clock proper-time signatures, arXiv:2509.09573). Add: sweep the delocalization scale and look for a systematic residual scaling with it beyond the predicted relativistic and quantum-time-dilation terms.
*Discriminates against:* standard QM + GR, if a scale-dependent residual is found.
*Feasibility:* moderate-to-high; MAGIS-100 implementation reportedly requires no additional apparatus.
*Discriminating power:* high **if and only if PIF supplies a predicted magnitude for the scale-time conversion factor.** Without a number, a null result cannot falsify PIF, which is fatal to the framework's own falsifiability commitments. See §5.4 Bridge 3 route A: the conformal algebra may fix that number without free parameters.

**E6. Gravitationally-induced entanglement (C2), as a watching brief.**
*Design:* the Bose-Marletto-Vedral programme.
*Status:* actively contested as of 2025-2026. Marletto & Vedral published a 2025 review of quantum-information methods for lab-based quantum-gravity tests; Aziz & Howl argue in *Nature* (2025) that classical gravity theories can produce entanglement `[SECONDARY ATTRIBUTION, PRIMARY NOT RETRIEVED]`; arXiv:2511.07348 argues the opposite; arXiv:2510.20991 shows certain semi-classical theories generate none.
*Recommendation:* do not build a PIF prediction on this until the theoretical dispute settles. If C2 is right that light and gravity are one substrate phenomenon, PIF should be able to say *which side of this dispute it is on*, and saying so is a cheap, immediate, falsifiable commitment. **Making that commitment publicly, now, before the dispute resolves, would be the single most credibility-generating act available to the framework.**

**Not recommended.** Any experiment framed around consciousness, brain-scale coherence, or observer-as-mind. The decoherence objection will terminate the conversation and the Putnam-Shimony taboo (§4.7) will do the rest. PIF's C1 does not require any of it. Keep it out.

---

## 6. Anti-Hallucination Log

**Verified with primary or authoritative-secondary confirmation:** Page & Wootters 1983 (DOI, journal, volume, page, abstract content, 538 cit.); Moreva et al. 2014 (DOI, arXiv:1310.4691, authors, 144 cit.); Isham gr-qc/9210011 (984 cit., NATO Salamanca provenance); Anderson arXiv:1009.2157 (v3 date, taxonomy); Kuchař 1992 (proceedings pagination and IJMPD 20 (2011) 3-86 reprint); Höhn-Smith-Lock arXiv:1912.00033 / PRD 104, 066001 (184 cit., content); arXiv:2007.00580 relativistic extension; Gambini-Porto-Pullin-Torterolo PRD 79, 041501 (107 cit.); Marletto-Vedral PRD 95, 043510 (84 cit.); Adlam *Found. Phys.* 52 (2022), arXiv:2203.06755 (15 cit., three critiques); Connes-Rovelli CQG 11, 2899 (Tomita-Takesaki mechanism); Rovelli RQM IJTP 35, 1637 (1286 cit.); Rovelli "Partial observables" PRD 65, 124013 (344 cit.); Rovelli "Forget time" arXiv:0903.3832 (172 cit.); Bombelli-Lee-Meyer-Sorkin PRL 59, 521 (949 cit.); Rideout-Sorkin PRD 61, 024002 (329 cit.); Sorkin gr-qc/0703098 (54 cit.); Barbour-Koslowski-Mercati PRL 113, 181101 (141 cit.); Barbour-Koslowski arXiv:1604.03956 (13 cit.); Höhn-Vanrietvelde NJP 22, 123048 (88 cit.); Smith-Ahmadi *Nat. Commun.* 11, 5360 (108 cit.); Kim et al. PRL 84, 1 (517 cit.); Manning et al. *Nat. Phys.* 11, 539 (161 cit.); Jacques et al. *Science* 315, 966 (count unreliable); Nagel et al. *Nat. Commun.* 6, 8174 with the (9.2 ± 10.7) × 10^-19 bound (fetched from arXiv:1412.6954); Kostelecký-Russell *Rev. Mod. Phys.* 83, 11, arXiv:0801.0287 v19 (Feb 2026); Varela *JCS* 3, 330-349 (1996); Fuchs arXiv:1601.04360; conformal-group inversion decomposition and Dirac 1936 six-cone; Cunningham-Bateman 1909 conformal covariance of Maxwell.

**Flagged `[UNVERIFIED]` or partially verified:**
- DeWitt 1967 *Phys. Rev.* 160, 1113 exact citation: not independently retrieved; universally attributed.
- Wheeler 1990 pagination: three inconsistent page ranges in secondary sources. Cite volume, not pages.
- Wheeler "Law without Law" pagination: not retrieved.
- The quotation "The past is not really the past until it has been registered in the present": attributed to Wheeler throughout the brief and consistent with all retrieved material, but **exact wording and source essay not confirmed.**
- Barbour, *The End of Time* (1999) and *The Janus Point* (2020): not independently verified this pass; uncontroversially attributed.
- Giovannetti-Lloyd-Maccone "Quantum time" (2015): located in citing literature; DOI not independently retrieved.
- Herrmann et al. rotating optical cavity Δc/c = (0.6 ± 1.2) × 10^-17: located via search summary, DOI not independently retrieved.
- Ma et al. 2013 PNAS "Quantum erasure with causally disconnected choice": URL confirmed, full citation details not retrieved.
- Aziz & Howl 2025 *Nature* result on classical gravity producing entanglement: secondary attribution only.
- Richard Healey's pragmatist QM: named in the supplement's target list; **not searched this pass** (budget), included as a lead only.
- Penrose-Hameroff Orch-OR: not searched this pass.
- Abramsky-Brandenburger contextuality sheaves as machinery for Q1: **suggested as a lead, not retrieved.**
- CPT / T-violation precision numbers: **not retrieved; search budget exhausted.** Kostelecký-Russell is the correct entry point for a follow-up pass.

**Explicitly searched and NOT found (report as absences, not as gaps in effort):**
- No independent critical assessment of Nottale's scale relativity. Searches returned only supportive or author-adjacent overviews. This indicates non-engagement by the mainstream, which is distinct from refutation. State it that way.
- No source addressing why neurophenomenology has not penetrated physics. The structural explanation offered in §4.7 is **my inference from Varela's primary text**, labelled as such, not a retrieved claim.
- No programme in the retrieved corpus proposing that smaller scales are more future-ward (C7's specific form). Genuinely unattempted as far as this search reached.
- No programme identifying light and gravity as temporal phases of one substrate (C2). Nearest is CCC, and the resemblance is partial.
- No programme giving the observer geometric interior structure (C1's distinctive move). Genuinely unattempted.
- No formalization of Page-Wootters with multiple *simultaneous* temporal axes. Many-clocks-one-at-a-time is well developed; many-at-once is not.

---

## 7. Bibliography

**Problem of time, canonical.**
- DeWitt, B. S. (1967). "Quantum Theory of Gravity. I. The Canonical Theory." *Phys. Rev.* 160, 1113. `[NOT INDEPENDENTLY VERIFIED]`
- Kuchař, K. (1992). "Time and Interpretations of Quantum Gravity." *Proc. 4th Canadian Conf. on GR and Relativistic Astrophysics*, World Scientific, 211-314. Reprinted *Int. J. Mod. Phys. D* 20 (2011) 3-86.
- Isham, C. J. (1993). "Canonical Quantum Gravity and the Problem of Time." arXiv:gr-qc/9210011; NATO Sci. Ser. C 409, 157. DOI 10.1007/978-94-011-1980-1_6. [984]
- Anderson, E. (2012). "The Problem of Time in Quantum Gravity." arXiv:1009.2157v3.
- Anderson, E. (2019). "A Local Resolution of the Problem of Time. I." arXiv:1905.06200.

**Page-Wootters and relational quantum dynamics.**
- Page, D. N. & Wootters, W. K. (1983). "Evolution without evolution: Dynamics described by stationary observables." *Phys. Rev. D* 27, 2885. DOI 10.1103/PhysRevD.27.2885. [538]
- Gambini, R., Porto, R. A., Pullin, J., Torterolo, S. (2009). "Conditional probabilities with Dirac observables and the problem of time in quantum gravity." *Phys. Rev. D* 79, 041501(R). arXiv:0809.4235. [107]
- Marletto, C. & Vedral, V. (2017). "Evolution without evolution and without ambiguities." *Phys. Rev. D* 95, 043510. arXiv:1610.04773. [84]
- Höhn, P. A., Smith, A. R. H., Lock, M. P. E. (2021). "Trinity of relational quantum dynamics." *Phys. Rev. D* 104, 066001. arXiv:1912.00033. [184]
- Höhn, P. A., Smith, A. R. H., Lock, M. P. E. (2021). "Equivalence of approaches to relational quantum dynamics in relativistic settings." *Front. Phys.* 9, 587083. arXiv:2007.00580.
- Adlam, E. (2022). "Watching the Clocks: Interpreting the Page-Wootters Formalism and the Internal Quantum Reference Frame Programme." *Found. Phys.* 52(5). arXiv:2203.06755. [15]
- Moreva, E., Brida, G., Gramegna, M., Giovannetti, V., Maccone, L., Genovese, M. (2014). "Time from quantum entanglement: an experimental illustration." *Phys. Rev. A* 89, 052122. arXiv:1310.4691. [144]
- Giovannetti, V., Lloyd, S., Maccone, L. (2015). "Quantum time." *Phys. Rev. D* 92, 045033. `[PARTIALLY VERIFIED]`
- "Relational dynamics and Page-Wootters formalism in group field theory." *Quantum* 9, 1610 (2025).
- "Parallel-in-time quantum simulation via Page and Wootters quantum time." *Phys. Rev. Research* (2026).
- "Measuring time in a timeless universe." *Phys. Rev. D* (2026).

**Quantum reference frames.**
- Höhn, P. A. & Vanrietvelde, A. (2020). "How to switch between relational quantum clocks." *New J. Phys.* 22, 123048. arXiv:1810.04153. [88]
- Vanrietvelde, A., Höhn, P. A., Giacomini, F., Castro-Ruiz, E. (2020). "A change of perspective: switching quantum reference frames via a perspective-neutral framework." *Quantum* 4, 225.
- Giacomini, F., Castro-Ruiz, E., Brukner, Č. (2019). "Quantum mechanics and the covariance of physical laws in quantum reference frames." *Nat. Commun.* 10.
- Castro-Ruiz, E., Giacomini, F., Belenchia, A., Brukner, Č. (2020). "Quantum clocks and the temporal localisability of events in the presence of gravitating quantum systems." *Nat. Commun.* 11.
- "Quantum Relativity of Subsystems." arXiv:2103.01232.
- "Spacetime Quantum Reference Frames and superpositions of proper times." *Quantum* 5, 508 (2021). arXiv:2101.11628.
- "Measurement events relative to temporal quantum reference frames." arXiv:2308.10967.
- "Algebraic properties of quantum reference frames: Does time fluctuate?" arXiv:2211.04520.

**Wheeler, participatory universe, delayed choice.**
- Wheeler, J. A. (1990). "Information, Physics, Quantum: The Search for Links." In Zurek, W. H. (ed.), *Complexity, Entropy, and the Physics of Information*, Addison-Wesley. `[PAGINATION UNVERIFIED]`
- Wheeler, J. A. (1983). "Law without Law." In Wheeler & Zurek (eds.), *Quantum Theory and Measurement*, Princeton UP. `[PAGINATION UNVERIFIED]`
- Jaeger, G. (2022). "On Wheeler's Quantum Circuit." Springer. DOI 10.1007/978-3-031-12986-5_2.
- Fuchs, C. A. (2016). "On Participatory Realism." arXiv:1601.04360.
- Kim, Y.-H., Yu, R., Kulik, S. P., Shih, Y., Scully, M. O. (2000). "Delayed 'Choice' Quantum Eraser." *Phys. Rev. Lett.* 84, 1. arXiv:quant-ph/9903047. [517]
- Jacques, V. et al. (2007). "Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment." *Science* 315, 966-968. DOI 10.1126/science.1136303. [count unreliable]
- Ma, X.-S. et al. (2013). "Quantum erasure with causally disconnected choice." *PNAS* 110.
- Manning, A. G., Khakimov, R. I., Dall, R. G., Truscott, A. G. (2015). "Wheeler's delayed-choice gedanken experiment with a single atom." *Nat. Phys.* 11, 539. DOI 10.1038/nphys3343. [161]
- "Temporal Wheeler's delayed-choice experiment based on cold atomic quantum memory." *npj Quantum Inf.* (2020). DOI 10.1038/s41534-020-00301-1.
- "A generalized multipath delayed-choice experiment on a large-scale quantum nanophotonic chip." *Nat. Commun.* 12 (2021). DOI 10.1038/s41467-021-22887-6.
- "Observations of the delayed-choice quantum eraser using coherent photons." *Sci. Rep.* 13 (2023). DOI 10.1038/s41598-023-36590-7.
- Qureshi, T. (2020). "Demystifying the Delayed-Choice Quantum Eraser." *Eur. J. Phys.* arXiv:1908.03920.
- Qureshi, T. (2025). "The Enigma of Delayed Choice Quantum Eraser." arXiv:2510.23539.

**Rovelli programme.**
- Rovelli, C. (1996). "Relational Quantum Mechanics." *Int. J. Theor. Phys.* 35, 1637-1678. arXiv:quant-ph/9609002. DOI 10.1007/BF02302261. [1286]
- Connes, A. & Rovelli, C. (1994). "Von Neumann algebra automorphisms and time-thermodynamics relation in generally covariant quantum theories." *Class. Quantum Grav.* 11, 2899-2918. DOI 10.1088/0264-9381/11/12/007. [97, split record]
- Rovelli, C. (2002). "Partial observables." *Phys. Rev. D* 65, 124013. arXiv:gr-qc/0110035. [344]
- Rovelli, C. (2011). "'Forget time'." *Found. Phys.* 41(9), 1475-1490. arXiv:0903.3832. [172]
- Laudisa, F. & Rovelli, C. "Relational Quantum Mechanics." *Stanford Encyclopedia of Philosophy* (2002, rev. 2019).
- van Fraassen, B. (2010). "Rovelli's World." *Found. Phys.*
- Smerlak, M. & Rovelli, C. (2007). "Relational EPR." *Found. Phys.*
- Rovelli, C. (2010). "Thermal time and the Tolman-Ehrenfest effect: temperature as the 'speed of time'." arXiv:1005.2985.

**Barbour and shape dynamics.**
- Barbour, J. (1999). *The End of Time.* `[NOT INDEPENDENTLY VERIFIED]`
- Barbour, J. (2020). *The Janus Point.* `[NOT INDEPENDENTLY VERIFIED]`
- Barbour, J., Koslowski, T., Mercati, F. (2013). "A gravitational origin of the arrows of time." arXiv:1310.5167.
- Barbour, J., Koslowski, T., Mercati, F. (2014). "Identification of a Gravitational Arrow of Time." *Phys. Rev. Lett.* 113, 181101. arXiv:1409.0917. [141]
- Barbour, J. & Koslowski, T. (2016). "Janus Points and Arrows of Time." arXiv:1604.03956. [13]
- Mercati, F. (2014). "A Shape Dynamics Tutorial." arXiv:1409.0105.
- "Pure Shape Dynamics." arXiv:2503.00996 (2025).
- "Pure shape dynamics, self-subsisting structures, and the nature of time." arXiv:2407.21132 (2024).

**Causal sets.**
- Bombelli, L., Lee, J., Meyer, D., Sorkin, R. D. (1987). "Space-time as a causal set." *Phys. Rev. Lett.* 59, 521. [949]
- Rideout, D. P. & Sorkin, R. D. (2000). "Classical sequential growth dynamics for causal sets." *Phys. Rev. D* 61, 024002. arXiv:gr-qc/9904062. [329]
- Sorkin, R. D. (2007). "Relativity Theory Does Not Imply that the Future Already Exists: A Counterexample." arXiv:gr-qc/0703098; in *Relativity and the Dimensionality of the World*, Springer FTP. [54]

**Conformal, cyclic, and scale programmes.**
- Penrose, R. (2010). *Cycles of Time: An Extraordinary New View of the Universe.*
- "Toward fixing a framework for conformal cyclic cosmology." *Gen. Relativ. Gravit.* (2023). DOI 10.1007/s10714-023-03142-3.
- Bars, I. (2006). "The Standard Model of Particles and Forces in the Framework of 2T-physics." arXiv:hep-th/0606045.
- Bars, I. (2010). "Gauge Symmetry in Phase Space, Consequences for Physics and Spacetime." arXiv:1004.0688.
- Dirac, P. A. M. (1936). Conformal-space wave equations (the "six-cone"). `[PRIMARY NOT RETRIEVED; content confirmed via multiple secondary sources]`
- Cunningham (1909) and Bateman (1909), conformal covariance of Maxwell's equations. `[PRIMARY NOT RETRIEVED]`
- Nottale, L. (2008). "Scale relativity and fractal space-time: theory and applications." arXiv:0812.3857.
- Fukuma, M., Matsuura, S., Sakai, T. (2003). "Holographic Renormalization Group." *Prog. Theor. Phys.* 109, 489. arXiv:hep-th/0212314.
- "Emergent AdS Geometry and Black Hole Thermodynamics from Functional Renormalization Group." arXiv:2605.17209 (2026).

**Empirical bounds.**
- Nagel, M., Parker, S. R., Kovalchuk, E. V., Stanwix, P. L., Hartnett, J. G., Ivanov, E. N., Peters, A., Tobar, M. E. (2015). "Direct Terrestrial Test of Lorentz Symmetry in Electrodynamics to 10^-18." *Nature Communications* 6, 8174. arXiv:1412.6954.
- Kostelecký, V. A. & Russell, N. (2011, rev. 2026). "Data Tables for Lorentz and CPT Violation." *Rev. Mod. Phys.* 83, 11. arXiv:0801.0287 v19.
- Smith, A. R. H. & Ahmadi, M. (2020). "Quantum clocks observe classical and quantum time dilation." *Nat. Commun.* 11, 5360. DOI 10.1038/s41467-020-18264-4. arXiv:1904.12390. [108]
- "Quantum time dilation: A new test of relativistic quantum theory." arXiv:2004.10810.
- "Quantum signatures of proper time in optical ion clocks." arXiv:2509.09573 (2025).
- "Witnessing mass-energy equivalence with trapped atom interferometers." *Quantum* 9, 1827 (2025).
- "Atom interferometer as a freely falling clock for time-dilation measurements." *Quantum Sci. Technol.* (2024). DOI 10.1088/2058-9565/ad9e2e.
- "On the feasibility of detecting quantum delocalization effects on relativistic time dilation in optical clocks." *Quantum Sci. Technol.* (2024). DOI 10.1088/2058-9565/ad752c.
- "Measuring gravitational time dilation with delocalized quantum superpositions." *Phys. Rev. D* 104, 084001 (2021).
- "Classical gravity cannot mediate entanglement." arXiv:2511.07348.
- "Absence of gravitationally induced entanglement in certain semi-classical theories of gravity." arXiv:2510.20991.

**Observer, phenomenology, disciplinary gap.**
- Varela, F. J. (1996). "Neurophenomenology: A Methodological Remedy for the Hard Problem." *Journal of Consciousness Studies* 3(4), 330-349.
- Lutz, A. & Thompson, E. (2003). "Neurophenomenology." *Journal of Consciousness Studies*.
- Ismael, J. *The Situated Self*; *How Physics Makes Us Free*; "From Physical Time to Human Time"; "Passage, Flow, and the Logic of Temporal Perspectives" (jenanni.com).
- d'Espagnat, B. (2006). *On Physics and Philosophy.* Princeton UP.
- Stapp, H. P. *Mind, Matter and Quantum Mechanics.* Springer Frontiers Collection.
- Healey, R. Pragmatist quantum theory. `[LEAD ONLY - NOT SEARCHED THIS PASS]`

---

## 8. Cross-Reference to Master Brief Section 4

The master brief's base Section 4 targets are all discharged here: Wheeler-DeWitt primary and review literature (§2.1); Barbour including *The End of Time*, *The Janus Point*, and the shape-dynamics technical papers with Koslowski and Mercati (§2.4, and the C7 contradiction in §5.1, which is the most consequential single result for the master brief's Section 4); Rovelli's thermal time hypothesis from Connes-Rovelli 1994 forward (§2.4, §3.1, §4.6); LQG treatment of time (covered via Anderson's review commentary and via Rovelli's partial-observables programme, which is the LQG-adjacent route; a dedicated LQG-spin-foam pass is **not** done here and should be flagged for a follow-up if the master brief needs it); causal set theory including Sorkin and Bombelli-Lee-Meyer-Sorkin 1987 (§2.4); Page-Wootters 1983 with Moreva et al. 2014 (§2.2); and the problem-of-time reviews Kuchař 1992, Isham 1993, Anderson 2012 (§2.1).

Extensions beyond the base spec, added under the supplement's authority: the Höhn-Smith-Lock trinity and the full internal-QRF programme; the Kuchař-objection resolution history; the complete delayed-choice landscape through 2025; QBism and participatory realism as Wheeler's formalized descendant; Bars's 2T-physics and Nottale's scale relativity as previously unmapped adjacencies for C3 and C7; holographic RG as scaffold for C7; the conformal-group inversion primitive as scaffold for C1 and C2; the disciplinary-gap history including the Putnam-Shimony taboo; and quantitative empirical bounds for C6.

**Open items for a follow-up pass, in priority order:** (1) CPT and T-violation precision numbers from the Kostelecký-Russell tables; (2) a dedicated LQG and spin-foam treatment of time; (3) Healey's pragmatist quantum theory; (4) the Abramsky-Brandenburger sheaf machinery as a candidate formalism for Q1; (5) primary verification of the Wheeler quotation and pagination; (6) Penrose-Hameroff Orch-OR for completeness of the disciplinary-gap history.
