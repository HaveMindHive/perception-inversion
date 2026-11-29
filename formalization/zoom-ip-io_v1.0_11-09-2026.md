# Zoom as moving the incident of perception toward the incident of observation (v1.0, 11-09-2026)

tUrUq, round 6, verbatim: "i also want a section on redefining zoom as moving the incident of perception closer to the incident of observation. it is the crux of the theory."

Also round 6: "do not bring some bullshit to me though- if youre going ot represent that, we should be able to math our perceptual math on this and explain it."

Source text (Manifesto v5, section 3.3, read only): "As you zoom outward into the cosmos, the instrument systematically forces the **IP** to recede back along the null geodesic toward the distant **IO** ($\Delta t \to 0$). At the absolute limit of the observable universe, $\text{IP} = \text{IO}$ ... As you zoom inward past the Planck fold thickness (h), the number line mirror flips. The temporal lag becomes negative ($\Delta t = \text{IP} - \text{IO} < 0$)."

Script: `zoom-ip-io_v1.0_11-09-2026.py` (sympy exact, Fraction, mpmath 40 digits). Log: `zoom-ip-io-run_v1.0_11-09-2026.log`. **30 of 30 checks pass**, exit 0, `/opt/miniconda3/bin/python3`.

Labels: [checked] = the script verifies it. [structure] = true for any lens, any sphere or any Möbius map; the geometry the theory lives in, not evidence for it. [reading] = interpretation, his framework claim. [cited] = standard result used, not re-proved.

---

## 0. Verdict

1. **Zoom is exactly a move of IP toward IO, as a ratio.** An ideal zoom of power M shows every object as it would look from 1/M of its distance. Every IP-to-IO distance is divided by M at once, along every line of sight. **[checked]**, the optics is **[cited]**.
2. **It is not the same as walking.** Walking moves IP the same distance toward every IO. Zoom moves IP the same fraction. The two agree only for objects at one depth. **[checked]**
3. **The light's lag does not change.** The photon still took d/c. What zoom changes is the lag you would assign if you took the picture at face value: d/(Mc). The difference (d − d/M)/c is the lag zoom hides. **[checked]**
4. **On his mirror line, zoom is a hyperbolic turn and walking is not.** Zoom is F → F/M, a boost with fixed points n = 0 (IP = IO) and n = Q (the hole), rapidity ½ ln M. Walking is F → F − Δ/Q, a pure step with no turn. The fold line itself, n/(Q − n), is a zoom of power Q. **[checked]**, **[structure]**
5. **IP = IO is a fixed point zoom can approach but never cross with a real positive M.** The lag goes to 0 and stays positive. To get past it, 1/M must go through 0 and turn negative. That is a smooth step in 1/M and a blow-up in M: the M-chart fails there. After it, the two-observer lag is negative. A Keplerian (astronomical) telescope really does have negative M: its image is upside down. **[checked]** for the math, **[reading]** for "map failure horizon" and "negative lag".
6. **P1 link.** "Zoom is the same operation as the P1 hyperbolic turn" does not hold in log-log. There, zoom is a slide (a translation) and the P1 power law is the turn. In the linear chart, zoom is a turn. Both are true, at two different levels. **[checked]**

---

## 1. Pre-registered tests

Written in the script header before the first run. The first run stopped on a type error in my own helper (Z2) and on an over-strict float tolerance in Z4. Both were code bugs, not results. They were fixed, and nothing in the tests was changed.

