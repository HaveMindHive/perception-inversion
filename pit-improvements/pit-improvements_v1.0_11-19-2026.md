# Perception Inversion Theory: proposed improvements (11-19-2026)

Theory: Turaq Rayn-McLean. Checks and drafting: Claude (agent).
Status: **every item below is a PROPOSAL for him to accept or reject.** Nothing in the whitepaper (v2.2), the live page or the Lean project was edited.

Starting point: Whitepaper v2.2 (`perception-inversion-formalization_v1.0_11-09-2026/Perception_Inversion_Whitepaper_v2.2_11-09-2026.md`), the live page `physics/perception-inversion.html`, the Lean file `PerceptionInversion.lean`, and tonight's results: the fold thermodynamics probe, the St. Clair follow-up (Compton/Schwarzschild mirror), the bridge tests, and the Cleveland blind test.

Checks: `pit-improvements-checks_v1.0_11-19-2026.py` (blocks I1 to I10, all pass, under 1 s). Each block has its expected result written above the assert. Tags like "(I3)" below point to that block.

Labels are the page's: **PROVEN** (verified, specific to this theory), **GEOMETRY** (true of any such geometry), **THEORY** (his position), **STANDARD MODEL** (published account, used as a lens). Most of tonight's material is GEOMETRY: it is a dictionary, not a discovery. What it gives PIT is new places where the theory's own objects get an exact meaning.

---

## Ranked list

| # | Improvement | Kind | New vs v2.2 | Strength |
|---|---|---|---|---|
| 1 | The perception sphere's information geometry: Ω is an occupation, the angle from the focus is the information distance, and map failure is a coordinate failure, not a loss of information | GEOMETRY (dictionary), identifications offered as THEORY | New | Strong: one exact identity ties Sections 4, 5 and 21 to the thermo dictionary, and no time goes into the premises |
| 2 | Where "a little past" comes from: the lattice cost over ln 2 is the sum of KL steps, ≈ half the sum of squared angle steps, paid mostly in the cells next to the two ends | GEOMETRY | New | Strong as math; whether it is his "a little past" is his call |
| 3 | Planck at the coin or at the ends: both placements stated exactly, with what each one changes on the page | His call, on exact identities | New (St. Clair map) and sharper (T and 1/T) | Strong as a decision aid |
| 4 | Ledger: crossing time is √2 t_P, not t_P; where 4/Q is exact; continuing past IP = IO depends on the chart | Precision | New | Small but real |
| 5 | Zoom as an odds update: ln F shifts by ln M; cost bounded by one bit; the gap between two observers is a zoom | Restatement + cost reading | Partly new | Moderate: cleaner wording, no new test |
| 6 | A candidate cost structure for the missing unit (kT per nat of log-odds) | Candidate only | New | Weak: it moves the unknown scale from Q to kT and does not fix it |

Dropped or failed: see the section "What did not survive".

---

## 1. The information geometry of the perception sphere

### What it adds
v2.2 has p = n/Q = sin²(θ/2) and Ω = 1/(1 + F) = cos²(θ/2) (Theorem 5.1, Corollary 5.2), with θ measured from the focus. Tonight's probe showed that F(n) = n/(Q − n) is exactly the odds of a two-state system with occupation p = n/Q. These two facts join exactly, and the join answers candidate 1, what map failure means:

