# Mirror size perception: the perceptual math, and photo 18 after perspective

Date 11-09-2026. Script: `mirror-size-perception_v1.0_11-09-2026.py` (runs clean, all asserts pass). Run log: `mirror-size-perception-run_v1.0_11-09-2026.log`. Pre-registration (written before re-measuring): `mirror-size-preregistration_v1.0_11-09-2026.txt`.

His words (round 6): "the size perception in the mirror is still a strong case. do not bring some bullshit to me though- if youre going ot represent that, we should be able to math our perceptual math on this and explain it."

Labels: **[checked]** exact or numeric check in the script; **[structure]** true for any geometry of this kind, so not evidence for this theory over another; **[reading]** the theory's interpretation; **[cited]** standard optics or published work.

---

## 0. Verdict up front

1. **The math holds and is exact.** In the two-observer model a plane mirror is the pair mirror of you (A) and your twin behind the glass (B). Your face traced on the glass is exactly 1/2 size at every distance. That 1/2 is, all at once: similar triangles, the midpoint of A to B (the glass is the set F_AB = 1), the bubble law d′ = a·d/(a + d) at balance a = d, and the model's scale Ω = 1/(1 + F) at F = 1. These are one identity, verified symbolically. **[checked]**. It is also exactly what standard optics says. **[structure]**. So it is a consistency result, not new evidence.
2. **Photo 18 after perspective: the raw 0.816 is perspective.** A pinhole fit to the six real toothpicks predicts the 2-inch reflected/real ratio as 0.8175 with zero free parameters. Re-measured: 0.819 ± 0.046. Difference z = 0.03. The 2-inch ratio is not evidence for κ = 30 (√3/2) or for √(2/3). It equals √(2/3) only because the camera sat about 19 to 20 inches down the ruler line. The "0.025% match, 250× tighter than any other candidate" claim in the May 9 note does not stand: the real uncertainty on that ratio is about ±0.05, not ±0.0002.
3. **The fixed-coefficient reading fails.** If 0.816 were a fixed mirror projection, the ratio would be 0.816 at every depth. Measured at 2, 4, 6, 8 inches: 0.819, 0.613, 0.487, 0.382. The ratio follows the perspective shape (Dp − k)/(Dp + k), not a constant. 10 to 69 sigma off √(2/3) at 4 to 8 inches.
4. **There is a small leftover, and this photo cannot tell what it is.** The far reflections sit slightly shallower than an ideal square mirror predicts. Fitted depth factor κ = 0.92 to 0.97 (baseline 0.948 ± 0.021), depending on the error model. That is 1.3 to 4.8 sd from 1, and 2.1 to 7.4 sd from √3/2. A mirror out of square with the ruler by only 0.15° to 0.5° produces κ = 0.95 in a simulation of this exact pipeline, and 0.4° to 1.4° produces κ = 0.866. Nobody measured the mirror's lean. So photo 18 cannot measure κ to better than a few percent, in either direction.
5. **The clean test is the face trace, done with a ruler and a phone.** It is insensitive to mirror lean to first order. Standard and this model both say 0.500. A depth factor κ says 1/(1 + κ): κ = 30 gives 0.536, √(2/3) gives 0.551. Protocol in Section 4.

**Publishable as a strong case:** the exact derivation (Section 2), stated as the model reproducing mirror optics exactly with the glass as the shared now between you and your twin, plus the 2× pin reading (Section 2.4). Plus the home protocol with its pass/fail numbers. **Not publishable:** photo 18 as evidence for κ = 30 or √(2/3).

---

## 1. Pre-registered tests and how they came out

Written in the pre-registration file before re-measuring.

| Test | Rule | Result |
|---|---|---|
| P-A standard square mirror, zero-parameter prediction | all reflection rows within 3σ and κ interval contains 1 | **FAIL, marginally**: T2′ and T1′ at z = 3.15 and 3.19; κ = 0.901, 3σ interval [0.825, 0.978] |
| P-B κ = √3/2 | 3σ interval contains 0.866 and excludes 1 | **PASS in the pre-registered pipeline** (0.866 is 1.3 sd from 0.901). **Does not survive** the placement-error model (2B). See below. |
| P-C fixed √(2/3) at every depth | fail if any depth is >3σ from 0.8165 | **FAIL** (z = 0.1, 10.8, 31.9, 68.7 at 2, 4, 6, 8 in) |
| P-D raw 2-inch ratio as evidence | needs >3σ from zero-parameter standard | **NO** (0.8190 vs 0.8175, z = 0.03) |