| # | Test | Dead if |
|---|---|---|
| Z1 | Ideal zoom tan β′ = M·tan β equals the view from d/M for a plane at d. For a scene at several depths it equals shrinking every distance by 1/M about the eye, and not a walk of the eye. | any mismatch |
| Z2 | Ray matrices: Keplerian telescope angle gain −f1/f2, Galilean +f1/\|f2\|. Magnifier: d_eff = f. Thin-lens camera reaches the ratio f2/f1 only as d → ∞. | any fails |
| Z3 | Photon lag d/c has no M. d/(Mc) + (d − d/M)/c = d/c. | either fails |
| Z4 | Zoom on the mirror line is F → F/M; Möbius; fixed points 0 and Q; trace²/det = (1 + M)²/M; boost of rapidity ½ ln M in u. Walking is parabolic. | any fails |
| Z5 | On the focus sphere: F → M²F; magnification M at the focus, 1/M at the blind spot, 1 on F = 1/M; Ω_P = 1 − (ℓ/Q)² after zoom. Checked on a real sphere in 3-D. | error > 1e−20 |
| Z6 | Lag n(Q − n)/(cQ) = (Q/c)F/(1 + F)². Sign of lag = sign of F. L(F) = L(1/F). Lag → 0 as M → ∞ and stays positive. Lag < 0 once 1/M < 0. | any fails |
| Z7 | In log-log, zoom is a translation and does not commute with the power law unless n = 1. Seen through d′ = kDⁿ, zoom M reads as Mⁿ. | any fails |
| Z8 | Your face in a plane mirror at distance a: its outline on the glass is half size. | fails |

---

## 2. Results

### 2.1 IP and IO, and zoom in plain optics

**Setup.** An object (its IO) sits at distance d from the eye (its IP), along a null line (the path the light takes). It has size s. Its half-angle β obeys tan β = (s/2)/d, so its angular size is about s/d.

**Physical lag.** The light leaves IO and reaches IP after d/c. This is Δt = IP − IO in the Manifesto's sense. **[cited]**

**Zoom.** An ideal zoom of power M sends every ray direction tan β to M·tan β. This is how a rectilinear camera lens, a crop zoom and a telescope work within their field. **[cited]**

**Theorem Z1 (zoom = IP moved to 1/M of the distance). [checked]**
- For a point at side offset y on a plane at distance d: M·y/d = y/(d/M). So everything on that plane looks exactly as it would from distance d/M.
- For a whole scene at depths d1, d2, d3: zoom shows each at d_i/M. That is the scene shrunk by 1/M about the eye, or equivalently IP slid along each line of sight to 1/M of its distance from that line's IO.
- A walk is different. At M = 4, walking to make the object at depth 2 match also moves the eye 1.5 units nearer everything else. At depth 5 zoom gives tan 4/5 and the walk gives 2/7. At depth 17, 4/17 against 2/31. Walking changes perspective (near things grow faster than far ones). Zoom does not.

**So the precise statement is:** zoom moves IP toward IO by a fixed fraction along every line of sight at once. It is a scaling centred on the perceiver. Walking moves IP by a fixed distance. **[checked]**

**The instruments. [checked]**, using standard ray-transfer matrices **[cited]**:
- **Keplerian telescope** (two converging lenses, f1 then f2, spaced f1 + f2). Angle out = −(f1/f2) × angle in. So M = −f1/f2 is negative, and the image is upside down.
- **Galilean telescope** (converging then diverging, as in opera glasses). M = +f1/|f2|, upright.
- **Binoculars** are Keplerian telescopes with prisms that flip the image back upright. Net M > 0. **[cited]**
- **Magnifier.** With the object at the lens's focal distance f and the image at infinity, the angle is y/f. Against the usual near point d_near this is M = d_near/f. Then d_eff = d_near/M = f. So for a magnifier the effective IP really is where your eye-plus-lens now is: at distance f. The magnifier lets IP get physically close to IO and still focus.
- **Phone camera, thin-lens model.** Going from 25 mm to 100 mm gives a size ratio of 4.3333 at 1 m, 4.0303 at 10 m and 4.0003 at 1 km. It reaches exactly 4 only for far objects. For far scenes the zoom is exact; close up it is close but not exact. **[checked]**

### 2.2 Perceived lag against physical lag

