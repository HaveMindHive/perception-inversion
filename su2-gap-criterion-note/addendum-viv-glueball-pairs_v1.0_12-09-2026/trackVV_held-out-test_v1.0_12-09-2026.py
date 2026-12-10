"""trackVV held-out test (12-09-2026). Scores the pre-registration (commit acc51ba) on tables NOT in the fit.
Continuum values typed from: Chen 2006 Table VIII (own column + MP 1999 column [4]), Meyer 2005 thesis Table 7.12 (stat error only:
the second error is the common string-tension scale, which cancels in order and in dM/m0). LTW 2004 has no C=- states.
Chen gives two lattice reps for some J (E and T2); both are scored, as separate rows."""
import math
A, K = 0.600, -0.495
T = {  # label: (mass, err)
 "MP1999 SU(3)": {"0++": (4.21, .11), "2++": (5.85, .02), "0-+": (6.33, .07), "2-+": (7.55, .03), "1+-": (7.18, .03),
                  "3+-": (8.66, .04), "1--": (9.50, .04), "2--": (9.59, .04), "3--": (10.06, .21), "2+-": (10.10, .07)},
 "Chen2006 SU(3) E/A": {"0++": (4.16, .11), "2++": (5.82, .05), "0-+": (6.25, .06), "2-+": (7.49, .07), "1+-": (7.27, .04),
                  "3+-": (8.80, .03), "1--": (9.34, .04), "2--": (9.71, .03), "3--": (10.25, .04), "2+-": (10.32, .07)},
 "Chen2006 SU(3) T2": {"0++": (4.16, .11), "2++": (5.83, .04), "0-+": (6.25, .06), "2-+": (7.34, .11), "1+-": (7.27, .04),
                  "1--": (9.34, .04), "2--": (9.83, .08), "2+-": (10.32, .07)},
 "Meyer2005 SU(3)": {"0++": (1.475, .030), "0++*": (2.755, .070), "2++": (2.150, .030), "2++*": (2.880, .100),
                  "0-+": (2.250, .060), "0-+*": (3.370, .150), "2-+": (2.780, .050), "2-+*": (3.480, .140),
                  "1+-": (2.670, .065), "3+-": (3.270, .090), "1--": (3.240, .330), "2--": (3.660, .130), "3--": (4.330, .260)},
}
fails = 0
for src, S in T.items():
    m0 = S["0++"][0]
    print(f"\n{src}  (m0 = {m0})")
    for J in "0123":
        for C in "+-":
            for star in ("", "*"):
                a, b = S.get(f"{J}+{C}{star}"), S.get(f"{J}-{C}{star}")
                if not (a and b): continue
                d = abs(b[0] - a[0]); sig = math.hypot(a[1], b[1]); H = math.sqrt(a[0] * b[0])
                law = A * m0 * (H / m0) ** K; lo, hi = sorted((a[0], b[0])); F = math.sqrt(lo / hi); n = F / (1 - F)
                plus_lighter = a[0] < b[0]
                tests = []
                if C == "+": tests.append(("V1 P+ lighter", plus_lighter, True))
                if C == "-" and J == "1": tests += [("V2 P+ lighter", plus_lighter, True), ("V5 dM>=0.9law", d >= 0.9 * law, False)]
                if C == "-" and J == "2": tests += [("V3 P- lighter", not plus_lighter, True), ("V4 dM<0.9law", d < 0.9 * law, False)]
                if C == "-" and J not in "12": tests.append(("(no prediction)", None, False))
                for name, ok, is_order in tests:
                    if ok is None: verdict = "-"
                    elif is_order and d < sig: verdict = "UNDECIDED"
                    else: verdict = "PASS" if ok else "FAIL"
                    fails += verdict == "FAIL"
                    print(f"  J{J}{C}{star:1} dM/law {d/law:5.2f}  n {n:6.2f}  gap/sigma {d/sig:5.1f}  {name:16} {verdict}")
print(f"\nFAILS: {fails}")
