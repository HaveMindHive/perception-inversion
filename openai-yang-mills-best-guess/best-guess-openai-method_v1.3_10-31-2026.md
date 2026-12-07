# My best guess as to what OpenAI did

By Turaq Rayn-McLean, October 31, 2026 (version 1.3)

This is a reconstruction. I have not seen OpenAI's proof, their Lean files, or anything that is not public. Nobody at OpenAI or on the review committee gave me anything. It is my best guess, built from public statements, public papers and my own calculations. When the proof comes out, I will say plainly where I was right and where I was wrong.

Version 1.1 adds what I had missed: OpenAI's public two-dimensional papers, which show how its models attack this kind of problem. Version 1.2 adds my conjecture about what "infinite distances" means, and an addendum with the corrections a standard reading calls for. Version 1.3 sharpens that conjecture, answers the standard objection, and separates mathematical infinity from physical space.

## What has actually been said

OpenAI, October 26, 2026, in the post "Working with academic communities to build scientific understanding." The post describes a physics collaboration that "will understand and explain a result that gives a mathematically rigorous existence proof of certain interacting quantum field theories containing gauge fields and fermions in four dimensions, including Quantum Chromodynamics (QCD) and a unified completion of the Standard Model of particle physics." (The section heading says "completions"; the body says "a unified completion.") The post also says:

- "Our work builds on Balaban's approach in constructive quantum field theory." The link goes to J. Dimock's review "The renormalization group according to Balaban, I. Small fields" (Reviews in Mathematical Physics, 2013).
- The work "includes a proof of the existence of pure Yang-Mills theory," part of the Clay Millennium problem.
- "The existence proof pertains to the simplest grand unified theory that includes the gauge fields and fermions of the Standard Model (as the Standard Model itself cannot be extrapolated to arbitrarily short distances)."
- "Asymptotic freedom is also the key mechanism underlying the existence of these theories as mathematically rigorous objects."
- Dates: Yang-Mills proof September 9, QCD proof September 18, Lean formalization of Yang-Mills existence October 16.
- The physics group (David Gross, with Michael Douglas, Arthur Jaffe, Igor Klebanov and Nikita Nekrasov) will write it up and decide on release.

The committee's statement (October 2026) says the work builds on Wilson's lattice and on the renormalization group, and: "Balaban's ideas were among the important elements that recently enabled OpenAI to follow the theory all the way to infinite distances and prove the existence of its proper continuum limit. But confinement and the mass gap remain very important open challenges." So, in the committee's own words, the mass gap and confinement are still open. They plan to check the definitions and the Lean, release the Lean, and later release the 1147 pages of proofs with their assessment.

Not public: the four-dimensional proof itself, the gauge groups covered, which axioms are proven, the observables, how infinite volume and the fermions are handled, and whether the Lean assumes anything.

## OpenAI's public 2D papers

OpenAI's public repository github.com/openai/math lists, as item 215 of its CONTENTS.md, five preprints on two-dimensional O(n) spin models, dated September 23 to October 5, 2026. These models are the standard 2D cousin of 4D Yang-Mills: asymptotically free, with an expected mass gap.

- O(n) exponential decay (Sept 23): spin correlations decay at every temperature, for n at least 3.
- O(4) sharp mass bounds (Sept 23): a full mass gap at every coupling, of the right size at weak coupling.
- O(3) continuum limit (Oct 4): unique vacuum, positive mass gap, "without selecting subsequences."
- O(3) isolated particle pole (Oct 4).
- O(4) exact mass asymptotics (Oct 5): m(beta) ~ 32 e^{pi/4 - 1/2} sqrt(beta) e^{-pi beta}.

Only the decay paper is formalized in Lean, and the Lean notes say infinite volume and the O(4) gap are not included. None of the five is about gauge theory. The repository has nothing on four-dimensional Yang-Mills.

They are the best public evidence of OpenAI's house method. As I read them, it has three parts:

1. A crude estimate that works at every coupling, with no window to cross. It uses a "stiffness": how hard it is to twist the spins between a box and its boundary, proved for every choice of boundary values. Non-commuting rotations push it down by a fixed amount each time the box grows, at any coupling. Once it is small, correlations decay.
2. An exact block-spin renormalization group, used only at weak coupling. It runs to a fixed final coupling and stops.
3. One finite-box test based on reflection positivity, checked once on one box at a reference lattice, then frozen for all finer lattices.

The paper on sharp bounds says the blocking "can stop at a large H: long-distance decay is supplied by the preliminary argument on the reference lattice."

