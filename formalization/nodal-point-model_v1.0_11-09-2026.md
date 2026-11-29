# Nodal-Point Model: each observer's own line to the event (v1.0, 11-09-2026)

tUrUq, 11-09-2026, verbatim:
"and i think we have something wrong here. the mirror couldnt be perfectly center. if two observers observe an event, their distance to the observed cannot be the same except in theory. so it will never be the mirror is the center, each space is defined both to and past the mirror point or mutual anodal point on the line - so each space is percieved differently by focal point distance, and in the case of two people looking at each other that focal point is themselves really, so no mirror, direct line of faster perception and a shared, synced by physicality, "now". so there are a few expanse and compressions going on here and from the focal points. is that how we see this here or are we more narrow?"

"Nodal point" below is the working name for his "mirror point or mutual anodal point on the line": the observed event, as it sits on each observer's own line.

Script: `nodal-point-model_v1.0_11-09-2026.py` (sympy exact, Fractions, mpmath 40 digits, numpy). Log: `nodal-point-model-run_v1.0_11-09-2026.log`. **45 of 45 checks pass**, exit 0, /opt/miniconda3/bin/python3.

Labels: [checked] = the script verifies it. [structure] = true of any geometry of this kind, not evidence for the theory. [reading] = interpretation. [cited] = outside number used as data.

Sibling files (not duplicated here): `zoom-ip-io_v1.0_11-09-2026.py` (zoom as moving IP toward IO, lag under zoom) and `mirror-size-perception_v1.0_11-09-2026.py` (the photo 18 mirror).

---

## 0. Verdict

**The papers were narrower than his view. The lead's assessment holds, and the general model is simple.**

- The math already allowed unequal distances: the event X sits on its own pair-pencil level F_AB(X) = (d_A/d_B)², not on the mirror F_AB = 1 [checked, N6b]. But every headline picture (the centre mirror, Ω_A + Ω_B = 1, the shared lag, the shared hole) was the equidistant case.
- **The general model.** Each observer i has its own line to the event and its own Q_i = d_i. The event is the nodal point of each line. Each observer's space runs "to" the node and "past" it, and the two sides are traded by the reflection through the event (F → 1/F) [checked, N1].
- **The whole two-observer, one-event geometry, up to the unit, is one number:** k = (B − X)/(A − X). Its size is d_B/d_A (how differently they perceive the node). Its angle is the angle AXB [checked, N3].
- **The map between the two observers' charts fixes the event, never the AB midpoint** (unless the event is the midpoint). It is a pure turn only when d_A = d_B. Otherwise it carries a boost of rapidity ln(d_B/d_A) [checked, N2].
- **The centre mirror is measure zero.** In the plane it needs the event on one line (the bisector). On the line it needs one point. On the whole-number fold line with odd Q it does not exist at all: Q = 7 and 1729 have the void [checked, N4].
- **Mutual gaze is the one configuration where the symmetry is physical.** IP_A = IO_B and IO_A = IP_B, so d_A = d_B = |AB| identically, both lags are |AB|/c, and no third point is involved. The direct line is the fastest possible path between them [checked, N5].
- **What survives from v2.1:** every formula. **What changes:** which case is the main picture. The balanced case is now the special case; generic configurations carry the extra factor d_A/d_B everywhere [checked, N6].

---

## 1. Pre-registered tests (in the script header, written before the first run)

| # | Test | Dead if |
|---|---|---|
| N1 | Own chart in both readings of Q (q-duality A2). Radius reading F_i = n/(2d_i − n): event at F = 1; to side [0, d_i) → F in [0, 1); past side (d_i, 2d_i) → F > 1; n → 2d_i − n is F → 1/F; Ω = 1/2 at the event for every d_i. Diameter reading G_i = n/(d_i − n): event is the pole; past side G < −1. F = G/(2 + G). | any identity fails |
| N2 | (a) Event between A and B: u_B = −(d_A/d_B)u_A; with the facing flip, a Möbius map with trace²/det = (d_A + d_B)²/(d_A d_B), equal to 4 only at d_A = d_B (then the old F_B = 1/F_A); fixed points F = 1 and F = −1; midpoint has F_A = 1 iff d_A = d_B. (b) Event beyond both: u_B = +(d_A/d_B)u_A, hyperbolic. (c) Plane: T(z) = X + k(z − X); T(A) = B; fixed points X and ∞ only; elliptic iff \|k\| = 1; midpoint fixed iff k = −1. | any fails |
| N3 | k fixes the triangle AXB up to the unit (law of cosines); 3 lines × 2 sides = 6 zones; 3 lengths, 2 ratios | mismatch |
| N4 | Measure zero: random configurations, fraction with \|d_A − d_B\| < ε goes like ε, exact equality 0; fold line equidistant whole n iff Q even; whole-number grid, odd separation gives 0 | fraction does not scale with ε, or an odd case hits |
| N5 | Mutual gaze identities (exact Fractions); relay via any off-segment point is longer; third-event desync \|d_A − d_B\| ≤ \|AB\| | any fails |
| N6 | Restatements: 10-21 lag, F_AB level, Ω_P, shared hole, common-unit scale ratio, moon distances, P3 1e | any fails |

