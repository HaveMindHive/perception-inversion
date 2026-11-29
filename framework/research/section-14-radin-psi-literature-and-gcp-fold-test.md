# Dean Radin / Parapsychology Literature Pull + Epoch Fold Test Against Real GCP Data

**Scope note:** the literature survey below is raw material from outside sources, gathered for
reference — not a claim that it carries equal standing to the Epoch fold framework, and not an
endorsement of psi as established. Where a result has a published independent critique or
reanalysis, that critique is cited alongside it, not omitted. The second half of this document is
our own new empirical work (10-01-2026): a pre-registered test of the Epoch fold time-wave against
real, downloaded Global Consciousness Project raw data — distinct from anything Radin or Nelson
has published, and reported honestly including the null result.

---

## 1. The RNG / psychokinesis meta-analyses

**Radin & Nelson (1989), *Foundations of Physics* — "Evidence for consciousness-related anomalies
in random physical systems."** The founding meta-analysis: 597 experimental sessions + 235 control
sessions from 68 different investigators, 1959–1987, testing whether human intention shifts the
output of true-random (and pseudorandom) hardware generators. The headline combined significance is
often quoted as astronomical (~10^35:1), but the *effect size in practical terms is tiny* — the
combined, quality-weighted shift in RNG output is on the order of 50.02% vs. the 50.00% chance
expectation. That gap between "astronomically significant p-value" and "nearly imperceptible effect
size" is a direct function of the enormous N, the same trap flagged earlier in this session's work
on the atomic-constant papers (huge sample size manufactures significance from a trivial effect).
Published critiques exist specifically targeting the combination method: at least one recombination
of the same underlying data yields a non-significant result, meaning the "significance" is sensitive
to analytic choices made after the data existed.

**Bösch, Steinkamp & Boller (2006), *Psychological Bulletin* — "Examining Psychokinesis: The
Interaction of Human Intention With Random Number Generators — A Meta-Analysis."** An independent
(non-Radin) meta-analysis of 380 studies. Found a very small overall positive effect, but — critically
— detected a strong correlation between effect size and study quality/sample size consistent with
**publication bias and small-study effects**, and concluded the evidence does not support a genuine
causal effect of intention on RNGs once that bias is accounted for. This is the standard skeptical
counter-citation to Radin & Nelson 1989 and should be cited alongside it, not instead of it.

## 2. Presentiment (pre-stimulus physiological response)

**Mossbridge, Tressoldi & Utts (2012), *Frontiers in Psychology* 3:390, doi:10.3389/fpsyg.2012.00390
— "Predictive Physiological Anticipation Preceding Seemingly Unpredictable Stimuli: A Meta-Analysis."**
(Note: this specific meta-analysis is Mossbridge/Tressoldi/Utts, not Radin directly — it meta-analyzes
the experimental paradigm Radin originated in 1997.) 26 reports, 1978–2010: physiological measures
(skin conductance, heart rate, EEG, pupil dilation) taken in the seconds *before* a randomly-ordered
emotional vs. neutral stimulus is shown, testing whether the pre-stimulus signal already differs by
what's about to be shown. Combined effect size ES=0.21, p<2.7×10⁻¹². A 2018 update (Duggan &
Tressoldi, *F1000Research*) using an expanded dataset reports the effect holds up under updated
methods. Open, debated question in the literature: whether this reflects a genuine anticipatory
signal or a subtle confound in stimulus-randomization/expectation effects — several published critical
commentaries (not deep-dived here) argue for the latter.

## 3. The double-slit "observer consciousness" experiments

