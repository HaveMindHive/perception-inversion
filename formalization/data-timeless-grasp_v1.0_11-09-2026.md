# Timeless grasp vs the film: published data against the Round 11 theory

Theory (tUrUq, Round 11, THEORY): perception happens timelessly; time is the cost of perception in the physical. "i know instantly after one note 'this is bach'". The eureka moment grasps an entire structure at once. "the film must play... or is it?"

Files: pre-registration `data-timeless-grasp-prereg_v1.0_11-09-2026.txt` (written before any number was pulled), script `data-timeless-grasp_v1.0_11-09-2026.py` (asserts, runs clean), log `data-timeless-grasp-run_v1.0_11-09-2026.log`.

## 0. Up front

The two shapes from the model:
- STEP (film): grasp built frame by frame, time grows with content.
- TURN (eureka): whole structure at once, time does not grow with content.

| Test | What the published numbers do | Leans | Strength |
|---|---|---|---|
| T1 jump vs ramp | Neural marker sits in the last 3.0% of the solve window, only for insight solutions. Warmth data mixed. | TURN | moderate |
| T2 minimal input | Most of the full-length grasp is already present at 67 to 400 ms. Below about 100 ms, accuracy still rises with input length. | TURN at 200 to 400 ms; STEP at 100 ms and below | strong at 200 to 400 ms |
| T3 time vs content (the discriminator) | Doubling the scenes changes median time by 1 ms. Clutter does not predict time. Asking for a finer category adds 16 ms. | TURN for amount of content; STEP for depth of category, though the size is small | strong for amount; weak against for depth |

Both shapes show up, and they split along one line. How long the input lasts acts like a step: the 13 to 80 ms and 100 to 200 ms ranges cost accuracy. How much is in the scene acts like a turn: two scenes take the same time as one. This matches his phrase "time is always the cost of perception in the physical": the cost follows the input, and the grasp does not follow the content. Every measured grasp still takes a finite time (about 150 ms or more). The theory has not yet put its own number on the size of the physical cost. So these finite times do not count for or against "timeless". That is a gap inside the theory, not a verdict on it.

## 1. Pre-registered measures (copied from the pre-registration)

- T1: J = (warmth rise in the final interval) / (total warmth rise). Leans TURN if insight J ≥ 0.5 and non-insight J is clearly lower. A neural marker that comes a few hundred ms before insight solutions only also counts toward TURN.
- T2: r = (accuracy at shortest - chance) / (accuracy at longest - chance). TURN if r ≥ 0.5 at ≤ 400 ms; STEP if r < 0.25; anything between is MIXED.
- T3: relative slope = slope × complexity range / mean time. TURN if < 0.10; STEP if > 0.30; anything between is MIXED. Wolfe's visual-search slopes are shown next to these only as a reference shape, not as a verdict.

## 2. Results (all numbers from the script run)

### T1 Insight: jump or ramp
- **Metcalfe & Wiebe 1987** (Mem Cognit 15:238). The interval-by-interval warmth ratings are NOT ACCESSED (paywalled), so J cannot be computed. The published summary says, in words: for incremental problems, warmth rose gradually before solution; for insight problems it "did not increase much" before solution. That points toward TURN, but it is qualitative only.
- **Hedne, Norman & Metcalfe 2016** (magic tricks, PMC5005374):
  - Differential warmth: insight 2.92 (SD 23.26) vs non-insight 0.30 (SD 19.52). Computed d = 0.122.
  - Angular warmth: 0.41 (SD 2.60) vs -0.004 (SD 0.29). Computed d = 0.224.
  - In this data set, insight and non-insight solutions look about the same. Neither shape separates out.
- **Jung-Beeman et al. 2004** (PLoS Biol 2:e97):
  - A gamma-band burst over the right anterior temporal area starts about 0.3 s before insight responses.
  - Alpha activity runs from about 1.4 s to 0.4 s before the response.
  - Against a mean solve time of 9.94 s, the 0.3 s lead is 0.0302 of the window (the final 3.0%). The marker is specific to insight.
  - Total solve time does not separate the two types: 10.25 vs 11.28 s (Exp 1) and 9.94 vs 9.25 s (Exp 2). The search before the insight takes ordinary time; the arrival itself is the brief part.

### T2 Recognition from minimal input
| Source | Shortest input | r | Leans |
|---|---|---|---|
| Schellenberg, Iverson & McKinnon 1999 (5 songs, 5-way match; chance mean 1, full mean 5 at 20 s) | 200 ms (mean 3.45) | 0.6125 | TURN |
| same | 100 ms (mean 1.70) | 0.1750 | STEP |
| McKellar & Cohen 2015, replication of Krumhansl 2010 (titles, 400 ms vs 15 s: 33.24% vs 72.94%) | 400 ms | 0.4557 | MIXED |
| same (artists, 29.51% vs 57.25%) | 400 ms | 0.5155 | TURN |
| Greene & Oliva 2009 (gist, 2AFC, 75% threshold 19 to 67 ms) | ≤ 67 ms | ≥ 0.5 (lower bound) | TURN |

Not computable, with raw numbers kept:
- **Krumhansl 2010:** about 25% artist and title correct at 400 ms. The long-clip baseline was not accessed.
- **Gjerdingen & Perrott 2008:** genre labels for 250 ms clips agreed with labels for 3 s clips in 44% of cases. The number of labels (chance level) was not verified.
- **Bigand et al. 2005:**
  - Highly moving and weakly moving excerpts were already distinguished significantly by 250 ms, with no effect of style or expertise.
  - The emotional MDS structure "did not apparently differ" between 1 s and 25 s excerpts. No correlation coefficient is printed.
  - In 12 of the excerpts, the first second held only a single chord or interval (9 excerpts) or a single tone (3 excerpts). This is the published case closest to "one note: this is bach".