1. **p is an area share (Archimedes).** On a sphere of diameter Q, the cap from the observer up to height n has area πQn, a share n/Q of the sphere. So p = n/Q is the share of the sphere of directions enclosed by the circle at height n, and F = enclosed area / beyond area. (I1) **[GEOMETRY]**
2. **Ω is the other occupation, and 1/Z.** Ω = (Q − n)/Q is the share beyond the circle (on the hole's side). In the two-state reading with energy gap e = −ln F, the partition function is Z = 1 + F, so Ω = 1/Z exactly. (I1) **[GEOMETRY]**
3. **The leak is the enclosed share.** leak/4π = n/Q = p exactly, so the leak (Theorem 5.4) counts the occupation, in units of the whole sphere. (I1) **[GEOMETRY]**
4. **The information distance is the angle from the focus.** The information metric of the two-state reading, dp²/(p(1 − p)), equals dθ² exactly when p = sin²(θ/2). The thermodynamic metric (energy variance × de²) is the same metric. So the information distance between two readings is the angle between them on the perception sphere. Observer to hole is π, and unity to either end is π/2. (I2) The information metric is **[STANDARD MODEL]** (Rao's metric); its equality with the perception sphere's angle is **[GEOMETRY]**, exact.
5. **Map failure is a coordinate failure.** At the hole: Ω → 0, the beyond share is empty, and the entropy H(p) → 0 (a pure state). Nothing is lost there in information terms. The hole sits at a finite information distance (π from the observer, which is v2.2 Theorem 5.3's πQ/2 with radius Q/2). What diverges is the log-odds ln F, the energy gap over kT: d ln F / dp = 1/(p(1 − p)) → ∞. The same divergence sits at the IP = IO end (n → 0). The entropy is one bit (ln 2) only on the balance circle. (I2) **[GEOMETRY]**

**Premises used:** the sphere, the chart, and p = n/Q. No time, no spacetime. This fits his direction ("time is an axis of perception").

**Generic or PIT-specific:** generic. What is PIT-specific is the identification already made in v2.2 (the mirror line is the observer's stereographic chart). This item adds that the same chart carries the two-state information geometry exactly.

**Falsification:** internal only, pre-registered in I1 and I2 (each could fail; none did). No physical prediction.

### Proposed wording (PROPOSAL, a new Proposition 5.7 after Theorem 5.4)

> **Proposition 5.7 (the chart is a two-state reading).** On the perception sphere of diameter Q, the circle at height n splits the sphere of directions into an enclosed share p = n/Q and a beyond share Ω = (Q − n)/Q (Archimedes). F(n) = p/(1 − p) is their ratio, Ω = 1/(1 + F) is one over the two-state partition function, and the leak is 4π·p. The information distance between two readings is their angle on the sphere: dp²/(p(1 − p)) = dθ² with p = sin²(θ/2). **[GEOMETRY]**, verified (I1, I2).
>
> **Remark 5.8 (what fails at the hole).** At the hole the beyond share is empty and the reading is pure: entropy 0, at a finite information distance π from the observer. What fails is the log-odds coordinate, which runs to infinity at the hole and at IP = IO. Map failure is a failure of the chart's coordinate, not a loss of information. Entropy peaks at one bit, ln 2, on the balance circle. **[GEOMETRY]**; reading map failure this way is offered as **[THEORY]** for the author to accept or reject.

---

## 2. Where "a little past" comes from on the fold lattice

### What it adds
Probe P5: erasing step by step on the fold's own positions, from unity down to n = 1, costs ln 2 + about (ln Q − 2)/(2Q). That is a little past Landauer's ln 2. Candidate 1 asked whether the leak 4πn/Q relates to this. It does, but through its uniformity, not its size:

1. **The excess is a sum of KL steps, exactly.** Each sudden step k → k − 1 (jump the gap, then relax) dissipates KL(p_k ‖ p_{k−1}). The total excess over the smooth free-energy change equals Σ KL to 10⁻¹². (I3) **[GEOMETRY]**, a standard identity.
2. **It is half the sum of squared angle steps.** To leading order KL ≈ ½(Δθ)², with Δθ the angle step on the perception sphere (item 1). Ratio excess / (½ΣΔθ²): 1.023 at Q = 1729, 1.015 at Q = 10⁵, tending to 1. (I3) **[GEOMETRY]**
3. **Why there is an excess at all.** The fold lattice (n = 0, 1, 2, ...) cuts the sphere into equal-area bands, equivalently equal leak, 4π/Q each. Equal-area bands are not equal-angle bands. Next to either end, one band spans an angle of about 2/√Q (the first cap). At the now it spans about 2/Q. The big angle steps near the ends drive the cost.
4. **Where it is paid.** About half the excess is paid in the first √Q cells next to the end (share 0.511 at Q = 1729, 0.507 at 10⁵). (I3)
5. **Equal-angle stepping is cheaper.** With the same endpoints and the same number of steps, stepping in equal angles costs less: the lattice costs 1.64× as much at Q = 1729 and 2.39× at 10⁵, and the ratio grows with Q. (I3) **[GEOMETRY]**

So "the leak relates to the excess" is true in one exact sense. The leak is uniform per cell (equal area), and that uniformity, read in angle, is what makes the lattice pay past ln 2. The leak's size does not set the excess. **[GEOMETRY]**

**Generic or PIT-specific:** generic to any evenly spaced probability grid (as the probe said). New relative to v2.2 and to the probe: the cause (equal area vs equal angle), the location (first √Q cells at each end) and the comparison protocol.

**Falsification:** pre-registered in I3 (excess = Σ KL; ratio to ½ΣΔθ² within 3% at 1729; share near 1/2; equal-angle cheaper, with a ratio that grows). All could fail; none did.

**A translation that fails (dead is information; recorded so it is not made later).** If the fold cells were read as perceptual resolution cells about the gaze focus, equal-area cells would make the focus the coarsest place in angle (first cap about 2/√Q wide) and the 90° ring the finest. The eye does the reverse: acuity is highest at the fovea **[STANDARD MODEL]**. So "fold cells = acuity cells about the focus" is dead on textbook data. Whether the cells are equal-area (the lattice in n) or equal-angle is his call. I have not run any other reading.

### Proposed wording (PROPOSAL, a remark after Proposition 4.2 or in the "thickness of now" discussion)

> **Remark 4.9 (the cost of equal cells).** The fold's positions cut the perception sphere into Q bands of equal area, each enclosing curvature 4π/Q. Read as a two-state system, stepping a reading across these bands one at a time costs ln 2 per full distinction plus an excess equal to the sum of the KL steps, ≈ ½ΣΔθ², which tends to (ln Q)/(2Q). The excess comes from the bands next to the two ends, where an equal-area band is widest in angle; about half of it is paid in the first √Q bands. **[GEOMETRY]**, verified (I3). The author has said physicality sits "a little past the expected number" (11-14-2026); whether this excess is that "little" is open **[THEORY, open]**.

---

## 3. Planck: at the coin, or at the ends

### The two placements, exactly

**Placement A, the coin (St. Clair follow-up T1, re-verified in I5).** Map a probe of mass m by n/Q = r_s/(ƛ + r_s), with ƛ the reduced Compton length and r_s the Schwarzschild radius. Then:
- F = r_s/ƛ = 2(m/m_P)².
- Unity falls at m = m_P/√2, where the two lengths cross.
- The mirror F(n)F(Q − n) = 1 is exactly the mass swap that exchanges the two lines.
- n → 0 is pure wavelength (m → 0). n → Q is pure horizon (m → ∞).
- **A microscope zoom (resolve L → L/M) acts on this map as F → M²F.** It is a hyperbolic turn whose fixed points are the two ends, and it **passes through Planck at a finite power**.

So in Placement A, the infinite microscope does not end at Planck. It crosses Planck, the balance where wave and horizon are equal, and ends at pure horizon: the same kind of edge as the telescope's horizon. **[GEOMETRY]** (generic: any pair a·m^−p, b·m^p does this), **[STANDARD MODEL]** for the lengths.

**Placement B, the ends (live page, #instruments and the zoom section).** Zoom is F → F/M on the observer's line, and its fixed points are IP = IO (n = 0) and the hole (n = Q). The page puts Planck at an end: "The Planck fold is the place 1/M crosses 0" **[THEORY]**, and the microscope's road ends at the Planck time. Placement B matches his 11-15-2026 words (verbatim file):

> "the planck scale is scalarly further "away" than the big bang. and this is absolutely map failure, we just do a better job at seeing down into the funnel than we do seeing out to the edge of the past which is infinite and makes more sense that the expanse seems further away"

The "scalarly further" part checks out on standard-model distances (I6). From a 1 m perceiver, the Planck length is 34.8 decades in. The horizon is 26.6 decades out (particle horizon 4.40×10²⁶ m) or 26.1 (c × age). The two are equally far, in decades, only for a perceiver of 0.05 to 0.08 mm, the PIF geometric mean (R(Planck, universe), PIF R-sweep). So for anything larger than about a tenth of a millimetre, Planck is scalarly further than the Big Bang. **[STANDARD MODEL]** numbers, **[GEOMETRY]** arithmetic. (The memory notes record that a post-hoc match of this crossover to the eye's limit was already examined on 10-29; it is not counted here.)

### One line read two ways (the new piece)
In the two-state dictionary with a fixed gap, ln F = −gap/kT. Chart the same line two ways (I4):
- **By inverse temperature β (the log-odds):** the coordinate fails at the two ends (β = ±∞ at n = 0 and n = Q). The coin is β = 0, an ordinary point. This is Placement B's picture: map failure at the ends.
- **By temperature T = 1/β:** the coordinate fails at the coin. T = +∞ and T = −∞ meet at unity, and the ends are T = +0 and T = −0, two zero-temperature pure states. This is "−infinity, fold/coin, positive infinity" (his 10-29-2026 words as recorded in the Planck-thread note), read with the two infinities meeting at the coin: Placement A's picture.
- **By angle θ (item 1):** nothing fails anywhere. The ends are at 0 and π, the coin at π/2.

T and β are each other's inversion (T = 1/β). So **where the map fails depends on which of two inverse charts you read in.** Swapping them moves the failure from the ends to the coin and back. That is exact and generic, and it is the theory's own move (inversion) deciding the question. Which chart perception reads in is his call.

### What each choice changes (if he picks one)
- **If the coin (A):** the page sentence "the Planck fold is the place 1/M crosses 0" and the microscope "ends at the Planck time" would change to "Planck is the balance of the microscope's road, where wavelength and horizon are equal; past it, horizon wins". Map failure at Planck would be distinction failure: one bit undecided. The ends would be pure wavelength and pure horizon.
- **If the ends (B):** keep the page as is. Add one sentence saying that the Compton/Schwarzschild mirror puts Planck at its own unity, but that this is a different chart (mass, not perceiver distance), so Planck at the coin of the mass chart and Planck at the end of the zoom chart do not conflict.
- **Both held:** Planck is the coin of the mass chart and an end of the zoom chart. The T ↔ β inversion is the exact form of "the same point read through an inversion".

**Falsification:** none from data. This is a choice of chart. The identities are pre-registered in I4 and I5.

### Proposed wording (PROPOSAL, a remark for the #instruments section and the whitepaper's Section 7 standard identities)

> **Remark 7.10 (where Planck sits).** Write a probe's two lengths, its reduced Compton length ƛ and its Schwarzschild radius r_s, as one mirror line: n/Q = r_s/(ƛ + r_s), F = 2(m/m_P)². The mirror F(n)F(Q − n) = 1 swaps the two lengths, and unity is the crossing at m_P/√2, where the light-crossing time is √2·t_P. On this chart Planck is the coin and the ends are pure wavelength and pure horizon; a microscope zoom passes through Planck. On the observer's zoom chart (Section 19), Planck is placed at the end where 1/M crosses 0. **[GEOMETRY]**, **[STANDARD MODEL]**, verified (I5). In two-state terms these are the line read by temperature (failure at the coin, where +∞ meets −∞) and by inverse temperature (failure at the ends), two charts that are each other's inversion (I4). Which one is the map failure the author means is **[THEORY, the author's call]**.

---

## 4. Ledger and precision

1. **The Planck crossing is √2 t_P, not t_P.** The page says the microscope reaches its horizon "at the Planck time, about 5 × 10⁻⁴⁴ seconds". It checks √(t_C·t_S/2) = t_P (telescope-microscope T4; Lean `t4_planck_meeting`). That identity is true, but the factor 2 inside the root is a choice. The point where wavelength equals horizon is t_C = t_S = √(t_C·t_S) = √2·t_P = 7.62×10⁻⁴⁴ s (reduced convention). In the full-h convention it is 2√π·t_P = 1.91×10⁻⁴³ s. (I5)
   *Proposed wording:* "That happens near the Planck time: wavelength and horizon are equal at √2·t_P ≈ 7.6 × 10⁻⁴⁴ s (the factor depends on convention; the order of magnitude is the content)."
2. **Where 4/Q is exact.** At odd Q (I9):
   - The F gap at the now is 4Q/(Q² − 1), exact (already in v2.2).
   - The log-odds gap is 2 ln((Q + 1)/(Q − 1)) = 4/Q + 4/(3Q³) + ..., exact (new; from the probe).
   - The enclosed curvature per cell is exactly 4π/Q, so 4/Q is exact as leak per cell over π.
   - The Doppler cell is exactly 2/Q, and the angle of the now cell is about 2/Q.
   *Proposed wording for "thickness of now":* "Δ = 4/Q: exact as the curvature each cell encloses (over π); the leading term of the gap between the two positions straddling the now, in F and in log-odds." This also covers the St. Clair note 3 ("4/Q (leading order)").
3. **Past IP = IO depends on the chart.** The page: "Past it, the lag is negative." That holds in the axial chart (D = Q·F scaled by μ = 1/M through 0 gives F < 0, the polarity flip). In the sphere chart (d = Q·tan(θ/2) scaled through 0), the reading passes through the focus to its other side: F stays positive and the lag stays positive. Both are exact (I10). The page should say which chart it uses, or present both. This is his call (see the list below).
4. **Label notes.** Tonight's items entering the paper should carry **[GEOMETRY]** (the dictionary entries, the Compton/Schwarzschild mirror, coupling as shared information), with only the identifications as **[THEORY]**. On the page, "The microscope ends at a horizon" is tagged PROVEN + STANDARD MODEL; by the page's own definitions PROVEN means specific to this theory. The Planck identity is not specific, so STANDARD MODEL + GEOMETRY (with the verified stamp kept) fits the scheme better. Small, his call.

---

## 5. Zoom as an odds update

### What it adds (candidate 3)
- **Zoom shifts the log-odds by ln M.** F → F/M is ln F → ln F − ln M, which is log₂M bits of log-odds. Two zooms add (I7). This is the odds form of an evidence update: a zoom of power M is a likelihood ratio M toward IP = IO. v2.2 already has "rapidities add" (Proposition 7.6, Z4); the bits wording is new. **[GEOMETRY]**
- **Cost, in the two-state reading:**
  - Zooming from the coin all the way to IP = IO erases exactly one bit (ln 2) on the smooth line, and a little more cell by cell (item 2).
  - Reaching IP = IO needs an infinite log-odds shift (infinite power), while the information distance left is finite (θ).
  - This has the form of the third law (absolute zero cannot be reached in finitely many steps, though the cost stays bounded). It matches the page's "approached, never crossed" **[GEOMETRY]**; reading it as his crux is **[THEORY]**.
  - A fixed zoom moves the reading by an angle dθ ≈ ½·sin θ·ln M. The angle is largest at the coin and goes to zero near both ends (I7), so equal zoom steps carry less and less information as IP = IO is approached.
- **Two observers (candidate 4).** The nodal model (N2) already found that two observers' charts of one event differ by a boost of rapidity ln(d_B/d_A). In odds terms that is a zoom of power d_B/d_A, so their readings of the same event differ by log₂(d_B/d_A) bits. Mutual gaze (d_A = d_B) is 0 bits: the synced now as zero relative log-odds. (I8) That is a quantitative "shared now" in his continuous model. It renames a v2.2 / nodal quantity; it does not add a new one.
  - Discrete version (his call whether it applies): if each perceiver's Q counts cells on a closed loop, the two readings of one position share exactly log₂ gcd(Q_A, Q_B) bits (I8, the coupling-as-shared-information result). Perceivers with coprime Q share none.

**Test:** no new one. The existing pre-registered Z7 test already covers the odds form: through an instrument of power M, judged distance should be the naked-eye judgement divided by M^n, with n the same person's naked-eye exponent. Kill: the ratio differs from M^n beyond error at three or more powers. The T2 recognition walk (Section 24) covers the two-observer side.

**Cost vs his "time is the cost":** v2.2 Section 22 keeps the round trip T fixed as the physical cost while n → Q. The entropy cost here is a different quantity, from the two-state reading. Whether zoom has a cost in his terms besides T is his call.

### Proposed wording (PROPOSAL, two sentences in Section 19 after "Zoom as the move into a focal potential")
> In odds form, a zoom of power M multiplies the mirror ratio by 1/M: it shifts the log-odds by ln M, log₂M bits toward IP = IO, and successive zooms add. From the balance to IP = IO the reading gives up exactly one bit, at a finite angle on the perception sphere, while the power needed is infinite: approached, never crossed. **[GEOMETRY]**, verified (I7).

---

## 6. A candidate cost structure for the missing unit (candidate 5; candidate only)

Open items: the physical meaning of Q (v6) and, from PIF, "name the physical quantity a locus tracks and its cost structure". The dictionary offers a shape for the cost, not a unit:
- What a locus tracks: a two-state occupation p = n/Q, equivalently the one-way split ε (Section 20, ε = n/Q) or the area share of item 1.
- Cost structure: energy in kT per nat of log-odds.
  - One full distinction (unity to an end) costs kT ln 2 on the smooth line, a little more on the lattice.
  - The finest step, at the now, is 2 ln((Q + 1)/(Q − 1))·kT ≈ (4/Q)·kT.
  - The same steps read as velocity are Doppler steps of 2c/Q (b = tanh(ln F/2)).

**What it does not do:** it fixes neither Q nor kT. The unknown scale moves from Q to the perceiver's temperature. The Cleveland blind test still stands: nothing converts lss, Q or angle into kelvin or pascals. Do not add this to the paper unless he says what temperature means in his terms. **Status: candidate.**

---

## What did not survive

- **Leak size ↔ erasure excess.** The leak per cell is uniform (4π/Q); the excess comes only from cells near the ends. The relation is through uniformity (item 2), not magnitude. Dropped as a magnitude link.
- **"Information is lost at the hole."** False in the two-state reading: the hole is a pure state (entropy 0) at a finite information distance. What fails is the log-odds coordinate (item 1).
- **A new physical test from the zoom-cost reading.** None found; the existing Z7 test already covers it.
- **Shared now as mutual information in the continuous model.** For an opposite pair the readings determine each other (F_B = 1/F_A), so mutual information is just the entropy and adds nothing. Only the nodal log-odds difference (item 5) and the discrete gcd version carry content.
- **Fold cells as acuity cells about the focus.** Dead on textbook acuity (item 2).
- **A unit from thermodynamics.** Not supplied (item 6).

---

## His calls

1. **Planck at the coin or at the ends** (or both, coin of the mass chart and end of the zoom chart). If the coin, two page sentences change (item 3).
2. **Which chart perception reads in at the edges:** log-odds (failure at the ends), temperature (failure at the coin), or angle (no failure).
3. **Past IP = IO:** polarity flip (negative lag, axial chart) or through the focus to its other side (sphere chart).
4. **Is the lattice excess, ln 2 + about (ln Q − 2)/(2Q), his "a little past"?** And are the fold cells equal-area (as the lattice is) or equal-angle?
5. **Polarity of the occupations:** which of p (enclosed) or Ω (beyond) is the observer's own state. Not assigned here.
6. **Does zoom have a cost in his terms** besides the round trip T (the one-bit reading of item 5)?
7. **Is a perceiver's Q a count of cells on a closed loop?** This is needed before the gcd shared-information measure applies to two perceivers.
8. **What temperature is for a perceiver.** Needed before item 6 means anything physical.
9. **Accept or reject the ledger edits** (√2 t_P wording, 4/Q wording, label notes) for the page, the whitepaper and the Lean file. None were made.

## Files
- `pit-improvements_v1.0_11-19-2026.md` (this file)
- `pit-improvements-checks_v1.0_11-19-2026.py` (I1 to I10, all pass)