Radin has published a series of experiments claiming focused attention/intention measurably affects
double-slit interference-pattern visibility (an "observer effect" framed as evidence mind affects
quantum-scale physical process). ~80GB of raw data + MATLAB analysis code are public on OSF
(osf.io/ywktp). **This is the one place in Radin's published body of work with an existing,
specific, published independent reanalysis of his own raw data**: a PLOS ONE paper ("Independent
re-analysis of alleged mind-matter interaction in double-slit experimental data") and a related
PMC-indexed paper ("False-Positive Effect in the Radin Double-Slit Experiment on Observer
Consciousness as Determined With the Advanced Meta-Experimental Protocol") both reran his own public
data and concluded the originally reported effect is a methodological artifact — a false positive
from how trials were binned/segmented, not evidence of the claimed mechanism. Any future Epoch work
touching this dataset needs to engage with why that reanalysis found an artifact, not just rerun past
it.

## 4. Global Consciousness Project (Radin & Nelson, ongoing since 1998)

~70 hardware RNGs worldwide, each producing one 200-bit-sum trial per second, continuously archived
and **fully public** (web export tool, no permission needed, at global-mind.org). Their own published
method: a single aggregate statistic (Stouffer Z across the egg network) computed during
pre-registered windows around globally significant news events, looking for a network-wide variance
spike correlated with large-scale shared attention/emotion. This is the one dataset in Radin's orbit
genuinely suited to being re-read through a structural lens his own method has never applied — see
§5.

## 5. New work (10-01-2026): pre-registered Epoch fold test against real GCP data

**Hypothesis tested (stated before any data was examined):** raw GCP trial deviations
d(t) = trial_value(t) − 100 correlate with the Epoch fold time-wave
Ψ(t) = sin(2πt/7) + sin(2πt/13) + sin(2πt/19), where t = the trial's absolute Unix timestamp. This is
a different question than anything GCP's own published method asks — it has nothing to do with named
"global events," and tests for an always-on structural signature in the raw RNG streams themselves.

**Decision rule (set in advance, before computing anything):** given the huge sample sizes involved,
p-values alone would be trivially "significant" for a meaningless effect. Primary criterion: treat
|r| > 0.01 as a candidate real signal worth a second look; anything smaller is reported as a clean
null regardless of p-value.

**Data:** two full days of real, downloaded raw GCP trial data, pulled directly from the project's
own public CGI export endpoint (`global-mind.org/cgi-bin/eggdatareq.py`):

| Day | Eggs reporting | (egg, second) observations | Pearson r (deviation vs Ψ(t)) | p-value | Verdict |
|---|---|---|---|---|---|
| 2015-01-01 | 41 | 3,292,812 | −0.000318 | 0.564 | NULL |
| 2010-06-15 (replication) | 61 | 5,165,252 | −0.000109 | 0.805 | NULL |

Both days' raw trial statistics matched the theoretical null exactly (mean deviation ≈ 0, std ≈
7.07 = √(200×0.25)), confirming the data pull and parsing are correct — this is not a null from a
broken pipeline, it's a clean negative result on a working one.

**Honest read:** no evidence of fold time-wave structure in raw GCP trial streams, replicated across
two independent days eleven years apart. This doesn't touch GCP's own event-based claim (untested
here) and doesn't rule out a fold signature that's event-coupled rather than always-on — that would
be a different, specific next test, not a variant run after seeing this result.

**Possible next tests (none of these were tried after seeing the null above — listed as candidates
for a separate, freshly pre-registered run):**
- Restrict to known, already-published GCP "flagged event" windows (e.g. a well-documented date) and
  test the same Ψ(t) correlation only within those windows, since the fold claim could plausibly be
  event-coupled rather than universal.
- Test relative within-day position (seconds since local midnight) instead of absolute Unix time, in
  case the relevant fold phase is tied to a diurnal/local reference rather than the Unix epoch
  origin.
- Per-egg analysis instead of pooled, in case a geographic/device-specific effect is being washed out
  by averaging across the whole network.

## 6. Follow-up (same day, 10-01-2026): a phase-independent test, the single most-cited event day, and two real compression codecs

The linear-correlation test above has a real blind spot: it assumes one fixed, in-phase template.
The fold is explicitly described as counter-rotating (r7 backward, r13 forward, r19 fast) — a linear
correlation against one aligned sine-sum could miss real phase-shifted periodic structure entirely.
Three follow-up tests, each a differently-shaped instrument, each pre-registered before computing:

**6a. Spectral/periodogram test (phase-independent).** Tests for excess power at periods of exactly
7, 13, and 19 seconds in the network-averaged deviation signal, regardless of phase — this is the
correct tool for a claim about rotation/periodicity rather than fixed linear alignment. Also added a
third day: **2001-09-11, the single most-cited high-variance day in the entire GCP literature**, as
the sharpest possible test case. Decision rule: Bonferroni-corrected across 3 periods × 3 days,
α=0.01 → per-test threshold p<0.00111.

| Day | Period 7s | Period 13s | Period 19s |
|---|---|---|---|
| 2015-01-01 | p=0.0081 | p=0.90 | p=0.57 |
| 2010-06-15 | p=0.53 | p=0.59 | p=0.21 |
| 2001-09-11 | p=0.14 | p=0.97 | p=0.15 |

All 9 null against threshold. The closest value (period-7, 2015-01-01, p=0.0081) is exactly what 1-in-9
bins is expected to show by chance under the null — not a near-hit, the generic signature of scanning
multiple bins. Script: `calculations/gcp_fold_spectral_test_v1.0_10-01-2026.py`.

**6b/6c. Compression-as-structure-detector, two real codecs.** Idea: a general-purpose compressor is
a much broader net than a correlation or periodogram — it can in principle exploit *any* learnable
sequential dependency, linear or not. Test: does either codec compress the **real temporal order** of
a day's trial bytes smaller than the **identical values shuffled** (same byte-value distribution,
only sequence order differs)? Decision rule set in advance: gap (shuffled_ratio − real_ratio) > 0.005,
consistent in direction across all three days, counts as a candidate signal.

