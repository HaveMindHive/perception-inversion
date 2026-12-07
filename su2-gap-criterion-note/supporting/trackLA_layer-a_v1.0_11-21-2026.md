# Track LA: Layer A for 4D SU(2) lattice Yang-Mills. What is proved, what is not, and the one lemma left (v1.0, 11-21-2026)

Question (from trackOM Sec. 5c): find a non-perturbative inequality, valid at every beta_W (or every beta_W >= beta_0 with strong coupling below), that makes the box-doubling number
  Delta4_beta(n) = 16 log Z(n^4) - log Z((2n)^4) = 8 p_1 + 4 p_2 + 2 p_3 + p_4 >= 0
small on a box of side n <= C xi(beta). This is the role Theorem 3.1 of SHARP plays in OpenAI's 2D O(4) proof.

Tags: [proved] complete argument here, checkable line by line; [derived] my algebra from stated inputs; [known: cite] literature; [reading] interpretive remark or judgement, not part of the mathematics; [conjecture] believed, unproved; [dead] route closed, with the reason.

Sources read: trackOM, trackOS, trackNS-YM, trackYM4, trackSS, YM_RESEARCH_SUMMARY; SHARP tex `finite-volume.tex` (Lemma squaring, Prop. criterion, eq. quadratic-recursion); Kanazawa, arXiv:0808.3442 (pdftotext, no PDF opened with a reader; Theorems 1, 2, 5, eqs. (4), (28), (101), (135), (148)); web: Ito-Seiler arXiv:0711.4930 and 0803.3019, Tomboulis arXiv:0712.2620, de Forcrand-von Smekal hep-lat/0107018.

---

## 0. Result in plain terms

1. [proved] The finite-volume criterion ports to 4D with explicit constants: if Delta4_beta(n) <= 2^-11 at one even n, then Delta4(2n) <= 576 Delta4(n)^2, and the gauge-invariant transfer matrix on every spatial torus (2^k n)^3 has lambda_2/lambda_1 <= 2^(-1/n); every sector (every J^PC, every electric flux) is included. Full gap >= (log 2)/n, from reflection positivity alone.
2. [proved] Delta4 splits exactly into a center-charged part and a center-neutral part. The charged part is controlled both ways by the seven center-twisted partition functions Z_t (the vortex free energies): Delta4(n) >= 8 log[8 / (1 + Sum_{t != 0} (Z_t/Z)^2)] >= 4 (1 - Z_tw/Z). So Delta4 small FORCES the vortex free energy to be small on the same box (electric-flux sectors: 't Hooft 1979; the flux/neutral split itself appeared earlier in Sessford's Lean development and in Bhattacharjee et al., see the credit line in Sec. 3) ('t Hooft's confinement criterion, as a number). The converse fails: the neutral part, the purity pi_0 of the zero-electric-flux sector, is not touched by any twist.
3. [derived, dead] The O(n) engine (a Ward identity for a local twist of a continuous global symmetry, with a non-abelian bracket gain) has no analogue in pure gauge theory: there is no continuous global internal symmetry; local gauge twists cost nothing (Elitzur); the only twist is the discrete center. Every twist-based inequality in the literature (Tomboulis-Yaffe 1985, Kanazawa 2008 Theorem 5) bounds observables that are CHARGED under the twisted symmetry. Kanazawa's condition (100), zero symmetry-average of the observable, is exactly what every gauge-invariant local observable violates. The glueball sector is out of reach of all of them.
4. The one open lemma is the neutral purity lemma (Sec. 6): for every beta there is n <= C exp(kappa beta) at which the zero-flux sector of the transfer matrix on the n^3 torus is pure to 2^-12 at time extent n. It is equivalent to a quantitative finite-volume mass gap and to nothing weaker. No route evaluated here (twist/vortex, Tomboulis 2007, cutoff comparison, correlation inequalities, monotonicity) replaces it.
5. Numerical test done on 2^4 (4^4 still running): center-twisted heatbath at ten betas, checked against trackDB's Delta4(2). Theorem 2a holds at every beta. The charged (twist-controlled) part is 90% of Delta4 at beta 0.6 and 22% at beta 2.6 (torelons are the cheap excitations on small boxes); Delta4(2) itself grows to 75 at beta 2.6, 10^5 above the threshold. Script, table and scorecard in Sec. 7.

---

## 1. Objects