- **Potter et al. 2014:** d' at 13 ms per picture was above zero in every group. d' values derived as t × SEM:
  - Exp 1: 0.721 (name before), 1.099 (name after).
  - Exp 2: 0.499 (before), 0.439 (after).
  - Grand mean: d' 1.33 with 6 pictures vs 1.06 with 12.
  - Detection improved from 13 to 80 ms (the paper's own statement).
  - Note: Exp 1, name after, 27 ms derives to 0.683, which is lower than the 13 ms value. The paper's t and SEM are reproduced as printed.
- **Thorpe, Fize & Marlot 1996:** images flashed for 20 ms; frontal ERP difference between go and no-go trials from about 150 ms. SECONDARY figures (search snippet, not checked in full text): 94% correct, median RT 445 ms.
- **Potter 1976:** NOT ACCESSED.

### T3 Does time-to-grasp grow with the content grasped?
- **Rousselet, Fabre-Thorpe & Thorpe 2002** (Nat Neurosci 5:629). Abstract, verified: subjects were "as fast at responding to two simultaneously presented natural images as they were to a single one". SECONDARY numbers (search snippet; the full text was not opened):
  - Median RT 390 ms vs 391 ms, so the slope is 1 ms per extra scene and the relative slope is 0.0026. **TURN, strong.**
  - Accuracy 90.4% vs 86.7%, so doubling the content costs some accuracy, not time.
- **Fabre-Thorpe et al. 2001** (J Cogn Neurosci 13:171), abstract: three weeks of training did not speed categorization, and novel scenes were as fast as familiar ones. Qualitative: familiarity did not change the speed.
- **Groen et al. 2013** (PMC6618700):
  - Scene clutter (spatial coherence) did not correlate with RT.
  - Ambiguous scenes took 571 ms vs 520 ms for consistently rated ones: +51 ms, relative 0.093. Ambiguity is not complexity; it is listed here only for completeness.
- **Greene & Oliva 2009**, Table 2:
  - Global properties (naturalness 19 ms up to openness 47 ms) average 33.86 ms. Basic-level categories (forest 30 ms up to river 67 ms) average 50.14 ms.
  - The difference is 16.29 ms, relative 0.388. **STEP by the pre-registered rule.** The variable here is how fine a category is asked for, not how much is in the scene, and the absolute size is small (16 ms).
- **Insight latency vs problem complexity:** no published number found. NOT ACCESSED.
- **Reference shape, Wolfe 1998** (2,500 search experiments): target-present slopes have mean 14.6, median 8.4 and 90th percentile 37.0 ms/item; serial-type searches run 20 to 30 ms/item. So per-item step costs do exist in item-by-item search. Grasping a whole scene's category (Rousselet) does not show them.

## 3. What is now pinned to numbers
- One extra full natural scene adds 1 ms to the median response (390 to 391 ms). Item-by-item search adds 20 to 30 ms per item. The scene numbers sit on the TURN side, the search numbers on the STEP side.
- The insight marker comes in the final 3.0% of the solve window (0.3 of 9.94 s), and only for insight solutions.
- Song identity: 61% of the full-length grasp is present at 200 ms, but only 17.5% at 100 ms. The step lives in the input below about 200 ms.

## 4. What stays open
- **Whether the grasp itself is timeless.** Every number here includes the physical cost (input plus response), and the theory has not stated how big that cost should be. A pre-stated magnitude would turn the finite latencies into a test.
- **Warmth-rating shape.** The 1987 interval numbers were not accessed, and the 2016 magic-trick data show only small differences (d 0.12 and 0.22).
- **Insight latency vs problem complexity.** No published data were found. This is the cleanest version of the discriminator that is still missing.
- **Source checking.** The Rousselet 2002 RTs and the Thorpe 1996 behavioral numbers are SECONDARY and should be checked against the full texts.

## 5. In his terms, for a v6 doc
The data split the way his words do. The film plays for the input: shorter slices cost accuracy up to about 200 ms. The grasp does not play like a film: two whole scenes take the same 390 ms as one, clutter does not slow it, and the insight arrives in the last 3% of the search window as a single burst. "Time is the cost of perception in the physical" fits the input side. "Perception happens timelessly" is the THEORY's position on the grasp side. The data show that the grasp time does not grow with content; they do not yet reach zero, because the theory has not yet named the size of its cost.

## Sources
- [Schellenberg et al. 1999 PDF](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/SchellenbergPB%26R1999.pdf)
- [McKellar & Cohen 2015 (Krumhansl replication)](https://jcaa.caa-aca.ca/index.php/jcaa/article/view/2810)
- [Greene & Oliva 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2742770)
- [Potter et al. 2014](https://puredhamma.net/wp-content/uploads/Detecting-Meaning-in-Rapid-Pictures-Potter-2014.pdf)
- [Bigand et al. 2005](https://lead.ube.fr/wp-content/uploads/2023/09/000135-the-time-course-of-emotional-responses-to-music.pdf)
- [Jung-Beeman et al. 2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC387268/)
- [Hedne et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5005374/)
- [Groen et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618700)
- [Wolfe 1998](https://www.cns.nyu.edu/~david/courses/perceptionLab/Readings/Wolfe1998.pdf)
- Rousselet et al. 2002 and Fabre-Thorpe et al. 2001: PubMed abstracts 12032544 and 11244543
- [Gjerdingen & Perrott 2008 (record)](https://bibbase.org/network/publication/gjerdingen-perrott-scanningthedialtherapidrecognitionofmusicgenres-2008)
- [Thorpe et al. 1996](https://www.nature.com/articles/381520a0)