Tried PMQC's `epoch_encode` (`~/HaveMindHive/pmqc/storage/EPOCH_STORAGE_v7.0_REFERENCE_02-12-2026.py`)
first, then the actual production Lattice WiFi codec (`ljfold`/`ljunfold` CLI,
`~/HaveMindHive/Lattice-factory/`), both round-trip-verified byte-exact on every run:

| Day | PMQC epoch_encode gap | Lattice (ljfold) gap |
|---|---|---|
| 2015-01-01 | +0.00004 | +0.00006 |
| 2010-06-15 | −0.00000 | −0.00001 |
| 2001-09-11 | +0.00002 | +0.00002 |

All noise-level, nowhere near the 0.005 threshold — real order and shuffled order compress
identically. Side-note, unrelated to the fold question: Lattice compresses this specific data type
*worse* than plain gzip (0.814 vs 0.660 ratio) — it's tuned for structured text/JSON messages, not
raw near-Gaussian numeric byte streams, a fair domain-mismatch, not a knock on the codec generally.
Scripts: `calculations/gcp_lattice_wifi_compression_test_v1.0_10-01-2026.py` (Lattice version; the
PMQC version used the same logic against `epoch_encode` and wasn't separately checked in, since the
production Lattice codec is the one meant to persist here).

**Where this leaves things.** Four differently-shaped tools now agree: linear correlation, a
phase-independent spectral test, and two real general-purpose compressors (one of them explicitly the
Epoch fold codec) all find nothing in raw GCP trial data — on two ordinary days eleven years apart,
and on the single most-studied "something happened" day in the project's 27-year history. This
sharpens a fork worth deciding on deliberately rather than running more variants into: either (a)
hardware RNG output genuinely isn't the right channel for this claim — consistent with the
framework's own CERN-analysis logic that physical instruments only ever see the Ro-facing projection,
never the Wu side directly, in which case no amount of cleverer statistics on this *kind* of data was
ever going to find it — or (b) there's nothing here to find in this specific dataset, full stop. Not
resolved here; flagged for a deliberate decision on which fork to pursue next, rather than treated as
license to keep trying variants until one lands.

## Sources
- [Examining Psychokinesis: RNG Meta-Analysis (Bösch, Steinkamp, Boller 2006)](https://www.researchgate.net/publication/6963201_Examining_psychokinesis_The_interaction_of_human_intention_with_random_number_generators-_A_meta-analysis)
- [A critique of the parapsychological RNG meta-analyses of Radin and Nelson](https://www.researchgate.net/publication/289884090_A_critique_of_the_parapsychological_random_number_generator_meta-analyses_of_Radin_and_Nelson)
- [Evidence for consciousness-related anomalies in random physical systems (Radin & Nelson 1989)](https://www.researchgate.net/publication/226398650_Evidence_for_consciousness-related_anomalies_in_random_physical_systems)
- [Predictive Physiological Anticipation Preceding Seemingly Unpredictable Stimuli: A Meta-Analysis (Mossbridge, Tressoldi, Utts 2012)](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00390/full)
- [An update of Mossbridge et al's meta-analysis (Duggan & Tressoldi 2018, F1000Research)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6124390)
- [Independent re-analysis of alleged mind-matter interaction in double-slit experimental data (PLOS ONE)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0211511)
- [False-Positive Effect in the Radin Double-Slit Experiment (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6714546/)
- [Global Consciousness Project — data access](https://global-mind.org/data_access.html)
- [Global Consciousness Project — REG design](https://global-mind.org/reg.html)

**Analysis script:** `calculations/gcp_fold_time_wave_test_v1.0_10-01-2026.py` (pre-registered test
definition in its own docstring). Run as `python3 gcp_fold_time_wave_test_v1.0_10-01-2026.py
<csv_file> "<label>"` against a day's raw GCP CSV. Raw CSVs not checked into this repo (large, and
trivially re-downloadable from the public GCP endpoint via
`global-mind.org/cgi-bin/eggdatareq.py?z=1&year=YYYY&month=M&day=D&stime=00:00:00&etime=23:59:59&gzip=No&idate=Yes`).