**Disclosed deviation from the pre-registration.** Two things changed after the first run, and both are reported.

(a) The first detector caught the bright top edge of each toothpick, not its centre. I checked crops of T1 and T2 at full resolution, and the detected line sat on the edge. I replaced it with a band-centroid on the tan colour of the wood, traced along the whole stick and taken where the stick crosses the ruler centreline. The first-detector numbers are in the conversation history but not in the log. They gave κ = 0.915 ± 0.027, the same picture.

(b) The six real toothpicks miss a perfect pinhole curve by up to 5 px, while each stick's own line fit scatters by only 1 to 3 px. So the sticks are not exactly on their marks. Toothpicks are about 2 mm thick and were taped by hand. Each reflection inherits its own stick's placement error. So I added a joint model (Part 2B): it fits each stick's true mark (prior: nominal ± σ_m) together with the camera map, the mirror plane and κ. This is the more honest model. Under it, P-B's pass does not survive: κ = 0.918 to 0.968 over nine error settings, and √3/2 is 2.1 to 7.4 sd away.

---

## 2. The perceptual math of a plane mirror (Part 1 of the script)

Set the glass at z = 0. Your eye A is at distance a in front. Your twin B is at distance a behind. An object point at distance d in front of the glass has its image at distance d behind.

### 2.1 Size on the glass

The sight line from A to the image of a point at lateral offset h crosses the glass at

  h_glass / h = a / (a + d).

**[checked]** symbolically. **[structure]**, **[cited]**: this is similar triangles, the standard plane-mirror result.

Your own face is at your eye, so d = a, and h_glass/h = 1/2 **for every a**. This is the classic fact: your face traced on a mirror is half size, and stepping back does not change the trace. **[checked]**, **[cited]**. Psychology studies (Bertamini and Parks 2005, *Cognition*; Lawson and Bertamini 2006, *Perception*; citations to be confirmed before publishing) report that most people get this wrong. They expect the trace to be life size and to shrink as they step back.

### 2.2 It is the bubble law at balance, the model's Ω at F = 1, and the midpoint of the pair: one identity

| Reading | Formula | Value for own face |
|---|---|---|
| Bubble law (Cor. 5.2) | d′/d = a/(a + d) with d′ = a·d/(a + d) | a = d gives d′ = d/2 |
| Model scale (Thm 5.1, axial chart, Q = a) | Ω = 1/(1 + F), F = d/a | F = 1 gives Ω = 1/2 |
| Pair pencil (D6) | glass = M_AB, the set F_AB = \|XA\|²/\|XB\|² = 1 | the glass cuts AB at its midpoint, so 1/2 |
| Thales split of the segment | a/(a + d) + d/(a + d) = 1 | 1/2 + 1/2 |

All four lines are checked equal in the script. **[checked]**

So the answer to "is it the bubble law at balance, or the Thales/half structure of the pair?" is: **both, and they are the same thing.** The bubble ratio a/(a + d) is the intercept (similar-triangle) ratio, and balance a = d puts the object at the twin, so the glass is the midpoint. **[structure]**

Why the trace does not depend on distance: the result depends only on the ratio d/a. That is Proposition 7.1 of the whitepaper (every quantity is degree 0 in the lengths, "Q is invisible to every ratio"). The mirror demonstrates it in your bathroom: moving changes Q = a, and the trace does not care. **[checked]** for the arithmetic, **[reading]** for the link.

Two different F's appear here, and the paper must not blur them. In the axial chart, F = d/a and the twin sits at F = 1. In the pair pencil, F_AB = 1 is the glass itself. Both are correct. They are two charts of the same picture. The twin is at balance in your axial chart, and the glass is the balance between you and your twin.

### 2.3 Angle versus glass versus felt size

- On the glass: exactly 1/2, fixed. **[checked]**
- Angle at the eye: your face (height h) sits at distance 2a, so it subtends 2·atan(h/4a). That shrinks as you step back. **[checked]**
- Felt size: people report the face in the mirror as about life size, the twin of themselves. **[cited]** (size constancy).

### 2.4 What the theory adds: the two pins differ by exactly 2 [reading]

