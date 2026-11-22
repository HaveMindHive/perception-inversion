# From the torus eigenvalue-ratio bound to a full Osterwalder-Schrader gap in infinite volume: 4D lattice SU(2) Wilson theory (v1.0, 11-22-2026)

Purpose. Section 2 of the main note and trackDR4 Sec. 0 tag the step "torus eigenvalue ratios => full OS transfer-matrix gap >= (log 2)/n in the infinite-volume state" as **[derived]** ("ports word for word from SHARP Prop. 2.2"). An internal check asked for it to be written out. This file is that write-up. It is self-contained modulo the hypotheses listed in Sec. 0.3, every one of which is either a Lean theorem of this project, a precisely cited classical result, or proved in an appendix here.

Source ported: OpenAI, "Sharp mass bounds for the two-dimensional O(4) model" (23 Sep 2026), Sec. 2 (`finite-volume.tex`: Lemma 2.1, Prop. 2.2 and its proof: slab bound, torus-vs-cylinder, local limits, spectral measure, density) and the subsection "Full fixed-lattice spectrum" of `preliminary.tex` (the elementary OS construction). Read in the tex. Cited below as [SHARP].

Status tags, one per step: **[proved here]** full proof in this file; **[Lean: name]** machine-checked in `lean-gap-target/` (standard axioms, no sorry); **[cited: ref]** standard result used as a black box with a precise reference; **[assumed]** hypothesis of the theorem, not proved anywhere in this project.

Conventions. Natural logs. ||.||_oo is the sup norm.

---

## 0. Setting, objects, statement

### 0.1 Lattice, action, tori

Links of Z^4 are oriented nearest-neighbour pairs; the link variable U_l in SU(2), with U_{-l} = U_l^dagger. Plaquette variable U_p = product of the four link variables around p. Wilson action

  S(U) = beta * Sum_p (1 - (1/2) Re tr U_p),  beta > 0.

For a torus T = (Z/a) x (Z/b) x (Z/c) x (Z/d) (sides >= 1) the Wilson measure is mu_T(dU) = Z(T)^{-1} e^{-S(U)} Prod_l dU_l with normalized Haar measure dU_l on every link, and Z(a,b,c,d) = Int e^{-S} Prod dU_l. Write lZ = log Z. Axis 1 is called time, coordinate t; the other three are space. Hypercubic symmetry of S gives Z(a,b,c,d) = Z(sigma(a,b,c,d)) for every permutation sigma.

Box-doubling number (proposal Sec. 2; Lean `BoxDoubling.delta4`):

  Delta4_beta(n) = 16 lZ(n,n,n,n) - lZ(2n,2n,2n,2n),  n >= 1.

Doubling defects (Lean `BoxDoubling.p1..p4`): p_i(B) = 2 lZ(B) - lZ(2_i B), where 2_i B doubles side i.

### 0.2 Local observables, slabs, limits

Omega := SU(2)^{E(Z^4)} (E = links), the product of compact groups, compact metrizable (Tychonoff). A **local** function is a bounded Borel function of finitely many link variables; its support is that finite set of links. The continuous local functions are dense in C(Omega) (Stone-Weierstrass). A **gauge transformation** g: Z^4 -> SU(2) acts by (R(g)U)_{x,mu} = g(x) U_{x,mu} g(x + mu)^dagger; F is **gauge invariant** if F o R(g) = F for every finitely supported g. Time translation by s in Z: (tau_s F)(U) := F(tau_{-s} U), so supp(tau_s F) = supp F + s. Site reflection theta: t -> -t, acting on configurations by pulling back along the lattice reflection (spatial links at time t go to time -t; the temporal link (x,t)->(x,t+1) goes to the reverse of (x,-t-1)->(x,-t), so (theta U)_{(x,t),0} = U_{(x,-t-1),0}^dagger). (theta F)(U) := F(theta U). Link reflection theta': t -> 1 - t, same conventions; as lattice maps theta' = tau_1 o theta, hence theta'(tau_1 F) = theta F.

F is **supported in the time slab [t_0, t_0 + r]** (r >= 0) if it depends only on links both of whose endpoints have time coordinate in [t_0, t_0 + r]. Two slabs [t_0, t_0 + r_1] and [t_1, t_1 + r_2] with t_1 >= t_0 + r_1 are **separated by d := t_1 - t_0 - r_1 >= 0 transfer steps** (d = 0 means they share one time slice).

**Periodic extension.** For a torus T = (Z/a) x (Z/m)^3, pi_T: SU(2)^{E(T)} -> Omega assigns to a torus configuration its periodic extension; mu~_T := (pi_T)_* mu_T is a probability measure on Omega concentrated on (a; m,m,m)-periodic configurations. If F is local and its support fits in a box of sides < (a; m,m,m), then mu~_T(F) = mu_T(F_T), where F_T is "the same observable placed on the torus" (the links of supp F inject into E(T)). Translation invariance of mu_T makes the placement irrelevant.

**Local limit.** A sequence of probability measures on Omega converges locally if it converges weak-* (equivalently: all finite-dimensional link marginals converge weakly; equivalently: expectations of continuous local functions converge).

### 0.3 Hypotheses