The 2D papers cite Balaban's work, and Dybalski, Stottmeister and Tanimoto's sigma-model work (arXiv 2403.09800), only as background. They say those results "do not supply the exact iterated O(4) density estimates required here." Their own block kernel is different from Balaban's. So in 2D, "builds on Balaban" means the lineage, not the engine.

One check I did myself. The constant 32 e^{pi/4 - 1/2} is exactly the 1990 physics prediction of Hasenfratz, Maggiore and Niedermayer: m/Lambda_MSbar = sqrt(32/(pi e)) for O(4), times the standard lattice Lambda ratio sqrt(32) e^{pi/4}. My code gets 42.5693... both ways, agreeing to about 2 parts in 10^16. The paper proves the number from the lattice; it does not assume it.

## Other public efforts

Two public projects are working on the same existence problem in the open, both with large language models, both through Balaban's program. Neither one is a guess at OpenAI's method.

- Levent Alpöge and Ethan Sussman, using Claude, publish their manuscripts on GitHub. Alpöge writes in the project README: "At the moment we do (appear to) have a YM4 (i.e. R^4, not just in finite volume) existence argument / slop, but it is extremely long and basically not understandable as is." They are rewriting it slowly, first in three dimensions, to show arguments such as "winning O(4)-invariance via an RP trick." He adds: "we need to not incentivize rushing out 10,000-page slop."
- Martin Peev and Akshunna S. Dogra (MathePhysics), working since August 26, 2026, with Claude and ChatGPT, build renormalized Wilson loops in finite volume. Their README says they are not pursuing infinite volume because of "the lack of a viable route for proving the existence of a mass gap."

Both point the same way as my guess: the natural route to existence is Balaban's lattice method, and the mass gap is where nobody has a road. I searched GitHub, Hacker News, Zenodo and the open web on October 30, 2026 and found no published reconstruction of OpenAI's method.

## My guess, in one paragraph

Start from Wilson's lattice. Run a Balaban-type block-spin renormalization group from a tiny lattice spacing up to a fixed physical length where the coupling is still small, with constants independent of the lattice spacing and the box size. Asymptotic freedom keeps this part under control. Stop there. Get the infinite-volume and continuum limits for smoothed, gauge-invariant quantities from bounds that hold uniformly, with the limit pinned down by a fixed normalization. Prove the axioms that do not need long-distance control (positivity, translations, rotations). Leave the mass gap open, and with it, I would guess, clustering and a unique vacuum. The committee names only confinement and the mass gap as open; the rest is my guess.

If the 4D proof follows the 2D papers, then the missing piece behind "the mass gap remains open" is the 4D version of their all-coupling estimate (part 1 above), not the renormalization group.

I put about 55 to 60% on this picture (it was 50%). About 20% on a version with a continuum cutoff instead of a lattice (it was 25%), and the rest on other routes.

## What "infinite distances" means: my conjecture

The committee writes that Balaban's ideas enabled OpenAI "to follow the theory all the way to infinite distances." In the mathematics this phrase rests on, an infinite-volume limit is a statement about finite boxes: bounds that hold the same way in every box, however large, so that the numbers settle as the box grows. No step of such a proof represents infinity itself. It works on finite maps and shows that they agree.

I put forth the conjecture that this is not a technical habit but a necessity. I take the side of potential infinity, the line Aristotle drew: you can always take one more step, but the completed whole is never held at once. On that side, what OpenAI built, if the committee is right, is a finite map that can be applied to, at best, all conceivable sizes. That is a rule that can always be applied again. It is not infinity.

The standard answer is the axiom of infinity: set theory declares that a set holding every natural number exists, held by its rule rather than by its ends. I know that answer, and I reject the axiom it rests on. It is an assumption, not a result. No one has derived it, and set theory without it is consistent if the usual one is. A rule that never stops being applied is a process, not a finished thing, and the axiom declares that the process counts as finished. Ask for the start of this set and you get a number. Ask for the end, and there is no number to give.

Whatever one decides about numbers, space is not number theory. It is a physical reality. In physical reality, infinity is what it is: not a stand-in, not a formula, not a limit over boxes. A mathematical infinite-volume limit is a statement about finite maps, and calling it "infinite distances" treats the map as the territory. So even on the standard reading, where the axiom is accepted, the proof reaches a mathematical infinity, not the physical one.

The mass gap did not follow from the proof; the committee says so. I do not think that is an accident, and this is my reading of why. A mass gap is a statement about the longest distances: correlations die off at a fixed rate however far apart two points are. That is exactly where an infinite-volume limit is a finite map standing in for infinite space. The proof can show that the map settles. It cannot show that the map is the space. So the one property that depends most on the difference between the two is the one that did not come out. A formula can be made to hold at every size anyone can name. Applying it to physical space, which is not a list of sizes, is a separate step, and that step is where the gap lives.

