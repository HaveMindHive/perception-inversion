# Section 6 — Foundations of Distance, C-Constancy, and Space Measurement

**Evidence map for the Perception-Inversion Framework (PIF)**
Primary relevance: **Commitment 6** (c as operation-rate; measured invariance as artifact of measurement being internal to the operation) and **Commitment 7** (scale-time coupling).
Secondary relevance: Commitments 1, 3, 8.

Compiled 2026-08-22.

---

## 0. Tooling and verification note (required disclosure)

**Tool substitution.** alphaXiv, Elicit, Consensus, and Scholar Gateway were not available. All retrieval was done with `WebSearch` + `WebFetch` against arXiv (abstract pages and the official `export.arxiv.org` API), publisher pages (A&A, MNRAS/Oxford, IOP, APS), and INSPIRE-HEP.

**Retrieval limits encountered:**

- The session's WebSearch budget (200 calls) was exhausted partway through; the remainder of verification was done by direct `WebFetch` of arXiv and publisher URLs. Two intended searches (Planck-XXIV via search; Mittal et al. via search) were instead satisfied by direct fetch.
- **NASA ADS returned HTTP 405 to automated fetch**, so *citation counts were generally not retrievable*. Where a citation count appears below it is attributed to the specific service that reported it and marked as such. Absence of a citation count in this document means "not retrievable," not "uncited."
- Where an abstract was read through a summarizing fetch rather than quoted from the publisher's own page, the entry is marked `[summary-fetch]`. Where a numeric value comes only from a search-result snippet and was **not** confirmed against the source document, it is marked `[SNIPPET-ONLY]`.
- Papers dated 2025–2026 were retrieved live from the arXiv API in this session; their IDs, titles and author lists are real, but one-line result characterizations for the bulk listing are summarizer-derived and marked accordingly.

**Explicit negative results (anti-hallucination):**

- No paper was found that directly tests, or even formulates, the proposition in Commitment 6 that *loci with radically different operational structure could measure different c*. The nearest formal literature is the conventionality-of-synchronization program (§6.2.3) and the Standard-Model Extension (SME) test framework (§6.3), neither of which is the same claim. **There is no existing empirical literature aimed at Commitment 6 as stated.**
- Searching for a "Murphy et al. rebuttal" of Webb et al. did **not** turn up a retraction or a paper by Murphy asserting the dipole is false. Murphy is a *co-author* on the principal dipole papers. The critical work is Whitmore & Murphy (2015) on instrumental systematics, which weakens rather than refutes. The framing "Webb vs. Murphy" in the assignment brief is not an accurate description of the literature; see §6.5.2.
- "Petrov et al. 2006" (named in some secondary literature as an Oklo bound) did not surface in an arXiv search for Oklo + fine structure constant. The corresponding 2006–2007 Oklo reanalysis that *did* surface is Gould, Sharapov & Lamoreaux. Treat any citation of "Petrov et al. 2006" as `[UNVERIFIED]` until checked against Phys. Rev. C directly.

---

## (i) State of the field

### 6.1 What "distance" is, operationally — the assumption stack

Cosmological distance is not measured. It is *inferred* through a stack of assumptions, each of which is a separate physical hypothesis. The stack, from the bottom:

1. **Geometric anchors** (parallax, masers, detached eclipsing binaries) — assumes Euclidean local geometry and rigid rods over the baseline.
2. **Standard candles / rulers** (Cepheids, TRGB, JAGB, Miras, SBF, SNe Ia, BAO) — assumes the calibrating physics (metallicity, crowding, population age, dust law, progenitor channel) is the same *there and then* as *here and now*.
3. **A metric** to convert observed flux/angle into a distance — assumes FLRW.
4. **Reciprocity** — Etherington's theorem, which gives $D_L = (1+z)^2 D_A$ *provided* photon number is conserved, photons travel on null geodesics of a metric theory, and geodesics have no torsion coupling.

Point 4 is the deepest and the least often examined. The Etherington (1933) reciprocity relation is what makes "the distance" a single number rather than two unrelated observables. It is testable, and it has been tested; see §6.4.4.

**Current state, distance ladder (2026).** The ladder is now best described not as rungs but as a *covariance network*: shared systematics (metallicity, crowding, zero-point) propagate across supposedly independent routes. The most recent comprehensive review (Chen & Wang 2026) organizes it as Level 0 geometric anchors → Level 1 stellar indicators (Cepheid, TRGB, JAGB, Mira, SBF) → Level 2 Hubble-flow probes (Tully–Fisher, SNe II), and reports $H_0 = 73.30 \pm 0.92$ km s⁻¹ Mpc⁻¹ when the Cepheid–SN Ia route is combined with six alternatives. That remains >5σ from Planck ΛCDM. The competing CCHP/Freedman program using JWST TRGB/JAGB reports substantially lower values (≈68.8–70.0). **Consensus position:** the tension is real and not obviously a ladder error. **Minority position (well-argued):** it is a ladder error, specifically in the Cepheid crowding/metallicity treatment.

Relevance to PIF: the framework should note that the *disagreement itself* is evidence that "distance" is theory-laden to a degree of several percent, which is far larger than any of the c-constancy bounds discussed below. Whatever PIF says about distance, it has several percent of slack in the astronomical rungs and essentially none in the local metrology.

### 6.2 What "c" is — three distinct questions that get conflated

This is the single most important clarification for Commitment 6, and the literature is unusually clear about it.

#### 6.2.1 c is a *definition*, not a measurement

Since the 1983 CGPM redefinition of the metre, and reinforced by the 2019 SI redefinition, $c \equiv 299\,792\,458$ m s⁻¹ **exactly**, by fiat. The metre is *defined* from c. Therefore "has c changed?" is, in SI units, not a physical question — it is a question about the metre. Any experiment claiming to measure a change in c is, on inspection, measuring a change in some dimensionless ratio.

#### 6.2.2 Only dimensionless quantities are observer-independent

The operative dimensionless quantities are:

- $\alpha = e^2/4\pi\varepsilon_0\hbar c \approx 1/137.036$ (fine-structure constant)
- $\mu = m_p/m_e \approx 1836.15$ (proton-to-electron mass ratio)
- $\alpha_s$, $G m_p^2/\hbar c$, etc.

**Every empirical bound quoted in this section as a "c bound" is really a bound on $\alpha$, on $\mu$, or on the *anisotropy* of light propagation relative to matter within a single frame.** This is not a technicality — it is the entire structure of the constraint, and it is the location of PIF's largest loophole (§ deliverable, Loophole L2).

#### 6.2.3 "c" plays at least four different roles

Ellis & Uzan's analysis is the canonical source here and should be treated as required reading for anyone proposing a varying-c theory.

> **Ellis, G.F.R. & Uzan, J.-P. (2005), "'c' is the speed of light, isn't it?", *American Journal of Physics* 73, 240.** arXiv: gr-qc/0305099.

They distinguish (their notation, paraphrased): $c_{\rm ST}$, the constant in the spacetime metric relating time and space units; $c_{\rm EM}$, the propagation speed of electromagnetic waves; $c_{\rm grav}$, the constant in the Einstein field equations relating curvature to stress-energy; and $c_{\rm S}$, the limiting speed in the Lorentz transformations. In standard physics all four are numerically equal; **that equality is a physical hypothesis, not a definition.** A coherent VSL theory must state which of the four varies and then re-derive the conservation laws, because making a former constant dynamical generically breaks Bianchi identities and stress-energy conservation.

This is *directly usable* by PIF. Commitment 6 ("c is the characteristic rate of the substrate operation") is naturally read as a statement about $c_{\rm ST}$ / $c_{\rm S}$ — a chart-generation rate — while every laboratory bound below is a bound on $c_{\rm EM}$ relative to matter, or on $\alpha$. **PIF should adopt the Ellis–Uzan decomposition explicitly and say which c it is talking about.** Failure to do so is the standard reason VSL papers are dismissed.

#### 6.2.4 The one-way speed of light is conventional