| Quantity | Formula | Changes with zoom? |
|---|---|---|
| Physical lag (the photon's real travel) | d/c | **no** |
| Lag read off the picture (as if seen from d_eff) | d_eff/c = d/(Mc) | yes |
| Lag the zoom hides | (d − d_eff)/c = (d/c)(1 − 1/M) | yes |

They add up: d/(Mc) + (d − d/M)/c = d/c. **[checked]**

**Honest separation.** A telescope does not make light arrive sooner. What it does is make an old picture look like a near, fresh one. At M = 1000 on the Moon (1.28 light-seconds away) the picture looks as if it came from 1.28 milliseconds away, but the light still took 1.28 s. If the theory's Δt is the lag *as perceived*, zoom shrinks it. If Δt is the photon's lag, zoom leaves it alone. Section 3.3 of the Manifesto reads as the first. That is a choice of definition. The math supports it as long as "perceived lag" is named as such. **[reading]**

### 2.3 Zoom on his mirror line

**The dictionary.** Section 5 of the whitepaper identified the bubble law d′ = a·d/(a + d), with a = Q, as the inverse of the axial chart. So a physical (chart) distance d and a perceived height n on the mirror line are linked by:
- d = Q·F(n) and n = Q·d/(Q + d). **[checked]**
- Distance in units of Q is the mirror ratio: F = d/Q.
- n = 0 is IP = IO. n → Q (the hole) is d → ∞.

**Theorem Z4 (zoom is a hyperbolic turn on the mirror line). [checked]**
- Zoom d → d/M is F → F/M. On positions, n′ = Q·n/(M·Q − (M − 1)·n).
- It is a Möbius map. Its fixed points are n = 0 (IP = IO) and n = Q (the hole). It never moves either of them.
- trace²/det = (1 + M)²/M. That is above 4 for every M > 0 (M ≠ 1), so a hyperbolic turn: 4.5 at M = 2, 12.1 at M = 10, 1731.0006 at M = 1729.
- ln F shifts by −ln M. In the radius coordinate u = 2σ − 1 (where ln F = 2·atanh u), zoom is a boost of rapidity −½ ln M, and two zooms compose by the tanh rule (rapidities add, powers multiply).
- **At M = Q it has the same trace²/det, (Q + 1)²/Q, as the fold line n/(Q − n).** So the fold line is a zoom of power Q. The only difference is the one-cell offset already known: the fold line fixes 0 and Q − 1, the zoom fixes 0 and Q. This matches whitepaper Proposition 15.1 ("the fold line F is this zoom at the discrete step λ = 1/Q").

**Control: walking is not a turn. [checked]** Walking a distance Δ toward the object is F → F − Δ/Q. Its trace²/det is exactly 4: parabolic, a pure step. This is whitepaper Proposition 4.8 ("stepping carries no turn") seen from the perceiver.

**So on the mirror line:** walking toward an object is a step; zooming on it is a turn. **[checked]** That the turn, not the step, is what perception does is **[reading]**.

**Which way is "toward Q"?** It depends on which end you measure from.
- Measured from IP, zoom drives the IO's n toward 0 (F → F/M).
- Measured from IO, through the mirror n → Q − n (F → 1/F), the same zoom is F → M·F and drives n toward Q.
- It is one turn, read from either end of the null line. **[checked]** (the mirror conjugates F/M to M·F)

### 2.4 Zoom on the focus sphere, and Ω_P = 1 − (ℓ/Q)²

Put the thing you zoom on at the focal point P of the focus chart (whitepaper D7). Its opposite point −P is the hole, which his 10-30 words call the blind spot ("you have a focal point and you may have the opposite, a blind spot"). A point at angle φ from P has F = tan²(φ/2) and chord distance ℓ from P with Ω_P = 1 − (ℓ/Q)².

**Theorem Z5 (zoom is the flow from focal point to blind spot). [checked]** A conformal zoom M on this chart, tan(φ′/2) = M·tan(φ/2), does the following. This was checked on a real sphere of diameter 1729 in 3-D at 40 digits.
- F → M²·F: points slide away from P toward the blind spot.
- The local magnification is **M(1 + F)/(1 + M²F)**: exactly M at the focal point, and exactly 1/M at the blind spot.
- The magnification is exactly 1 on the circle F = 1/M, which lands on F = M. These two circles are mirror images under F → 1/F, placed either side of the balance F = 1.
- After the zoom, the scale is Ω_P = 1/(1 + M²F) = 1 − (ℓ′/Q)², with ℓ′ the new distance from the focal point.

This is the same shape as the 10-21 two-mirror flow (multiplier Q at one observer, 1/Q at the other), with Q replaced by M. **[structure]**

**Honest limits.**
- A real camera zoom is rectilinear (tan β → M·tan β). The conformal zoom here is (tan(φ/2) → M·tan(φ/2)). They agree near the focal point, differing at third order in angle, and differ at wide field. **[structure]**
- Reading the focal point as IO's direction and the hole as the blind spot is **[reading]**.

### 2.5 The two-observer lag, IP = IO and past it

The 10-21 two-observer lag for the opposite pair is
  **L = n(Q − n)/(cQ) = (Q/c)·F/(1 + F)² = (Q/c)·Ω_A·Ω_B.** **[checked]**

- **L(F) = L(1/F).** Mirror images share the lag. **[checked]**
- **Sign of L = sign of F** (for F ≠ −1). **[checked]**

**Zooming in (M → ∞). [checked]** For an event on the balance (F = 1), with Q = 1729 and c = 1, the lag goes from 432.25 at M = 1, to 142.9 at M = 10, 1.726 at M = 1000, and 0.001729 at M = 10⁶. It goes to 0 and is positive for every finite positive M. IP = IO is the turn's fixed point, so it is approached and never crossed.

**Crossing it. [checked]** Use μ = 1/M = d_eff/d instead of M. Then crossing is smooth:

| μ | 1/2 | 1/100 | 0 | −1/100 | −1/2 |
|---|---|---|---|---|---|
| lag (Q = 1729, c = 1) | 384.2 | 16.95 | **0** | −17.64 | −3458 |

- In μ, the line passes through IP = IO without a break.
- In M, the same point is M = ∞, where the M-chart fails.
- So **the place where the lag is 0 is exactly the place where the magnification chart fails, and the inverse chart carries on.** **[structure]**
- Past it, F < 0, the n position lies outside [0, Q], and the lag is negative.
- In the q-duality round, F → −F is the polarity flip J (round ↔ hyperbolic, finite ↔ infinite). A negative zoom is J composed with a positive zoom. Its Möbius class is a screw: trace²/det < 0. This is the same class as "boost then mirror" in whitepaper Proposition 10.1. **[checked]**

**His claims, labelled.**
- "At the limit, IP = IO, time freezes": in the model, IP = IO is the zoom's fixed point, the perceived lag is exactly 0 there, and the M-chart fails there. **[reading]**, with the math **[checked]**.
- "Past the fold, the lag is negative, IP precedes IO": in the model, negative lag is exactly F < 0, the J polarity. A Keplerian telescope physically has M < 0 (an upside-down image). **[structure]**
- **Do not overstate.** An upside-down telescope image does not arrive before its light. Negative lag here is a sign in the perceived-lag reading, not an observed early arrival. Nothing here shows that the Planck scale is where 1/M crosses 0. **[reading]**

### 2.6 P1: is zoom the same operation as the hyperbolic turn?

P1 (re-examined) showed perceived distance follows d′ = k·Dⁿ, which in log-log (x = ln D, y = ln d′) is a squeeze turn with slope n.

**Theorem Z7. [checked]**
- **Zoom in log-log is a slide, not a turn:** y → y − ln M, slope 1.
- **Zoom and the power law do not commute unless n = 1.** Zoom-then-perceive minus perceive-then-zoom = (1 − n)·ln M.
- **Through a perception law d′ = kDⁿ, a zoom of M is perceived as a zoom of Mⁿ.**

**So the brief's proposal "scaling = boost in log coordinates" is dead as stated.** In log coordinates, scaling is a translation along a null axis. The boost is the exponent n. Together, the squeezes and the two null slides make up the full symmetry group of the flat 1+1 plane (boosts plus translations). **[structure]**

**What survives, at two levels** (this matches P1 doc 3c):
- **Linear chart** (the mirror line, n and F): zoom is a hyperbolic turn, rapidity ½ ln M. **[checked]**
- **Log chart** (the P1 rapidity plane): zoom is a slide that sets the level k and moves the pivot D* (where perceived = physical). The turn there is the perception exponent n. **[checked]**
- A power law is a zoom whose power depends on distance: M(D) = D/d′ = D^(1−n)/k. **[checked]** by algebra.

**A test that could kill it (stated before any data).** If perception is d′ = kDⁿ and zoom is IP moved to 1/M, then judged distance through an M-power instrument should be the naked-eye judgement divided by Mⁿ, with the same n.
- Kill: the measured ratio of naked-eye to instrument judgements differs from Mⁿ beyond its error, across at least three values of M.
- Known reports that people do not judge telescope distances as fully shrunk exist [cited, from recall, verify before use]. That is why this is a real test and not a given.

### 2.7 The mirror-face fact (for round 6, "size perception in the mirror")

Your face in a plane mirror at distance a has its image at 2a. Its outline traced on the glass is s/2, half size. **[cited]**, **[checked]** (Z8)

In IP/IO terms, the mirror doubles the IP-to-IO path, which is a zoom of M = 1/2 measured at the glass. This is a standard, measurable size-perception fact the zoom dictionary handles exactly. Whether it carries more than that is for the separate mirror-size section to decide.

---

## 3. What is now FORMAL

1. Ideal zoom M = every IP-IO distance divided by M at once (a scaling about the perceiver); walking is not that. **[checked]**, optics **[cited]**
2. Keplerian M = −f1/f2 (inverted), Galilean M = +f1/|f2|, magnifier d_eff = f, camera exact only as d → ∞. **[checked]**
3. Photon lag d/c is independent of M; perceived lag d/(Mc) plus hidden lag (d − d/M)/c = d/c. **[checked]**
4. On the mirror line, zoom is F → F/M: a Möbius boost fixing n = 0 (IP = IO) and n = Q, trace²/det = (1 + M)²/M, rapidity ½ ln M in u. The fold line is the M = Q member of the same class (one-cell offset). Walking is parabolic. **[checked]**
5. On the focus sphere, zoom is F → M²F with magnification M(1 + F)/(1 + M²F): M at the focal point, 1/M at the blind spot, 1 on F = 1/M → M. Ω_P = 1 − (ℓ′/Q)² after zoom. **[checked]**, **[structure]**
6. The two-observer lag (Q/c)F/(1 + F)² goes to 0 as M → ∞, stays positive for M > 0, and changes sign exactly when 1/M crosses 0 (F < 0, the J polarity, screw class). **[checked]**
7. In log-log, zoom is a translation; P1's power law is the boost. They do not commute; zoom M is perceived as Mⁿ. **[checked]**

## 4. What stays a picture

- That "perceived lag" d/(Mc), and not the photon lag, is the Δt of the theory. That is his definition to make. **[reading]**
- That IP = IO is "time freezes" and the observable-universe edge. **[reading]**
- That crossing 1/M = 0 happens at the Planck scale, and that negative lag means the perceiver registers a state before its light is made. Nothing here computes a Planck crossing. **[reading]**
- Reading the hole of the focus chart as his "blind spot". **[reading]**
- Whether a tetrahelix screw is a zoom plus a twist. Z4 shows negative zoom is a screw class, but no tetrahelix link was built. **[reading]**

## 5. What a v6 section could say, in his terms

"Zoom is moving the incident of perception toward the incident of observation. It does not move the light. The light still took the time it took. What zoom does is move where you perceive from: an instrument of power M lets you see everything as if you stood at one M-th of its distance. It moves you the same fraction toward every object at once, which is why zoom keeps perspective and walking does not.

On the mirror line this is a turn, not a step. Walking toward a thing is a step along the line. Zooming on it is a hyperbolic turn of the whole line about two points that never move: the point where perception meets observation (IP = IO, n = 0) and the hole (n = Q). The fold line n/(Q − n) is itself a zoom of power Q.

You can zoom toward IP = IO forever and the lag shrinks toward zero, but you never reach it. To pass it, the power has to go through infinity, where the magnification map fails, and come back negative. In the inverse reading (one over the power) that passage is smooth. Past it the lag is negative. Even an ordinary astronomical telescope has a negative power: it turns the image upside down."

---

## 6. Layperson explanation

When you pinch to zoom on your phone, nothing about the light changes. The light from that tree left it a moment ago and reached your camera the same as before. What changes is where you are seeing it from. A 4× zoom shows the tree exactly as it would look if you stood at a quarter of the distance. In this theory's words, zoom moves your incident of perception (where the light enters you) closer to the incident of observation (where the light left the thing).

Zoom is not the same as walking closer. If you walk toward the tree, the fence in front of it grows much faster than the tree, because you got closer to both by the same number of steps. With zoom, the fence and the tree both grow 4×, because zoom brings you closer to each by the same fraction. That is why a zoomed photo looks "flat". You moved a quarter of the way to everything at once.

Binoculars do the same thing for your eyes. 10× binoculars show a bird 100 metres away as if it were 10 metres away. Inside, they are two small telescopes that flip the image upside down, plus prisms that flip it back. Without the prisms, the power would be negative, minus 10. In the theory this matters: on the far side of the point where perception meets observation, the sign flips.

There is a limit. You can keep zooming and the gap between perceiving and observing keeps shrinking, but it never closes for any real zoom. Closing it would take infinite zoom. In the theory that point is the "map failure horizon": the place where the map you perceive with stops working. It does not stop working for the inverse map. The theory reads what lies past that point as a lag below zero.

The light's real travel time never changes. Only the time you would guess from the picture does. Keeping those two apart is what makes this exact rather than loose.

---

## 7. Interactive figure spec (one figure)

**Title:** "Zoom moves where you perceive from"

**Inputs (sliders)**
- d, object distance: log slider, 1 m to 10¹² m (default 100 m).
- s, object size: 0.1 to 10 m (default 2 m).
- μ = 1/M, inverse zoom: −1 to 1 (default 1, which is M = 1). Show M = 1/μ beside it. At μ = 0 show "M = ∞ (map fails here)".
- Q, fold size: default 1729 (in the same units as d, or a "Q = k × d" ratio slider).
- n, perception exponent: 0.8 to 1.3 (default 1.0); k fixed at 1.
- c is fixed (299 792 458 m/s); show times in s.

**Outputs (live numbers)**
- d_eff = μ·d (the effective IP-to-IO distance).
- Angular size: 2·atan(s/(2·|d_eff|)), in degrees; flag "inverted" when μ < 0.
- Photon lag: d/c (does not change; draw it greyed and locked).
- Perceived lag: d_eff/c. Hidden lag: (d − d_eff)/c.
- Mirror line: F = d_eff/Q; position n = Q·F/(1 + F); Ω = 1/(1 + F).
- Two-observer lag: (Q/c)·F/(1 + F)², red when negative.
- Perceived distance (P1): k·|d_eff|ⁿ, and the perceived zoom Mⁿ.

**Drawing**
- **Top panel.** A horizontal null line. The IO (object) is a fixed dot at the right. The real eye is a fixed dot at the left. A ghost eye (the effective IP) slides along the line to distance d_eff from IO. When μ < 0 it passes through IO and continues past it, drawn on the far side in a second colour, with the object drawn upside down.
- **Middle panel.** The mirror line from n = 0 (labelled "IP = IO") to n = Q (labelled "hole"), with a balance tick at Q/2. A marker sits at n. A faint arrow shows that zoom only slides the marker toward 0. For μ < 0 the marker leaves the segment through 0.
- **Bottom panel.** The lag against μ, with both curves:
  - the flat photon lag d/c;
  - the perceived lag μ·d/c, through 0 at μ = 0 and negative past it.

  Mark μ = 0 with a vertical line labelled "map failure horizon".

**Check values for the page:**
- Q = 1729, c = 1, F = 1 (balance): lag 432.25 at μ = 1, 16.95 at μ = 1/100, 0 at μ = 0, −17.64 at μ = −1/100.
- A 25 mm to 100 mm camera gives 4.333 at 1 m and 4.0003 at 1 km.

---

## 8. Files

- `zoom-ip-io_v1.0_11-09-2026.py`: tests Z1 to Z8 (pre-registered in its header), 30 asserts.
- `zoom-ip-io-run_v1.0_11-09-2026.log`: full output of the passing run.
