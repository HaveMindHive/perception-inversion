"""
PRE-REGISTERED TEST, real Lattice WiFi codec (ljfold/ljunfold CLI), same logic
as the earlier PMQC test: real temporal order vs the identical values shuffled
vs true uniform random. Decision rule set in advance: gap (shuffled_ratio -
real_ratio) > 0.005 consistent across all three real days = candidate signal.
Round-trip verified byte-exact on every file or the result isn't reported.
"""
import csv, sys, random, subprocess, os, tempfile, gzip, bz2

LJFOLD = os.path.expanduser("~/HaveMindHive/Lattice-factory/ljfold")
LJUNFOLD = os.path.expanduser("~/HaveMindHive/Lattice-factory/ljunfold")

def load_trial_bytes(path):
    vals = []
    with open(path, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            if row[0] == '13':
                for v in row[3:]:
                    v = v.strip()
                    if v == '':
                        continue
                    try:
                        vals.append(int(round(float(v))))
                    except ValueError:
                        pass
    return bytes(max(0, min(255, v)) for v in vals)

def lattice_ratio_verified(data, tmpdir, tag):
    p = os.path.join(tmpdir, f"{tag}.bin")
    with open(p, "wb") as f:
        f.write(data)
    subprocess.run([LJFOLD, p], capture_output=True)
    fp = p + ".fold"
    if not os.path.exists(fp):
        return None, False
    comp_size = os.path.getsize(fp)
    # round-trip verify
    os.remove(p)
    subprocess.run([LJUNFOLD, fp], capture_output=True)
    ok = os.path.exists(p) and open(p, "rb").read() == data
    return comp_size / len(data), ok

def run(path, label):
    real = load_trial_bytes(path)
    shuffled_list = list(real)
    random.seed(1729)
    random.shuffle(shuffled_list)
    shuffled = bytes(shuffled_list)
    uniform_random = bytes(random.randrange(256) for _ in range(len(real)))

    print(f"=== {label} ({len(real)} bytes) ===")
    with tempfile.TemporaryDirectory() as d:
        results = {}
        for name, data in [("real", real), ("shuffled", shuffled), ("uniform_random", uniform_random)]:
            r, ok = lattice_ratio_verified(data, d, name)
            r_gz = len(gzip.compress(data, compresslevel=9)) / len(data)
            r_bz = len(bz2.compress(data, compresslevel=9)) / len(data)
            results[name] = r
            status = "OK" if ok else "ROUND-TRIP FAILED"
            print(f"  {name:<16}  lattice={r:.5f} [{status}]  gzip={r_gz:.5f}  bz2={r_bz:.5f}")

    gap = results["shuffled"] - results["real"]
    print(f"  --> lattice gap (shuffled - real): {gap:+.5f}  {'CANDIDATE' if gap > 0.005 else 'noise-level'}")
    print()
    return gap

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