All passed on the first run.

---

## 2. Results

### 2.1 Each observer's own line (task 1, N1)

Put observer i at n = 0 on its own line, the event X at n = d_i. Two readings of Q_i = d_i, the same two the q-duality report found for the single line:

| | Radius reading (Q_i = d_i, origin on the mirror) | Diameter reading (Q_i = d_i, origin at the observer) |
|---|---|---|
| Chart | F_i(n) = n/(2d_i − n) | G_i(n) = n/(d_i − n) |
| The event | **F = 1: the event is the mirror point** | **G = ∞: the event is the hole** |
| "to" side, 0 ≤ n < d_i | F in [0, 1) | G in [0, ∞) |
| "past" side, n > d_i | F > 1 up to n = 2d_i, the observer's reflection through the event | G < −1 (sign flips through ∞ at the event) |
| Swap | n → 2d_i − n is F → 1/F, reflection through the event | |
| Scale at the event | Ω = 1/(1 + F) = 1/2 for every d_i | Ω = 0 |

They are one line: F = G/(2 + G) [checked]. His words "the mirror point or mutual anodal point on the line" fit the radius reading literally (the event is the mirror point). The diameter reading is the one that matches the v2.1 pair pencil (the observed thing is the hole). Which one he means is his call; both are carried below.

**Compression and expansion, decided by the math.** In the radius reading, a stretch of length d_i on the "to" side fills the finite interval F in [0, 1), and the same length on the "past" side fills (1, ∞). So the "to" side is held in a finite chart band and the "past" side is spread to infinity. Calling "to" the compression side and "past" the expansion side is what the F chart says [checked]. The opposite naming holds in the inverse direction (the bubble law n = Q·D/(Q + D) packs an infinite physical range into a finite perceived band). Which direction is perception and which is physicality is his call, not assigned here.

**In space (radius reading).** Observer i's hole is H_i = 2X − O_i, so i's perception sphere is the sphere **centred on the event with radius d_i**. Two observers of one event have two concentric spheres about the shared node. They coincide only when d_A = d_B. The single shared sphere of v2.1 is that coincident case [structure].

### 2.2 The map between two observers' charts (task 1, N2)

**On one line, event between them** (A at 0, B at d_A + d_B). In radius coordinates u_i = (signed distance from the event)/d_i:

  u_B = −(d_A/d_B)·u_A.

In F, after the facing flip (B looks the other way), the change is the Möbius map with matrix [[d_A + d_B, d_B − d_A], [d_B − d_A, d_A + d_B]]:
- trace²/det = (d_A + d_B)²/(d_A d_B) = 4 + (d_A − d_B)²/(d_A d_B). It is a **hyperbolic turn (boost)** whenever d_A ≠ d_B, and the identity only when d_A = d_B, which is the old F_B = 1/F_A.
- Its fixed points are F = 1, **the event**, and F = −1, the far point of the line.
- The AB midpoint has F_A = 1 only if d_A = d_B. So the map does not fix the midpoint; it fixes the node.

**On one line, event beyond both** (both look the same way, e.g. two people at different distances from the same lamp): u_B = +(d_A/d_B)·u_A, the same boost class with the same trace²/det [checked].

