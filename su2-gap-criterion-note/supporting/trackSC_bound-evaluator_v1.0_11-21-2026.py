#!/usr/bin/env python3
"""trackSC: numerical evaluation of the strong-coupling Delta4 bound for 4D SU(2) Wilson.

Theorem (trackSC paper, Sec. 4): with D = 20, eD := e*D, polymer-activity bound |rho(X)| <= h_{|X|},
closed-polymer counts N_k <= (eD)^(k-1) (N_k = 0 for k < 6), KP weights a(Y) = alpha |links(Y)|,
d(X) = d |X|, A := e^{2 alpha}, xi := e^{-d}:
   (KP)  6 * sum_{k>=6} N_k h_k (A/xi)^k  <=  alpha           [alpha >= (A-1)/(2A)]
   (D4)  Delta4_beta(n) <= 288 alpha n^3 xi^{4n}  <= 2^-10    [alpha <= (A-1)/2],  n >= 4.
Variants:
   A  analytic : h_k = g^k, g = e^beta - 1, N_k = (eD)^(k-1)        (Lean: StrongCoupling.lean, n*=16)
   B  Hoelder  : h_k = ||f_p||_k^k by rigorous upper Riemann sums (generalized Hoelder on the product Haar measure)
   C  exact N  : N_k exact for k <= 11 from trackSC_enumerate-closed-polymers (N_6=4, N_7..9=0, N_10=60, N_11=66)
   D  B + C
Search in floats; every reported (beta*, n*, A, xi) is then re-certified in exact rational arithmetic
with e <= 2.7182818286 and quadrature values carrying a 1e-6 relative margin (mpmath, 30 digits).
"""
import math
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 30

E_UP = F("2.7182818286")          # Real.exp 1 < 2.7182818286  (Mathlib Real.exp_one_lt_d9)
D = 20
eD = E_UP * D
ETA = F(1, 1024)
N_EXACT = {6: 4, 7: 0, 8: 0, 9: 0, 10: 60, 11: 66}    # exact enumeration, Z^4, containing a fixed plaquette
KEXACT = 11
KH = 80                                               # Hoelder norms used for k <= KH, g^k beyond

def hoelder_hk(beta, kmax, cells=2000, exact=True):
    """Upper bounds on h_k = int |f|^k dU, k=1..kmax, f = e^{beta cos th}/c0 - 1, c0 in [1, e^{beta^2/8}].
    |f| <= h(th) = max(e^{b cos}-1, 1 - e^{b cos - b^2/8}); h is quasi-convex in th (max of a decreasing
    and an increasing function), weight w = (2/pi) sin^2; upper Riemann sum with endpoint maxima."""
    b = mp.mpf(beta)
    def h(th):
        c = mp.cos(th)
        return max(mp.e ** (b * c) - 1, 1 - mp.e ** (b * c - b * b / 8))
    out = [mp.mpf(0)] * (kmax + 1)
    th = [mp.pi * i / cells for i in range(cells + 1)]
    hv = [h(t) for t in th]
    wv = [(2 / mp.pi) * mp.sin(t) ** 2 for t in th]
    for i in range(cells):
        hm = max(hv[i], hv[i + 1])
        wm = (2 / mp.pi) if th[i] < mp.pi / 2 < th[i + 1] else max(wv[i], wv[i + 1])
        base = wm * (th[i + 1] - th[i])
        pk = mp.mpf(1)
        for k in range(1, kmax + 1):
            pk *= hm
            out[k] += base * pk
    if exact:
        return [None] + [F(mp.nstr(v * (1 + mp.mpf('1e-6')), 20)) for v in out[1:]]
    return [None] + [float(v) * (1 + 1e-6) for v in out[1:]]

# small-beta shape constants c_k = (2/pi) int cos^k sin^2 (float, search only)
def c_k(k):
    return float(2 / mp.pi * mp.quad(lambda t: abs(mp.cos(t)) ** k * mp.sin(t) ** 2, [0, mp.pi]))
CK = {k: c_k(k) for k in range(1, KH + 1)}

def kp_lhs(g, A, xi, variant, hk=None):
    """6 * sum_{k>=6} N_k h_k (A/xi)^k with the geometric tail in closed form. None if divergent.
    Works for floats (search) and Fractions (certificate) alike."""
    r = A / xi
    q = eD * g * r if isinstance(g, F) else float(eD) * g * r
    if q >= 1: return None
    tot = 0
    kstart = 6
    if variant in "CD":
        for k in range(6, KEXACT + 1):
            h = (hk[k] if (variant == "D" and hk is not None) else g ** k)
            tot += N_EXACT[k] * h * r ** k
        kstart = KEXACT + 1
    if variant in "BD":
        for k in range(kstart, KH + 1):
            tot += eD ** (k - 1) * hk[k] * r ** k
        kstart = KH + 1
    # tail from kstart with h_k <= g^k, N_k <= (eD)^(k-1):  sum = (eD)^(kstart-1) (g r)^kstart / (1 - q)
    tot += eD ** (kstart - 1) * (g * r) ** kstart / (1 - q)
    return 6 * tot

