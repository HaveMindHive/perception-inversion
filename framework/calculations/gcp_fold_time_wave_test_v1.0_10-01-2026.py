"""
PRE-REGISTERED TEST (written before any result is seen):

H0: GCP RNG trial deviations d(t) = trial_value - 100 are uncorrelated with the
    Epoch fold time-wave Psi(t) = sin(2*pi*t/7) + sin(2*pi*t/13) + sin(2*pi*t/19),
    where t = absolute Unix timestamp of the trial (one value of t per second,
    shared across all eggs reporting that second).

Test: pool all (egg, second) observations with a present value across the full
day. Pearson correlation r between d and Psi(t). Psi(t) is a deterministic
covariate (same value for every egg at a given t) -- each (egg,t) pair is still
one independent physical RNG trial, so pooling across eggs is valid, not
double-counting a single random draw.

Decision rule set in advance: because N is huge, p-value alone will be
trivially "significant" for a meaningless effect size. Primary criterion is
|r| -- treat |r| > 0.01 as a candidate real signal worth a second look;
anything smaller is reported as a clean null regardless of p.

Plan: run on day 1 (2015-01-01, already downloaded). If anything above the
|r|>0.01 threshold shows up, run exactly one replication day before claiming
anything. No other variants (different t definitions, per-egg splits, phase
shifts) are tried for the primary test.
"""
import csv, math
import numpy as np
from scipy import stats
import sys

def load_day(path):
    egg_ids = None
    times = []
    rows = []
    with open(path, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            if row[0] == '12':
                # header row: 12,"gmtime",,<egg ids...>
                egg_ids = row[3:]
                continue
            if row[0] == '13':
                t = int(row[1])
                vals = row[3:]
                times.append(t)
                rows.append(vals)
    return egg_ids, times, rows

def run_test(path, label):
    egg_ids, times, rows = load_day(path)
    n_eggs = len(egg_ids)
    d_list = []
    psi_list = []
    for t, vals in zip(times, rows):
        psi = math.sin(2*math.pi*t/7) + math.sin(2*math.pi*t/13) + math.sin(2*math.pi*t/19)
        for i in range(min(n_eggs, len(vals))):
            v = vals[i].strip() if i < len(vals) else ''
            if v == '':
                continue
            try:
                val = float(v)
            except ValueError:
                continue
            d_list.append(val - 100.0)
            psi_list.append(psi)

    d_arr = np.array(d_list)
    psi_arr = np.array(psi_list)
    r, p = stats.pearsonr(d_arr, psi_arr)

    print(f"=== {label} ===")
    print(f"Eggs reporting: {n_eggs}")
    print(f"Total (egg,second) observations: {len(d_arr)}")
    print(f"Mean deviation: {d_arr.mean():.6f}  (expect ~0 under null)")
    print(f"Std deviation: {d_arr.std():.6f}  (expect ~7.07 under null, sqrt(200*0.25))")
    print(f"Pearson r (deviation vs Psi(t)): {r:.6f}")
    print(f"p-value: {p:.3e}")
    print(f"Decision: {'CANDIDATE SIGNAL (|r|>0.01)' if abs(r) > 0.01 else 'NULL (|r|<=0.01)'}")
    print()
    return r, p, len(d_arr)

if __name__ == "__main__":
    run_test(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else sys.argv[1])
