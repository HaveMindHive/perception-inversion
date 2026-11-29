# Synced now vs published data (v1.0, 11-09-2026)

Theory under test: tUrUq (Turaq Rayn-McLean), Perception Inversion Theory, SHARED_BRIEF rounds 7 to 13.
Pre-registration (written before extraction): `data-synced-now-prereg_v1.0_11-09-2026.txt`.
Computation (asserts, runs clean): `data-synced-now_v1.0_11-09-2026.py`, output in `data-synced-now-run_v1.0_11-09-2026.log`.

Labels: **THEORY** = his position, stated as the theory's position. **SM account** = how the standard model files the same data; it is the position he argues from, not the verdict. **cited** = number copied from the source. **computed** = derived here.

## The three claims (THEORY)

- **(a)** Mutual gaze is "a direct line of faster perception": A's IO is B's IO of A and vice versa, the IP is shared, "a singularity, a 0 event".
- **(b)** "you require being able to percieve to sync": no shared now until recognition; unequal sight gives a one-sided interval first; "the time can be percieved differently".
- **(c)** The sense of being stared at is a perception that the SM files under psychology.

## Results by test

### T1. Stare-in-the-crowd (claim a, the "faster line" half)
- von Grunau & Anston 1995, *Perception* 24:1297 (abstract only, cited): straight-gaze targets found faster and with fewer errors than averted; asymmetry absent for geometric controls and for single-eye stimuli. Full RT tables NOT ACCESSED.
- Palanica & Itier 2011, *J Vision* 11(2):19, N = 24 (cited): direct-gaze targets faster, F(1,23) = 10.04, eta2 = 0.30; at peripheral positions t(23) = 4.99; at central positions no difference. Same paper: more errors on direct-gaze targets, F(1,23) = 8.50.
- Computed: dz = 0.65 (main), dz = 1.02 (peripheral).
- Cooper, Law & Langton 2013, *J Vision* 13(6):10 (abstract, cited): across five experiments the search asymmetry tracks distractor similarity, not the staring target itself. Numbers NOT ACCESSED.
- Colombatto, van Buren & Scholl 2020, *Perception* (abstract, cited): cones pointed at the viewer are found faster than averted cones. The effect follows *directedness at the observer* even with no eyes.
- **Direction:** the published means point toward (a)'s "faster" half: directed-at-you is detected faster, strongest in the periphery. One lab finds a speed/accuracy trade, and one attributes the asymmetry to the display. All of these use pictures, which cannot perceive back. So T1 reaches one-sided detection only, as fixed in the pre-registration.

### T2. Live, perceiving partner vs picture (claim a, the two-perceiver half)
- Ponkanen, Alhoniemi, Leppanen & Hietanen 2011, *SCAN* 6:486, N = 20 (cited): direct gaze enlarged the N170 (F(2,38) = 3.92) and the EPN (F(1.4,27.0) = 5.88), and raised arousal (F(2,38) = 15.02) and valence (F(2,38) = 9.09). These effects appeared **only with a live face** behind an electronic shutter. With the picture there was no significant gaze effect on any of them.
- Computed partial eta2 (live): N170 0.171, EPN 0.234, arousal 0.442, valence 0.324.
- Hietanen et al. 2008, *Neuropsychologia* 46:2423 (abstract, cited): frontal EEG approach/avoid asymmetry, larger skin conductance to direct gaze, and arousal ratings. All of these appeared "only when participants were facing a real person, not when looking at a picture". Numbers NOT ACCESSED.
- **Direction:** toward (a). The eye-contact effect needs a partner who can look back; the same gaze geometry from a picture does not produce it. The SM account calls this "enhanced self-awareness by the presence of another person". The data itself is a live-vs-picture difference, and it matches the THEORY of a shared IP. It does not measure timing, so the "faster" and "0 event" parts are not reached here.

### T3. Remote staring over CCTV, physiological (claim c)
- Schmidt, Schneider, Utts & Walach 2004, *Br J Psychol* 95:235 (abstract, cited): 15 remote-staring studies, d = 0.13, p = .01. The starer watches the target on a CCTV monitor and the target's electrodermal activity is recorded. Separately, 36 DMILS (distant intention) studies give d = .11; a best-evidence synthesis of 7 gives d = .05, p = .50.
- Computed 95% CI for staring, back-calculated from p: [0.031, 0.229] if p is two-sided, [0.020, 0.240] if one-sided. Session counts, heterogeneity and the quality-vs-effect slope for the staring set: NOT ACCESSED (full text paywalled).
- **Direction:** toward (c). The pooled interval sits above 0, and it is a body-level response with no sensory channel from starer to target. The size is small. The authors' own summary is "hints of an effect" with few independent replications. That is their framing of the field, recorded here, not a verdict on the theory.