**In the plane, any positions.** The chart change is the similarity T(z) = X + k(z − X), k = (B − X)/(A − X). T(A) = B, T(X) = X, and its only fixed points are X and infinity. With D12's classes:
- Im(trace²/det) = (|k| − 1/|k|)·sin(arg k). So the change is **elliptic (a pure turn, no scale) iff |k| = 1, iff d_A = d_B**, iff X is on the bisector of AB.
- k real and positive (collinear, same side), k ≠ 1: hyperbolic.
- Everything else, the generic case: a screw (turn plus boost). All 500 random configurations were screws; the midpoint was never fixed [checked].
- The old balanced centre mirror is k = −1: trace²/det = 0, the half-turn about the midpoint, the one case where the midpoint is fixed.

So the shared nodal point sits at the event itself, for both observers, always. What differs between them is the boost ln(d_B/d_A) around it, plus the turn angle AXB.

### 2.3 How many expansions and compressions (task 1, N3)

For two observers and one event:

| Line | Its Q | Zones |
|---|---|---|
| A to X | d_A | to, past |
| B to X | d_B | to, past |
| A to B (mutual line) | D = \|AB\| | to, past |

- **6 zones on 3 lines, set by 3 lengths.** Within each line the two zones are not independent: one mirror (n → 2Q − n) trades them.
- **No true scale (Proposition 7.1):** the unit drops out, leaving **2 independent numbers**, the complex k: |k| = d_B/d_A and arg k = angle AXB. D follows from the law of cosines, D² = d_A² + d_B² − 2d_A d_B cos(arg k) [checked].
- Of the two, **one is a pure scale between the two observers' views of the node: d_B/d_A** (the boost). The other is a turn. When the angle is 0 or π the three points are collinear and D/d_A carries the same information.

So "a few expanse and compressions" counts as: 6 zones, 3 per-line scales, 2 shape numbers after the unit, 1 inter-observer boost [checked for the counting; the zone names are a reading].

### 2.4 The balanced centre mirror is measure zero (task 2, N4)

- **Continuous plane.** d_A = d_B puts X on the bisector of AB, a line inside the plane. 2 million random configurations: the fraction with |d_A − d_B| < ε is 0.121, 0.0122, 0.00122, 0.000112 at ε = 10⁻¹ to 10⁻⁴, a steady 1.1 to 1.2 per unit ε, going to 0 with ε. Exact equality: 0 cases [checked]. The centre mirror on the line (k = −1) is a single point, smaller still.
- **The fold line.** With A = 0, B = Q and events at whole positions, an equidistant position exists iff Q is even. **At Q = 7, 13 and 1729 it does not exist**: it is the void of Proposition 4.2 (3.5, 864.5) [checked].
- **Whole-number grid.** A = (0, 0), B = (b, 0): odd b gives 0 equidistant events (b = 7: 0 of 3600; b = 1729: 0 of 1600). Even b gives a single column, N of N² (1.7% at N = 60, 0.5% at N = 200), going to 0 [checked].

"their distance to the observed cannot be the same except in theory": in the continuous model the balanced case has measure zero; on the odd fold line it is literally the void. [checked] for both statements; the match to his words is a [reading].

### 2.5 Mutual gaze (task 3, N5)

A looks at B, B looks at A. With IO = incident of observation (where the observed light leaves) and IP = incident of perception (where it enters):

  IO_A = B, IP_A = A, IO_B = A, IP_B = B, so **IP_A = IO_B and IO_A = IP_B**.

Each one's point of perception is the other's point of observation. Checked exactly on 200 random rational pairs [checked].

- **The distances are equal identically**, not by coincidence: d_A = d_B = |AB| for every position of A and B. Both lags are |AB|/c. This is the one configuration where d_A = d_B holds as an identity rather than on a measure-zero set. Every random third event in the same run was desynced [checked].
- **The focal point of each is the other.** Radius reading: A's mirror point (F_A = 1) is B itself, and B's is A [checked]. There is no third point. Diameter reading: each is the other's hole, which is exactly the v2.1 pair pencil (D6), and Ω_A + Ω_B = 1 at every whole position of the segment (Thales, Proposition 4.4), checked exactly at |AB| = 1729 [checked].
- **"Direct line of faster perception."** A relay through any point Y off the segment (a mirror, a third object) has path |AY| + |YB| > |AB|, so the direct gaze is the fastest possible exchange between them (500 random Y, all strictly longer) [checked, structure: triangle inequality].
- **Third event, compared.** Lags d_A/c and d_B/c, desync (d_A − d_B)/c, zero only on the bisector. The desync is never more than |AB|/c, the mutual-gaze lag, with equality only when A, B and X are collinear with X outside the segment [checked].
- **Where the old midpoint goes.** In mutual gaze the two radius charts trade by u_B = −1 − u_A, the reflection through the AB midpoint [checked]. So the midpoint survives as the place where the two charts swap, but nothing is observed there: it is not an event and not a mirror anyone looks into. Reading it as his "no mirror" is a [reading].