Wilson SU(2) action S = beta Sum_p (1 - (1/2) tr U_p) on a torus B = (n_1, n_2, n_3, n_4); Z(B); lZ = log Z.
- Transfer matrix in direction i: Z(B) = Tr(P_G K_i^{n_i}) on L^2(SU(2)^{links of an (n_j n_k n_l) slice}), P_G the gauge projector, [P_G, K_i] = 0, P_G K_i positive, trace class for powers >= 2. [known: Luscher 1977 for the temporal-gauge transfer matrix; Osterwalder-Seiler 1978 for reflection positivity in every axis, site and link reflections]
- Purity in direction i: p_i(B) = 2 lZ(B) - lZ(2_i B) >= 0, e^{-p_i} = Sum_a t_a^2 with t_a = lambda_a^{n_i}/Z the normalized trace weights (SHARP eq. purity). 2_i B doubles side i.
- Rectangle identity (exact algebra): p_i(2_j B) = 2 p_i(B) - 2 p_j(B) + p_j(2_i B), i != j.
- Squaring lemma (SHARP Lemma squaring, dimension-free): s = Sum_{a>=2}(lambda_a/lambda_1)^{n_i} <= e^{p_i} - 1; if p_i(B) <= 1/4 then (lambda_2/lambda_1)^{n_i} <= 2 p_i(B) and p_i(2_i B) <= 4 p_i(B)^2.
- Delta4(n) := 16 lZ(n^4) - lZ((2n)^4) = 8 p_1(n^4) + 4 p_2(2n,n,n,n) + 2 p_3(2n,2n,n,n) + p_4(2n,2n,2n,n), and the same with the four directions in ANY order (the telescoping is order-free; the hypercube is permutation symmetric). Hence p_i(n^4) <= Delta4/8, p_j(2_i n^4) <= Delta4/4, p_k(2_i 2_j n^4) <= Delta4/2, p_l(2_i 2_j 2_k n^4) <= Delta4, for any distinct i, j, k, l. [derived, trackOM Sec. 5a; re-checked]
- Energy form: Delta4_beta(n) = 6 (2n)^4 Int_0^beta [<P>_{n^4} - <P>_{(2n)^4}] dbeta', <P> = mean of (1/2) tr U_p. [derived, trackOM]
- Free-energy form: with f(n) = lZ(n^4)/n^4, Delta4(n) = 16 n^4 [f(n) - f(2n)]. f is non-increasing along n, 2n, 4n, ... (each p >= 0), so f_inf = lim f(2^k n) exists and
    Delta4(n) = 16 c(n) - c(2n) <= 16 c(n),   c(n) := n^4 [f(n) - f_inf] >= 0.   [derived]
  c(n) is the finite-size free energy of the n^4 torus in units of 1/n^4 (the "effective Casimir number"). Layer A is the statement c(n) <= 2^-15 at some n <= C xi(beta).

---

## 2. Theorem 1 [proved]: 4D finite-volume criterion with constants

**Statement.** Let n be even and Delta := Delta4_beta(n) <= 2^-10. Then Delta4_beta(2n) <= 576 Delta^2. If Delta4_beta(n) <= eta_4 := 2^-11, then for every k >= 0, Delta4(2^k n) <= 2^{-2^k}/576 and
  lambda_2/lambda_1 (spatial torus (2^k n)^3) <= 2^{-1/n} = e^{-(log 2)/n}.

**Proof.** Write Delta4(2n) = 8 p_1((2n)^4) + 4 p_2(4n,2n,2n,2n) + 2 p_3(4n,4n,2n,2n) + p_4(4n,4n,4n,2n). Each term is p_i on a box whose side i is 2n; square it from the box with side i equal to n:
- A1 := p_1(n,2n,2n,2n) <= Delta (last slot of the ordering 2,3,4,1).
- A2 := p_2(4n,n,2n,2n) = p_2(2_1(2n,n,2n,2n)) <= 2 p_2(2n,n,2n,2n) + p_1(2_2(2n,n,2n,2n)) = 2 p_2(2n,n,2n,2n) + p_1((2n)^4). By symmetry p_2(2n,n,2n,2n) <= Delta, and p_1((2n)^4) = p_1(2_1 A1-box) <= 4 A1^2 <= 4 Delta^2. So A2 <= 2 Delta + 4 Delta^2 <= 2.004 Delta.
- A3 := p_3(4n,4n,n,2n) = p_3(2_2(4n,2n,n,2n)) <= 2 p_3(4n,2n,n,2n) + p_2(4n,2n,2n,2n). By symmetry (swap 2,3) p_3(4n,2n,n,2n) <= A2-bound; and p_2(4n,2n,2n,2n) = p_2(2_2 A2-box) <= 4 A2^2 <= 4 (2.004)^2 Delta^2. So A3 <= 4.008 Delta + 16.07 Delta^2 <= 4.024 Delta.
- A4 := p_4(4n,4n,4n,n) = p_4(2_3(4n,4n,2n,n)) <= 2 p_4(4n,4n,2n,n) + p_3(4n,4n,2n,2n). By symmetry (swap 3,4) p_4(4n,4n,2n,n) <= A3-bound; and p_3(4n,4n,2n,2n) = p_3(2_3 A3-box) <= 4 A3^2 <= 4 (4.024)^2 Delta^2. So A4 <= 8.048 Delta + 64.8 Delta^2 <= 8.112 Delta.
All squarings are legal: the largest base is A4 <= 8.112 Delta <= 1/4 for Delta <= 2^-10, and the dropped terms (-2 p_j) are <= 0. Now
  Delta4(2n) <= 8 (4 A1^2) + 4 (4 A2^2) + 2 (4 A3^2) + 4 A4^2
            <= [32 + 16 (2.004)^2 + 8 (4.024)^2 + 4 (8.112)^2] Delta^2 = [32 + 64.3 + 129.5 + 263.2] Delta^2 = 489 Delta^2 <= 576 Delta^2.