Whitepaper Prop 7.1(c): pinning true scale at the observer gives Ω_D = 1/(1 + F). Pinning it on the shared mirror gives Ω_R = 2/(1 + F). These differ by exactly 2 everywhere. At the twin (F = 1): Ω_D = 1/2 is the trace on the glass, and Ω_R = 1 is life size. **[checked]** arithmetic.

The reading: the "half size on the glass, life size in the mind" puzzle is the factor 2 between the two pins. The glass record is pinned at the observer. Felt size is pinned on the shared now (the mirror). The paradox is two units of one scale. This is a reading, not a derivation of size constancy. It makes no new number, and a critic will say so. It is honest to present it as the model's explanation of why both reports are correct.

### 2.5 Spacing behind the glass versus in front

A camera at distance D down the line of objects, slightly above them, sees a point at range r at image height proportional to 1/r. Take the real mark k (range D − k) and the virtual mark k (range D + k). The reflected gap over the real gap for the symmetric pair is

  (D − k)/(D + k) = 1/C(k/D), with C(u) = (1 + u)/(1 − u).

**[checked]**. For any camera tilt the same ratio is (Dp − k)/(Dp + k), a cross-ratio, where Dp is read off the fit. **[checked]**, **[structure]**.

C is the Cayley map of whitepaper Prop 8.1: the radius chart with R = D and the origin on the glass. So reflected spacing looks compressed by exactly the model's mirror ratio F in the radius chart: F = (D + k)/(D − k) is the ratio of the image's range to the object's range. The glass is the origin u = 0, the eye is u = −1, the [1 = −1] end. **[checked]** identity, **[reading]** for the naming.

This is the key consequence for photo 18. The ratio is a **function of depth and camera distance**, not a constant. Any fixed number (0.816, 0.866) can be hit at one depth by putting the camera at the right distance. For the 2-inch pair, Dp = 19.80 in gives exactly √(2/3). Photo 18's camera was at Dp = 19.24 in.

### 2.6 What a depth factor κ would do

The κ = 30 idea puts the image of a point d in front at κ·d behind. The trace becomes a/(a + κ·d), and the own face becomes 1/(1 + κ):

| κ | own-face trace |
|---|---|
| 1 (standard, and this model) | 0.5000 |
| √3/2 (κ = 30) | 0.5359 |
| √(2/3) | 0.5505 |

**[checked]**. This is what makes the face trace a clean discriminator (Section 4).

---

## 3. Photo 18, measured again (Part 2 and 2B)

**Photo.** `blurred_perpendicular_05-08-2026.jpeg`, iPhone 16 Pro, 1219 × 5167 px.

**Detection.** Each toothpick is detected as the half-maximum centroid of its tan band, column by column. A robust straight line is fitted along the stick and read where the stick crosses the ruler centreline (fitted from the ruler edges). The glass toothpick is resolved into **two** sticks, 22 px apart. The real T6 is at 1432.4 and its reflection T6′ at 1410.4. So the "doubled" stick is a real stick and its reflection, slightly separated. **Five** reflections are found, not four. The May 8 analysis labelled the farthest one (row ~921) T2′. It is T1′. The real T2′ (row 993) was missed.

| stick | row | stick | row |
|---|---|---|---|
| T1 (10 in) | 3130.9 | T6′ | 1410.4 |
| T2 (8 in) | 2543.3 | T5′ | 1266.4 |
| T3 (6 in) | 2145.9 | T4′ | 1159.7 |
| T4 (4 in) | 1848.6 | T3′ | 1068.8 |
| T5 (2 in) | 1610.7 | T2′ | 992.7 |
| T6 (glass) | 1432.4 | T1′ | 923.0 |

**Camera fit.** Any pinhole, at any tilt, images a straight line by y = (A·m + B)/(c·m + 1). This is fitted to the six real sticks. The mirror is perpendicular to the ruler, so the reflected sticks lie on the same line, and standard optics then predicts them with zero free parameters, once the reflecting plane is located from T6′ alone.

- The reflecting plane is 3.5 mm beyond the glass toothpick (later fits: 5.7 mm). That fits a back-silvered mirror with glass a few mm thick. **[checked]**, physically sensible.
- The predicted 2-inch ratio is 0.8175. The measured ratio is 0.8190 ± 0.046. **The raw 0.816 is perspective.**
- The far reflections land 12 to 37 px shallower than predicted (T4′ to T1′).

**Joint model (2B).** This fits each stick's true mark, with priors of ±0.5, 1 or 2 mm, and pixel errors of 1.5, 2.5 or 4 px:

- κ = 0.918 to 0.968. Baseline (2.5 px, 1 mm): **κ = 0.948 ± 0.021**. χ² = 21.0 on 8 dof with κ = 1, and 15.2 on 7 dof with κ free.
- Moving the merged glass pair by ±3 px gives κ = 0.924 to 0.972.
- Distance from 1: 1.3 to 4.8 sd. From √3/2: 2.1 to 7.4 sd. From √(2/3): 3.9 to 11.0 sd.

**Systematic that swamps it.** The script simulates this exact pipeline with the mirror out of square with the ruler by ε, with the camera 3 to 10 in above the ruler. κ_eff = 0.95 needs ε = 0.15° to 0.50°. κ_eff = 0.866 needs ε = 0.41° to 1.35°. Bathroom mirrors lean on their clips by more than that, and the ruler on the counter was not squared to the glass. The portrait-mode blur on the far reflections is a second, unquantified systematic.

**Plain conclusion.** Perspective explains the 0.816. A leftover of about 5% in depth exists. A sub-degree mirror lean could explain it, so this photo cannot weigh in on κ. Neither κ = 30 nor √(2/3) is what the photo shows, under any error model I tried. **[checked]**

On the January photo IMG_7186 (0.897): the 2-inch ratio depends on camera distance, so 0.897 is what a camera farther down the line gives. It is not comparable to 0.816 without its own perspective fit. Not re-measured here.

---

## 4. The clean home test (protocol with pass/fail)

**Why not toothpicks again:** depth along the line of sight is sensitive to sub-degree mirror lean (Section 3). The face trace is not, to first order. Tilting the ruler a few degrees out of parallel changes the result by cos θ, about 0.1% at 2°.

**Phone version (leaves a photo a critic can re-measure):**
1. Tape ruler G flat on the mirror glass, horizontal.
2. Hold a second ruler R (30 cm) horizontal and parallel to the glass, with its edge touching the phone right beside the camera lens. R is then at the lens plane.
3. Measure a, the distance from lens to glass, with a tape (a = 20, 40, 80 cm).
4. Photograph straight on. In the photo, read on G where the 0 and 30 cm marks of R's reflection fall. Ratio r = (G span)/300 mm.
5. Repeat 5 times at each a, with the phone rotated 0°, 30° and 45° in the plane of the glass (this tests the step-function prediction in the May 9 note).

**Eye version:** the same, with one eye closed, the ruler held under the open eye, and a helper dotting the glass with a dry-erase marker.

**Correction for back-silvered glass** (thickness t, index n ≈ 1.52): r = a/(2a + 2t/n). With t = 5 mm, that is 0.4959 at 40 cm and 0.4919 at 20 cm. A first-surface mirror removes the correction.

**Pass/fail (state before measuring):**
- **Standard optics and this model:** r = 0.500 (glass-corrected), the same at every distance and rotation. Pass if the mean is within ±0.015 of the corrected value at every a.
- **κ = 30:** r = 0.536 at every distance. **√(2/3):** r = 0.551. **Step function with rotation** (May 9 note): r jumps between rotations.
- Precision: ±1 mm per end on a 150 mm span gives about ±0.005 per trial, and 5 trials give ±0.002. 0.500 versus 0.536 separates by more than 10 sd.

Whatever comes out, the result is information. If r = 0.500 everywhere, the model's mirror claim is exactly what Section 2 derives, and the κ ideas for flat mirrors are retired.

---

## 5. What a public page can say, in his terms

- "Your face on the mirror is exactly half size, at any distance. In our geometry the glass is the shared now between you and your mirror twin. Your twin sits at the balance of your chart, and the scale there is exactly 1/2 on the glass record and exactly 1 pinned on the shared now. Half and whole are the same scale read from two pins, a factor of exactly 2. Standard optics gets the same 1/2 by similar triangles. We show it is our bubble law at balance." **[checked]** math, **[reading]** for the pins.
- "Distance does not change the trace because only ratios exist inside a perception. Your personal Q drops out." **[checked]**, **[reading]**.
- "Objects behind the glass look bunched together by exactly our mirror ratio (D + k)/(D − k) in the radius chart, the same perspective a camera sees." **[checked]**.
- Do **not** say: "photo 18 measured κ = 30" or "the mirror reads the cube magic angle √(2/3)". After perspective it does neither.