"synced by physicality": in the model, the now is shared because both lags are one segment traversed both ways, so equality holds for every A and B. Note what this is not: the shared now is still a lag of |AB|/c each way, synced, not instantaneous [checked for the equality, reading for "now"].

### 2.6 Earlier results in the general frame (task 4, N6)

| v2.1 result | In the nodal frame | Status |
|---|---|---|
| Pair pencil level F_AB | The event sits on its own level F_AB(X) = (d_A/d_B)² = 1/\|k\|². The mirror F_AB = 1 is the balanced case. | survives, reframed [checked] |
| Ω_A + Ω_B = 1 (Thales) | Holds on the mutual-gaze segment, where it is physical. For a third event it needs d_A = d_B. | survives, narrowed [checked] |
| Ω_P = 1 − (ℓ/Q)² (Thm 7.4) | Focus at the event, one common Q: Ω_P(A)/Ω_P(B) = (Q² − d_A²)/(Q² − d_B²), equal iff d_A = d_B. Each observer in its own unit (diameter 2d_i): Ω_P = 3/4 for both. The difference moves entirely into the unit ratio d_A/d_B. | formula unchanged; "equal at both" is now the special case [checked] |
| Shared hole (Thm 6.4) | With each observer keeping its own radius d_i, the event serves as both observers' hole with Ω = 1 at each, for every configuration. Thm 6.4's "only on the mirror" is the extra demand of one common radius, which forces d_A = d_B. | survives; the restriction came from the common unit [checked] |
| Personal-scale ratio (Thm 7.2: Ω_B/Ω_A = F_AB) | Radius reading, common unit, at the event: Ω_B/Ω_A = 1/F_AB(X). The two constructions agree only at F_AB = 1. | **changes**: the nodal frame gives the inverse. Not resolved here; flagged [checked] |
| 10-21 lag d(Q − d)/(cQ) | With d_A + d_B = Q it is L_A L_B/(L_A + L_B), the parallel combination of the two lags. It is symmetric by construction, so it hides the desync L_A − L_B = (2d − Q)/c, which is zero only at d = Q/2. The honest pair is (d_A/c, d_B/c). | survives as a convention; it is not either observer's lag [checked] |
| P3 1e, moon focus off zenith | Unchanged on the sky sphere: focus at elevation 90° − α puts the smallest moon there (70° for α = 20°). New: with the focus on the moon itself, size is 1 at every elevation, so the illusion needs the focus off the event. And the physical d does not carry it: the horizon moon is 1.0167 times farther than the zenith moon (rapidity 0.0166), the wrong sign and far too small for 1.34 to 1.6. Two Earth observers of the moon are desynced by at most 2R⊕/c = 42.5 ms. | survives; the moon is a near-balanced shared event [checked; distances cited] |

---

## 3. What is now FORMAL

1. Own chart: F_i = n/(2d_i − n) (event = mirror) and G_i = n/(d_i − n) (event = hole) are one line, F = G/(2 + G). To and past are traded by the reflection through the event. [checked]
2. Chart change between two observers of one event: T(z) = X + k(z − X), k = (B − X)/(A − X). Fixed points: the event and infinity only. Elliptic iff d_A = d_B; otherwise it carries the boost ln(d_B/d_A). On the line it is the hyperbolic Möbius map with trace²/det = (d_A + d_B)²/(d_A d_B). [checked, structure]
3. Two observers and one event, up to the unit: 2 numbers (k). [checked]
4. The balanced case has measure zero; on the odd fold line it is the void. [checked]
5. Mutual gaze: IP_A = IO_B, IO_A = IP_B, d_A = d_B identically, direct line strictly fastest, third-event desync ≤ |AB|/c. [checked, structure]

## 4. What stays a picture

- Which reading of Q_i = d_i is his: event as mirror point (radius) or event as hole (diameter).
- Which side, "to" or "past", is compression in perception versus physicality.
- That the shared "now" of mutual gaze is his "synced by physicality". The model gives equal lags, not zero lag.
- Thm 7.2 versus N6e: the pair pencil and the nodal frame give inverse personal-scale ratios at the event. One of the two constructions has to be chosen for the merged doc, or the inverse read as the polarity pair. Not assigned here.
- "The focal point is themselves really" is modelled as IP_A = IO_B. Whether he means more than that is his to say.