Induction: with 576 eta_4 = 576/2048 = 0.281 <= 1/2, Delta4(2^k n) <= (1/576)(576 eta_4)^{2^k} <= 2^{-2^k}/576. Finally (lambda_2/lambda_1)^{2^k n} <= 2 p_1((2^k n)^4) <= Delta4(2^k n)/4 <= 2^{-2^k}; take the (2^k n)-th root. QED.

**Remarks.**
- The gap statement is on the gauge-invariant Hilbert space with all electric-flux sectors (Z = Tr P_G K^n sees them all), so it bounds glueballs AND the flux (torelon) energies at once. The passage from the torus eigenvalue bound to the OS gap of the periodic infinite-volume state is the same slab-covariance argument as SHARP Prop. criterion (trackOM Sec. 3) and ends in our `gap_of_decay`. [derived, same as trackOM]
- The 4D constant is larger than 2D (576 vs 64), so the threshold is 2^-11 instead of 2^-10. Nothing else changes. This is the Lean target `finite_volume_criterion_4d` (hypotheses: positive trace-class K_i in each direction, four rectangle identities, one permutation symmetry).
- Sharpness: not sharp. Delta4(2n) ~ C (2n)^3 e^{-2mn} against 576 (C n^3 e^{-mn})^2 is slack by 576 C n^3/8 in a dilute-glueball picture. The threshold is sufficient, not necessary.

---

## 3. Theorem 2 [proved]: the center-sector split of Delta4

**Credit.** The electric-flux (center) sector decomposition used below is 't Hooft's: G. 't Hooft, "A property of electric and magnetic flux in non-Abelian gauge theories", Nucl. Phys. B 153 (1979) 141-160. The split of the doubling defect into a flux part and a trivial-sector (neutral) part was given earlier, in Lean, by I. J. Sessford, "The Mass Gap of SU(N) Gauge Theory Seen by an Observer of Fixed Physical Resolution" (github.com/Agience/entroptics-mass-gap, v0.3.0, 9 Nov 2026; `CentreSectorSeed.lean`, `FluxShareSquaring.lean`), and in paper form by D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford, S. Singha Roy (Zenodo 10.5281/zenodo.24196600, 13 Nov 2026; Lemma 7.68, Theorem 7.69, Prop. 7.70). Both are unrefereed. What is specific to this file is the exact inequality Delta4 >= 8 log[8/(1 + Sum_{t != 0} r_t^2)] >= 4(1 - r_1), a sharper form of that known statement.

**Setting.** On the spatial torus n^3, the three center transformations C_i (multiply every spatial link in direction i on the hyperplane x_i = 0 by -1) are unitary, square to 1, commute with each other, with P_G and with K. [derived: the Wilson transfer kernel depends on spatial links only through plaquettes, each containing a flipped link 0 or 2 times; C_i is not a gauge transformation because the hyperplane wraps the torus]. The gauge-invariant space splits into 8 electric-flux sectors e in Z2^3, C_i = (-1)^{e_i}. Inserting C_t = Prod_i C_i^{t_i} between two time slices flips the sign of beta on the (0,i)-plaquettes at x_0 = t_0, x_i = 0 for each i with t_i = 1: the 't Hooft twist in plane (0,i). So
  Z_t := Tr(P_G C_t K^n) = partition function with center twist t,   r_t := Z_t/Z,   F_v(t) := -log r_t (vortex free energy).
Sector weights x_e := Z_e/Z, Z_e = Tr(P_G Pi_e K^n). Then r_t = Sum_e (-1)^{e.t} x_e and x_e = (1/8) Sum_t (-1)^{e.t} r_t (Fourier on Z2^3); |r_t| <= 1 since K >= 0.

**(a) Charged lower bound.** Group the trace weights by sector: Sum_a t_a^2 = Sum_e Sum_{a in e} t_a^2 <= Sum_e x_e^2 = (1/8) Sum_t r_t^2 (Parseval). Hence
  p_1(n^4) >= log 8 - log(1 + Sum_{t != 0} r_t^2).
Dropping all twists but one (r_t^2 <= 1 for the other six) and using Sum_e x_e^2 <= max_e x_e <= (1 + r_1)/2:
  **Delta4(n) >= 8 p_1(n^4) >= 8 log[8 / (1 + Sum_{t != 0} r_t^2)] >= 8 log[2/(1 + r_1)] >= 4 (1 - r_1) = 8 P(e_1 = 1),**
