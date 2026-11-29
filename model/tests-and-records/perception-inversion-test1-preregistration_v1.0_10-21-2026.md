# Test 1 pre-registration: perception-as-inversion vs perceived distance
Written 10-21-2026 BEFORE any data was fetched or fitted.

## Hypothesis (tUrUq)
Perception is an inversion of physicality about the perceiver. Measured from the observer
on the inner surface of a Geocosmos-type inversion of radius a, physical distance d maps to

    d' = a·d / (a + d)        (exact consequence of rR = a², with R = a + d)

## Models (all 2 free parameters, so the comparison is matched)
- INV  (inversion):   d' = c · a·d/(a+d)        params c, a  (a > 0, horizon)
- POW  (Stevens):     d' = k · d^n               params k, n
- FOLD (sign flip):   d' = c · Q·d/(Q-d)         params c, Q  (Q > max d, pole)
LIN (d' = k·d, 1 param) is reported as a baseline only.

## Fitting
Least squares on log(d') (judgments are multiplicative-error), per dataset and per condition
where data allow. Compare AIC (2 params each, so AIC ranks the same as residual error).

## Falsification (decided now)
- INV is dead as a privileged law if POW beats it (lower AIC) in a majority of datasets/conditions.
- INV is supported only if it wins a majority AND its fitted horizon a is finite and inside
  the plausible range (not driven to infinity, which would collapse it to LIN).
- FOLD is dead if its fitted Q runs to infinity (collapsing to LIN) or loses to both others.
- A tie (|ΔAIC| < 2) counts as no evidence either way.
- Test 2 seed: record fitted a per condition; if a is constant across conditions that differ in
  observer scale (eye height, posture, body size), the "a = perceiver's own scale" reading fails.