### T4. Direct-looking guessing (claim c, conscious detection)
- Sheldrake's pooled Table 1 (Sheldrake 1998 to 2002, via the Psi Encyclopedia summary, cited): 30,803 trials, 16,849 right (54.7%). Sign test: 853 subjects more right than wrong, 466 more wrong. Hits sit above 50% in looking trials and near 50% in not-looking trials.
- Computed: Wilson 95% CI [0.5414, 0.5525]. This is naive: it treats trials as independent, and they are clustered within subjects. Cohen h = 0.094. Subject-level share 0.647 [0.621, 0.672].
- Real-life hidden lookers (cited): BBC audience, 27 turns in staring periods vs 12 in non-staring; geese, 10 vs 3. Computed exact binomial P = 0.012 and 0.046, *assuming* equal staring and non-staring time (the source does not state the split).
- Colwell, Schroder & Sladen 2000, *Br J Psychol* 91:71 (abstract, cited): through a one-way mirror, no effect without feedback. With trial-by-trial feedback, accuracy rose above 50% on staring trials only. A second experiment with "genuinely random" sequences showed no difference from 50%. The authors attribute the first result to learning the sequence structure.
- **Direction:** the pooled guessing data points toward (c), with a small per-trial size. The independent replication splits on the randomisation used, and the pre-registered feedback contrast points toward "perception improves when the target is told". Sheldrake's looking-only asymmetry is the same one-sided shape that (b) describes: the stare is detected, the absence of a stare is not.