with r_1 the single-plane twist ratio (all three equal by symmetry; r_2 double, r_3 triple). The last step uses log(2/(1+u)) >= (1-u)/2 on [0,1].
Consequence: Delta4(n) <= eta implies Sum_{t != 0} (1 - r_t^2) <= 8 e^{eta/8} - 8 <= 1.01 eta... precisely 1 + Sum r_t^2 >= 8 e^{-eta/8}, so each 1 - r_t <= 1 - r_t^2 <= 8(1 - e^{-eta/8}) <= eta. **The criterion at eta_4 = 2^-11 forces every vortex free energy on the n^4 box to be <= 2^-11.** 't Hooft's confinement criterion becomes a number on one box. By hypercubic symmetry the spatial twists (planes (i,j)) are the same numbers.

**(b) Neutral upper bound.** Write pi_e := Sum_{a in e} (t_a/x_e)^2 in (0,1], the purity inside sector e. Then e^{-p_1} = Sum_e x_e^2 pi_e >= x_0^2 pi_0, so
  **p_1(n^4) <= -log pi_0(n) + 2 F_{e=0}(n),   F_{e=0} := -log x_0 = -log[(1/8) Sum_t r_t] >= 0.**
The second term is a twist quantity (small whenever all twists are nearly free: F_{e=0} <= -log((1 + 7 r_min)/8)). The first term, -log pi_0, is the purity defect of the zero-electric-flux sector alone: Sum over e = 0 excited states of (lambda_a/lambda_1)^n. **No twist, no center operator, no Wilson loop sees pi_0.** The same decomposition holds for p_2, p_3, p_4 on their boxes, so
  Delta4(n) <= Sum_i c_i [ -log pi_0^{(i)}(B_i) + 2 F_{e=0}^{(i)}(B_i) ],  c = (8,4,2,1),  B = (n^4), (2n,n,n,n), (2n,2n,n,n), (2n,2n,2n,n).

**(c) What (a) does and does not give with Tomboulis-Yaffe.** TY Theorem 1 [known: Tomboulis-Yaffe CMP 100 (1985); Kanazawa 0808.3442 eq. (4)]: for a rectangular loop C of area A_C in the (mu,nu) plane on a periodic lattice of sides L_mu, L_nu in that plane,
  <W(C)> <= 2 [ (1/2)(1 - Z^-/Z) ]^{A_C/(L_mu L_nu)},
Z^- the partition function with one twisted sheet (Kanazawa eq. (28): area law follows if 1 - Z^-/Z = O(e^{-rho L_mu L_nu}) on the growing lattice). Feed in Theorem 1 + (a): on the (2^k n)^4 torus, 1 - r_1 <= Delta4(2^k n)/4 <= 2^{-2^k}/2304 = 2^{-N/n}/2304 with N = 2^k n. That is exponential in the SIDE N, not in the area N^2. For a loop of side R inside a box N = 2R: <W> <= 2 (2^{-2R/n}/4608)^{1/4} = O(e^{-(log 2) R/(2n)}): a perimeter-type bound. So **the finite-volume criterion gives the mass gap but, through TY, only a perimeter bound on the Wilson loop, not the area law.** Reason: Delta4 is dominated by glueballs (e^{-mN}), the flux sectors (e^{-sigma N^2}) are a vanishing part of it; (a) is loose by exactly that factor in the confined regime. [derived]

---

## 4. Why the O(n) engine has no 4D gauge analogue [derived, dead]

SHARP Theorem 3.1 drives a STIFFNESS (response to a local rotation of the global O(4) symmetry) down by (log L)/pi per block, from a Ward identity whose non-abelian bracket term supplies the gain; small stiffness means local rotations are cheap, and cheap rotations erase boundary data, giving mixing and then small Delta. Each ingredient and its gauge fate:

| O(4) ingredient | Pure SU(2) gauge theory | Status |
|---|---|---|
| Continuous global internal symmetry G = O(4) | None. The global part of the gauge group acts trivially on gauge-invariant observables; constant SU(2) twists of the torus are gauge-equivalent to periodic (a constant twist Omega = exp(i theta sigma_3) is removed by g(x) = exp(i theta sigma_3 x_1/n)). Only the center Z2 survives, and only as a discrete twist. | dead |
| Local rotation by a profile eta(x), not a symmetry, cost = stiffness | Local gauge rotation IS a symmetry: the Ward identity reads 0 = 0 on gauge-invariant observables (Elitzur). The "half rotation" of a single link is the Schwinger-Dyson equation, which has no gradient-energy (stiffness) structure, only the staple. | dead |
| Non-abelian bracket term [a,b] = c in the fourth variation | Needs two non-commuting continuous directions of a GLOBAL symmetry to be twisted locally. The center is Z2: no derivative, no bracket. | dead |
| Charged -> invariant observables (SHARP 3.11, sign clusters) | Not needed in YM (every observable is invariant) but also impossible: the inequality one can prove from a twist controls charged objects only. See next row. | dead for the gap |
| Twist insensitivity => decay (Kanazawa Thm 5, eq. (101)): \|<Gamma(n)>\|/<Gamma(0)> <= 2 [...]^{n/L} [1 - Int dg <O(g)[V]>]^{n/L} | Requires condition (100): Int_G dg f(g phi) = 0, i.e. the observable has ZERO average under the twisted symmetry. Gauge-invariant local observables (plaquettes, glueball operators) are center-neutral: f(-U) = f(U). Condition (100) fails identically; the theorem gives 0 <= 0. The gauge version (TY Thm 1, Kanazawa Thm 2) bounds Wilson loops of nonzero N-ality, i.e. charged objects. | dead for the gap; alive for the area law |
| Reflection positivity, finite-volume criterion, Delta recursion | Port verbatim (Sec. 2). | alive |