I have not seen their proof. If it contains a step that works on the infinite object directly, rather than a uniform statement over finite ones, this conjecture is refuted for their proof, and I will say so.

## Why I think so

1. They named Balaban and linked the standard review of his lattice block-spin method. Its main output is a finite-volume partition-function bound that does not depend on the lattice spacing.
2. Balaban never computed observables or took infinite volume. Jaffe and Witten's Clay description names that as the next step, and "follow the theory all the way to infinite distances" reads like it.
3. Jaffe and Witten wrote that a bare compactness argument does not count unless properties of the limit are proven. So I expect a list of axioms that hold.
4. The committee says the mass gap is still open. The 2D papers show that when OpenAI's models have a gap, they say so (the O(4) and O(3) papers prove one). So I read "open" as meaning they have no bound that holds uniformly at long distances, the kind a gap needs. Their "infinite distances" is, I conjecture, a finite map applied to all conceivable sizes, which is not infinity (see the previous section).
5. In 2D, their renormalization group stops at a fixed final coupling, as I guessed for 4D before seeing these papers.

## The formula

Coupling after one block step by a factor L (two loops):

    1/g_{k+1}^2 = 1/g_k^2 - 2 b0 ln L - 2 b1 g_k^2 ln L + (higher order)

    16 pi^2 b0 = (11/3) C_A - (2/3) sum over Weyl fermions of T(R) [- (1/3) sum over complex scalars of T(R)]

For QCD with N_f quarks this is 16 pi^2 b0 = 11 - 2N_f/3 and (16 pi^2)^2 b1 = 102 - 38N_f/3.

Bare coupling at lattice spacing a (the "line of constant physics"):

    1/g_0^2(a) = 2 b0 ln(1/(a Lambda)) + (b1/b0) ln ln(1/(a Lambda)) + constant + (terms that vanish as a -> 0)

In OpenAI's 2D papers this line is not imposed by a formula. It is defined by shooting: pick the bare coupling so the exact block map ends at the fixed final coupling. The first two drift coefficients are derived by computing one partition function two ways. The result has the same two-loop shape as mine (for O(4), N ln L = pi beta - (1/2) ln beta + O(1)).

Effective action after k steps (the shape of Balaban's method; the exact form in OpenAI's proof is my guess):

    S_k(V) = (1/g_k^2) sum over plaquettes Re tr(1 - V_p) + E_k + sum over polymers X of R_k(X, V)

with remainders decaying like exp(-kappa |X|) on small fields. The key estimate I expect, c independent of spacing and volume:

    exp(-c |volume|) <= Z_k / Z_k(free) <= exp(+c |volume|)

What I checked myself, with my own code (all checks pass):

- The block-step formula follows from the two-loop beta function, and the coefficients reproduce the known values (SU(3): 11 and 102).
- The bare-coupling formula is right only with the "+ constant" included.
- Asymptotic freedom is the selection rule OpenAI describes. The Standard Model's hypercharge coupling is not asymptotically free (b = +41/10 in the usual normalization). QCD is asymptotically free for up to 16 quark flavours. The simplest grand unified theory, which I read as SU(5) with three generations of 5-bar plus 10 fermions, is asymptotically free (16 pi^2 b0 = 43/3), and its fermions cancel the gauge anomaly.
- For SU(2), going from g^2 = 1 to g^2 = 18 takes about 13 to 15 doublings of length (perturbative running, so only rough).
- The 2D constant 32 e^{pi/4 - 1/2} matches the 1990 physics prediction, as above.

## Where my first guess was wrong or weak

I wrote a first version on October 29 and a second on October 30. Checking them against OpenAI's own words and the 2D papers:

- I missed the grand unified theory. I treated fermions only as massive quarks. The simplest grand unified theory has chiral fermions, which cannot have a mass without a Higgs field, and whose path-integral weight is not a positive probability. Putting them on a lattice gauge-invariantly is a famous hard problem. This is still the part I trust least, and the 2D methods lean hard on positivity, which chiral fermions lack. My revised guess: uniform bounds on correlation functions, with positivity proven separately.
- I expected a limit along a subsequence. The O(3) paper gets a unique limit by fixing the normalization. I now expect the 4D proof to aim for that too.
- I listed two ways rotation invariance could come back. The O(3) paper uses a third: tilted first blockings giving a rotation by an irrational angle.
- I missed the 2D papers in version 1.0. They were public. I should have looked.
- The bare-coupling formula needed a constant, and my first step counts were rounded up. Both fixed.
- In my own side work, I found that the Tomboulis-style route (comparing a simplified Migdal-Kadanoff flow to the exact theory) cannot be closed by any inequality that ignores the gauge group. OpenAI's 2D estimate does not ignore it (it cannot hold for n = 2), one reason I take it seriously.

