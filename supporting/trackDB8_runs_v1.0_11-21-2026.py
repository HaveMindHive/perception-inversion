"""trackDB8: <P> on 8^4 and 16^4 near the N_t = 8 deconfinement coupling (pre-registered in trackDB8_preregistration)."""
import csv, importlib.util
from multiprocessing import Pool
s = importlib.util.spec_from_file_location('db', 'trackDB_box-doubling_v1.0_11-21-2026.py')
db = importlib.util.module_from_spec(s); s.loader.exec_module(db)
db.SWEEPS = {8: 30000, 16: 6000}
def run(job): return db.run(job)   # defined here so worker processes can pickle it

BETAS = [2.2, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.7]
if __name__ == "__main__":
    jobs = [(16, b) for b in BETAS] + [(8, b) for b in BETAS]
    with open('trackDB8_runs_v1.0_11-21-2026.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['L', 'beta', 'P', 'err'])
        with Pool(12) as pool:
            for r in pool.imap_unordered(run, jobs):
                w.writerow(r); f.flush(); print(*r, flush=True)