**(A) Transfer matrix with gauge projector** [assumed; cited: Luscher 1977; Osterwalder-Seiler 1978; a complete sketch is in Appendix A]. For every rectangular spatial torus Lambda_s = (Z/b) x (Z/c) x (Z/d), with H := L^2(SU(2)^{E_s}, Haar) (E_s = the 3bcd spatial links), let K be the integral operator with the Luscher kernel

  K(U,U') = e^{-S_s(U)/2} [ Prod_{l in E_s} kappa(U_l, U'_l) ] e^{-S_s(U')/2},  kappa(V,V') = exp[ beta ((1/2) Re tr(V V'^dagger) - 1) ],

S_s = Wilson action of the spatial plaquettes of one slice. Let G_s = SU(2)^{sites of Lambda_s} act unitarily on H by (Pi(g) psi)(U) = psi(R(g)^{-1} U), and P_G := Int_{G_s} Pi(g) dg the orthogonal projector onto the gauge-invariant subspace H_G := P_G H. Hypothesis (A) is:

  (A1) K is a positive (K >= 0) trace-class operator on H, with a continuous kernel; [P_G, K] = 0.
  (A2) For every a >= 1: Z(a,b,c,d) = Tr(P_G K^a) = Sum_j lambda_j^a, where lambda_1 >= lambda_2 >= ... >= 0 are the eigenvalues of P_G K P_G on H_G listed with multiplicity, and lambda_1 > 0.
  (A3) For every a >= 1 and every bounded measurable gauge-invariant G on the torus (Z/a) x Lambda_s supported in a time slab of thickness r < a: mu_{a;Lambda_s}(G) = Tr(P_G K_G K^{a-r}) / Tr(P_G K^a), where K_G is the slab kernel of Definition 1.2 below.

(A1)-(A2) is "P_G K positive trace class, Z = Tr(P_G K^a)" (proposal Sec. 2, trackDR4 Sec. 1). (A3) is the same temporal-gauge computation with an insertion; Appendix A derives (A2) and (A3) together from a one-line change of variables, and recalls why (A1) holds (character expansion for positivity, Mercer for trace class). We allow all of (A) to be assumed; the appendix is included so the referee can see there is nothing hidden.

**(B) The Lean theorems** [Lean], used exactly as stated in `BoxRecursion.lean`: `delta4_decomp`, `delta4_nonneg`, `corner1`, `delta4_recursion`, `delta4_iter`, and the definitions `Nonneg`, `Squaring`, `C4 = 512`, `eta4 = 1/1024`. These are theorems about an arbitrary function lZ : N^4 -> R satisfying the two abstract box properties `Nonneg lZ` and `Squaring lZ`. The finite-family wrapper `FiniteTransfer` / `finite_volume_criterion_exp` is NOT used (its hypotheses are not met by a trace-class operator, as an internal check noted); its role is played by Appendix B, which proves the squaring lemma for summable eigenvalue families on paper, and by `gap_of_decay` (`GapTarget.lean`) at the end.

### 0.4 The OS Hilbert space of a state

Let mu be a probability measure on Omega that is invariant under Z^4-translations, under theta, and under finitely supported gauge transformations, and site-reflection positive on gauge-invariant local functions (Lemma 6.1 below will provide these for every state in the theorem). Let A_+ be the vector space of bounded measurable gauge-invariant local functions supported in some slab [0, r], r >= 0. Put

  <F, G>_OS := E_mu[ theta(conj F) G ],  F, G in A_+.

H_OS(mu) := completion of A_+ / {F : <F,F>_OS = 0}. [F] denotes the class of F; Omega_vac := [1], ||Omega_vac|| = 1. The transfer matrix is T[F] := [tau_1 F]. Section 7 proves T is well defined, self-adjoint, 0 <= T <= 1, T Omega_vac = Omega_vac. The **full gap** of mu is -log || T restricted to Omega_vac^perp || (the definition of [SHARP] eq. (mass-definition), with "local observables" read as "local gauge-invariant observables"; see Flag 2 in Sec. 9 for why).

### 0.5 The class of states covered

Fix beta > 0 and n >= 1. For m = 2^k n (k >= 0) and a in {1, 2, ...} let mu~_{a;m} be the periodic extension of the Wilson measure of the torus (Z/a) x (Z/m)^3, and let mu~_{oo;m} := omega~_m be the cylinder state of Definition 3.1 (the a -> oo limit; it exists by Lemma 3.2). Define

  L_n(beta) := { weak-* limit points in P(Omega) of sequences (mu~_{a_i; m_i})_i with m_i = 2^{k_i} n, k_i -> oo, a_i in {1,2,...} U {oo}, and a_i - m_i/2 -> +oo }.

In words: every subsequential local limit of periodic tori whose spatial side runs through the dyadic sequence 2^k n and whose time extent is at least half the spatial side plus something that grows (square tori (2^k n)^4, tori longer in time, and the cylinders a = oo are all included). By compactness (Lemma 5.2) L_n(beta) is non-empty and every such sequence has a limit point in it.

### 0.6 Theorem IV (infinite-volume gap)

Let beta > 0, n >= 1, and assume (A). Suppose

  Delta4_beta(n) <= 2^{-10}.

Then:

**(i) Finite volume** [Lean + proved here, Prop. 2.1]. For every k >= 0, on the spatial torus (Z/m)^3, m = 2^k n: the top eigenvalue lambda_1 of P_G K P_G on H_G is simple and every other eigenvalue satisfies lambda_j / lambda_1 <= rho_0 := e^{-(log 2)/n}. Moreover Delta4_beta(m) <= 2^{-9} 2^{-2^k} and, for k >= 1, the excited trace tail at half the box satisfies Sum_{j>=2} (lambda_j/lambda_1)^{m/2} <= e^{Delta4_beta(m/2)} - 1.

**(ii) Infinite volume.** Let mu in L_n(beta). Then
  (a) mu is translation invariant, invariant under theta and under the spatial cubic group, invariant under finitely supported gauge transformations, and a Gibbs state for the Wilson specification (DLR equations) [proved here, Lemma 5.2];
  (b) slab clustering: for all bounded measurable gauge-invariant local F, G supported in time slabs separated by d >= 0 transfer steps,
      | mu(FG) - mu(F) mu(G) | <= ||F||_oo ||G||_oo e^{-(log 2) d / n}   [proved here, Prop. 5.3];
  (c) on H_OS(mu): T is self-adjoint, 0 <= T <= 1, T Omega_vac = Omega_vac, and
      || T restricted to Omega_vac^perp || <= e^{-(log 2)/n},  ker(1 - T) = C Omega_vac   [proved here, Prop. 8.2].
  Equivalently the OS Hamiltonian H := -log T (self-adjoint on the orthogonal complement of ker T, +oo on ker T) has spec(H) subset {0} U [(log 2)/n, +oo], and 0 is a simple eigenvalue: a full gap >= (log 2)/n in lattice units, in every sector generated from the vacuum by local gauge-invariant observables.

What the theorem does not say is listed in Sec. 9 (uniqueness of mu is not claimed; charged/external-source sectors are not covered; only dyadic spatial sides; lattice units at the fixed beta).

---

## 1. The transfer matrix with gauge projector, and slab kernels

Throughout this section the spatial torus Lambda_s = (Z/b)x(Z/c)x(Z/d) is fixed, H, K, P_G, H_G as in (A).

**Definition 1.1 (temporal-gauge form of a slab observable).** Let G be a bounded measurable gauge-invariant function on the configurations of (Z/a) x Lambda_s (or of Z x Lambda_s, or of Z^4 with the spatial support inside Lambda_s), supported in the time slab [t_0, t_0 + r]. Its temporal-gauge form is the function of r + 1 spatial-slice configurations

  G~(U(t_0), ..., U(t_0 + r)) := G( configuration with spatial links U(t) at slice t and all temporal links of the slab equal to 1 ).

||G~||_oo <= ||G||_oo. By gauge invariance of G under time-independent gauge transformations h (which fix the temporal links 1), G~(R(h)U(t_0), ..., R(h)U(t_0 + r)) = G~(U(t_0), ..., U(t_0 + r)).

**Definition 1.2 (slab kernel).** For r = 0, K_G := multiplication by G~. For r >= 1, K_G is the integral operator with kernel

  K_G(U, U') := Int Prod_{s=1}^{r-1} dU(s)  G~(U, U(1), ..., U(r-1), U')  K(U, U(1)) K(U(1), U(2)) ... K(U(r-1), U').

(For r = 1 there is no integration: K_G(U,U') = G~(U,U') K(U,U').) Write K^{(r)} for the kernel of K^r (the same integral without G~; K^{(r)} >= 0 pointwise).

**Lemma 1.3 (properties of slab kernels)** [proved here]. Let lambda_1 be the top eigenvalue of P_G K P_G on H_G and put K^ := K / lambda_1, A_G := K_G / lambda_1^r.
  (1) [P_G, K_G] = 0; K_G maps H_G into H_G.
  (2) Pointwise |K_G(U,U')| <= ||G||_oo K^{(r)}(U,U').
  (3) || A_G restricted to H_G || <= ||G||_oo.
  (4) (Composition.) If G_1 is supported in [t_0, t_0 + r_1], G_2 in [t_1, t_1 + r_2], d = t_1 - t_0 - r_1 >= 0, then the slab kernel of the product G_1 G_2 on the slab [t_0, t_1 + r_2] is K_{G_1} K^d K_{G_2}, so A_{G_1 G_2} = A_{G_1} K^^d A_{G_2}.
  (5) (Reflection.) If G is supported in [1, r + 1] then theta'(conj G) is supported in [-r, 0] and K_{theta'(conj G)} = (K_G)^*.
  (6) (Time shift.) The slab kernel of G on an enlarged slab [t_0 - d', t_0 + r + d''] is K^{d'} K_G K^{d''}.

Proof. (1) Pi(h) K_G Pi(h)^{-1} has kernel K_G(R(h)^{-1}U, R(h)^{-1}U'); substitute U(s) -> R(h)^{-1}U(s) in the integral (Haar invariance), use the invariance of G~ (Def. 1.1) and of K (K(R(h)U, R(h)U') = K(U,U'), because S_s is gauge invariant and Re tr(V V'^dagger) is invariant under V -> h(x) V h(x+i)^dagger, V' -> h(x) V' h(x+i)^dagger). So K_G commutes with every Pi(h), hence with P_G = Int Pi(h) dh. (2) K >= 0 pointwise and |G~| <= ||G||_oo. (3) Let phi, psi in H_G. Gauge transformations act on H as measure-preserving point maps, so |phi|, |psi| in H_G. By (2), |<phi, K_G psi>| <= ||G||_oo <|phi|, K^r |psi|> <= ||G||_oo ||K^r restricted to H_G|| ||phi|| ||psi|| = ||G||_oo lambda_1^r ||phi|| ||psi||, since K restricted to H_G is positive self-adjoint with norm lambda_1. (4) The slab [t_0, t_1 + r_2] has interior slices t_0 < s < t_1 + r_2; writing the integral over them as the integral over the interior of slab 1, then the slice t_0 + r_1, then the d - 1 intermediate slices, then the slice t_1, then the interior of slab 2, and noting that (G_1 G_2)~ = G_1~ G_2~ (each factor depends on its own slices) gives exactly the kernel of K_{G_1} K^d K_{G_2}; the half-weights e^{-S_s/2} at the two junction slices combine from the adjacent kernels to the full weight e^{-S_s}, as they must for an interior slice. If d = 0 the two slabs share the slice t_0 + r_1 = t_1, the integral over it is the composition K_{G_1} K_{G_2}, and again the half-weights combine. (5) theta' maps slice s to slice 1 - s and temporal links to inverses of temporal links; in temporal gauge (all 1) this is consistent, so (theta'(conj G))~(U(-r), ..., U(0)) = conj G~(U(0), U(-1), ..., U(-r)). The kernel K is real and symmetric, K(U,U') = K(U',U). Hence K_{theta' conj G}(U, U') = Int Prod dU(s) conj G~(U', U(-1), ..., U(-r+1), U) Prod K = conj K_G(U', U), which is the kernel of K_G^*. (6) Immediate from the definition. QED

**Remark 1.4.** Lemma 1.3(3) is the one place where the 2D argument needs a sentence more in the gauge case: the norm of A_G is taken on H_G, with lambda_1 the top eigenvalue on H_G, and the proof uses that H_G is closed under phi -> |phi|. No Perron-Frobenius statement about the full space is used anywhere in this file.

---

## 2. The finite-volume input in trace-class form

**Proposition 2.1 (ratio bound on the dyadic spatial tori)** [Lean + proved here]. Assume (A) and Delta4_beta(n) <= 2^{-10}, n >= 1. Then for every k >= 0 and m = 2^k n:
  (1) Delta4_beta(m) <= 2^{-9} 2^{-2^k}.
  (2) On Lambda_s = (Z/m)^3: lambda_1 is simple and lambda_j / lambda_1 <= 2^{-1/n} = e^{-(log 2)/n} for every j >= 2.
  (3) For k >= 1: t_{m/2}(m) := Sum_{j>=2} (lambda_j/lambda_1)^{m/2} <= e^{Delta4_beta(m/2)} - 1 <= e^{2^{-9} 2^{-2^{k-1}}} - 1.

Proof. Define lZ : N^4 -> R by lZ(a,b,c,d) := log Z(a,b,c,d) when all four sides are >= 1 and lZ := 0 otherwise. Then `BoxDoubling.delta4 lZ n` = Delta4_beta(n) for n >= 1.

*Nonneg lZ.* Let B = (a,b,c,d). If some side is 0, both B and 2_i B have a zero side, so p_i(B) = 0. If all sides are >= 1, then by (A2) applied in axis i (for i = 1 directly; for i = 2,3,4 after permuting the coordinates, using Z(sigma B) = Z(B)) we have Z(B) = Sum_j lambda_j^{a_i} and Z(2_i B) = Sum_j lambda_j^{2 a_i} with the same eigenvalue family (that of the transverse torus of B, which 2_i B shares), so p_i(B) = p(a_i) in the notation of Appendix B, and p(a_i) >= 0 by Lemma B.1(i).

*Squaring lZ.* Degenerate boxes: 0 <= 4 * 0^2. Otherwise p_i(2_i B) = p(2 a_i) <= 4 p(a_i)^2 whenever p(a_i) <= 1/4, by Lemma B.1(ii).

Now (1) is `BoxRecursion.delta4_iter` applied to this lZ. For (2): `delta4_decomp` with `Nonneg` gives 8 p_1(m,m,m,m) <= Delta4(m) (the Lean proof of `finite_volume_criterion` does exactly this), so p(m) := p_1(m,m,m,m) <= 2^{-12} 2^{-2^k} <= 1/4, and Lemma B.1(iii) gives, for every j >= 2 (including any j with lambda_j = lambda_1, were there one),

  (lambda_j / lambda_1)^m <= 2 p(m) <= 2^{-11} 2^{-2^k} <= 2^{-2^k} = (2^{-1/n})^m,

hence lambda_j/lambda_1 <= 2^{-1/n} < 1; in particular no j >= 2 has lambda_j = lambda_1, i.e. lambda_1 is simple. For (3): `corner1` gives p_1(n', 2n', 2n', 2n') <= Delta4(n') with n' = m/2 = 2^{k-1} n, i.e. p(m/2) on the spatial torus (Z/m)^3 is <= Delta4_beta(m/2); Lemma B.1(i) gives log(1 + t_{m/2}(m)) <= p(m/2); combine with (1) at k - 1. QED

**Remark 2.2 (what is Lean and what is paper here).** `delta4_recursion`, `delta4_iter`, `delta4_decomp`, `corner1` are proved in Lean for an arbitrary lZ with `Nonneg` and `Squaring`; they are used verbatim. The two paper steps are the extension of lZ by 0 to degenerate boxes (needed only because the Lean properties are quantified over all of N^4) and Lemma B.1 (the squaring lemma for a summable family instead of a finite one). This is the "routine but not formalized" passage noted by an internal check, now written out. Nothing about the Wilson measure is used beyond (A).

**Remark 2.3 (all sectors).** Tr(P_G K^a) sums over the whole gauge-invariant space H_G of the spatial torus, which is the direct sum of the eight electric-flux (center) sectors of trackLA Thm 2 (the center operators C_i commute with K and P_G). The eigenvalue list lambda_1 >= lambda_2 >= ... in (2) runs over all of them: the bound covers glueball-type excitations and torelon (flux) excitations alike, on the finite torus. The vacuum eigenvector Omega_m lies in one flux sector (it is an eigenvector of each C_i); which one is not needed below.

---

## 3. Cylinder states and the slab covariance bound

Fix m = 2^k n and the spatial torus (Z/m)^3; lambda_j, Omega_m (normalized eigenvector for lambda_1, unique up to phase by Prop. 2.1(2)), K^ = K/lambda_1, P := |Omega_m><Omega_m|, K^' := K^(1 - P) on H_G, rho(m) := lambda_2/lambda_1 <= rho_0. Then K^^a = P + K^'^a for a >= 1 (as operators on H_G), ||K^'^a|| = rho(m)^a, and ||K^'^a||_1 = t_a(m) := Sum_{j>=2}(lambda_j/lambda_1)^a (trace norm), finite for a >= 1.

**Definition 3.1 (cylinder state).** For a bounded measurable gauge-invariant G on Z x (Z/m)^3 supported in a time slab of thickness r, put omega_m(G) := <Omega_m, A_G Omega_m>.

**Lemma 3.2** [proved here]. (1) omega_m(G) is independent of the slab chosen for G (Lemma 1.3(6) and K^ Omega_m = Omega_m). (2) For every such G, omega_m(G) = lim_{a -> oo} mu_{a;m}(G_a), where G_a is G placed on the torus (Z/a) x (Z/m)^3 (defined once a > r); the limit may be taken along even a. Hence omega_m is positive, normalized, time-translation invariant, invariant under theta, and extends uniquely to a probability measure omega~_m on Omega (its periodic extension in space), namely the weak-* limit of mu~_{a;m} as a -> oo. (3) |omega_m(G)| <= ||G||_oo.

Proof. (2) By (A3) and Lemma 1.3(1), for a > r,

  mu_{a;m}(G_a) = Tr(P_G K_G K^{a-r}) / Tr(P_G K^a) = [ <Omega_m, A_G Omega_m> + Tr(A_G K^'^{a-r}) ] / (1 + t_a(m)),

where the trace is over H_G and we separated P from K^^{a-r} = P + K^'^{a-r}, using Tr(A_G P) = <Omega_m, A_G Omega_m>. Now |Tr(A_G K^'^{a-r})| <= ||A_G|| ||K^'^{a-r}||_1 <= ||G||_oo t_{a-r}(m) -> 0 and t_a(m) -> 0 as a -> oo (each term (lambda_j/lambda_1)^a -> 0 since lambda_j/lambda_1 <= rho_0 < 1, and the series is dominated by its value at a = 1, finite by trace class). So the limit is <Omega_m, A_G Omega_m>. A limit of states is a state; positivity, normalization, translation and reflection invariance pass to the limit; the weak-* limit of the probability measures mu~_{a;m} on the compact Omega exists because it exists on the dense set of continuous local functions, and defines omega~_m. (3) is Lemma 1.3(3). QED

**Lemma 3.3 (slab covariance bound in the cylinder state)** [proved here]. Let G_1, G_2 be bounded measurable gauge-invariant functions on Z x (Z/m)^3 supported in time slabs separated by d >= 0 transfer steps. Then

  | omega_m(G_1 G_2) - omega_m(G_1) omega_m(G_2) | <= ||G_1||_oo ||G_2||_oo rho(m)^d <= ||G_1||_oo ||G_2||_oo e^{-(log 2) d / n}.

Proof. By Lemma 1.3(4), omega_m(G_1 G_2) = <Omega_m, A_{G_1} K^^d A_{G_2} Omega_m>. Insert K^^d = P + K^'^d (for d = 0 read K^'^0 := 1 - P): the P term is <Omega_m, A_{G_1} Omega_m><Omega_m, A_{G_2} Omega_m> = omega_m(G_1) omega_m(G_2), and the other term is bounded by ||A_{G_1}|| ||K^'^d|| ||A_{G_2}|| <= ||G_1||_oo ||G_2||_oo rho(m)^d by Lemma 1.3(3) (for d = 0, ||1 - P|| = 1). Prop. 2.1(2) gives rho(m) <= rho_0. QED

No prefactor depending on the slab sizes appears, exactly as in [SHARP] eq. (slab-bound).

---

## 4. Torus versus cylinder

**Lemma 4.1** [proved here]. Let m = 2^k n with k >= 1, a >= 1, and G a bounded measurable gauge-invariant function supported in a time slab of thickness r with a - r >= m/2. Then

  | mu_{a;m}(G_a) - omega_m(G) | <= 2 ||G||_oo t_{a-r}(m) <= 2 ||G||_oo t_{m/2}(m) <= 2 ||G||_oo ( e^{2^{-9} 2^{-2^{k-1}}} - 1 ).

Proof. From the display in the proof of Lemma 3.2, with c := <Omega_m, A_G Omega_m> and E := Tr(A_G K^'^{a-r}),

  mu_{a;m}(G_a) - c = (c + E - c(1 + t_a)) / (1 + t_a) = (E - c t_a)/(1 + t_a),

so |mu_{a;m}(G_a) - c| <= |E| + |c| t_a <= ||G||_oo (t_{a-r} + t_a) <= 2 ||G||_oo t_{a-r}, since t is non-increasing in its index (each ratio is <= 1). The last two inequalities are a - r >= m/2 and Prop. 2.1(3). QED

This is the "separating the ground projection in numerator and denominator" step of [SHARP]; the only 4D/gauge content is that the half-box bound p_1(m/2; m,m,m) <= Delta4(m/2) is the Lean `corner1`, and that the trace is over H_G.

---

## 5. Infinite-volume limits

**Lemma 5.2 (existence and properties of the limits)** [proved here; compactness cited]. Let (a_i, m_i) be as in Sec. 0.5. (1) The sequence mu~_{a_i;m_i} has weak-* limit points, and every limit point mu is a probability measure on Omega. (2) Every mu in L_n(beta) is invariant under Z^4-translations, under theta, under the spatial cubic group, and under finitely supported gauge transformations. (3) Every mu in L_n(beta) satisfies the DLR equations for the Wilson specification: for every finite set Lambda of links and every continuous local F, mu(gamma_Lambda F) = mu(F), where gamma_Lambda(F | U_{Lambda^c}) := Z_Lambda(U_{Lambda^c})^{-1} Int F(U_Lambda U_{Lambda^c}) e^{-S_Lambda(U_Lambda | U_{Lambda^c})} Prod_{l in Lambda} dU_l and S_Lambda is the sum over the plaquettes meeting Lambda.

Proof. (1) P(Omega) is weak-* compact and metrizable since Omega is compact metrizable (Banach-Alaoglu with C(Omega) separable; [cited: Reed-Simon I, Thm IV.21 and the Riesz-Markov theorem IV.14]). (2) For a continuous local F and s in Z^4, mu~_{a_i;m_i}(tau_s F) = mu~_{a_i;m_i}(F) once supp F and supp F + s fit in the fundamental domain (the torus measure is invariant under torus translations); pass to the limit; continuous local functions are dense in C(Omega). Same for theta (t -> -t mod a_i is a symmetry of each torus, of each cylinder, and of the Wilson action), for the cubic group, and for a finitely supported gauge transformation g: F o R(g) is local and continuous, and for large i it equals (F_torus o R(g_torus)) o pi, whose torus expectation equals that of F_torus by gauge invariance of the Wilson measure. (3) The Wilson interaction is finite range and continuous, so gamma_Lambda F is a continuous local function (it depends on the links of the plaquettes meeting Lambda). For i large the set Lambda together with those plaquettes embeds in the torus (Z/a_i) x (Z/m_i)^3 (or in the cylinder), and the torus measure's conditional law of U_Lambda given the other torus links is gamma_Lambda, because e^{-S_torus} = e^{-S_Lambda(U_Lambda | U_{Lambda^c})} x (a factor independent of U_Lambda); hence mu~_{a_i;m_i}(gamma_Lambda F) = mu~_{a_i;m_i}(F). For a_i = oo the same holds for omega~_{m_i} as the a -> oo limit (gamma_Lambda F continuous). Pass to the limit in i. QED

(3) is the sense in which the states in L_n(beta) are "periodic infinite-volume Gibbs states". It is not used in the proof of the gap; it justifies the name. [Georgii, Gibbs Measures and Phase Transitions, 2nd ed., Ch. 4, Thm 4.17 proves closedness of the set of Gibbs measures under local limits for quasilocal specifications; the three-line argument above is that proof specialized.]

**Proposition 5.3 (slab clustering in every limit state)** [proved here]. Let mu in L_n(beta), and let F, G be bounded measurable gauge-invariant local functions supported in time slabs separated by d >= 0 transfer steps. Then

  | mu(FG) - mu(F) mu(G) | <= ||F||_oo ||G||_oo e^{-(log 2) d / n}.

Proof. Step 1, F and G continuous. Let F be supported in [t_0, t_0 + r_1], G in [t_1, t_1 + r_2], r := r_1 + d + r_2 the thickness of the slab of FG. Let mu = lim_i mu~_{a_i;m_i}. For i large: the spatial supports fit in (Z/m_i)^3, r < a_i, and a_i - r >= m_i/2 (because a_i - m_i/2 -> oo); if a_i = oo the torus expectations below are replaced by omega_{m_i} directly and the error terms are absent. Then by Lemma 4.1 applied to FG, F, G (all three gauge invariant, slabs of thickness r, r_1, r_2 <= r),

  mu~_{a_i;m_i}(FG) = omega_{m_i}(FG) + e_i,  mu~_{a_i;m_i}(F) = omega_{m_i}(F) + e_i',  mu~_{a_i;m_i}(G) = omega_{m_i}(G) + e_i'',

with |e_i|, |e_i'|, |e_i''| <= 2 ||F||_oo ||G||_oo eps_i (take ||F||, ||G|| >= 1 w.l.o.g. by scaling; eps_i := e^{2^{-9} 2^{-2^{k_i - 1}}} - 1 -> 0). On the cylinder, F and G are supported in slabs separated by d steps, so Lemma 3.3 gives |omega_{m_i}(FG) - omega_{m_i}(F) omega_{m_i}(G)| <= ||F||_oo ||G||_oo rho_0^d. Hence

  | mu~_{a_i;m_i}(FG) - mu~_{a_i;m_i}(F) mu~_{a_i;m_i}(G) | <= ||F||_oo ||G||_oo rho_0^d + C eps_i,

with C depending only on the sup norms. Let i -> oo: the left side converges to |mu(FG) - mu(F) mu(G)| (F, G, FG continuous local), and eps_i -> 0.

Step 2, bounded measurable. Let F be bounded measurable with link support Lambda_F in the slab [t_0, t_0 + r_1]. The marginal of mu on SU(2)^{Lambda_F} is a Borel probability measure on a compact metric space, so there are continuous F_j on SU(2)^{Lambda_F} with F_j -> F in L^2(mu); truncating at ||F||_oo keeps continuity and ||F_j||_oo <= ||F||_oo and does not increase the L^2 distance. Replace F_j by its average over the compact group of gauge transformations supported at the sites of Lambda_F (a finite product of copies of SU(2)): the average is continuous, gauge invariant (F itself is invariant, so averaging F gives F back), has the same sup bound and the same slab, and by gauge invariance of mu (Lemma 5.2(2)) the averaging operator is an L^2(mu)-contraction, so the averaged F_j still converge to F in L^2(mu). Do the same for G. Then mu(F_j G_j) -> mu(FG), mu(F_j) -> mu(F), mu(G_j) -> mu(G) (Cauchy-Schwarz; all functions bounded by the fixed sup norms), and Step 1 applies to each pair (F_j, G_j) with the constants ||F||_oo ||G||_oo. QED

---

## 6. Reflection positivity of the limit states

**Lemma 6.1 (site reflection positivity)** [proved here; classical: Osterwalder-Seiler 1978]. (1) On the torus (Z/a) x (Z/m)^3 with a EVEN, for every bounded measurable F (gauge invariant or not) supported in a slab [0, r] with r <= a/2: mu_{a;m}( theta(conj F) F ) >= 0. (2) The same holds for omega_m (every m = 2^k n) and for every mu in L_n(beta), for every bounded measurable gauge-invariant local F supported in some slab [0, r].

Proof. (1) Split the links of the torus into V_0 (spatial links at t = 0), V_{a/2} (spatial links at t = a/2), U_+ (spatial links at 0 < t < a/2 and temporal links (x,t)->(x,t+1) with 0 <= t <= a/2 - 1), and U_- := theta(U_+). Every plaquette lies in exactly one of: the slice t = 0 (action S_0, a function of V_0), the slice t = a/2 (S_{a/2}), the open half 0 < t < a/2 including the temporal plaquettes between t and t+1 for 0 <= t <= a/2 - 1 (S_+, a function of V_0, U_+, V_{a/2}), and its reflection (S_- = S_+ o theta). F depends on V_0 and U_+ only; theta(conj F) on V_0 and U_-. Hence

  Z mu_{a;m}(theta(conj F) F) = Int dV_0 dV_{a/2} e^{-S_0 - S_{a/2}} Phi(V_0, V_{a/2}) Psi(V_0, V_{a/2}),
  Phi := Int dU_+ F e^{-S_+},  Psi := Int dU_- theta(conj F) e^{-S_-} = conj Phi,

the last equality by the change of variables U_- = theta(U_+') (a permutation of links composed with inversions on temporal links; Haar measure is invariant under both). So the integrand is e^{-S_0 - S_{a/2}} |Phi|^2 >= 0. (2) For omega_m use Lemma 3.2(2) along even a: theta(conj F) F is a local gauge-invariant function in the slab [-r, r], so omega_m(theta(conj F)F) = lim_{a even} mu_{a;m}(theta(conj F)_a F_a) >= 0. For mu in L_n(beta): first let F be continuous. By Lemma 4.1 (slab [-r, r] of thickness 2r; a_i - 2r >= m_i/2 for large i), mu~_{a_i;m_i}(theta(conj F)F) >= omega_{m_i}(theta(conj F)F) - 2||F||_oo^2 eps_i >= -2||F||_oo^2 eps_i; let i -> oo. For bounded measurable F approximate as in Step 2 of Prop. 5.3 (the approximants F_j are supported in the same slab; E[theta(conj F_j) F_j] -> E[theta(conj F) F] by Cauchy-Schwarz and theta-invariance of mu). QED

(The torus with a odd is not needed: the limit states are reached through the even-a tori and Lemma 4.1 regardless of the parity of the a_i.)

**Lemma 6.2 (link reflection positivity for gauge-invariant functions)** [proved here; classical: Osterwalder-Seiler 1978]. For every mu in L_n(beta) and every bounded measurable gauge-invariant local G supported in a slab [1, r + 1]: mu( theta'(conj G) G ) >= 0.

Proof. First on the torus (Z/a) x (Z/m)^3 with a even and a > 2r + 2. theta'(conj G) is supported in [-r, 0]. By (A3) with the two insertions (the residual temporal slice of the temporal gauge is placed in the complementary arc, which has length a - 2r - 2 >= 2 steps; Lemma 1.3(4) applies with the one K step between slice 0 and slice 1):

  Z mu_{a;m}( theta'(conj G) G ) = Tr( P_G K_{theta' conj G} K K_G K^{a - 2r - 2} ) = Tr( P_G K_G^* K K_G K^{2q} ),  2q := a - 2r - 2,

by Lemma 1.3(5). By cyclicity, [P_G, K] = [P_G, K_G] = 0 and P_G = P_G^2,

  = Tr( P_G K^q K_G^* K K_G K^q P_G ) = Tr( B^* K B ),  B := K_G K^q P_G.

K >= 0 (A1), so B^* K B >= 0, and it is trace class; its trace is >= 0. Then pass to omega_m along even a (Lemma 3.2(2)) and to mu by Lemma 4.1 and approximation exactly as in Lemma 6.1(2). QED

**Remark 6.3.** Lemma 6.2 is where "the transfer-matrix positivity encodes link reflection positivity" (trackDR4 Sec. 5) is made literal. The gauge invariance of G is used in (A3) (temporal gauge). For gauge-variant functions link RP is not claimed and not needed.

---

## 7. The OS Hilbert space and the transfer matrix

Let mu in L_n(beta). With A_+ and <.,.>_OS as in Sec. 0.4:

**Lemma 7.1** [proved here; construction as in [SHARP] "Full fixed-lattice spectrum"; origin Osterwalder-Schrader 1973, 1975].
  (1) <.,.>_OS is a positive semidefinite Hermitian form on A_+; H_OS(mu) is a Hilbert space; Omega_vac = [1] has norm 1.
  (2) T[F] := [tau_1 F] is well defined and extends to a self-adjoint contraction on H_OS(mu) with T Omega_vac = Omega_vac and T >= 0.
  (3) For F in A_+ and d >= 0: <[F], T^d [F]>_OS = E_mu[ theta(conj F) tau_d F ].
  (4) The vectors [F] - mu(F) Omega_vac, F in A_+, are dense in Omega_vac^perp.

Proof. (1) Hermitian: conj <F,G> = E[theta(F) conj G] = E[theta(theta(F) conj G)] = E[F theta(conj G)] = <G,F>, using theta-invariance of mu and theta^2 = 1. Positive: Lemma 6.1(2). Omega_vac: E[1] = 1. (2) tau_1 F in A_+ (slab [1, r+1] subset [0, r+1]). Put a_d := <[tau_d F], [tau_d F]> = E[theta(conj tau_d F) tau_d F] = E[tau_{-d} theta(conj F) tau_d F] = E[theta(conj F) tau_{2d} F] (theta tau_d = tau_{-d} theta, then translation invariance by d). Also a_d = E[theta(conj tau_{d-1}F) tau_{d+1} F] = <[tau_{d-1}F], [tau_{d+1}F]> for d >= 1 (the same computation), so Cauchy-Schwarz for the semidefinite form gives a_d^2 <= a_{d-1} a_{d+1}, while 0 <= a_d <= ||F||_oo^2. If a_1 > a_0 > 0 then a_{d+1}/a_d >= a_d/a_{d-1} >= ... >= a_1/a_0 > 1 and a_d grows geometrically, contradicting boundedness; if a_0 = 0 then a_1^2 <= 0 * a_2 = 0. Hence ||[tau_1 F]|| <= ||[F]||: T is well defined on the quotient and is a contraction; extend by continuity. Symmetric: <[F], T[G]> = E[theta(conj F) tau_1 G] = E[tau_{-1} theta(conj F) G] (translation by -1) = E[theta(conj tau_1 F) G] = <T[F], [G]>. T Omega_vac = [tau_1 1] = Omega_vac. T >= 0: <[F], T[F]> = E[theta(conj F) tau_1 F] = E[theta'(conj(tau_1 F)) tau_1 F] >= 0 by Lemma 6.2 applied to G := tau_1 F (supported in [1, r+1]) and theta'(tau_1 F) = theta F (Sec. 0.2). A bounded symmetric operator is self-adjoint. (3) <[F], T^d[F]> = <[F], [tau_d F]> = E[theta(conj F) tau_d F]. (4) Every v in H_OS is a limit of [F_j], F_j in A_+; <Omega_vac, [F_j]> = E[theta(1) F_j] = mu(F_j); so [F_j] - mu(F_j) Omega_vac -> v - <Omega_vac, v> Omega_vac, which equals v when v is orthogonal to Omega_vac. QED

---

## 8. Spectral exclusion and the conclusion

**Lemma 8.1 (moment decay excludes spectrum)** [proved here; Lean form: `YangMills.GapReading.gap_of_decay`]. Let nu be a finite positive Borel measure on [0, 1] (or on [-1, 1]) and suppose Int x^d dnu(x) <= C rho^d for all integers d >= 0, for some C >= 0 and 0 < rho < 1. Then nu((rho, 1]) = 0 (resp. nu({|x| > rho}) = 0).

Proof. If nu([rho + eps, 1]) =: c > 0 for some eps > 0, then c (rho + eps)^d <= Int x^d dnu <= C rho^d for all d, i.e. c ((rho + eps)/rho)^d <= C for all d, impossible. On [-1, 1] use even d: c (rho + eps)^{2d} <= Int x^{2d} dnu <= C rho^{2d}. Correspondence with the Lean lemma: push nu restricted to (0, 1] forward by E := -log x to a finite measure nu_E on [0, oo); for real t >= 0 with d := floor t, Int e^{-tE} dnu_E <= Int e^{-dE} dnu_E = Int_{(0,1]} x^d dnu <= C rho^d = C e^{-m d} <= C e^{m} e^{-m t}, m := -log rho; `gap_of_decay` (hypothesis: Laplace transform <= C' e^{-mt} for all real t >= 0, C' = C e^m) gives nu_E([0, m)) = 0, i.e. nu((e^{-m}, 1]) = nu((rho, 1]) = 0. The point x = 0 (E = +oo) carries no spectrum below m and is harmless. QED

**Proposition 8.2 (the gap)** [proved here]. Let mu in L_n(beta). Then || T restricted to Omega_vac^perp || <= rho_0 = e^{-(log 2)/n}, and ker(1 - T) = C Omega_vac.

Proof. Let F in A_+ with mu(F) = 0, supported in [0, r]. By theta-invariance, mu(theta(conj F)) = conj mu(F) = 0. For d >= 0, theta(conj F) is supported in [-r, 0] and tau_d F in [d, d + r]: two slabs separated by d transfer steps. By Lemma 7.1(3) and Prop. 5.3,

  <[F], T^d [F]> = E_mu[theta(conj F) tau_d F] = Cov_mu(theta(conj F), tau_d F) <= ||F||_oo^2 rho_0^d.

Let nu be the spectral measure of T for the vector [F]; by Lemma 7.1(2) it lives on [0, 1] and Int x^d dnu = <[F], T^d[F]>. Lemma 8.1 gives nu((rho_0, 1]) = 0, i.e. E_{(rho_0, 1]}(T) [F] = 0 for the spectral projection E_{(rho_0,1]}(T). Now [F] - mu(F)Omega_vac = [F] for centered F, and by Lemma 7.1(4) such vectors are dense in Omega_vac^perp; E_{(rho_0,1]}(T) is bounded, so E_{(rho_0,1]}(T) v = 0 for every v in Omega_vac^perp. Omega_vac^perp is T-invariant (T self-adjoint, T Omega_vac = Omega_vac), and the restriction of T to it is a positive self-adjoint operator whose spectral projection onto (rho_0, 1] vanishes; hence its spectrum lies in [0, rho_0] and its norm is <= rho_0. Finally, if Tv = v with v in Omega_vac^perp then ||v|| = ||Tv|| <= rho_0 ||v|| forces v = 0, so ker(1 - T) = C Omega_vac. QED

**Proof of Theorem IV.** (i) is Prop. 2.1. (ii)(a) is Lemma 5.2. (ii)(b) is Prop. 5.3. (ii)(c): Lemma 7.1 and Prop. 8.2. The Hamiltonian statement is the spectral theorem applied to -log T. QED

---

## 9. Which limits are covered, and where 4D or the gauge structure changes the 2D argument

**Covered.** Every mu in L_n(beta): every subsequential local limit of the periodic tori (2^k n)^4 (the case a_i = m_i), of periodic tori (a_i; (2^k n)^3) with a_i - 2^{k-1} n -> oo (longer in time), and of the cylinder states a = oo. Along any such sequence at least one limit point exists, and every limit point has the gap.

**Not covered / not claimed.**
  1. Uniqueness of the periodic limit is NOT claimed. What is proved is time-clustering of each limit (Prop. 5.3), hence each mu in L_n(beta) is extremal among time-translation-invariant states and ker(1 - T) is one-dimensional in ITS OS space. Two subsequences may still produce two different states mu, mu' in L_n(beta); each then has a gapped transfer matrix with a simple vacuum. [SHARP] has the same caveat ("if the periodic infinite-plane state is unique then gap(beta) >= ..."); its uniqueness proof uses the all-observable mixing estimate of its Sec. "preliminary", which has no 4D gauge analogue here (trackLA Sec. 4).
  2. Tori whose spatial side is not of the form 2^k n (the Lean ratio bound is dyadic). Tori thin in time (a_i < m_i/2 eventually) are finite-temperature systems and are not covered; their a_i -> fixed limits are thermal states for which the statement is different.
  3. Lattice units at the fixed beta only. Nothing about beta-dependence, physical units, or asymptotic scaling.
  4. The hypothesis Delta4_beta(n) <= 2^{-10} is the open problem (proposal Sec. 3). At present it is proved only for beta_W <= 0.0087 (n = 16; Lean numerics) and <= 0.0127 (exact-rational certificate; interval status settled in FIX_trackSC_v1.0_11-22-2026.md).

**Flags: what differs from the 2D O(4) proof.**
  F1. *Gauge projector.* The trace is Tr(P_G K^a), not Tr K^a; the whole argument (Secs. 1-4) runs on H_G = P_G H. Everything commutes with P_G because observables are gauge invariant (Lemma 1.3(1)); the operator-norm bound uses that H_G is closed under absolute value (Remark 1.4). In 2D the full L^2 is used and the kernel is strictly positive; here nothing about K on H_G^perp is used or known from Delta4.
  F2. *Which Hilbert space.* H_OS(mu) is generated by GAUGE-INVARIANT local functions (the physical Hilbert space of Osterwalder-Seiler 1978). This is forced: (A3), Lemma 1.3 and Lemma 6.2 need gauge invariance, and the finite-volume input Tr(P_G K^a) carries no information about gauge-variant slice states. Concretely, states with external static charges (Wilson lines ending on sources) live in the gauge-variant part of the time-zero slice; their energies (the static potential) are outside this theorem. Gauge-variant local functions supported strictly at t >= 1 are OS-null anyway (average them over gauge transformations at t >= 1, which leave theta(conj F) and mu invariant), so the only vectors lost are those of functions gauge-variant at the t = 0 slice. The "full gap in every sector" of the theorem means every sector generated from Omega_vac by local gauge-invariant observables: all J^{PC} glueball channels, including C-even and C-odd, scalar and tensor, and every channel created by plaquettes, Wilson loops, or time-like local loops.
  F3. *Simplicity of the top eigenvalue and the state property of omega_m.* [SHARP] uses the strictly positive kernel (Jentzsch) for a simple, positive ground vector. Here simplicity of lambda_1 on H_G comes from the ratio bound itself (Prop. 2.1(2)), positivity of Omega_m as a function is never used, and omega_m is a state because it is the a -> oo limit of torus states (Lemma 3.2). This avoids any Perron-Frobenius input on H_G.
  F4. *Electric-flux (center, Polyakov) sectors.* On the finite spatial torus H_G splits into eight flux sectors ('t Hooft 1979; trackLA Thm 2) and the ratio bound covers all of them (Remark 2.3), so torelon energies are >= (log 2)/n above the vacuum on every (2^k n)^3. In the infinite-volume OS space the flux label does not exist (no local observable detects it; wrapping Polyakov loops are not local), and nothing is claimed about wrapping observables. The twisted partition functions Z_t never enter: all tori are periodic.
  F5. *Parity of n.* Not needed (trackDR4 Sec. 5). Evenness of m = 2^k n for k >= 1 is used twice: for the half-box m/2 in Lemma 4.1 and for the two fixed slices of the site reflection on the torus in Lemma 6.1(1). The limit uses only k >= 1.
  F6. *Rectangular transverse tori.* The four-axis bookkeeping (Lean `Nonneg`, `Squaring`) needs (A) for every rectangular spatial torus (b,c,d), not only cubic ones; Appendix A and Luscher's construction do not use cubicity. The ratio bound (Prop. 2.1(2)) is stated for the cubic tori (2^k n)^3 only, which is all the limit needs.
  F7. *Constants.* 512 and 2^{-10} replace 44 (64) and 2^{-10}; the comparison error in Lemma 4.1 is e^{2^{-9} 2^{-2^{k-1}}} - 1 instead of e^{2^{-6} 2^{-2^{k-1}}} - 1. Immaterial.
  F8. *Gibbs property.* Same argument as in 2D (DLR passes to local limits of finite-range continuous specifications); included because the theorem's wording says "Gibbs state".
  F9. *Positivity of T.* Needed only to phrase the result as spec(H) subset {0} U [m, oo]. The norm bound || T|_{Omega^perp} || <= rho_0 holds even without Lemma 6.2 (use even powers in Lemma 8.1).

---

## 10. Status table

| Step | Where | Status |
|---|---|---|
| Transfer matrix: K >= 0, trace class, [P_G,K] = 0; Z = Tr(P_G K^a); slab-insertion formula | (A1)-(A3), App. A | [assumed] per task; [cited: Luscher 1977 (construction and positivity), Osterwalder-Seiler 1978 (RP, transfer matrix), Simon Trace Ideals 2nd ed. Thm 2.12 / Mercer (trace class)]; derivation sketched in App. A |
| Squaring lemma, defects >= 0, ratio bound, for summable families | App. B | [proved here] (finite families: [Lean: `pur_nonneg`, `pur_double`, `ratio_pow_le_two_pur`]) |
| Recursion Delta4(2n) <= 512 Delta4(n)^2, iteration, decomposition, corner bound | Prop. 2.1 | [Lean: `delta4_recursion`, `delta4_iter`, `delta4_decomp`, `corner1`]; lZ extension [proved here] |
| Ratio bound on (2^k n)^3, simplicity of lambda_1, half-box tail | Prop. 2.1 | [proved here] from the above |
| Slab kernels: commute with P_G, norm <= sup norm, composition, reflection | Lemma 1.3 | [proved here] |
| Cylinder state exists, is a state, formula <Omega, A_G Omega> | Lemma 3.2 | [proved here] |
| Slab covariance bound in the cylinder state | Lemma 3.3 | [proved here] |
| Torus vs cylinder, error 2 sup t_{m/2}(m) -> 0 | Lemma 4.1 | [proved here] |
| Existence of local limits; invariances; DLR | Lemma 5.2 | [proved here]; compactness [cited: Reed-Simon I, IV.14, IV.21] |
| Slab bound survives the limit; extension to bounded measurable | Prop. 5.3 | [proved here] |
| Site RP (all functions, even tori) and in the limit | Lemma 6.1 | [proved here]; classical [cited: Osterwalder-Seiler 1978] |
| Link RP (gauge-invariant functions) from K >= 0 | Lemma 6.2 | [proved here]; classical [cited: Osterwalder-Seiler 1978] |
| OS space, T well defined, self-adjoint, positive contraction | Lemma 7.1 | [proved here]; construction [cited: SHARP "Full fixed-lattice spectrum"; Osterwalder-Schrader 1973, 1975] |
| Moment decay excludes spectrum | Lemma 8.1 | [proved here]; [Lean: `gap_of_decay`] after the change of variables written out |
| Density of centered local vectors; conclusion | Lemma 7.1(4), Prop. 8.2 | [proved here] |

Conclusion of the audit: with (A) assumed, Theorem IV is fully proved. The [derived] tag of proposal Sec. 2, line "From torus eigenvalue ratios to a full OS transfer-matrix gap", can be replaced by "[proof: PROOF_infinite-volume-gap_v1.0_11-22-2026.md, under the transfer-matrix hypothesis (A)]". Nothing in the Lean files needs to change; the Lean wrapper `FiniteTransfer` remains a finite model and is not on the path used here.

---

## Appendix A. The transfer matrix and the two trace formulas (hypothesis (A))

A.1 Positivity and trace class of K [cited: Luscher 1977, Sec. 2-3]. The kernel kappa(V,V') = e^{-beta} e^{(beta/2) tr(V V'^dagger)} (tr is real on SU(2)) has the character expansion e^{(beta/2) tr W} = Sum_{j in (1/2)N} c_j(beta) chi_j(W) with c_j(beta) = (2j+1) (2/beta) I_{2j+1}(beta) > 0 (from Int_0^pi e^{beta cos th} sin((2j+1)th) sin th (2/pi) dth = I_{2j}(beta) - I_{2j+2}(beta) = (2(2j+1)/beta) I_{2j+1}(beta)), and chi_j(V V'^dagger) = Sum_{m,n} D^j_{mn}(V) conj D^j_{mn}(V') is a positive-definite kernel. So kappa is a continuous positive-definite kernel on SU(2), the product over links is positive definite (Schur), and K = D T_0 D with D = multiplication by e^{-S_s/2} > 0 is a positive operator with continuous kernel on the compact space SU(2)^{E_s}. A positive operator with continuous kernel on a compact space with a finite Borel measure of full support is trace class with Tr = Int K(U,U) dU [cited: Simon, Trace Ideals and Their Applications, 2nd ed., Thm 2.12 and the remark following it; equivalently Mercer's theorem]. [P_G, K] = 0 because K(R(h)U, R(h)U') = K(U,U'). P_G K P_G = (K^{1/2} P_G)^* (K^{1/2} P_G) >= 0 is trace class on H_G.

A.2 Temporal gauge [cited: Luscher 1977, Sec. 2; Creutz 1977]. Torus (Z/a) x Lambda_s. Given temporal links U_0(x,t), put g(x,0) := 1, g(x,t) := U_0(x,0) U_0(x,1) ... U_0(x,t-1) for 1 <= t <= a-1, and V(x) := U_0(x,0) ... U_0(x,a-1) (the Polyakov holonomy). Then R(g) sets U_0(x,t) = 1 for 0 <= t <= a-2 and U_0(x,a-1) = V(x), and the map (g(x,t))_{t>=1}, V, U' := R(g)U_spatial  <->  U is a bijection of SU(2)^{(a-1)|sites|} x SU(2)^{|sites|} x SU(2)^{a|E_s|} onto SU(2)^{E(T)} which preserves the product Haar measure (triangular change of variables on each column of temporal links: U_0(x,0) = g(x,1), U_0(x,t) = g(x,t)^dagger g(x,t+1), U_0(x,a-1) = g(x,a-1)^dagger V(x); and, for fixed g, U_i(x,t) = g(x,t)^dagger U'_i(x,t) g(x+i,t) on spatial links; Fubini and Haar invariance). For gauge-invariant f, f(U) = f(R(g)U) = f(U^{(V)}), where U^{(V)} has temporal links 1 except V at t = a-1 and spatial links U'. Hence

  Int f Prod dU_l = Int dV Int Prod_t dU(t) f(U^{(V)}).

The Wilson action at U^{(V)} is Sum_t S_s(U(t)) + Sum_{t=0}^{a-2} Sum_{x,i} beta(1 - (1/2) Re tr(U_i(x,t) U_i(x,t+1)^dagger)) + Sum_{x,i} beta(1 - (1/2) Re tr(U_i(x,a-1) (R(V)U(0))_i(x)^dagger)); so e^{-S(U^{(V)})} = Prod_{t=0}^{a-2} K(U(t), U(t+1)) K(U(a-1), R(V)U(0)) (each S_s(U(t)) split in halves between the two adjacent kernels; for a = 1 the single factor is K(U(0), R(V)U(0))).

A.3 Z = Tr(P_G K^a) (A2). From A.2 with f = e^{-S}: Z = Int dV Int dU(0) K^{(a)}(U(0), R(V)U(0)) = Int dU(0) k_a(U(0), U(0)), where k_a(U,U') := Int dV K^{(a)}(U, R(V)U') is the (continuous, positive-definite) kernel of K^a P_G = P_G K^a P_G >= 0: indeed (K^a Pi(V) psi)(U) = Int K^{(a)}(U,U'') psi(R(V)^{-1}U'') dU'' = Int K^{(a)}(U, R(V)U') psi(U') dU'. By A.1 (Mercer), Int k_a(U,U) dU = Tr(P_G K^a P_G) = Sum_j lambda_j^a.

A.4 Slab insertion (A3). Same computation with f = G e^{-S}, G gauge invariant in the slab [t_0, t_0 + r] with r < a: choose the residual slice t = a-1 (the one carrying V) outside the slab by a time translation; then G(U^{(V)}) = G~(U(t_0), ..., U(t_0 + r)) and the integral over the interior slices of the slab produces K_G in place of K^r: Z mu(G) = Int dV Int dU(t_0) [kernel of K_G K^{a-r} Pi(V)] (U(t_0), U(t_0)) = Tr(P_G K_G K^{a-r}) by the same Mercer step (the operator K^{a-r} P_G is positive with continuous kernel; K_G has a bounded kernel, and the trace of a product of a bounded-kernel operator with a continuous-kernel positive trace-class operator equals the integral of the diagonal of the composed kernel: write K^{a-r} P_G = C^*C with C := (K^{a-r} P_G)^{1/2} Hilbert-Schmidt and use Tr(K_G C^* C) = Tr(C K_G C^*) = Int Int of the L^2 kernels). The two-insertion version used in Lemma 6.2 is identical.

Nothing in A.1-A.4 depends on the transverse torus being cubic or on the parity of a.

## Appendix B. The squaring lemma for a summable eigenvalue family

**Lemma B.1** [proved here; finite case: Lean `pur_nonneg`, `tail_le`, `pur_double`, `ratio_pow_le_two_pur`]. Let lambda_1 >= lambda_2 >= ... >= 0 with lambda_1 > 0 and Sum_j lambda_j < oo. For integers a >= 1 put Z(a) := Sum_j lambda_j^a (finite), p(a) := 2 log Z(a) - log Z(2a), t_a := Sum_{j>=2} (lambda_j/lambda_1)^a (finite, <= Sum_j lambda_j / lambda_1). Then
  (i) p(a) = 2 log(1 + t_a) - log(1 + t_{2a}) >= log(1 + t_a) >= 0;
  (ii) if p(a) <= 1/4 then t_a <= e^{p(a)} - 1 <= p(a) e^{p(a)} <= 2 p(a) and p(2a) <= 4 p(a)^2;
  (iii) if p(a) <= 1/4 then (lambda_j/lambda_1)^a <= 2 p(a) for every j >= 2.

Proof. Z(a) = lambda_1^a (1 + t_a) gives the first equality in (i). Since lambda_j/lambda_1 <= 1, termwise (lambda_j/lambda_1)^{2a} <= (lambda_j/lambda_1)^a, so t_{2a} <= t_a and log(1 + t_{2a}) <= log(1 + t_a), which gives (i). For (ii): from (i), 1 + t_a <= e^{p(a)}, so t_a <= e^p - 1 <= p e^p (from e^{-p} >= 1 - p) <= 2p because e^{1/4} <= e^{1/2} <= 2. For nonnegative summable y_j, Sum y_j^2 <= (Sum y_j)^2 (expand the square; all cross terms are >= 0; the series of squares converges since y_j -> 0): with y_j = (lambda_j/lambda_1)^a this is t_{2a} <= t_a^2. Then p(2a) = 2 log(1 + t_{2a}) - log(1 + t_{4a}) <= 2 log(1 + t_{2a}) <= 2 t_{2a} <= 2 t_a^2 <= 2 p^2 e^{2p} <= 4 p^2, using e^{2p} <= e^{1/2} <= 2. (iii): each term of t_a is <= t_a <= 2p. QED

Every inequality is the Lean one with a finite sum replaced by a convergent series of nonnegative terms; no limit interchange is needed because all series converge absolutely.

## References

- [SHARP] OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 Sep 2026, github.com/openai/math entry 215; tex in that repository at `entry215/src/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/` (`finite-volume.tex`: Lemma 2.1, Prop. 2.2; `preliminary.tex`: "Local periodic limits", "Full fixed-lattice spectrum", proof of Cor. all-temperature; `introduction.tex`: eq. (mass-definition)).
- M. Luscher, Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories, Commun. Math. Phys. 54 (1977) 283-292.
- K. Osterwalder, E. Seiler, Gauge field theories on a lattice, Ann. Phys. 110 (1978) 440-471 (reflection positivity for site and link reflections, transfer matrix, physical Hilbert space of gauge-invariant functions).
- M. Creutz, Gauge fixing, the transfer matrix, and confinement on a lattice, Phys. Rev. D 15 (1977) 1128.
- E. Seiler, Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics, Lecture Notes in Physics 159, Springer 1982 (Ch. 4: reflection positivity and the thermodynamic limit for lattice gauge theories).
- K. Osterwalder, R. Schrader, Axioms for Euclidean Green's functions I, II, Commun. Math. Phys. 31 (1973) 83; 42 (1975) 281.
- B. Simon, Trace Ideals and Their Applications, 2nd ed., AMS Math. Surveys and Monographs 120 (2005), Thm 2.12 (positive operators with continuous kernels are trace class with trace the integral of the diagonal).
- M. Reed, B. Simon, Methods of Modern Mathematical Physics I, Thm IV.14 (Riesz-Markov), Thm IV.21 (Banach-Alaoglu); spectral theorem (Ch. VII).
- H.-O. Georgii, Gibbs Measures and Phase Transitions, 2nd ed., de Gruyter 2011, Ch. 1 (specifications, DLR), Ch. 4, Thm 4.17 (closedness under local limits).
- G. 't Hooft, Nucl. Phys. B153 (1979) 141 (electric flux sectors).
- This project: `lean-gap-target/BoxDoubling.lean`, `BoxRecursion.lean`, `GapTarget.lean`; `trackDR4_4d-finite-volume-criterion_v1.0_11-21-2026.md`; `trackLA_layer-a_v1.0_11-21-2026.md` (Thm 1, Thm 2).