So the only non-gauge twist in pure YM controls exactly the charged half of Delta4 (Theorem 2a, and Kanazawa 3.2's heuristic "walls disorder charged correlators"), and the neutral half pi_0 is structurally unreachable by any twist. This is not a gap in the literature that a better twist fills; the missing symmetry is absent from the theory. [derived]

Note on where the (log L)/pi analogue would come from if an engine existed: the one-loop beta function Int d^4k/k^4 gives a log per blocking in 4D as the frequency sum Int d^2k/k^2 does in 2D (marginal coupling in both). The dimension count matches; the symmetry does not.

---

## 5. Routes evaluated

**5a. Tomboulis-Yaffe + vortex free energy.** [known: TY 1985; Kanazawa 2008; numerics Kovacs-Tomboulis hep-lat/9806030, de Forcrand-von Smekal hep-lat/0107018 (r_t -> 1 below T_c with exp(-sigma L^2) deficit, flux sectors equal above T_c)]. Direction available: small F_v => area law for Wilson loops. Not available: small F_v => small Delta4, because pi_0 is untouched (Sec. 3b, 4). What IS new here is the converse: Delta4 small => F_v small (Theorem 2a). [dead for Layer A]

**5b. Tomboulis 2007 (arXiv:0707.2179).** Claims F_v ~ exp(-rho L^2) at all beta via approximate decimations with interpolating bounds. Ito-Seiler (0711.4930) object that inequality (5.15) is unproven at weak coupling; Tomboulis replies (0712.2620) that it is used only at strong coupling; Ito-Seiler (0803.3019) maintain "the proof depended on a claim which remains to be proved". No later resolution found (web, 11-21-2026). Even if accepted, it delivers only F_v, the charged side. [known: cite; dead for Layer A either way]

**5c. Cutoff comparison with the Sussman-Alpoge flow (O3 assembly, factor-2 accuracy).** *[Caveat added on release: 2^1600 below is the edge as stated in the Alpöge-Sussman statement. The audit in `trackWP2_edge-audit_v1.0_11-21-2026.md` finds that the floors used inside their proofs are larger, and that an explicit-constant version of that architecture would still sit at an estimated beta_W ~ 10^3 to 10^6; the step count 10^477 quoted here is therefore not current. The conclusion of 5c is unchanged.]* Layer B of SHARP/O3 shows Delta at cutoff N equals Delta at cutoff K for the same terminal coupling, up to e^{-dK}. It needs ONE reference box where Delta is small. If the reference cutoff is in the Sussman-Alpoge region (beta_W >= 2^1600) the reference box has side ~ exp(kappa 2^1600) lattice units and its Delta4 must be shown small by a non-perturbative all-beta estimate anyway. If the reference is at strong coupling (where Delta4 small is provable), the comparison must run from 2^1600 to below 2/9 through the crossover, which is the window problem (trackYM4: 10^477 rungs). The factor-2 slack of O3 loosens the RATE Layer A must have (xi_prelim <= exp(2 kappa beta) suffices); it does not supply Layer A. [derived; dead as a substitute]

**5d. Strong coupling.** For beta_W below the convergence threshold of the character/polymer expansion, log Z(n^4) = n^4 f_inf + O(n^4 e^{-c n}) with explicit c(beta) > 0, so c(n) <= C n^4 e^{-cn} and Delta4(n) <= 16 c(n) <= 2^-11 at an explicit n. Theorem 1 then gives the full all-sector gap >= (log 2)/n. [known in substance: Osterwalder-Seiler 1978 mass gap at strong coupling; the packaging through one box number is new here but adds no range in beta.] This covers the "with Dobrushin below" clause of the question.

**5e. Finite-volume perturbation theory (n << xi): why Layer A must bite exactly at n ~ xi.** In the femto-universe (Luscher 1983, van Baal) the n^4 torus at weak coupling has a spectrum of zero-mode (toron) states with splittings O(g^{2/3}/n) and six massless gluon modes; the finite-size free energy is scale-free: c(n) = n^4[f(n) - f_inf] -> a constant c_* of order the Casimir number of 6 massless modes (O(1) to O(10)), with 1/beta corrections; hence Delta4(n) = 16 c(n) - c(2n) -> 15 c_* = O(10) for all n << xi(beta). [derived from scale invariance; c_* not computed here] So no inequality with a beta-independent box size can make Delta4 small at large beta, and Delta4 <= 2^-11 can only hold once n is several xi. Layer A is therefore precisely the statement "the crossover from femto-universe to confinement on the n^4 torus is complete by n = C exp(kappa beta)": the window problem in box-size variables, with the RG replaced by the dyadic n -> 2n ladder. The two formulations are the same problem; neither is easier. Also: in the femto regime r_t is an O(1) number strictly between 0 and 1 (the twisted sector has a different zero-mode manifold: with n_{01} = 1 the twist eaters are Omega_0 = i sigma_1, Omega_1 = i sigma_3 and no constant abelian field in directions 0,1), so Theorem 2a gives an O(1) lower bound on Delta4 there, consistent with 15 c_*. [derived; the numbers are for the numerical test, Sec. 7]

**5f. Monotonicity in the box ("finite-volume c-theorem").** [conjecture] c(n) is non-increasing in n, equivalently 17 g(2n) <= g(n) + 16 g(4n) for g(n) = f(n) - f_inf, equivalently Delta4(2n) <= Delta4(n). The massless Casimir case g = c_*/n^4 is the exact boundary case (equality), any faster decay gives strict decrease. True in the dilute-glueball and strong-coupling regimes; not proved; and even if proved it gives monotone decrease, not smallness at n ~ xi. [not a route to Layer A]

**5g. Correlation inequalities (Griffiths/Ginibre/FKG) in beta or in the box.** None exist for SU(2) link variables with the Wilson action; the sign-cluster structure that SHARP/DECAY exploit needs two-body ferromagnetic couplings and an embedded Ising sign. [known; dead]

**5h. Where the measured flow enters.** trackSS: per-rung drop floor 0.198 vs one loop 0.2575 vs the 0.129 the O3 assembly would need. In box language: Delta4_beta(n) depends on n/xi(beta) up to lattice artifacts, and the measured a(beta) says xi grows by a factor 2 per 0.20-0.25 in beta_W across the window. So the Layer A inequality, if true with the physical xi, holds with log xi(beta) <= kappa beta for kappa within 1.3 of one loop. The data are comfortably inside the factor-2 slack; the proof is absent. [observed + derived]

---

## 6. The single open lemma

**Neutral purity lemma.** There are kappa <= 2 x 3 pi^2/11, C, beta_0 such that for every beta_W >= beta_0 there is an even n <= C exp(kappa beta_W) with
  -log pi_0^{(i)}(B_i) <= 2^-15 for the four boxes B_i of Sec. 3b, and all seven r_t(n) >= 1 - 2^-15.
Then Delta4(n) <= 8(2^-15 + 2 F_{e=0}) + ... <= 2^-11, Theorem 1 applies, full gap >= (log 2)/n >= (log 2)/C e^{-kappa beta}, at every beta_W >= beta_0; strong coupling (5d) covers beta_W < beta_0.

Equivalent forms: (i) c(n) <= 2^-15 at some n <= C e^{kappa beta} (free-energy form); (ii) the zero-flux sector of the transfer matrix on the n^3 torus has Sum_{a>=2}(lambda_a/lambda_1)^n <= 2^-15 (spectral form, a quantitative finite-volume gap with glueball density counted); (iii) 6 (2n)^4 Int_0^beta [<P>_{n^4} - <P>_{(2n)^4}] <= 2^-11 (energy form).
Why nothing weaker does it: the twist part is controlled (Theorem 2a, and r_t small is the confinement criterion), so the lemma IS the neutral-sector gap in finite volume; Sec. 5e shows it cannot hold below n ~ xi. Any proof must contain a non-perturbative mechanism acting on center-neutral observables at weak coupling. None is known to me; the candidates (Balaban-type small-field RG, Sussman-Alpoge) reach beta_W >= 2^1600 only and give power-law decay in blocked units (trackYM4 Q2), i.e. nothing about pi_0 at the physical scale.

What would count as progress short of the lemma: (1) a proof of monotonicity 5f (then the dyadic ladder is one-directional and a single measured crossing would be meaningful); (2) a proof that pi_0 is non-decreasing in beta at fixed n (false in general: the femto regime has pi_0 far from 1 at large beta and the strong-coupling regime has pi_0 ~ 1, so pi_0 DEcreases with beta at fixed n; recorded to prevent re-trying it); (3) any inequality bounding a center-neutral two-point function by a center-charged one; I found none and Sec. 4 says why none is expected.

---

## 7. Numerical test (pre-registered, running)

Script: `trackLA_twist-vs-delta4_v1.0_11-21-2026.py` (uses the trackFG heatbath; signed staples; hot start; flat-weight fallback where signed staples cancel exactly, which happens on sheet links at a cold start). Measures <P_s>_t for the single (t=1), double (t=2) and triple (t=3) center twists on 2^4 (30000 sweeps) and 4^4 (20000 sweeps) at beta = 0.6, 1.0, 1.4, 1.8, 2.0, 2.2, 2.3, 2.4, 2.5, 2.6 (a subset of the trackDB grid; the twist integrand is below 1e-3 under beta = 0.6 on both boxes, since 1 - r ~ (beta/4)^{n^2} at strong coupling), 3 workers (machine at load 20-80 with trackDB's 14 workers running; a first launch with the cold start and the full grid was stopped and restarted, see run log). Identity used: log r_t(beta) = 6 n^4 Int_0^beta [<P_s>_t - <P>] dbeta', trapezoid from 0, <P> from trackDB_runs (same grid, higher statistics). Output: `trackLA_twist-runs_v1.0_11-21-2026.csv`; `python3 trackLA_twist-vs-delta4_v1.0_11-21-2026.py analyze` prints r_1, r_2, r_3, the three lower bounds of Theorem 2a and trackDB's Delta4(n) side by side.

Checks fixed before any number was seen:
1. Theorem 2a must hold: 8 log[8/(1 + 3r_1^2 + 3r_2^2 + r_3^2)] <= Delta4(n) + 2 sigma at every beta where both exist. A violation means a code or identity error, not physics.
2. Ordering r_3 <= r_2 <= r_1 <= 1 is NOT required (no theorem); reported.
3. Prediction [derived, 5e]: on n = 2, r_1 falls from ~1 at beta <= 1.4 to an O(1) value strictly between 0 and 1 by beta = 2.6 (n = 2 is far inside the femto regime there: N_t = 2 deconfines at beta_c ~ 1.88); on n = 4, r_1 stays within 0.05 of 1 up to beta ~ 2.2 (N_t = 4 deconfines at 2.30) and drops after. Where r_1 < 0.9 the bound of Theorem 2a is a sizable fraction (>= 1/4) of Delta4; where r_1 > 0.99 it is < 1/10 of Delta4 (the glueball part dominates). Pass/fail is on the fraction thresholds.
Everything is reported, pass or fail. Results appended in Sec. 7.1 when the run finishes (status line at the end of this file).

### 7.1 Results

**Delta4(2) from trackDB rows (their run, computed here with the identity; L=4 at beta 0.2 not yet run, taken equal to L=2 there, shift < 1e-5):**

| beta | <P>_2 - <P>_4 | Delta4(2) |
|---|---|---|
| 0.4 | +3.2e-4 | 0.05 ± 0.05 |
| 0.8 | +1.8e-3 | 0.65 ± 0.07 |
| 1.2 | +7.8e-3 | 3.32 ± 0.09 |
| 1.6 | +3.0e-2 | 13.73 ± 0.11 |
| 2.0 | +6.2e-2 | 43.59 ± 0.15 |
| 2.2 | +4.2e-2 | 60.14 ± 0.16 |
| 2.3 | +2.9e-2 | 65.55 ± 0.16 |

Sign positive at every beta (RP) [observed]. Delta4(2) GROWS with beta at fixed n = 2: 8 p_1 <= Delta4 gives p_1 <= 8.2, i.e. e^{-p_1} >= 2.8e-4, so at beta 2.3 the 2^4 box behaves as >= 3000 near-degenerate trace states; against the threshold 2^-11 it is 10^5 away. This is the plateau of Sec. 5e seen from the strong side (c(2) ~ Delta4/15 ~ 4.4 and still rising): pi_0 DEcreases with beta at fixed box, as stated in Sec. 6 (2). Delta4(4) needs trackDB's 8^4 rows (hours; not duplicated here).

**Center-twist ratios on 2^4 and the Theorem 2a bounds (my run, 30000 sweeps per point; <P> and Delta4 from trackDB):**

| beta | r_1 | r_2 | r_3 | 4(1-r_1) | 8 log(2/(1+r_1)) | 8 log(8/(1+S)) | Delta4(2) | bound/Delta4 | Thm 2a |
|---|---|---|---|---|---|---|---|---|---|
| 0.6 | 0.982 | 0.981 | 0.990 | 0.073 | 0.073 | 0.244 | 0.27 ± 0.06 | 0.90 | holds |
| 1.0 | 0.953 | 0.916 | 0.918 | 0.188 | 0.190 | 0.974 | 1.56 ± 0.07 | 0.62 | holds |
| 1.4 | 0.815 | 0.703 | 0.648 | 0.740 | 0.776 | 3.93 | 6.87 ± 0.09 | 0.57 | holds |
| 1.8 | 0.435 | 0.270 | 0.181 | 2.26 | 2.66 | 11.85 | 26.2 ± 0.1 | 0.45 | holds |
| 2.0 | 0.250 | 0.119 | 0.060 | 3.00 | 3.76 | 14.96 | 43.6 ± 0.1 | 0.34 | holds |
| 2.2 | 0.140 | 0.051 | 0.020 | 3.44 | 4.50 | 16.12 | 60.2 ± 0.2 | 0.27 | holds |
| 2.3 | 0.107 | 0.035 | 0.013 | 3.57 | 4.73 | 16.33 | 65.6 ± 0.2 | 0.25 | holds |
| 2.4 | 0.084 | 0.026 | 0.009 | 3.66 | 4.90 | 16.45 | 69.5 ± 0.2 | 0.24 | holds |
| 2.5 | 0.068 | 0.020 | 0.007 | 3.73 | 5.02 | 16.52 | 72.6 ± 0.2 | 0.23 | holds |
| 2.6 | 0.056 | 0.016 | 0.005 | 3.78 | 5.11 | 16.56 | 75.3 ± 0.2 | 0.22 | holds |

S = 3 r_1^2 + 3 r_2^2 + r_3^2. Errors on log r_t are about 0.01 (n = 2: 96 plaquettes times 3e-4 per point times the trapezoid weights).

Scorecard against Sec. 7's fixed checks:
1. Theorem 2a holds at every beta (bound <= Delta4 + 2 sigma): PASS, 10/10. The full Parseval bound 8 log(8/(1+S)) is the one that matters; the single-twist forms are 4 to 5 times weaker.
2. Ordering r_3 <= r_2 <= r_1 holds for beta >= 1.0; at 0.6 r_3 > r_1 by 0.008, inside one sigma. Reported, nothing claimed.
3. Prediction on r_1(2.6): it is 0.056, strictly between 0 and 1 but small, not the O(1) I wrote from the continuum twist-eater picture; the 2^4 lattice is far from the continuum femto-universe (vortex free energy F_v = 2.9 at beta 2.6, the seven twisted sectors carry only 1/18 to 1/190 of the weight each). Fraction thresholds: "bound >= 1/4 of Delta4 where r_1 < 0.9" holds at beta 1.4 to 2.3 (0.57 down to 0.25) and FAILS at 2.4 to 2.6 (0.24, 0.23, 0.22): the Parseval bound saturates at 8 log 8 = 16.6 while Delta4 keeps growing. "bound < 1/10 of Delta4 where r_1 > 0.99": no grid point has r_1 > 0.99, and at r_1 = 0.98 (beta 0.6) the fraction is 0.90, the opposite of what I expected.

What the data say beyond the checks [observed]: on the 2^4 box at strong coupling the charged part is almost all of Delta4 (90% at beta 0.6, 62% at 1.0). That is the known torelon-versus-glueball order on small boxes: a flux (torelon) state costs about sigma n^2 against a glueball's m n, and with m ~ 3.5 sqrt(sigma) the flux states are the cheaper excitations whenever n sqrt(sigma) < 3.5. Consequence for Layer A: at the box where the criterion first bites (n of order 10/m, i.e. n sqrt(sigma) ~ 3), the charged part of Delta4 is of the same order as the neutral part, so twist control is not negligible there; it is just not sufficient, because the neutral part is of the same order and nothing bounds it. Delta4(2) at beta 2.6 is 75, against 8 log 8 = 16.6 from the sectors: p_1 ~ 9, about 8000 near-degenerate trace states on 2^4, so the box is 10^5 away from the threshold 2^-11 as expected.

4^4: my twist rows are still being produced (background, written to the csv); trackDB's 8^4 rows (for Delta4(4)) take hours. Rerun `python3 trackLA_twist-vs-delta4_v1.0_11-21-2026.py analyze` later; the n = 4 table prints itself when both exist. Prediction for it, fixed now: r_1(4) >= 0.95 up to beta 2.2 and falling after 2.3 (N_t = 4 deconfinement at 2.30), and the bound/Delta4 fraction LOWER than on 2^4 at matched beta (bigger box, glueballs take over).

---

## 8. Reading note

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## 9. Files

- This report: `trackLA_layer-a_v1.0_11-21-2026.md`
- Script + output: `trackLA_twist-vs-delta4_v1.0_11-21-2026.py`, `trackLA_twist-runs_v1.0_11-21-2026.csv`, `trackLA_twist-run-log_v1.0_11-21-2026.txt`
- Inputs: `trackDB_runs_v1.0_11-21-2026.csv`, SHARP tex (github.com/openai/math) `entry215/src/preprints/Sharp-mass-bounds-*/build/sections/finite-volume.tex`, Kanazawa arXiv:0808.3442 (text extracted from the public PDF; not included).
