# FIX trackSC: Lemma 1.2 proof line, and the beta-interval covered by the Hoelder certificates (v1.0, 11-22-2026)

Addresses two findings of an internal check (the Lemma 1.2 proof line, and the beta-interval covered by the certificates) against `trackSC_strong-coupling-anchor_v1.0_11-21-2026.md`. Nothing in trackSC, the proposal, the Lean files or the scripts was edited; this file records the corrected proof and the new lemma, and says exactly what wording in trackSC / the proposal becomes rigorous.

Notation as in trackSC Sec. 0: beta > 0, c_0 = (2/beta) I_1(beta) = Sum_{m>=0} (beta^2/4)^m / (m! (m+1)!), f_p(U) = e^{(beta/2) tr U_p} / c_0 - 1, tr U_p = 2 cos theta, class measure (2/pi) sin^2 theta dtheta on [0, pi].

Numerical checks referred to below were run in `trackSC_fix-check_v1.0_11-22-2026.py` (included in this bundle) (scipy/numpy, plus a call into `trackSC_bound-evaluator_v1.0_11-21-2026.py`'s own `certify`). They are checks, not part of the proofs.

---

## 1. Lemma 1.2 (activity bound): corrected proof

**Statement (unchanged).** For every polymer X, |rho(X)| <= g^{|X|} with g := sup_U |f_p(U)| = e^{beta}/c_0 - 1 <= e^{beta} - 1.

**What was wrong.** trackSC's proof line "1 - e^{-beta}/c_0 <= 1 - e^{-beta} <= e^{beta} - 1" has its first inequality reversed: c_0 >= 1 gives e^{-beta}/c_0 <= e^{-beta}, hence 1 - e^{-beta}/c_0 >= 1 - e^{-beta}. (Checked false at beta = 0.0087, 0.0127, 0.1, 0.5, 1, 2, 5.) The conclusion is true; here is a proof.

**Proof.** Since tr U in [-2, 2], f_p takes values in [e^{-beta}/c_0 - 1, e^{beta}/c_0 - 1], both endpoints attained (U = -1 and U = 1), so

  g = max( e^{beta}/c_0 - 1, 1 - e^{-beta}/c_0 ).

The difference of the two candidates is (e^{beta} + e^{-beta})/c_0 - 2 = 2 (cosh(beta)/c_0 - 1). Claim: c_0 <= cosh(beta). Both are power series in beta^2 with nonnegative coefficients,

  c_0 = Sum_{m>=0} beta^{2m} / (4^m m! (m+1)!),  cosh(beta) = Sum_{m>=0} beta^{2m} / (2m)!,

and termwise (2m)! <= 4^m m! (m+1)!, because (2m)! = C(2m, m) (m!)^2 <= 4^m (m!)^2 <= 4^m m! (m+1)!. (Equality at m = 0; strict for m >= 1.) Hence cosh(beta)/c_0 >= 1, the first candidate is the larger one, and

  g = e^{beta}/c_0 - 1 <= e^{beta} - 1,

the last step because c_0 >= 1 (its m = 0 term is 1 and all terms are >= 0). QED

**Remarks.** (a) The sup is attained at U_p = 1, which is trackSC's own observation "g = f_p(U = 1)" in the note after the lemma; the corrected proof just shows that this is the sup of |f_p| and not only of f_p. (b) For beta <= 0.0087 one has 1 - e^{-beta}/c_0 >= 1 - e^{-beta} by about beta^3/8, so the original line fails by a tiny but definite margin at every beta. (c) Nothing downstream changes: Lean `StrongCoupling.g_le` only checks e^{0.0087} - 1 <= 11/1250, and every use of Lemma 1.2 in Secs. 3-4 uses only g <= e^{beta} - 1. The Hoelder refinement (Lemma 1.2') also used only c_0 in [1, e^{beta^2/8}], which stands: c_0 <= Sum (beta^2/4)^m / (m! 2^m) = e^{beta^2/8} since (m+1)! >= 2^m.

---

## 2. Does the 0.0127 certificate cover the whole interval beta <= 0.0127?

**Answer: yes.** Each exact-rational certificate of variants B and D (Hoelder norms), run at a coupling beta_c, proves Delta4_beta(n*) <= 2^{-10} for every beta in (0, beta_c], not only at beta_c. The reason is not monotonicity of h_k(beta) = Int |f_p|^k dU itself (the referee is right that f_p is not pointwise monotone in beta, and h_k need not be either), but monotonicity in beta of the UPPER BOUND on h_k that the certificate actually uses. Details follow.

### 2.1 What the certificate checks, and where beta enters

For fixed n*, fixed rationals A > 1, 0 < xi < 1, and a coupling beta_c, `certify(beta_c, n*, A, xi, variant)` in `trackSC_bound-evaluator_v1.0_11-21-2026.py` verifies two inequalities:

  (KP)  6 Sum_{k>=6} N_k^{up} h_k^{up}(beta_c) (A/xi)^k <= (A - 1)/(2A),
  (D4)  288 (A - 1)/2 (n*)^3 xi^{4 n*} <= 2^{-10},