## What would confirm or refute this

It would confirm the guess if the released proof:

- uses a Wilson-type lattice and a Balaban-type block-spin renormalization group, with constants uniform in the volume, stopped at a fixed coupling;
- proves its theorem for smoothed, gauge-invariant correlation functions;
- proves positivity, translation invariance and rotation invariance, and does not claim clustering or a unique vacuum for pure Yang-Mills;
- comes with a written Lean scope that leaves out parts of the paper, as the 2D Lean notes do.

It would refute the guess if the proof:

- proves long-distance exponential decay for pure Yang-Mills (the 2D papers show they would claim it if they had it);
- contains no block-spin renormalization group of any kind;
- treats the grand unified theory with Higgs scalars and Yukawa couplings (then my reading of "gauge fields and fermions" is wrong);
- contains a step that acts on the infinite-volume object directly, not as a uniform statement over finite boxes (then my conjecture on infinity is wrong for their proof).

A unique infinite-volume limit is no longer on the refute list.

## Addendum: the standard reading, and the corrections it calls for

No one is likely to engage with the point that the mathematics never deals with infinity, only with a stand-in for it. So I acknowledge how the standard reading will put it: a uniform bound over all finite boxes is a proof of the infinite-volume limit, and on that reading OpenAI did follow the theory all the way to infinite distances. Taking the standard reading on its own terms, version 1.1 needed these corrections, which are made above:

- The committee says the mass gap and confinement are open. It does not say clustering or a unique vacuum are open. Version 1.1 listed those as open as if the committee had; that is now marked as my guess.
- "Stop there" in my one-paragraph guess refers to the renormalization group stopping at a fixed physical length. It does not mean the proof stops short of infinite volume. In the standard reading the committee says they have the infinite-volume limit, and my guess already took that limit through uniform bounds.
- In "Why I think so," point 4 read "open" as "the 4D long-distance control is not there." The narrower statement is that they lack a bound uniform in lattice spacing and volume at long distances, which is what a gap needs, while having the infinite-volume limit.
- The committee's own words on fermions: the proof is of "the existence of quantum Yang-Mills theory, including coupling to fermions," and they describe SU(3) Yang-Mills coupled to quarks as QCD.

## Sources

- OpenAI, "Working with academic communities to build scientific understanding," October 26, 2026, https://openai.com/index/building-scientific-understanding-with-academic-communities/
- Statement by the shepherding committee (Douglas, Gross (chair), Jaffe, Klebanov, Nekrasov), October 2026, https://kitp.ucsb.edu/sites/default/files/YM_working_group.pdf
- OpenAI, github.com/openai/math, CONTENTS.md item 215, "Canonical O(3) continuum limit and exact O(4) mass asymptotics," with these files:
  - https://github.com/openai/math/tree/main/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026
  - https://github.com/openai/math/tree/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026
  - https://github.com/openai/math/tree/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026
  - https://github.com/openai/math/tree/main/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026
  - https://github.com/openai/math/tree/main/preprints/Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026
  - https://github.com/openai/math/blob/main/lean/docs/215.md (Lean scope)
- P. Hasenfratz, M. Maggiore and F. Niedermayer, "The exact mass gap of the O(3) and O(4) non-linear sigma models," Physics Letters B 245 (1990) 522; P. Hasenfratz and F. Niedermayer, Physics Letters B 245 (1990) 529
- J. Dimock, "The renormalization group according to Balaban," I-III, arXiv 1108.1335, 1212.5562, 1304.0705
- W. Dybalski, A. Stottmeister and Y. Tanimoto, "The Balaban variational problem in the non-linear sigma model," arXiv 2403.09800
- M. Douglas, "The Yang-Mills Millennium problem," Nature Reviews Physics 8 (2026) 86-97, doi 10.1038/s42254-025-00909-2
- E. Tomboulis, arXiv 0707.2179; T. Ito and E. Seiler, arXiv 0711.4930 and 0901.4246
- L. Alpöge and E. Sussman, Yang-Mills LLM experiment, https://github.com/ethanwsussman/Yang--Mills-LLM-experiment (README, read October 30, 2026)
- M. Peev and A. S. Dogra (MathePhysics), Wilson loops through the renormalisation group, https://github.com/MathePhysics/4D_Wilson_Loop_RG
- A. Jaffe and E. Witten, "Quantum Yang-Mills Theory," Clay Mathematics Institute problem description

This is a reconstruction from public information, not OpenAI's work. Only the released proof settles any of this.
