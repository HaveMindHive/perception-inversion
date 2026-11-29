"""
PRE-REGISTERED SPECTRAL TEST (written before computing on any of the three files
below -- chosen specifically to fix the Pearson test's blind spot: that test
assumed one fixed in-phase template and would miss counter-rotating/phase-shifted
periodic structure entirely).

H0: the per-second, network-averaged RNG deviation signal is white noise -- no
excess power at periods of exactly 7, 13, or 19 seconds beyond what white noise
produces by chance.

Method: for each day, average deviation across all reporting eggs at each
second to get one time series d(t) (this is the network-mean signal GCP's own
method also starts from). Compute the periodogram (squared magnitude of the
DFT, normalized). Under the white-noise null, each periodogram ordinate I(f)
is asymptotically distributed as (sigma^2/2) * chi-squared(2), i.e.
exponential with mean = average periodogram power across all other
frequencies. For each of the three target periods (7s, 13s, 19s -> frequencies
1/7, 1/13, 1/19 cycles/sec), find the nearest FFT bin and compute
p = exp(-I_target / I_mean), the standard exponential-tail test for a single
periodogram ordinate against the noise floor.

Decision rule set in advance: Bonferroni-correct for 3 target frequencies x 3
days = 9 tests, alpha=0.01 -> per-test threshold p < 0.00111. No other
frequencies are tested or reported as "interesting" after the fact.
"""
import csv, math
import numpy as np
import sys

def load_day_network_mean(path):
    egg_ids = None
    times = []
    means = []
    with open(path, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            if row[0] == '12':
                egg_ids = row[3:]
                continue
            if row[0] == '13':
                t = int(row[1])
                vals = row[3:]
                present = []
                for v in vals:
                    v = v.strip()
                    if v == '':
                        continue
                    try:
                        present.append(float(v))
                    except ValueError:
                        pass
                if present:
                    times.append(t)
                    means.append(np.mean(present) - 100.0)
    return np.array(times), np.array(means)

def run_spectral_test(path, label):
    times, d = load_day_network_mean(path)
    n = len(d)
    # assume 1 sample/sec, contiguous (true for a full GCP day)
    d = d - d.mean()
    fft = np.fft.rfft(d)
    power = np.abs(fft)**2 / n
    freqs = np.fft.rfftfreq(n, d=1.0)  # cycles per second

    results = {}
    mean_power = power[1:].mean()  # exclude DC
    for period in (7, 13, 19):
        target_f = 1.0 / period
        idx = np.argmin(np.abs(freqs - target_f))
        I_target = power[idx]
        p = math.exp(-I_target / mean_power)
        results[period] = (freqs[idx], I_target, I_target/mean_power, p)

    print(f"=== {label} ===")
    print(f"N samples: {n}, mean periodogram power (noise floor): {mean_power:.4f}")
    for period, (f, I, ratio, p) in results.items():
        thresh = 0.01 / 9  # Bonferroni, 9 total tests across 3 days x 3 periods
        flag = "CANDIDATE" if p < thresh else "null"
        print(f"  Period {period}s (f={f:.6f} Hz): power={I:.4f}, ratio-to-floor={ratio:.3f}x, p={p:.4f}  [{flag}, thresh={thresh:.5f}]")
    print()
    return results

if __name__ == "__main__":
    run_spectral_test(sys.argv[1], sys.argv[2])