where N_k^{up} = exact counts N_6 = 4, N_7..9 = 0, N_10 = 60, N_11 = 66 for k <= 11 (variant D) and (eD)^{k-1} otherwise; and, for k <= 80, h_k^{up}(beta_c) is the quadrature upper bound of trackSC Lemma 1.2' (next subsection), while for k > 80 the certificate uses g(beta_c)^k with g(beta_c) a rational >= e^{beta_c} - 1 and sums the geometric tail in closed form. (D4) does not involve beta. In (KP) beta enters only through h_k^{up}(beta_c) (k <= 80) and g(beta_c) (k > 80). All coefficients are >= 0.

By trackSC Sec. 3, (KP) and (D4) at the true values N_k, h_k(beta) (any upper bounds for them) imply Delta4_beta(n*) <= 2^{-10}. So the question is exactly: for beta <= beta_c, is h_k(beta) <= h_k^{up}(beta_c) and e^{beta} - 1 <= g(beta_c)? The second is trivial. The first is Prop. 2.4 below.

### 2.2 The envelope and the quadrature (trackSC Lemma 1.2', made explicit)

With c = cos theta in [-1, 1] and 1 <= c_0 <= e^{beta^2/8}:

  |f_p| = | e^{beta c}/c_0 - 1 | <= H_beta(c) := max( e^{beta c} - 1,  1 - e^{beta c - beta^2/8} ).

(If e^{beta c}/c_0 >= 1 use c_0 >= 1; otherwise use c_0 <= e^{beta^2/8}.) The script computes, with w(theta) = (2/pi) sin^2 theta and the grid theta_i = pi i / 2000,

  h_k^{up}(beta) := (1 + 10^{-6}) Sum_i [max(H_beta(cos theta_i), H_beta(cos theta_{i+1}))]^k * [max over the cell of w] * (theta_{i+1} - theta_i),

rounded to a rational. This is a rigorous upper Riemann sum for Int_0^pi H_beta(cos theta)^k w(theta) dtheta, PROVIDED the maximum of H_beta(cos theta) over each cell is attained at a cell endpoint. That holds: as a function of c, e^{beta c} - 1 is increasing and 1 - e^{beta c - beta^2/8} is decreasing, so H_beta(c) is quasi-convex in c (max of an increasing and a decreasing function), and cos is monotone on [0, pi], so theta -> H_beta(cos theta) is quasi-convex on [0, pi]: its maximum over any interval is at an endpoint. For w the script takes the endpoint maximum except on the cell containing pi/2, where it takes the global maximum 2/pi. So

  h_k(beta) <= Int_0^pi H_beta(cos theta)^k w(theta) dtheta <= h_k^{up}(beta)   for every beta > 0, k >= 1.   [proved here]

(This confirms the "rigorous upper Riemann sum" claim of trackSC Lemma 1.2' and the internal check's "Hoelder refinement rigorous"; it is restated because Prop. 2.4 needs the envelope H_beta explicitly.)

### 2.3 Lemma M (the envelope is monotone in beta) [proved here]

For every fixed c in [-1, 1], the function beta -> H_beta(c) is non-decreasing on (0, oo).

Proof. Put f_1(beta) := e^{beta c} - 1 and f_2(beta) := 1 - e^{beta c - beta^2/8}, so H = max(f_1, f_2). Note f_2'(beta) = (beta/4 - c) e^{beta c - beta^2/8}. Let 0 < beta_1 < beta_2.

Case c <= 0. Then f_1 <= 0 <= f_2 (the exponent beta c - beta^2/8 is <= 0), so H = f_2, and f_2' = (beta/4 - c) e^{...} > 0. Done.

Case c > 0. f_1 is increasing in beta, so f_1(beta_1) <= f_1(beta_2) <= H_{beta_2}(c). For f_2(beta_1): if f_2(beta_1) <= 0 then f_2(beta_1) <= 0 <= f_1(beta_2) <= H_{beta_2}(c) (f_1 >= 0 since c > 0). If f_2(beta_1) > 0 then beta_1 c < beta_1^2/8, i.e. c < beta_1/8, hence for every beta in [beta_1, beta_2] we have c < beta/8 < beta/4 and f_2'(beta) > 0; so f_2(beta_1) <= f_2(beta_2) <= H_{beta_2}(c). In both sub-cases H_{beta_1}(c) = max(f_1(beta_1), f_2(beta_1)) <= H_{beta_2}(c). QED

(Where the referee's observation lives: f_p itself, i.e. e^{beta c}/c_0 - 1, is not monotone in beta for 0 < c < c_0'/c_0; the envelope replaces c_0 by its two-sided bounds, and that removes the non-monotone piece.)

Numerical check (not part of the proof): H_beta(c) sampled on 20001 values of c and 400 values of beta in each of (0, 0.0127] and [0.0127, 4] is non-decreasing in beta at every c, to machine precision.

### 2.4 Proposition (the certificate covers the interval) [proved here]