## 5. What a v6 section should say (in his terms)

"The mirror is never the centre except in theory. Each observer has its own line to what they observe, and the observed event is the nodal point on that line. Each space runs to the node and past it, and the two sides are mirrors of each other through the node. Two people watching the same event have two different lines of two different lengths, so they see the same node at two different scales: the ratio d_B/d_A, a boost around the node. That ratio is the whole difference, apart from the angle between them. The centre mirror of the earlier picture is the special case where the two distances happen to be equal, which on the odd fold line never happens at all. When two people look at each other there is no third point: each one's point of perception is the other's point of observation, the distances are equal because they are the same line, both lags are equal, and the direct line is the fastest one there is. That is the one now that is shared by physicality rather than by theory."

## 6. Plain language

You were right that we were narrow. The math always let two people stand at different distances from what they watch, but every picture we drew put the mirror dead centre. That is the special case, and it almost never happens: in a real room the chance that two people are exactly the same distance from the thing they are both looking at is zero, and on an odd fold line like 1729 the centre spot does not even exist.

So the general picture is this. Each person has their own line to the event. The event is the turning point on that line. Everything between you and the event is your "to" side, held in a finite band of your chart. Everything beyond it is your "past" side, spread out to infinity. The event flips one into the other. Two people see the same event through two lines of two lengths, and the only real difference between their two views is the ratio of those lengths (and the angle between them). The map from one person's view to the other's keeps the event fixed and stretches everything around it by that ratio. It never keeps the midpoint fixed unless the distances are equal.

Looking at each other is different. There is no third thing. What I see is where you are, and what you see is where I am. Our distances are equal because it is one line, so both delays are the same, and nothing else could get the light between us faster. That is the one case where the shared now is built into the physical setup instead of being an idealization.

Counting it up for two people and one event: three lines, each with a to side and a past side, makes six zones. They are set by three distances, and once you drop the unit (no true scale) there are two numbers left. One of them, the distance ratio, is the scale difference between the two people.

Two things are left for you to call: whether the event is the mirror point of each line or its hole (the math carries both), and which side is compression for perception versus for the physical world.

## 7. Interactive figure spec (for the webpage)

**Canvas.** Plane, dark or light theme tokens, full width on phone, 16px gutter. Three draggable handles: A (observer), B (observer), X (event). Touch and mouse drag. Keyboard: Tab to a handle, arrow keys move it.

**Drawn for each observer i (A in one colour, B in another):**
- Sight line from O_i through X and on to H_i = 2X − O_i, then fading dashed beyond.
- "to" zone (O_i to X): solid band, shade by F from 0 to 1.
- "past" zone (X to H_i and beyond): lighter band, shade by F above 1 (cap the colour at F = 10).
- Radius-reading circle: centred on X with radius d_i (thin ring). The two rings are concentric; label "coincide only when d_A = d_B".
- Toggle "diameter reading": X becomes the hole marker (open circle), the ring becomes the circle of diameter d_i through O_i and X.

**Shared elements:**
- X drawn as the nodal point (filled diamond), labelled "node: F_A = F_B = 1".
- AB midpoint and the bisector, dashed grey, labelled "balanced mirror, only if X is on this line". When X is within 1 px of the bisector, it highlights.
- Mutual line A to B, thin.

**Readout panel (live):** d_A, d_B, |AB|; ratio d_B/d_A and rapidity ln(d_B/d_A); angle AXB; k as (|k|, arg k); map class (pure turn / boost / screw); lags d_A/c, d_B/c and desync; F_AB(X) = (d_A/d_B)²; the bound "desync ≤ |AB|/c" with a bar.

**Mutual-gaze button:** snaps X onto B for A's line and onto A for B's line (draw one segment with arrows both ways). Labels IP_A = IO_B at A, IO_A = IP_B at B. Readout switches to "d_A = d_B = |AB| (identity)", both lags equal, and draws a dashed relay path through a draggable Y to show it is always longer.

**Odd-Q strip (optional, below):** the fold line 0..Q with A at 0 and B at Q, slider for Q; shows the balance cell for even Q and the void for odd Q (7, 1729).

No fast animation; changes follow the drag only.