> **Anderson, R., Vetharaniam, I. & Stedman, G.E. (1998), "Conventionality of synchronisation, gauge dependence and test theories of relativity", *Physics Reports* 295, 93–180.**
> Companion philosophical treatment: *Stanford Encyclopedia of Philosophy*, "Conventionality of Simultaneity" (https://plato.stanford.edu/entries/spacetime-convensimul/).

Every terrestrial and astronomical measurement of light speed is a **two-way** (round-trip) measurement, or is reduced to one by an assumed synchronization convention. The one-way speed is fixed only once you *choose* a simultaneity convention (Einstein's $\varepsilon = 1/2$). Anderson et al. formalize this as a synchronization *gauge*, recast the Mansouri–Sexl test theory to be gauge-consistent, and argue Malament's uniqueness proof for standard simultaneity is erroneous.

**Status:** this is a *live minority position in philosophy of physics*, not a fringe one — it is published in Physics Reports and treated seriously in SEP. The majority working-physicist position is that the conventionality is real but empty (a gauge choice with no observable content). The strongest version of each side:

- *Conventionality is substantive:* the empirical content of SR is exhausted by two-way results plus the Mansouri–Sexl parameters; one-way anisotropy is a free function, so a theory that says "the one-way structure is generated by the observer" is not thereby refuted by any existing experiment.
- *Conventionality is empty:* any $\varepsilon \neq 1/2$ theory is related to standard SR by a coordinate transformation and predicts identical invariants; naming it a different physics is a category error.

**Relevance to PIF: this is the strongest existing formal foothold for Commitment 6 and for Commitment 1.** PIF's claim that the temporal-linear chart is *generated by the locus* is a physical proposal about what fixes the synchronization gauge. If PIF can derive $\varepsilon$ (or a locus-dependent $\varepsilon$) from its inversion operation, it converts a conventionality into a prediction — which is exactly what the Anderson–Vetharaniam–Stedman framework is set up to test.

### 6.3 Laboratory bounds — isotropy of light propagation

These are the tightest numbers in all of physics on anything c-like.

| Experiment | Bound | Source |
|---|---|---|
| Rotating optical cavity, 1 yr of data | anisotropy $\Delta c / c \sim 1\times10^{-17}$ | Herrmann, Senger, Möhle, Nagel, Kovalchuk & Peters (2009), *Phys. Rev. D* **80**, 105011; arXiv:1002.1284 |
| Cryogenic sapphire + optical, 9 boost/rotation coefficients | orientation-dependent $\Delta\nu/\nu = (9.2 \pm 10.7)\times10^{-19}$, 95% CL | Nagel, Parker, Kovalchuk, Stanwix, Hartnett, Ivanov, Peters & Tobar (2015), *Nature Communications* **6**, 8174; arXiv:1412.6954 |
| Rotating cryogenic optical cavities | $(\tilde\kappa_{e-})^{ZZ} = (-2.9\pm2.2)\times10^{-14}$ | Schiller, Antonini & Okhapkin (2005), arXiv:physics/0510169 |
| Odd-parity asymmetric ring resonator | $\tilde\kappa_{\rm tr} = (3.4 \pm 6.2)\times10^{-9}$ | Baynes, Luiten & Tobar (2011), arXiv:1108.5414 |
| Comprehensive tabulation, all sectors, updated annually | — | **Kostelecký, V.A. & Russell, N., "Data Tables for Lorentz and CPT Violation", *Rev. Mod. Phys.* 83, 11 (2011); living document arXiv:0801.0287, current edition January 2026** |

**The assignment's "c invariance to ~1 part in 10¹⁷" corresponds to Herrmann et al. 2009.** The strongest single number is Nagel et al. 2015 at ~10⁻¹⁸ for orientation-dependent frequency shifts.

**Critical caveat, and it is decisive for PIF:** these are bounds on the *anisotropy of $c_{\rm EM}$ within one laboratory frame*, expressed in SME photon-sector coefficients $\tilde\kappa$. They are *not* bounds on the rate of any substrate operation, and they are *not* bounds on one-way speed. A theory in which the light-propagation rate and the rate of the atomic clock and the length of the cavity all rescale together produces **exactly zero signal** in every one of these experiments. That is the co-scaling (or "conspiracy") loophole, and Commitment 6 as written appears to assert precisely such co-scaling.

### 6.4 Bounds on α across time and space — the real constraint on Commitment 6

Because "c varies" reduces to "$\alpha$ varies" (§6.2.2), this is the operative constraint set. Ordered by lookback time.

#### 6.4.1 Now — atomic clocks (z = 0)

> **Filzinger, M., Dörscher, S., Lange, R., Klose, J., Steinel, M., Benkler, E., Peik, E., Lisdat, C. & Huntemann, N. (2023), "Improved limits on the coupling of ultralight bosonic dark matter to photons from optical atomic clock comparisons", *Phys. Rev. Lett.* 130, 253001.** arXiv:2301.03433. *INSPIRE-reported citation count: 130.*

Comparing the E3 (α-sensitive) and E2 transitions of ¹⁷¹Yb⁺, and Yb⁺ against ⁸⁷Sr, over Sep 2020 – Nov 2022:

$$\frac{1}{\alpha}\frac{d\alpha}{dt} = 1.8(2.5)\times10^{-19}\ \mathrm{yr}^{-1}$$
$$\frac{c^2}{\alpha}\frac{d\alpha}{d\Phi} = -2.4(3.0)\times10^{-9}$$

Both consistent with zero; roughly a factor-4 improvement on prior work. The second number is the coupling to the **solar gravitational potential**, sampled by Earth's orbital eccentricity.

**This is the tightest constraint relevant to Commitment 6 anywhere.** Read as an operation-rate bound: the substrate operation rate, *as expressed in the α-dependence of electronic structure*, is stable at the 2.5×10⁻¹⁹/yr level locally.

#### 6.4.2 z ≈ 0.14 (1.8–2 Gyr) — the Oklo natural reactor

The tightest deep-time bound, and methodologically the most interesting because it is not spectroscopic. It exploits a 97.3 meV neutron-capture resonance in ¹⁴⁹Sm; the resonance position is exquisitely sensitive to the Coulomb contribution to nuclear level energies, so a ~90 meV shift out of an ~MeV nuclear scale bounds α at the 10⁻⁷–10⁻⁸ level.

| Analysis | Bound (Δα/α over ~2 Gyr) | Source |
|---|---|---|
| Damour & Dyson (1996) | $-0.9\times10^{-7} < \Delta\alpha/\alpha < 1.2\times10^{-7}$ (95% CL) | *Nucl. Phys. B* **480**, 37–54; arXiv:hep-ph/9606486 |
| Gould, Sharapov & Lamoreaux | $-0.24\times10^{-7} \le \Delta\alpha/\alpha \le 0.11\times10^{-7}$ (2σ) | arXiv:nucl-ex/0701019 |
| Hamdan & Davis (2015) | $|\Delta\alpha/\alpha| \lesssim 10$ ppb | arXiv:1510.00856 (DPF 2015) |
| Gould & Sharapov (2012) | reactor temperature determination — the dominant systematic | arXiv:1202.3682 |

**Assumption structure / failure modes of the Oklo bound (important for PIF):** it assumes (a) reactor operating temperature (the dominant systematic — a temperature error propagates directly into an apparent resonance shift), (b) that only α varied and not the strong-coupling or quark-mass contributions to the resonance (this degeneracy is real and is why the bound is "α *or* a conspiracy of couplings"), (c) standard fission-product transport and no subsequent geochemical redistribution over 2 Gyr, and (d) that nuclear-structure model dependence in converting a resonance shift to Δα is under control. Damour & Dyson were explicit about (b).

#### 6.4.3 z ≈ 0.4–7.1 — quasar absorption spectroscopy

This is the only dataset that ever produced a *positive* claim, and it is the most contested.

| Result | Value | Source |
|---|---|---|
| Keck+VLT combined, spatial **dipole**, 4.2σ, direction RA $17.5\pm0.9$ h, Dec $-58\pm9°$ | — | **Webb, King, Murphy, Flambaum, Carswell & Bainbridge (2011), *Phys. Rev. Lett.* 107, 191101; arXiv:1008.3907** |
| 23 systems, 18 quasars, VLT, z=0.4–2.3 | $\Delta\alpha/\alpha = (0.22\pm0.23)\times10^{-5}$ | Wilczynska, Webb, King, Murphy, Bainbridge & Flambaum (2015), *MNRAS* 454, 3082; arXiv:1510.02536 |
| z = 7.085 quasar J1120+0641 (universe 0.8 Gyr old), X-SHOOTER | $\Delta\alpha/\alpha = (-2.18\pm7.27)\times10^{-5}$ | Wilczynska et al. (2020), *Science Advances*; arXiv:2003.07627 |
| **Most precise single system**, HE 0515−4414 (z=1.15), ESPRESSO/VLT | $\Delta\alpha/\alpha = 1.3 \pm 1.3\,({\rm stat}) \pm 0.4\,({\rm sys})$ ppm | Murphy, Molaro, Milaković et al. (2022), arXiv:2112.05819 |
| Review: ~300 measurements from 8-m class telescopes; dipole is a "hint"; "systematic effects could dominate" | — | Milaković, D. (2023), Moriond Gravitation proceedings; arXiv:2310.01071 |

#### 6.4.4 The systematics that undercut the dipole — the honest version

> **Whitmore, J.B. & Murphy, M.T. (2015), "Impact of instrumental systematic errors on fine-structure constant measurements with quasar spectra", *MNRAS* 447, 446; arXiv:1409.4467.**

Using a "supercalibration" technique against solar-twin and asteroid spectra, they found that **wavelength-scale distortions are ubiquitous and substantial in both VLT/UVES and Keck/HIRES, at typically ±200 m s⁻¹ per 1000 Å of long-range drift.** Injecting a distortion model into simulated spectra reproduces spurious Δα deviations of the same magnitude and sign structure as the reported signal. Their conclusion is that instrumental calibration is "capable of significantly weakening the evidence for variations in α from quasar absorption lines."

Note the sociology, because the brief mis-states it: **Murphy is a co-author on Webb et al. (2011).** This is not a rival team debunking a claim; it is the same community finding a systematic large enough to explain its own signal. That is a stronger epistemic situation than an adversarial dispute, and it should be represented that way.

A second, less-discussed degeneracy is at least as serious:

> **Webb, Lee, Milaković & Flambaum, "The Mystery of Alpha and the Isotopes", arXiv:2401.00888** (v1 Dec 2023, revised Mar 2025). Reported: toward HE0515−4414, the inferred discrepancy is **7σ under one set of isotopic-abundance assumptions and 2σ under another.** `[summary-fetch]`

Isotopic abundance ratios (e.g. ²⁴Mg/²⁵Mg/²⁶Mg) shift line centroids in a way that mimics Δα. Since those ratios depend on the *chemical evolution history* of the absorber — itself unknown — the α measurement is not cleanly separable from a galactic-chemical-evolution assumption.

**Consensus verdict on the dipole (2026): not established.** The tightest single-system measurements are consistent with zero at the ppm level, the calibration systematics are large enough to produce the historical signal, and the isotopic degeneracy remains open. Minority position (Webb, Flambaum and collaborators): the dipole survives and next-generation instrumentation (ESPRESSO, ANDES/ELT) plus laser-frequency-comb calibration will settle it.

#### 6.4.5 z ≈ 1100 — the CMB

> **Planck Collaboration, "Planck intermediate results. XXIV. Constraints on variation of fundamental constants", *A&A* 580, A22 (2015); arXiv:1406.7482.**

- $\Delta\alpha/\alpha = (3.6 \pm 3.7)\times10^{-3}$ (68% CL) at recombination
- $\Delta m_e/m_e = (4 \pm 11)\times10^{-3}$
- **Spatial dipole in α across the last-scattering sphere:** $\delta\alpha/\alpha = (-2.4 \pm 3.7)\times10^{-2}$

Roughly a factor-5 improvement over WMAP. Note the recombination-era bound is *four orders of magnitude weaker* than the quasar bound and *sixteen* orders weaker than the clock bound. The constraint is strongly redshift-graded — this matters a great deal for Commitment 7 (§iii).

#### 6.4.6 Cosmological "c" itself — the weakest link, and PIF's opening

> **Santos, J., Bengaly, C., Morais, J. & Gonçalves, R.S. (2024), "Measuring the speed of light with cosmological observations: current constraints and forecasts", *JCAP* 11 (2024) 062; arXiv:2409.05838.**

Using SNe Ia + cosmic chronometers + radial BAO with Gaussian-process reconstruction, the speed of light *as a cosmologically inferred quantity* is currently constrained at **≈6% precision**, forecast to improve to 2–2.5% with simulated gravitational-wave standard sirens and 1.5–2% with next-generation redshift surveys.

**Six percent.** That is the actual empirical grip on a cosmologically varying light speed, versus 10⁻¹⁷ in the lab. Commitment 6 lives comfortably inside that gap. This single contrast should be foregrounded in any PIF falsifiability discussion.

#### 6.4.7 Reviews of the whole constants program

> **Uzan, J.-P. (2011), "Varying Constants, Gravitation and Cosmology", *Living Reviews in Relativity* 14, 2.**
> **Updated: "Fundamental constants: from measurement to the universe, a window on gravitation and cosmology", *Living Reviews in Relativity* (2025); arXiv:2410.07281.** `[summary-fetch]`

The canonical synthesis. Central theoretical argument, and PIF must engage it: **any spatially or temporally varying dimensionless constant implies a nearly massless field coupled to matter, which implies a violation of the universality of free fall.** Eötvös-type experiments therefore constrain varying constants *indirectly and severely*. A PIF in which α (or c) varies with locus but the equivalence principle holds exactly is either (a) evading this by not being a field theory, in which case it must say what it is, or (b) already excluded.

### 6.5 Reciprocity / distance duality

$\eta(z) \equiv D_L(z)(1+z)^{-2}/D_A(z) = 1$ is required by Etherington's reciprocity theorem given metric propagation, null geodesics, and photon-number conservation. Violations would signal non-metric gravity, photon–exotic-particle mixing, or cosmic opacity.

- Etherington, I.M.H. (1933), *Phil. Mag.* ser. 7, vol. 15, 761 — original theorem.
- Model-independent tests using SNe Ia + radio-quasar angular sizes / eBOSS DR16 quasars find **no deviation up to z = 2.3**; typical parameterized result $\eta(z)=1+\varepsilon z$ with $\varepsilon = 0.001^{+0.023}_{-0.026}$, i.e. **~2–3% level**. See arXiv:2301.02997; arXiv:2212.00269; arXiv:1612.08784. `[summary-fetch]`
- Forecast: 10⁻³-level constraints on the violation parameter with future data + ANN methods.

Relevance: distance duality is the cleanest *geometric* consistency check on the assumption that "distance" is a single well-defined chart quantity. PIF's inversion operation (Commitment 1) generates a chart; if that chart is not a metric chart, $\eta \ne 1$ is the generic expectation. **PIF is therefore constrained at the ~2–3% level here, and this is one of its most direct falsification handles.**

### 6.6 Isotropy, homogeneity, and the cosmological principle

#### 6.6.1 Homogeneity scale

> **Scrimgeour, M.I. et al. (2012), "The WiggleZ Dark Energy Survey: the transition to large-scale cosmic homogeneity", *MNRAS* 425, 116; arXiv:1205.6812.**

Counts-in-spheres over ~1 h⁻³ Gpc³. Fractal dimension $D_2$ within 1% of 3 (i.e. homogeneous) above $71\pm8$ h⁻¹ Mpc at z≈0.2, $70\pm5$ at z≈0.4, $81\pm5$ at z≈0.6, $75\pm4$ at z≈0.8. A fractal with $D_2 < 2.97$ on scales ≳80 h⁻¹ Mpc is excluded at 99.99% confidence.

**Note the assumption:** the analysis is done *inside* an assumed FLRW background to convert redshift to distance. It is a consistency test, not an independent proof.

#### 6.6.2 CMB anomalies

> **Planck Collaboration, "Planck 2018 results. VII. Isotropy and statistics of the CMB", *A&A* 641, A7 (2020); arXiv:1906.02552.**

Confirms the large-angle anomalies: dipolar power (hemispherical) asymmetry now traced to smaller angular scales and describable by a phenomenological dipole-modulation model; a power deficit in one hemisphere; odd/even parity oscillations in the other. Individually these sit at ~2–3σ; the collaboration is careful about a-posteriori selection. **Consensus: anomalies present but not individually decisive; ΛCDM not rejected.** Minority: they are a coherent signature of a preferred axis.

#### 6.6.3 The number-count dipole — the live controversy

Ellis & Baldwin (1984) showed that if the CMB dipole is purely kinematic (solar-system motion at ~370 km/s), the *same* boost must produce a specific dipole in the number counts of distant radio sources and quasars, with amplitude fixed by the source flux-count slope and spectral index. It is a sharp, assumption-light test of the cosmological principle. The measured matter dipole has repeatedly come out **too large**.

| Study | Result | Source |
|---|---|---|
| Secrest, von Hausegger, Rameez, Mohayaee, Sarkar & Colin (2021) — 1.36M CatWISE2020 quasars | Direction ≈ CMB, **amplitude >2× expected**, kinematic interpretation rejected at $p=5\times10^{-7}$ (**4.9σ**) | *ApJL* **908**, L51; DOI 10.3847/2041-8213/abdd40. *SciSpace-reported citation count: 227 (not ADS-confirmed).* |
| Secrest et al. (2022) — joint NVSS radio galaxies + CatWISE quasars, systematically independent samples | radio $p=8.9\times10^{-3}$ (2.6σ), quasars $p=1.2\times10^{-5}$ (4.4σ), **joint 5.1σ** | *ApJL* **937**, L31; arXiv:2206.05624; DOI 10.3847/2041-8213/ac88c0 |
| **Dam, Lewis & Brewer (2023)** — *independent Bayesian re-analysis of the same CatWISE sample by a skeptical group* | Dipole present, direction consistent with CMB, **amplitude 2.7× kinematic expectation, 5.7σ** | *MNRAS* **525**, 231–245; arXiv:2212.07733; DOI 10.1093/mnras/stad2322 |
| **Mittal, Oayda & Lewis (2024)** — 1.3M quasars, *Quaia* catalogue, 40° Galactic-plane mask | **Dipole consistent with the CMB dipole in both amplitude and direction.** Contradicts the tension claim; attributes prior results to selection contamination near the plane | *MNRAS* **527**, 8497–8510; DOI 10.1093/mnras/stad3706 |
| Bashir, Chingangbam & Appleby (2025/26) — CatWISE reassessment with FLASK lognormal LSS simulations, quasar bias, radial selection, exact sky mask | Significance **reduced to 3.63σ / 3.44σ / 3.27σ** depending on clustering-dipole treatment. Anomaly persists but weakened | arXiv:2511.00822 |
| von Hausegger et al. (2025) — clustering properties of CatWISE2020 quasars | Reaffirms high dipole; clustering alone insufficient to explain | arXiv:2510.23769 `[arXiv-API listing; summarizer-derived]` |
| Land-Strykowski et al. (2025) — CMB vs IR and radio populations | Tension **above 5σ** | arXiv:2509.18689 `[arXiv-API listing; summarizer-derived]` |
| **Chen, S. et al. (2026)** — 1.17M DESI DR1 quasars | Peculiar velocity $443.8 \pm 204.1$ km/s, **consistent at 1.56σ** with the 370 km/s kinematic expectation; "no significant deviation from cosmological principle" | *A&A* **708**, A307 (2026); arXiv:2606.00551 |
| Mittal & Lewis (2026) — improved Ellis–Baldwin methodology | methodology advance; anomaly persists in their treatment | arXiv:2605.27520 `[arXiv-API listing; summarizer-derived]` |
| Gandhi et al. (2026) — kSZ bulk flow | consistent with ΛCDM; in tension with the quasar-dipole claim | arXiv:2605.12499 `[arXiv-API listing; summarizer-derived]` |
| GRB dipole tests (Mokal & Desai 2026; Mondal et al. 2025) | anisotropy <1σ after exposure correction — isotropy confirmed | arXiv:2606.21182; arXiv:2510.27644 `[arXiv-API listing; summarizer-derived]` |

**Honest current state (Aug 2026): unresolved and trending toward "systematics."** The strongest pro-anomaly case is that two *methodologically independent* teams (Secrest's frequentist, Dam–Lewis–Brewer's Bayesian) got 4.9σ and 5.7σ on the same sample, and that a radio sample with no shared objects goes the same way. The strongest anti-anomaly case is that the effect weakens or vanishes as sample selection improves — Quaia with a proper Galactic mask gives consistency, DESI DR1 gives 1.56σ, and careful LSS simulation drops CatWISE to ~3.3σ. The pattern (significance falling as selection modelling improves) is the classic signature of a selection systematic. **Do not present this as an established anomaly.**

#### 6.6.4 Review

> **Aluri, P.K., Cea, P., Chingangbam, P., Chu, M.-C., Clowes, R.G., Hutsemékers, D., Kochappan, J.P., Lopez, A.M., Liu, L., Martens, N.C.M., Martins, C.J.A.P., Migkas, K., Ó Colgáin, E., Pranav, P., Shamir, L., Singal, A.K., Sheikh-Jabbari, M.M., Wagner, J., Wang, S.-J., Wiltshire, D.L., Yeung, S., Yin, L. & Zhao, W. (2023), "Is the observable Universe consistent with the cosmological principle?", *Classical and Quantum Gravity* 40, 094001.** arXiv:2207.05765; DOI 10.1088/1361-6382/acbefc.

Catalogues: cosmological-parameter variation across the sky, cosmic dipole discrepancies, quasar polarization alignments, galaxy spin alignments, plus the H₀ and S₈ tensions. Suggests precision cosmology may have "outgrown the FLRW paradigm." **This is a minority-but-serious multi-author review, published in a mainstream journal as part of a Hubble-tension focus issue.** It is the single most useful entry point for PIF into the anti-cosmological-principle literature, and it is far more credible than any individual anomaly paper.

### 6.7 Global topology — what can and cannot be inferred about "the whole"

Directly relevant to Commitment 8 (finite map of infinite substrate). Local geometry does not fix global topology; the observable universe is compatible with a multiply-connected space if the fundamental domain is large enough.

| Constraint | Bound | Source |
|---|---|---|
| Matched-circle + likelihood searches, T³ cubic torus | $\mathcal{R}_i > 0.97\,\chi_{\rm rec}$ | **Planck Collaboration, "Planck 2015 results. XVIII. Background geometry and topology of the Universe", *A&A* 594, A18 (2016); arXiv:1502.01593** |
| Same, T¹ slab | $\mathcal{R}_i > 0.56\,\chi_{\rm rec}$ | ibid. |
| Orientable Euclidean manifolds, circle searches | shortest non-contractible loop through our location **> 98.5% of the comoving diameter of the last-scattering surface** | Petersen et al. (COMPACT collaboration), "Cosmic topology. Part I", arXiv:2211.02603 |
| Detectability threshold | correlation signal exceeds cosmic variance when nearest "clone" is closer than **~1.2× the LSS diameter** | Eskilt et al. (COMPACT), "Part IIa", arXiv:2306.17112 |
| Lens spaces | $p \le 9$ if $|\Omega_K|\approx0.05$; $p \le 24$ if $|\Omega_K|\approx0.02$ | Saha et al. (COMPACT), "Part Ic", arXiv:2409.02226 |
| Non-orientable Euclidean manifolds | eigenmodes + correlation matrices computed; same ~1.2× detectability scale | Copi et al. (COMPACT), "Part IIb", arXiv:2510.05030 |
| Programmatic overview | anomalies suggest topology at scales comparable to the horizon diameter | Akrami et al. (COMPACT), "Promise of Future Searches for Cosmic Topology", arXiv:2210.11426 |
| **Minority positive claim** | Betti functionals from Planck suggest a cubic 3-torus with side 2.0–3.0 Hubble lengths | Aurich & Steiner (2024), arXiv:2403.09221 `[arXiv-API listing]` |

**Key structural point for PIF:** the constraint is not "the universe is simply connected." It is "*we cannot see around it*." Any topology whose fundamental domain exceeds ~1× the last-scattering diameter is **empirically indistinguishable from infinite space** with current data. That is a hard, quantified limit on what a finite observer can infer about global structure — an empirical anchor for Commitment 8 that is stronger than any philosophical argument.

### 6.8 Time-rate observables at cosmological distance (Commitment 7)

| Test | Result | Source |
|---|---|---|
| **Cosmological time dilation of quasars**, 190 objects, 2 decades of multi-band monitoring, damped-random-walk model, Bayesian | Time dilation **detected** and scaling with redshift as expected; at z≈4 the universe "ran" ~5× slower | **Lewis, G.F. & Brewer, B.J. (2023), *Nature Astronomy* 7; arXiv:2306.04053** |
| Follow-up: influence of source properties/evolution | revisits and tests robustness of the above | *MNRAS* 537, 809 (2025); arXiv:2501.04171 |
| **CMB temperature–redshift relation**, $T(z)=T_0(1+z)^{1-\beta}$, 158 SPT clusters, 0.05<z<1.35 | $\beta = 0.017^{+0.030}_{-0.028}$ — consistent with 0 | SPT, arXiv:1312.2462 `[SNIPPET-ONLY for the numeric value]` |
| Planck monopole method | $\beta = 0.022 \pm 0.018$ (1σ) | Hurier et al., *ApJ* 757, 144 (2012); arXiv:1203.1825 `[SNIPPET-ONLY for the numeric value]` |
| Theory of why adiabatic photon production is hard | — | Chluba (2014), *MNRAS* 443, 1881 |

**These are the most directly quantitative constraints on Commitment 7 anywhere,** and they are the numbers PIF's scale-time conversion factor must reproduce. See §(iv) and §(v).

---

## (ii) Most relevant sources, with relevance-to-commitment

Ranked by usefulness to PIF, not by fame.

| # | Source | Year / ID | Commitment | Why it matters |
|---|---|---|---|---|
| 1 | Ellis & Uzan, "'c' is the speed of light, isn't it?", *AJP* 73, 240 | 2005 / gr-qc/0305099 | **6** | The four roles of c. PIF *must* state which c it means. Also the checklist of consistency conditions any VSL theory must satisfy. |
| 2 | Anderson, Vetharaniam & Stedman, *Phys. Rep.* 295, 93 | 1998 | **6, 1, 3** | One-way c is a synchronization gauge. The formal opening for an observer-generated temporal chart. |
| 3 | Filzinger et al., *PRL* 130, 253001 | 2023 / 2301.03433 | **6** | Tightest existing operation-rate bound: $\dot\alpha/\alpha = 1.8(2.5)\times10^{-19}$/yr, plus gravitational coupling $-2.4(3.0)\times10^{-9}$. |
| 4 | Santos, Bengaly, Morais & Gonçalves, *JCAP* 11 (2024) 062 | 2024 / 2409.05838 | **6, 7** | Cosmological c is only known to ~6%. The size of the actual loophole. |
| 5 | Uzan, *Living Rev. Rel.* 14, 2; update arXiv:2410.07281 | 2011 / 2025 | **6, 7** | Canonical synthesis; the varying-constant ⇒ light scalar ⇒ EP-violation argument PIF must answer. |
| 6 | Damour & Dyson, *Nucl. Phys. B* 480, 37 | 1996 / hep-ph/9606486 | **6, 7** | The Oklo bound and, more importantly, its explicit statement of the coupling-degeneracy caveat. |
| 7 | Whitmore & Murphy, *MNRAS* 447, 446 | 2015 / 1409.4467 | **6** | ±200 m/s per 1000 Å distortions can manufacture the α dipole. The model for "how a real-looking anomaly dies." |
| 8 | Webb et al., *PRL* 107, 191101 | 2011 / 1008.3907 | **6** | The dipole claim itself: 4.2σ, RA 17.5h, Dec −58°. Cite it as *contested*, never as established. |
| 9 | Murphy, Molaro, Milaković et al., ESPRESSO HE 0515−4414 | 2022 / 2112.05819 | **6** | Best single-system: $\Delta\alpha/\alpha = 1.3\pm1.3\pm0.4$ ppm. The current ceiling. |
| 10 | Webb, Lee, Milaković & Flambaum, "The Mystery of Alpha and the Isotopes" | 2024 / 2401.00888 | **6** | 7σ vs 2σ depending on isotope assumptions — an unresolved systematic degeneracy, not a detection. |
| 11 | Planck int. XXIV, *A&A* 580, A22 | 2015 / 1406.7482 | **6, 7** | α at recombination to $3.7\times10^{-3}$; spatial α dipole to $3.7\times10^{-2}$. |
| 12 | Nagel et al., *Nat. Commun.* 6, 8174 | 2015 / 1412.6954 | **6** | $\Delta\nu/\nu = (9.2\pm10.7)\times10^{-19}$, 9 anisotropy coefficients. The 10⁻¹⁸ number. |
| 13 | Herrmann et al., *PRD* 80, 105011 | 2009 / 1002.1284 | **6** | The "1 part in 10¹⁷" figure the brief refers to. |
| 14 | Kostelecký & Russell, *RMP* 83, 11 + living tables | 2011– / 0801.0287 | **6** | The complete parameterization. If PIF has an anisotropy it maps onto SME coefficients — do that mapping. |
| 15 | **Lewis & Brewer, *Nature Astronomy* 7** | 2023 / 2306.04053 | **7** | Quasar time dilation follows (1+z). *The* quantitative target for scale-time coupling. |
| 16 | SPT / Hurier CMB $T(z)$ tests | 2012–14 | **7** | $\beta = 0.02\pm0.02$: photon adiabaticity holds to ~2%. |
| 17 | Etherington duality tests, e.g. arXiv:2301.02997 | 2023 | **1, 7** | $\eta(z)=1$ to ~2–3% to z=2.3. Constrains any non-metric chart. |
| 18 | Aluri et al., *CQG* 40, 094001 | 2023 / 2207.05765 | **7, 8** | Best mainstream-published catalogue of cosmological-principle anomalies. |
| 19 | Secrest et al., *ApJL* 908 L51 / 937 L31; Dam, Lewis & Brewer *MNRAS* 525, 231 | 2021–23 | **7, 8** | The dipole excess, from both a frequentist and a skeptical-Bayesian direction. |
| 20 | Mittal, Oayda & Lewis, *MNRAS* 527, 8497; Chen et al. *A&A* 708, A307; Bashir et al. arXiv:2511.00822 | 2024–26 | **7, 8** | The counter-evidence. Cite these alongside #19 or the section is propaganda. |
| 21 | Planck 2015 XVIII, *A&A* 594, A18; COMPACT Parts I–IV | 2016 / 2022–26 | **8** | Global topology is unconstrained beyond ~1× LSS diameter. Empirical support for "finite map." |
| 22 | Scrimgeour et al., *MNRAS* 425, 116 | 2012 / 1205.6812 | **7, 8** | Homogeneity scale ~70–80 h⁻¹ Mpc; $D_2<2.97$ excluded at 99.99%. |
| 23 | Chen & Wang, distance-ladder review | 2026 / 2606.26831 | **7** | Ladder as covariance network; $H_0 = 73.30\pm0.92$; the systematics inventory. |
| 24 | Planck 2018 VII, *A&A* 641, A7 | 2020 / 1906.02552 | **7, 8** | Large-angle CMB anomalies, carefully stated with a-posteriori caveats. |

---

## (iii) Alignment with the framework

**A1 — c is definitional, not measured (strong alignment, Commitment 6).** The SI has fixed c exactly since 1983. Mainstream metrology *already agrees* that "the speed of light" is not an empirical quantity but a unit conversion — a bookkeeping factor relating the time chart to the space chart. PIF's reading of c as "the characteristic rate of the substrate operation, with measured invariance an artifact of measurement being internal to the operation" is a *physical interpretation* of a fact metrology has already accepted formally. This is the single cleanest alignment in the section and it costs PIF nothing to claim.

**A2 — one-way c is gauge (strong alignment, Commitments 1, 3, 6).** Anderson–Vetharaniam–Stedman establish, in Physics Reports, that the one-way speed is a synchronization gauge with no experiment able to fix it. PIF says the temporal-linear chart is *generated by the locus*. These are compatible statements about the same freedom. PIF can adopt the AVS gauge formalism wholesale and gain a rigorous language for Commitment 1's "local temporal-linear chart."

**A3 — the four c's (moderate alignment, Commitment 2).** Ellis & Uzan's separation of $c_{\rm EM}$ from $c_{\rm grav}$ is structurally sympathetic to Commitment 2 (light and gravity as the same substrate phenomenon at different temporal phases). Standard physics treats their equality as an empirical coincidence tested to ~10⁻¹⁵ (GW170817 photon/graviton arrival; *not primary-verified in this session*). PIF *predicts* the equality from identity of substrate. **That is a genuine explanatory advantage: PIF explains why $c_{\rm grav} = c_{\rm EM}$ instead of measuring it.** Develop this.

**A4 — global topology is unknowable beyond the horizon (strong alignment, Commitment 8).** COMPACT and Planck quantify precisely how far a finite observer can see around the universe: the fundamental domain must be smaller than ~1× the LSS diameter to be detectable. Beyond that, finite and infinite are *observationally identical*. Commitment 8's "finitude of the perceptual chart is constitutive" has a hard empirical anchor here, and it is mainstream-published.

**A5 — the cosmological principle is a working assumption under active challenge (moderate alignment, Commitment 7).** Aluri et al. (2023), in *Classical and Quantum Gravity*, argue precision cosmology may have outgrown FLRW. PIF does not need to overturn a settled consensus here; it needs to join an existing, respectable minority argument. Use Aluri as the anchor, not the individual dipole papers.

**A6 — distance is theory-laden at the several-percent level (moderate alignment, Commitments 1, 7).** The Hubble tension is a live demonstration that two careful teams applying the same physics to the same universe disagree by ~6% on the most basic distance-derived quantity. PIF's claim that distance is a chart artifact is not refuted by anything in the ladder — the ladder has the slack.

**A7 — the constants program's own logic points at a field (weak alignment / usable, Commitment 6).** Uzan's core argument — varying constant ⇒ nearly massless field ⇒ EP violation — is a *constructive* result for PIF if PIF's substrate operation can be given a field representation. It is a fatal result if PIF asserts variation with no field and no EP violation.

---

## (iv) Tensions with the framework

**T1 — 10⁻¹⁹ per year is a very small number (severe, Commitment 6).** Filzinger et al. bound the *local* fractional drift of α at $2.5\times10^{-19}$/yr. Over the ~13.8 Gyr age of the universe, naive linear extrapolation gives $\Delta\alpha/\alpha \lesssim 3\times10^{-9}$. If PIF's "operation rate" has any α-dependence at all, and if it drifts monotonically, it is dead at that level. PIF must argue either (a) the operation rate does not enter α, or (b) the rate is not monotonic in cosmic time, or (c) the co-scaling loophole (L1 below) applies exactly. Option (c) is the honest one, and it costs falsifiability.

**T2 — c-variation is not a coherent statement without specifying which c (severe, Commitment 6).** Ellis & Uzan is not a soft criticism; it is a demonstration that making c dynamical generically breaks stress-energy conservation and the Bianchi identities unless the theory is rebuilt from the action. **PIF currently states Commitment 6 in natural language with no Lagrangian, no field equations, and no statement of which of $c_{\rm ST}, c_{\rm EM}, c_{\rm grav}, c_{\rm S}$ varies. Until it does, Commitment 6 is not yet a physical claim and cannot be assessed.** This is the highest-priority formalization task in this section.

**T3 — the α dipole, PIF's most attractive empirical ally, is probably an instrument artifact (moderate).** It is tempting to read Webb's spatial α dipole as direct evidence for locus-dependent constants. Do not. Whitmore & Murphy showed ±200 m/s per 1000 Å distortions are ubiquitous and can manufacture exactly that signal; the isotopic degeneracy independently moves the answer between 2σ and 7σ; the best single-system measurement is $1.3\pm1.3\pm0.4$ ppm, consistent with zero. **If PIF stakes anything on the α dipole, PIF inherits its collapse.**

**T4 — the number-count dipole is weakening, not strengthening (moderate, Commitments 7, 8).** Significance has moved 4.9σ → 5.7σ (independent Bayesian, same data) → 3.3σ (with proper LSS simulation) → consistent-with-CMB (Quaia, properly masked) → 1.56σ (DESI DR1). The trend as selection modelling improves is downward. Building a PIF prediction on this anomaly is building on sand.

**T5 — quasar time dilation follows (1+z) exactly (severe, Commitment 7).** Lewis & Brewer detected cosmological time dilation in 190 quasars, consistent with the standard redshift scaling. Commitment 7 says smaller scales are more future-ward and larger/more distant more past-ward, and predicts a *scale-time conversion factor*. **Any such factor must reproduce the (1+z) scaling of quasar variability timescales to the precision of that measurement, or PIF is falsified.** This is not a soft constraint — it is a direct measurement of the "rate of time" at large lookback, and it came out standard.

**T6 — photon adiabaticity holds to ~2% and duality to ~2–3% (moderate, Commitments 1, 7).** $T(z)=T_0(1+z)^{1-\beta}$ with $\beta = 0.02\pm0.02$, and $\eta(z)=1$ with $\varepsilon \approx 0.001^{+0.023}_{-0.026}$. Any PIF mechanism that creates, destroys, or re-phases photons along the line of sight — which "event re-instantiation by re-observation" (Commitment 5) sounds like it might — is bounded at the couple-percent level.

**T7 — homogeneity is established above ~80 h⁻¹ Mpc (moderate, Commitment 7).** $D_2 < 2.97$ excluded at 99.99%. A PIF in which the perceived structure of space is strongly locus-dependent must still produce a statistically homogeneous chart at large scale.

**T8 — the EP-violation implication (severe, Commitment 6).** Uzan's argument closes the loop: spatial or temporal variation of a dimensionless constant implies a light scalar coupled to matter, implies universality-of-free-fall violation, which is bounded at the 10⁻¹⁵ level by torsion-balance and lunar-laser-ranging experiments. PIF must explicitly address whether its substrate operation is field-representable, and if so, why it does not show up in Eötvös experiments.

**T9 — PIF has no literature (structural).** As stated in §0, no paper was found that tests Commitment 6 as formulated. This means PIF cannot claim empirical support; it can only claim *non-exclusion*, and only after L1–L7 below are made explicit.

---

## (v) Open questions

1. **Which c?** State whether Commitment 6 refers to $c_{\rm ST}$, $c_{\rm EM}$, $c_{\rm grav}$, or $c_{\rm S}$ in the Ellis–Uzan decomposition. Nothing else in this section can be evaluated until this is answered.
2. **Is the operation rate field-representable?** If yes, write the action and confront Eötvös. If no, say what kind of object it is and why the EP argument does not apply.
3. **Does the operation rate enter α?** If yes, T1 applies at 10⁻¹⁹/yr. If no, what *is* the observable signature, and in what dimensionless ratio does it appear?
4. **What fixes the synchronization gauge?** If PIF's inversion operation determines $\varepsilon$ (the AVS gauge parameter) as a function of locus properties, that is a testable prediction and a publishable result. If it does not, Commitment 1 is a re-description of an existing conventionality.
5. **What is the scale-time conversion factor, numerically?** It must reproduce (a) quasar time dilation $\propto (1+z)$ (Lewis & Brewer), (b) $T_{\rm CMB}(z)=T_0(1+z)$ to $\beta<0.04$, (c) SNe Ia light-curve stretch $\propto(1+z)$. Give the functional form and show these three as limits.
6. **What is the temporal-axis coupling, numerically?** The twelve axes in Commitment 3 need a coupling matrix or at minimum a statement of which axes are observationally accessible. Currently none of the twelve maps onto a measured quantity.
7. **Does PIF predict a violation of Etherington duality?** If the perceptual chart is non-metric, $\eta \neq 1$ is generic. Predict the sign and magnitude; the bound is 2–3% now, heading to 10⁻³.
8. **Does PIF predict a preferred direction?** If yes, it must map onto SME photon coefficients $\tilde\kappa$ (bounded at 10⁻¹⁸ for some, 10⁻⁹ for $\tilde\kappa_{\rm tr}$) and onto the CMB α-dipole bound ($3.7\times10^{-2}$). The gap between those two numbers is 16 orders of magnitude and is where any PIF anisotropy has to live.
9. **What does PIF forbid?** No observation was identified in this section that PIF forbids and Standard permits. Until such an observation exists, the falsifiability requirement in the brief is unmet *for this section*.
10. **Is there a PIF statement about global topology?** Commitment 8 asserts finitude of the chart. Does it predict a detectable fundamental domain? If so, COMPACT's threshold (nearest clone < 1.2× LSS diameter) is the test, and the answer is currently "no clone detected, loop > 98.5% of LSS diameter."

---

## (vi) SECTION-SPECIFIC DELIVERABLE

### Precisely what is the empirical constraint on c-variability, at what confidence, under what conditions?

**Short answer: there is no direct empirical constraint on c. There are four *different* constraint families, none of which constrains "c" as such, and they span sixteen orders of magnitude in tightness depending on which condition you are willing to hold fixed.**

#### The constraint map

| # | What is *actually* constrained | Best value | Confidence | Conditions / epoch / scale | Source |
|---|---|---|---|---|---|
| **C1** | **Anisotropy of $c_{\rm EM}$ relative to matter, in one lab frame** | $\Delta\nu/\nu = (9.2\pm10.7)\times10^{-19}$ | 95% CL | Terrestrial, z=0, 1 g, Earth-orbit boosts, 9 SME rotation/boost coefficients | Nagel et al. 2015, *Nat. Commun.* 6, 8174 |
| **C1b** | same, earlier benchmark ("1 part in 10¹⁷") | $\Delta c/c \sim 1\times10^{-17}$ | 1 yr integration | Terrestrial, rotating optical cavity | Herrmann et al. 2009, *PRD* 80, 105011 |
| **C1c** | isotropic-shift coefficient $\tilde\kappa_{\rm tr}$ | $(3.4\pm6.2)\times10^{-9}$ | 1σ | Terrestrial, odd-parity ring resonator | Baynes et al. 2011, arXiv:1108.5414 |
| **C2** | **Temporal drift of $\alpha$, local** | $\dot\alpha/\alpha = 1.8(2.5)\times10^{-19}\,\mathrm{yr^{-1}}$ | 1σ, consistent with 0 | z=0, Earth lab, 2.2 yr baseline, Yb⁺ E3/E2 + Sr | Filzinger et al. 2023, *PRL* 130, 253001 |
| **C2b** | **Gravitational-potential coupling of $\alpha$** | $(c^2/\alpha)\,d\alpha/d\Phi = -2.4(3.0)\times10^{-9}$ | 1σ | Modulation over Earth's orbital $\Delta\Phi/c^2 \sim 3\times10^{-10}$ only. **Weak-field only.** | ibid. |
| **C3** | **$\Delta\alpha/\alpha$ at z ≈ 0.14 (2 Gyr)** | $-0.24\times10^{-7}$ to $+0.11\times10^{-7}$ | 2σ | Oklo, Gabon; assumes reactor temperature, transport, no strong-coupling conspiracy | Gould, Sharapov & Lamoreaux, arXiv:nucl-ex/0701019 (cf. Damour & Dyson 1996: $\pm\sim1.1\times10^{-7}$) |
| **C3b** | same, most aggressive claim | $\lesssim 10$ ppb | — | same, tighter resonance modelling | Hamdan & Davis 2015, arXiv:1510.00856 |
| **C4** | **$\Delta\alpha/\alpha$ at z = 1.15** | $1.3\pm1.3\,({\rm stat})\pm0.4\,({\rm sys})$ ppm | 1σ | Single system HE 0515−4414, ESPRESSO; **assumes isotopic abundances** | Murphy, Molaro, Milaković et al. 2022, arXiv:2112.05819 |
| **C4b** | $\Delta\alpha/\alpha$, z = 0.4–2.3, 23 systems | $(0.22\pm0.23)\times10^{-5}$ | 1σ | VLT/UVES; subject to wavelength distortions | Wilczynska et al. 2015, *MNRAS* 454, 3082 |
| **C4c** | $\Delta\alpha/\alpha$ at z = 7.085 (universe 0.8 Gyr old) | $(-2.18\pm7.27)\times10^{-5}$ | 1σ | X-SHOOTER, 4 measurements | Wilczynska et al. 2020, *Sci. Adv.*; arXiv:2003.07627 |
| **C4d** | *contested* spatial α dipole | 4.2σ, RA $17.5\pm0.9$h, Dec $-58\pm9°$ | claimed 4.2σ | Keck+VLT; **plausibly instrumental** | Webb et al. 2011, *PRL* 107, 191101 — see C4e |
| **C4e** | instrumental distortion capable of mimicking C4d | $\pm200$ m s⁻¹ per 1000 Å, ubiquitous both instruments | — | supercalibration of UVES & HIRES | Whitmore & Murphy 2015, *MNRAS* 447, 446 |
| **C5** | **$\Delta\alpha/\alpha$ at z ≈ 1100 (recombination)** | $(3.6\pm3.7)\times10^{-3}$ | 68% CL | Planck TT/TE/EE; assumes standard recombination | Planck int. XXIV, *A&A* 580, A22 |
| **C5b** | **spatial α dipole across the last-scattering sphere** | $\delta\alpha/\alpha = (-2.4\pm3.7)\times10^{-2}$ | 68% CL | ibid. — note: only $10^{-2}$! | ibid. |
| **C5c** | $\Delta m_e/m_e$ at recombination | $(4\pm11)\times10^{-3}$ | 68% CL | ibid. | ibid. |
| **C6** | **"c" as a cosmologically inferred quantity** | **≈6% precision** | — | SNe Ia + cosmic chronometers + radial BAO, Gaussian-process reconstruction, **within FLRW** | Santos et al. 2024, *JCAP* 11 (2024) 062 |
| **C7** | **one-way speed of light** | **NO CONSTRAINT — gauge** | n/a | all epochs, all scales | Anderson, Vetharaniam & Stedman 1998, *Phys. Rep.* 295, 93 |
| **C8** | rate of time at cosmological distance | consistent with $(1+z)$ | Bayesian detection | 190 quasars, 2 decades, DRW model | Lewis & Brewer 2023, *Nat. Astron.* 7 |
| **C9** | photon adiabaticity, $T(z)=T_0(1+z)^{1-\beta}$ | $\beta = 0.017^{+0.030}_{-0.028}$ | 1σ | 158 SPT clusters, 0.05<z<1.35 | SPT, arXiv:1312.2462 `[SNIPPET-ONLY]` |
| **C10** | metric consistency of distance, $\eta(z)$ | $\varepsilon = 0.001^{+0.023}_{-0.026}$ | 1σ | SNe + quasar angular sizes, to z=2.3 | e.g. arXiv:2301.02997 `[summary-fetch]` |

**Read the range: C1 constrains something at $10^{-18}$; C6 constrains something at $6\times10^{-2}$. That is sixteen orders of magnitude, and the difference is entirely a matter of *what is held fixed*.** Every tight number holds the local atomic structure fixed and looks for a mismatch *within* it. Every loose number lets the whole system move.

### Where are the loopholes?

Ordered by size. These are the places Commitment 6 can live.

**L1 — Co-scaling (the largest, and the one PIF actually asserts).**
Every laboratory bound is *differential*: it compares a light-propagation rate against an atomic transition rate against a cavity length. If the substrate operation rate rescales, and the atomic energy levels, the cavity length, and the light propagation all rescale together, **every experiment in C1 and C2 returns exactly zero.** This is not a dodge — it is the direct content of "measured invariance is an artifact of measurement being internal to the operation." *But it is also PIF's central falsifiability problem:* if the co-scaling is exact, there is no observable, and Commitment 6 is metaphysics. **PIF must identify at least one quantity that does NOT co-scale.** That is the whole game.

**L2 — c is a defined constant.**
Since 1983 c is exact by definition. So "c varies" can only mean (a) a dimensionless ratio varies, or (b) two of the Ellis–Uzan c's diverge from each other. Option (b) is under-explored and is where PIF should look. The best existing handle: $c_{\rm grav}$ vs $c_{\rm EM}$, bounded at ~10⁻¹⁵ by multi-messenger GW/photon arrival (*not primary-verified in this session* — treat the number as `[UNVERIFIED]` pending a check of Abbott et al. 2017, *ApJL* 848, L13).

**L3 — Cosmological c is only known to ~6%.**
C6. Sixteen orders of magnitude of room relative to the lab. Any PIF variation confined to cosmological scales and not expressible as an α drift is essentially unconstrained today, and will still have 1.5–2% of room after next-generation surveys.

**L4 — The one-way / synchronization gauge.**
C7. Formally, *nothing* constrains the one-way speed. AVS 1998 makes this rigorous and publishable. If PIF's inversion generates the synchronization, the entire two-way experimental corpus is silent on it.

**L5 — Redshift-graded weakness.**
The bounds get dramatically weaker with lookback: $10^{-19}$/yr now, $10^{-8}$ at z=0.14, $10^{-6}$ at z≈1, $10^{-5}$ at z=7, $10^{-3}$ at z=1100, $10^{-2}$ for the CMB spatial dipole. A PIF operation rate that varies *slowly now and rapidly early* is barely constrained. Note this is the opposite of what a naive linear-drift model assumes, and it is exactly the regime a "scale-time coupling" (Commitment 7) would predict if larger/more-distant = more past-ward.

**L6 — Coupling degeneracy in every deep-time bound.**
Oklo bounds a *combination* of α, the strong coupling, and quark masses via the Sm resonance position. Quasar spectra bound α *given* assumed isotopic abundances (7σ vs 2σ, arXiv:2401.00888) *and* given wavelength calibration (±200 m/s per 1000 Å). CMB bounds α *given* standard recombination. None of these is a clean single-parameter bound.

**L7 — Environmental/regime gaps.**
No test of α or c-anisotropy exists in strong gravitational field (C2b samples only $\Delta\Phi/c^2 \sim 3\times10^{-10}$), at high density, at extreme temperature, at scales below ~10⁻²⁰ m, above the horizon, or inside the light cone of a non-atomic "clock."

**L8 — All cosmological c and distance constraints assume FLRW.**
C6 and C10 are derived by fitting within a metric model. A framework that denies FLRW does not inherit those bounds directly; it inherits the *raw* observables (magnitudes, redshifts, angular sizes) and must fit them itself.

### What kind of loci would need to be constructed or observed to test Commitment 6?

Commitment 6 says: *loci with radically different operational structure could in principle measure c differently.* To test it you need two loci that differ in operational structure and a comparison that does not co-scale away. Ranked by leverage and feasibility.

**1. Clocks with radically different α-sensitivity coefficients $K_\alpha$ — the highest-leverage available route.**
Different transitions respond to a change in α with different enhancement factors. Comparing two clocks with very different $K_\alpha$ isolates an α shift from a common-mode rescaling. Current network: Yb⁺ E3 ($K \approx -6$), Yb⁺ E2, Sr lattice ($K \approx 0.06$), Al⁺, Hg⁺, Yb neutral.

- **The single best new locus is the ²²⁹Th nuclear clock.** Its transition is a *nuclear* transition of a few eV — a near-cancellation between Coulomb and strong contributions — giving an α-sensitivity enhancement estimated in the range $10^4$–$10^5$. A Th-229 clock referenced against an electronic optical clock compares a *nuclear* operational structure against an *electronic* one, which is the closest existing physical realization of "loci with different operational structure." A thorium-229 optical nuclear clock with a feedback loop is reported in arXiv:2606.04997 `[arXiv-API listing; not primary-verified]`. **This is the experiment PIF should be watching.**
- **Highly charged ions** (e.g. Cf¹⁵⁺/Cf¹⁷⁺) offer large $K_\alpha$ with different electronic structure again.
- **Molecular clocks** are sensitive to $\mu = m_p/m_e$ rather than α, giving an orthogonal axis.

**2. Loci separated in gravitational potential.**
C2b bounds the potential-coupling only over Earth's orbital eccentricity ($\Delta\Phi/c^2 \sim 3\times10^{-10}$). Space-borne optical clocks on eccentric or solar-approach orbits extend the lever arm by orders of magnitude. A dedicated mission concept exists (BOOST, arXiv:1805.01265, `[arXiv-API listing]`). Clocks near a white dwarf or on a solar-probe trajectory would be dramatic. **If PIF's operation rate depends on substrate depth/potential, this is the cleanest signature.**

**3. Loci separated in scale — a direct test of Commitment 7 as well as 6.**
Compare the inferred operation rate at atomic scale (clocks), nuclear scale (Th-229, Oklo), stellar scale (asteroseismology, white-dwarf cooling — see arXiv:2002.00095 "Variation of fundamental constants and white dwarfs"), galactic scale (quasar absorbers), and horizon scale (CMB). PIF's scale-time conversion factor makes a *specific prediction for the relative offsets between these five*. That is a real, publishable falsifiable prediction and it uses only existing data.

**4. Loci separated in time by the maximum possible: z ≳ 7 spectroscopy.**
Currently $7\times10^{-5}$ at z=7.085. ESPRESSO with laser-frequency-comb calibration, and ANDES on the ELT, target sub-ppm at high z with the wavelength-distortion systematic eliminated by construction. This is the route that will settle C4d one way or the other within the decade.

**5. Non-electromagnetic messengers — testing $c_{\rm grav}$ vs $c_{\rm EM}$ (Commitment 2 as well as 6).**
Gravitational waves and photons from a common source compare two propagation channels through the same substrate. This is the only existing measurement that directly compares two of Ellis & Uzan's four c's. Neutrinos from a supernova give a third channel. **A PIF that identifies light and gravity as one substrate phenomenon at different phases (Commitment 2) predicts exact equality; a PIF in which the "future-cusp" and "past" phases propagate at different substrate rates predicts a difference.** Specify which.

**6. The locus PIF must invent: a non-atomic observer.**
Every clock above is built out of the same atoms. A truly "radically different operational structure" in PIF's sense may require a locus whose internal sequencing is not electromagnetic at all. **If PIF cannot name a physically realizable locus of this kind, then Commitment 6 must be restated as a claim about the α/μ-sensitivity landscape (which is testable, item 1) rather than about c (which is not).** This is the concrete recommendation.

### Bottom line for this section

- **c itself is not constrained. It is defined.** All the famous numbers constrain α, μ, or light-propagation anisotropy relative to matter.
- **The tightest relevant number is $\dot\alpha/\alpha = 1.8(2.5)\times10^{-19}$/yr** (Filzinger et al. 2023), local, present epoch, weak field, atomic clocks.
- **The loosest relevant number is ~6%** — cosmologically inferred c (Santos et al. 2024). Sixteen orders of magnitude of room between them.
- **The formal loophole is total for one-way speed** (Anderson, Vetharaniam & Stedman 1998).
- **The practical loophole is co-scaling**, and it is both PIF's shelter and PIF's falsifiability crisis.
- **Commitment 6 is currently not-yet-a-physical-claim** because it does not say which c varies (Ellis & Uzan 2005). Fix that first.
- **Commitment 7 has three hard quantitative targets already on the table**: quasar time dilation $\propto(1+z)$ (Lewis & Brewer 2023), $T_{\rm CMB}(z)$ with $\beta<0.04$, and $\eta(z)=1$ to 2–3%. These are the numbers a scale-time conversion factor has to reproduce, and they are the fastest route to making PIF falsifiable in this domain.
- **No observation was found that PIF forbids and Standard physics permits.** That gap is, for this section, the framework's principal unmet obligation.

---

## Sources

- Anderson, Vetharaniam & Stedman (1998), *Phys. Rep.* 295, 93 — https://ui.adsabs.harvard.edu/abs/1998PhR...295...93A/abstract
- Stanford Encyclopedia of Philosophy, "Conventionality of Simultaneity" — https://plato.stanford.edu/entries/spacetime-convensimul/
- Ellis & Uzan (2005), *AJP* 73, 240 — https://arxiv.org/abs/gr-qc/0305099 · https://pubs.aip.org/aapt/ajp/article/73/3/240/1043979
- Uzan (2011), *Living Rev. Rel.* 14, 2; update (2025) — https://arxiv.org/abs/2410.07281
- Damour & Dyson (1996), *Nucl. Phys. B* 480, 37 — https://arxiv.org/abs/hep-ph/9606486
- Gould, Sharapov & Lamoreaux — https://arxiv.org/abs/nucl-ex/0701019 ; Gould & Sharapov (2012) — https://arxiv.org/abs/1202.3682
- Hamdan & Davis (2015) — https://arxiv.org/abs/1510.00856
- Filzinger et al. (2023), *PRL* 130, 253001 — https://arxiv.org/abs/2301.03433 · https://ar5iv.labs.arxiv.org/html/2301.03433
- Herrmann et al. (2009), *PRD* 80, 105011 — https://arxiv.org/abs/1002.1284
- Nagel et al. (2015), *Nat. Commun.* 6, 8174 — https://arxiv.org/abs/1412.6954
- Schiller, Antonini & Okhapkin (2005) — https://arxiv.org/abs/physics/0510169
- Baynes, Luiten & Tobar (2011) — https://arxiv.org/abs/1108.5414
- Kostelecký & Russell, *RMP* 83, 11 (2011), living tables — https://arxiv.org/abs/0801.0287
- Webb et al. (2011), *PRL* 107, 191101 — https://arxiv.org/abs/1008.3907
- Whitmore & Murphy (2015), *MNRAS* 447, 446 — https://arxiv.org/abs/1409.4467
- Wilczynska et al. (2015), *MNRAS* 454, 3082 — https://arxiv.org/abs/1510.02536
- Wilczynska et al. (2020), *Sci. Adv.* — https://arxiv.org/abs/2003.07627
- Murphy, Molaro, Milaković et al. (2022), ESPRESSO HE 0515−4414 — https://arxiv.org/abs/2112.05819
- Webb, Lee, Milaković & Flambaum, "The Mystery of Alpha and the Isotopes" — https://arxiv.org/abs/2401.00888
- Milaković (2023), Moriond review — https://arxiv.org/abs/2310.01071
- Planck int. XXIV (2015), *A&A* 580, A22 — https://arxiv.org/abs/1406.7482
- Santos, Bengaly, Morais & Gonçalves (2024), *JCAP* 11 (2024) 062 — https://arxiv.org/abs/2409.05838
- Etherington (1933), *Phil. Mag.* 15, 761; duality tests — https://arxiv.org/abs/2301.02997 · https://arxiv.org/abs/2212.00269 · https://arxiv.org/abs/1612.08784
- Scrimgeour et al. (2012), *MNRAS* 425, 116 — https://arxiv.org/abs/1205.6812 · https://academic.oup.com/mnras/article/425/1/116/996621
- Planck 2018 VII, *A&A* 641, A7 — https://arxiv.org/abs/1906.02552 · https://www.aanda.org/articles/aa/full_html/2020/09/aa35201-19/aa35201-19.html
- Planck 2015 XVIII, *A&A* 594, A18 — https://arxiv.org/abs/1502.01593 · https://www.aanda.org/articles/aa/full_html/2016/10/aa25829-15/aa25829-15.html
- COMPACT collaboration: Akrami et al. https://arxiv.org/abs/2210.11426 · Petersen et al. https://arxiv.org/abs/2211.02603 · Eskilt et al. https://arxiv.org/abs/2306.17112 · Saha et al. https://arxiv.org/abs/2409.02226 · Copi et al. https://arxiv.org/abs/2510.05030 · Noltmann et al. https://arxiv.org/abs/2602.15527
- Aurich & Steiner (2024) — https://arxiv.org/abs/2403.09221
- Secrest et al. (2021), *ApJL* 908, L51 — https://iopscience.iop.org/article/10.3847/2041-8213/abdd40
- Secrest et al. (2022), *ApJL* 937, L31 — https://arxiv.org/abs/2206.05624 · https://iopscience.iop.org/article/10.3847/2041-8213/ac88c0
- Dam, Lewis & Brewer (2023), *MNRAS* 525, 231 — https://arxiv.org/abs/2212.07733 · https://academic.oup.com/mnras/article/525/1/231/7235095
- Mittal, Oayda & Lewis (2024), *MNRAS* 527, 8497 — https://academic.oup.com/mnras/article/527/3/8497/7459359
- Bashir, Chingangbam & Appleby (2025/26) — https://arxiv.org/abs/2511.00822
- Chen, S. et al. (2026), *A&A* 708, A307 — https://arxiv.org/abs/2606.00551
- von Hausegger et al. (2025) — https://arxiv.org/abs/2510.23769 ; Land-Strykowski et al. (2025) — https://arxiv.org/abs/2509.18689 ; Mittal & Lewis (2026) — https://arxiv.org/abs/2605.27520 ; Gandhi et al. (2026) — https://arxiv.org/abs/2605.12499
- Aluri et al. (2023), *CQG* 40, 094001 — https://arxiv.org/abs/2207.05765 · https://iopscience.iop.org/article/10.1088/1361-6382/acbefc
- Lewis & Brewer (2023), *Nat. Astron.* 7 — https://arxiv.org/abs/2306.04053 · https://www.nature.com/articles/s41550-023-02029-2 ; follow-up *MNRAS* 537, 809 — https://arxiv.org/abs/2501.04171
- SPT CMB T(z) — https://arxiv.org/abs/1312.2462 ; Hurier et al. (2012), *ApJ* 757, 144 — https://arxiv.org/abs/1203.1825
- Chen & Wang (2026), distance-ladder review — https://arxiv.org/abs/2606.26831
- Thorium-229 nuclear clock — https://arxiv.org/abs/2606.04997 `[listing-verified only]`
- BOOST satellite Lorentz test concept — https://arxiv.org/abs/1805.01265 `[listing-verified only]`