Let n* >= 4, A > 1, 0 < xi < 1 rational, beta_c > 0, and suppose `certify(beta_c, n*, A, xi, variant)` returns PASS for variant B or D. Then Delta4_beta(n*) <= 2^{-10} for every beta in (0, beta_c]. (At beta = 0 the statement is trivial: Z is a pure Haar integral, Delta4_0 = 0.)

Proof. Fix beta in (0, beta_c]. By trackSC Sec. 3 it suffices to verify (KP) and (D4) with the true activities at beta. (D4) is beta-free and holds by the PASS. For (KP): for k <= 80, h_k(beta) <= Int H_beta^k w <= Int H_{beta_c}^k w <= h_k^{up}(beta_c), using Sec. 2.2 at beta, Lemma M (H >= 0 and k-th powers preserve the pointwise order), and Sec. 2.2 at beta_c. For k > 80, h_k(beta) <= g(beta)^k with g(beta) = e^{beta}/c_0 - 1 <= e^{beta} - 1 <= e^{beta_c} - 1 <= g_c (Lemma 1.2 as corrected in Sec. 1, and the rational g_c >= e^{beta_c} - 1 used by the certificate). The exact counts N_k are beta-free. So the left side of (KP) at beta is termwise <= the certified left side at beta_c, which is <= (A-1)/(2A). QED

Variant A (h_k <= g^k only) was already monotone through g; variant C (exact counts, no Hoelder) likewise. So all four columns of trackSC's table are interval statements.

### 2.5 Corrected statement of Theorem SC for the Hoelder variants

trackSC Sec. 4, Theorem SC, says "for every beta with e^beta - 1 <= g" (correct for variant A, where beta enters only through g). For variants B and D the correct wording is:

  **Theorem SC (variants B, D).** Fix n* >= 4 and rationals A > 1, 0 < xi < 1, and a coupling beta_c > 0 such that (KP) holds with N_k^{up} and h_k^{up}(beta_c) (k <= 80), g_c^k (k > 80), and (D4) holds. Then for every beta in [0, beta_c], Delta4_beta(n*) <= 2^{-10}, and (under hypothesis (A) of PROOF_infinite-volume-gap_v1.0_11-22-2026.md) the conclusions of Theorem IV there hold at every such beta with gap >= (log 2)/n*.

The certified numbers (trackSC table, exact-rational PASS at each row's beta_c) therefore read: Delta4_beta(16) <= 2^{-10} for all beta_W <= 0.01273 (variant D, n* = 16); for all beta_W <= 0.01206 (variant B); 0.01032 (C); 0.00884 (A; the Lean row uses the slightly smaller 0.0087 with g = 11/1250).

Numerical check (not part of the proof): re-running the script's `certify` for variant D at n* = 16 with its own searched constants (A = 51/50, xi = 31/40 after rational rounding; beta_c = 0.01276 in this rerun, the published row has 0.01273 with the script's original rounding) at beta = 0.001, 0.004, 0.008, 0.010, 0.012, 0.0127 and beta_c gives PASS at every point with a (KP) left side that increases with beta (0.000000, 0.000000, 0.000009, 0.000187, 0.002752, 0.008063, 0.009119 against alpha_lo = 0.009804). Consistent with Prop. 2.4; the proposition does not depend on it.

### 2.6 What to change in the wording (not done here; files untouched)

- trackSC Sec. 1, Lemma 1.2 proof: replace the line "and 1 - e^{-beta}/c_0 <= 1 - e^{-beta} <= e^{beta} - 1" by "and 1 - e^{-beta}/c_0 <= e^{beta}/c_0 - 1 because c_0 <= cosh(beta) (termwise: (2m)! <= 4^m m!(m+1)!), so g = e^{beta}/c_0 - 1 <= e^{beta} - 1".
- trackSC Sec. 4, Theorem SC: for variants B/D state "for every beta <= beta_c" with the monotonicity lemma (Sec. 2.3-2.4 above) as the justification; the table's rows are then interval statements.
- Proposal Sec. 5, WP1: "Delta4(16) <= 2^-10 for every beta_W <= 0.0087 (0.0127 from an exact-rational certificate at that single coupling)" can become "for every beta_W <= 0.0087 [Lean numerics], and for every beta_W <= 0.0127 [exact-rational certificate; interval by the envelope monotonicity lemma, FIX_trackSC]". The internal check's suggested fallback wording ("at beta = 0.0127 and at each certified grid point") is no longer needed.

---

## 3. Summary

1. Lemma 1.2's conclusion g <= e^{beta} - 1 is true; the reversed line is replaced by c_0 <= cosh(beta), which identifies the sup of |f_p| as e^{beta}/c_0 - 1 (attained at U_p = 1). No Lean or downstream change.
2. The Hoelder certificates cover the full interval (0, beta_c]: the quantity the certificate bounds is not h_k(beta) but Int H_beta^k w, and the envelope H_beta is pointwise non-decreasing in beta (Lemma M). The 0.0127 figure is a rigorous "for all beta_W <= 0.01273" statement at n* = 16, gap >= (log 2)/16, under the transfer-matrix hypothesis (A).