def alpha_lo(A): return (A - 1) / (2 * A)
def alpha_hi(A): return (A - 1) / 2
def d4_bound(A, xi, n): return 288 * alpha_hi(A) * n ** 3 * xi ** (4 * n)

def search(n, variant):
    """Float search: maximise beta over A (xi fixed by making (D4) tight)."""
    best = (0.0, None, None)
    for i in range(1, 120):
        A = 1 + i / 400                                   # A in (1, 1.3)
        rhs = 1 / (1024 * 144 * (A - 1) * n ** 3)
        xi = 0.9999 if rhs >= 1 else math.exp(math.log(rhs) / (4 * n)) * 0.9999
        lo, hi = 0.0, 0.05
        for _ in range(30):
            mid = (lo + hi) / 2
            g = math.exp(mid) - 1
            hk = [None] + [g ** k * CK[k] for k in range(1, KH + 1)] if variant in "BD" else None
            lhs = kp_lhs(g, A, xi, variant, hk)
            if lhs is not None and lhs <= alpha_lo(A): lo = mid
            else: hi = mid
        if lo > best[0]: best = (lo, A, xi)
    return best

def certify(beta, n, A, xi, variant):
    """Exact-rational certificate (A, xi rational, g >= e^beta - 1 with margin, rigorous h_k)."""
    g = F(mp.nstr(mp.e ** mp.mpf(beta) - 1 + mp.mpf('1e-12'), 25))
    hk = hoelder_hk(beta, KH) if variant in "BD" else None
    lhs = kp_lhs(g, A, xi, variant, hk)
    okKP = lhs is not None and lhs <= alpha_lo(A)
    okD4 = d4_bound(A, xi, n) <= ETA
    return okKP and okD4, lhs, okKP, okD4

if __name__ == "__main__":
    ns = [4, 8, 16, 32, 64]
    print("variant  n*    beta*     g*=e^b-1  A=e^{2alpha}  xi=e^{-d}   gap>=(log2)/n*  exact certificate")
    for variant in "ABCD":
        for n in ns:
            b, A, xi = search(n, variant)
            bc = math.floor(b * 0.998 * 1e5) / 1e5                    # shave 0.2%, 5 decimals
            Ar = F(A).limit_denominator(1000)
            xir = F(math.floor(xi * 1e6), 10 ** 6)
            ok, lhs, okKP, okD4 = certify(bc, n, Ar, xir, variant)
            print("%s        %-4d  %.5f   %.5f   %.4f        %.6f    %.4f          %s" %
                  (variant, n, bc, math.exp(bc) - 1, float(Ar), float(xir), math.log(2) / n, "PASS" if ok else "FAIL(KP=%s,D4=%s)" % (okKP, okD4)))
        print()
    # the wall n -> infinity (xi = 1): search A only
    for variant in "AD":
        best = 0
        for i in range(1, 200):
            A = 1 + i / 400
            lo, hi = 0.0, 0.05
            for _ in range(30):
                mid = (lo + hi) / 2
                g = math.exp(mid) - 1
                hk = [None] + [g ** k * CK[k] for k in range(1, KH + 1)] if variant == "D" else None
                lhs = kp_lhs(g, A, 1.0, variant, hk)
                if lhs is not None and lhs <= alpha_lo(A): lo = mid
                else: hi = mid
            best = max(best, lo)
        print("wall (n -> infinity, gap -> 0), variant %s: beta < %.5f" % (variant, best))
    # Lean constants check (variant A, n = 16): A = 441/400, xi = 151/200, beta = 0.0087, g = 11/1250
    g = F(11, 1250); A = F(441, 400); xi = F(151, 200)
    print("Lean constants: KP lhs = %.5f <= alpha_lo = %.5f : %s ; D4 = %.3e <= 2^-10 : %s ; e^0.0087-1 = %.6f <= g = %.6f" %
          (float(kp_lhs(g, A, xi, "A")), float(alpha_lo(A)), kp_lhs(g, A, xi, "A") <= alpha_lo(A),
           float(d4_bound(A, xi, 16)), d4_bound(A, xi, 16) <= ETA, math.exp(0.0087) - 1, float(g)))
