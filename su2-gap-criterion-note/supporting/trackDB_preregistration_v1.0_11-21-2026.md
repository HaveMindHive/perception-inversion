# trackDB pre-registration: the box-doubling number Delta4 on real SU(2) (v1.0, 11-21-2026)

Written before any Delta4 is computed. Method from trackOM (OpenAI entry 215, ported): Delta4(n) = 16 log Z(n^4) - log Z((2n)^4) = 6 (2n)^4 Int_0^beta [<P>_{n^4} - <P>_{(2n)^4}] dbeta'. If Delta4(n) <= eta_4 at one n, reflection positivity alone gives a full gap >= log2/n.
Reading [mine, from his words]: doubling the box is a scale mirror (n <-> 2n). Delta4 is what that mirror costs beyond pure volume. "A mirror carries no cost": the gap is where the doubling mirror becomes free.

Runs: Wilson SU(2) heatbath (trackFG script), boxes 2^4, 4^4, 8^4; beta = 0.2..2.0 step 0.2, 2.1..2.6 step 0.1; trapezoid from beta = 0 (P = 0 there exactly). Errors from 50 bins per run, propagated through the trapezoid.

## Checks fixed now
1. Sign (code check, must hold by reflection positivity): Delta4(n, beta) >= -2 sigma at every beta for n = 2 and 4. Failure means the code or the identity is wrong, not physics.
2. Shrinks with the box: Delta4(4) < Delta4(2) at every beta where both are > 2 sigma. Pass = holds at all such beta.
3. Rate: where both are resolved, m_eff = ln[Delta4(2) * (4/2)^3 / Delta4(4)] / 2 (from Delta4 ~ C n^3 e^{-m n}). Prediction: at beta 2.2-2.5, m_eff lies within a factor 2 of the known lightest glueball mass a*m0 (1.44 at 2.2, 1.22 at 2.3, 0.94 at 2.4, 0.70 at 2.5; Teper table already in trackSS). Outside that = the dilute-glueball picture of Delta4 is wrong at these boxes.
4. Squaring (the RP bootstrap shape): report Delta4(4)/Delta4(2)^2 at each resolved beta. No pass/fail; the 2D value was 0.13-0.48 against a bound of 64.
Everything is reported, every beta, pass or fail.