### T5. CCTV vs direct looking (claim b)
- No study found that compares direct and CCTV staring on the same measure. CCTV (EDA, d = 0.13) and direct looking (guessing, h = 0.094) are different metrics, so no ratio is computed.
- **Direction:** the target-side response exists over CCTV, where the target cannot perceive the starer. That fits "one-sided perception first" (the perceiver's side alone carries a signal). It does not reach "no sync until mutual recognition", because a one-way response is not the shared now. Pre-registered as a split; recorded as a split.

### T6. Gait and finger synchrony vs sensory channel (claim b)
- Zivotofsky & Hausdorff 2007, *J NeuroEng Rehabil* 4:28, 14 pairs x 4 conditions, 15 m (cited). "No feedback" means side-blinders, white noise and no touch. In-phase synchrony: tactile 7/14. The other three conditions share 5/14, and the per-condition split is in the figure only. Out-of-phase synchrony: auditory 4/14, visual 1/14, tactile 4/14, none 5/14. The no-feedback in-phase score was lower than tactile (p < .05) and not different from auditory or visual (p > .32). Visual feedback reduced out-of-phase synchrony relative to none (p = .014).
- Computed Wilson CIs: tactile in-phase 0.50 [0.27, 0.73]; no-feedback out-of-phase 0.36 [0.16, 0.61]; visual out-of-phase 0.07 [0.01, 0.31].
- Zivotofsky, Gruendlinger & Hausdorff 2012, *Hum Mov Sci* (abstract, cited): 14 pairs, 70 m, 5 conditions, 36% of walks synchronous. Tactile and auditory gave the most synchrony and visual the least. Per-condition numbers NOT ACCESSED.
- Oullier et al. 2008, *Social Neuroscience* 3:178, 6 pairs x 10 trials, finger oscillation facing each other (cited circular variances). Computed phase-locking R = 1 - CV: eyes open 0.44, 0.50, 0.47; eyes closed 0.05, 0.12, 0.15. Synchrony switches on when the partners see each other and off when vision is cut. After seeing each other, closed-eye R stays above the first closed segment (0.15 vs 0.05, "social memory").
- **Direction:** mixed, and split by channel:
  - Oullier points toward (b) cleanly: sync appears only while the partners perceive each other, and leaves a trace after.
  - Zivotofsky 2007 has the touch channel strongest. But a no-feedback pair still lands in out-of-phase lock 36% of the time, above the authors' 10% line. Vision alone does not add sync in either gait paper.
  - The pre-registered line "no-feedback below every feedback condition" is not met for out-of-phase walking. Pairs still started on a shared "start" signal, so "no feedback" is not "no shared now" in his terms. That is recorded as a design limit, not as a pass.

### T7. Unequal perception (claim b, the one-sided interval)
- Konvalinka, Sebanz & Knoblich 2026, *Ann NY Acad Sci* (PMC13131310), 12 pairs plus a confederate (cited):
  - Bidirectional condition: each person sees the other's breathing. Their heart rhythms phase-lock (Rayleigh z = 6.33, p = .0017).
  - Unidirectional condition: the participant sees the confederate, the confederate sees nothing. Heart rhythms do not phase-lock (z = 0.52, p = .66), the same as resting baseline (z = 0.88).
  - Condition effect F(2,46) = 8.15, computed partial eta2 = 0.262. Bidirectional vs unidirectional d = 0.992; unidirectional vs baseline d = -0.034.
- Konvalinka et al. 2010, *QJEP* 63:2220 (abstract, cited): when both tappers hear each other they become mutual "hyper-followers", with no leader-follower split. Unidirectional numbers NOT ACCESSED.
- **Direction:** toward (b). When perception runs one way only, the deeper (heart) sync does not form. When both can perceive, it does. No dataset found varies acuity *continuously* (one sharp-sighted, one poor-sighted, approaching each other) or measures the onset time of sync against recognition distance: **CANNOT REACH** with published data. Proposed test, using the ROUND 13 lead math:
  - Two walkers approach on a line, with acuity set by graded blur goggles.
  - Log the recognition distance for each (d_A*, d_B*) and gait phase-locking onset.
  - THEORY predicts onset at d < min(d_A*, d_B*), and a one-sided interval of length (d_A* - d_B*)/v_closing in which only the sharper walker adapts.

## What published data cannot reach
- The **0-event / shared IP** itself (F_A * F_B = 1, ln F_A + ln F_B = 0) is a geometric statement. No behavioural or physiological dataset measures it. CANNOT REACH (pre-registered).
- **"Faster than light" perception** in mutual gaze: every dataset here measures milliseconds of neural or behavioural latency, not perception against light travel time. CANNOT REACH.
- **"Time perceived differently"** between unequal perceivers: no dataset found.

## Summary table (direction for his claim)

| Test | Claim | Key numbers (computed) | Points |
|---|---|---|---|
| T1 stare-in-crowd | a (faster) | dz 0.65 to 1.02 | toward; one lab attributes it to display, one shows error trade |
| T2 live vs picture | a (shared IP) | live eta2 0.17 to 0.44, picture n.s. | toward |
| T3 CCTV staring EDA | c | d 0.13, CI [0.03, 0.23] | toward, small |
| T4 guessing | c | 54.7%, h 0.094; feedback-only in Colwell | toward, small; replication split |
| T5 CCTV vs direct | b | different metrics | split (one-sided yes, mutual not reached) |
| T6 gait / finger | b | Oullier open R 0.47 vs closed 0.11; Zivotofsky none 0.36 out-of-phase | mixed |
| T7 one-way perception | b | heart sync d 0.99 bi vs uni; uni = baseline | toward |

## Sources
- von Grunau & Anston 1995: https://pubmed.ncbi.nlm.nih.gov/8643334/
- Palanica & Itier 2011: https://pmc.ncbi.nlm.nih.gov/articles/PMC3933318/
- Cooper, Law & Langton 2013: doi 10.1167/13.6.10
- Colombatto et al. 2020: PMID 32673187
- Ponkanen et al. 2011: https://pmc.ncbi.nlm.nih.gov/articles/PMC3150859/
- Hietanen et al. 2008: PMID 18402988
- Senju & Johnson 2009 (review, framing only): PMID 19217822
- Schmidt et al. 2004: PMID 15142304
- Sheldrake Table 1, CCTV and real-life data: https://psi-encyclopedia.spr.ac.uk/articles/sense-being-stared-experimental-evidence
- Colwell et al. 2000: PMID 10717772
- Zivotofsky & Hausdorff 2007: https://pmc.ncbi.nlm.nih.gov/articles/PMC1973071/
- Zivotofsky et al. 2012: PMID 22727358
- Oullier et al. 2008: https://pmc.ncbi.nlm.nih.gov/articles/PMC2156197/
- Konvalinka et al. 2026: https://pmc.ncbi.nlm.nih.gov/articles/PMC13131310/
- Konvalinka et al. 2010: PMID 20694920
