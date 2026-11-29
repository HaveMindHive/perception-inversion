"""Fold line <-> critical line: exact checks (v1.0, 11-09-2026).

tUrUq's asymmetric mirror line F(n) = n/(Q-n), sigma = n/Q, swap n -> Q-n.
Run: /opt/miniconda3/bin/python3 fold_critical_line_theorems_v1.0_11-09-2026.py
Writes fold_critical_line_results_v1.0_11-09-2026.json next to this file.
"""
import json, math, os
from fractions import Fraction as Fr
import sympy as sp

QMAX = 400
INF = "inf"


def F(n, Q):
    return INF if n == Q else Fr(n, Q - n)


def mobius(M, x):
    """Apply 2x2 integer matrix to x on the projective line (x may be INF)."""
    (a, b), (c, d) = M
    if x == INF:
        return INF if c == 0 else Fr(a, c)
    den = c * x + d
    return INF if den == 0 else (a * x + b) / den


def part_A():
    out = {}
    for Q in range(2, QMAX + 1):
        for n in range(0, Q + 1):
            f, s = F(n, Q), Fr(n, Q)
            if n < Q:
                assert f == s / (1 - s)                                  # A1
                assert (f + 1) * (Q - n) == Q                            # A6
                assert (f == n) == (n in (0, Q - 1))                     # A5
                assert (f == 1) == (2 * n == Q)                          # A3
            if 0 < n < Q:
                assert F(Q - n, Q) == 1 / f                              # A2
                if f not in (1, -1):                                     # A7 cross-ratio (f,1/f;1,-1)
                    g = 1 / f
                    assert (f - 1) * (g + 1) / ((f + 1) * (g - 1)) == -1
            # A8: sigma -> F is the Mobius map [[1,0],[-1,1]]
            assert mobius(((1, 0), (-1, 1)), s) == f
        has_balance = any(F(n, Q) == 1 for n in range(Q))
        assert has_balance == (Q % 2 == 0)                               # A3
        if Q % 2:                                                        # A4
            m = (Q - 1) // 2
            lo, hi = F(m, Q), F(m + 1, Q)
            assert lo < 1 < hi and lo == Fr(m, m + 1) and hi == Fr(m + 1, m)
            assert lo * hi == 1 and hi - lo == Fr(4 * Q, Q * Q - 1)
            # nothing else lies in the gap
            assert all(not (lo < F(n, Q) < hi) for n in range(Q))
        elif Q >= 4:                                                     # even Q: 1 sits between (m-1)/(m+1) and (m+1)/(m-1)
            m = Q // 2
            assert F(m - 1, Q) * F(m + 1, Q) == 1 and F(m + 1, Q) - F(m - 1, Q) == Fr(8 * Q, Q * Q - 4)
        # 3/4 appears on the line exactly when 7 | Q (at n = 3Q/7)
        assert any(F(n, Q) == Fr(3, 4) for n in range(Q)) == (Q % 7 == 0)
    # A8 projective points
    M = ((1, 0), (-1, 1))
    assert mobius(M, Fr(1, 2)) == 1 and mobius(M, INF) == -1
    assert mobius(M, Fr(0)) == 0 and mobius(M, Fr(1)) == INF
    # swap F -> 1/F: fixed points on the projective line are exactly +1, -1
    fx = sp.symbols("x")
    assert set(sp.solve(sp.Eq(fx, 1 / fx), fx)) == {1, -1}
    # sigma -> 1-sigma conjugates to F -> 1/F (symbolic)
    sg = sp.symbols("sigma")
    Fs = sg / (1 - sg)
    assert sp.simplify(Fs.subs(sg, 1 - sg) - 1 / Fs) == 0
    # step n -> n+1 written in F: F' = ((Q+1)F+1)/(-F+Q-1); trace^2/det = 4 (parabolic, no rotation)
    Qs, Fv = sp.symbols("Q F", positive=True)
    n_of_F = Qs * Fv / (1 + Fv)
    Fnext = sp.simplify((n_of_F + 1) / (Qs - n_of_F - 1))
    assert sp.simplify(Fnext - ((Qs + 1) * Fv + 1) / (Qs - 1 - Fv)) == 0
    tr, det = 2 * Qs, (Qs + 1) * (Qs - 1) + 1
    assert sp.simplify(tr**2 / det - 4) == 0
    out["Q7"] = {"straddle": ["3/4", "4/3"], "product": "1", "gap": str(Fr(4 * 7, 48))}
    out["gap_formula"] = "4Q/(Q^2-1)"
    out["checked_Q_range"] = [2, QMAX]
    return out


def angles(Q):
    """Candidate angles (degrees) of the fold line at odd Q = 2m+1."""
    m = (Q - 1) // 2
    a, b = m / (m + 1), (m + 1) / m
    d = math.degrees
    # hyperbola (F+1)(n-Q) = -Q, centre (Q,-1); vertex direction from centre
    u, v = -math.sqrt(Q), math.sqrt(Q)
    assert abs(v * u + Q) < 1e-9
    return {
        "atan(a)": d(math.atan(a)),
        "atan(b)": d(math.atan(b)),
        "angle between (m,m+1),(m+1,m)": d(math.atan(b) - math.atan(a)),
        "atan(a)+atan(b)": d(math.atan(a) + math.atan(b)),
        "mirror constraint line n+m=Q direction": d(math.atan2(1, -1)),
        "hyperbola transverse axis": d(math.atan2(v, u)),
        "graph slope at void n=Q/2": d(math.atan(4 / Q)),
        "circle 2atan(a)": d(2 * math.atan(a)),
        "circle arc 2atan(b)-2atan(a)": d(2 * math.atan(b) - 2 * math.atan(a)),
        "arg cross-ratio (a,b;1,-1)": d(math.pi),
        "void subtended at origin in (n,F) graph": d(math.atan2(b, m + 1) - math.atan2(a, m)),
        "arg(a+ib)": d(math.atan2(b, a)),
        "DOC reading pi*a (not derived: fraction times pi)": 180 * a,
    }


def part_B():
    rows = {}
    for name in angles(7):
        vals = {Q: angles(Q)[name] for Q in range(3, 200, 2)}
        hit7 = abs(vals[7] - 135) < 1e-9
        others = [Q for Q, v in vals.items() if abs(v - 135) < 1e-9]
        rows[name] = {
            "Q7_deg": round(vals[7], 6),
            "gives_135_at_Q7": hit7,
            "Q_with_135": "all odd Q" if len(others) == len(vals) else others,
        }
    assert rows["hyperbola transverse axis"]["Q_with_135"] == "all odd Q"
    assert rows["mirror constraint line n+m=Q direction"]["Q_with_135"] == "all odd Q"
    assert rows["DOC reading pi*a (not derived: fraction times pi)"]["Q_with_135"] == [7]
    # doc reading equals interior angle of regular (Q+1)-gon: 180 - 360/(Q+1)
    for Q in range(3, 200, 2):
        m = (Q - 1) // 2
        assert Fr(180 * m, m + 1) == 180 - Fr(360, Q + 1)
    return rows


def part_C():
    out = {}
    # C1: 1D discrete divergence of F; exact form Q/((Q-n)(Q-n-1))
    for Q in range(1, 60):
        for n in range(-40, 80):
            if n in (Q, Q - 1):
                continue
            dF = Fr(n + 1, Q - n - 1) - Fr(n, Q - n)
            assert dF == Fr(Q, (Q - n) * (Q - n - 1)) and dF > 0
    seq = [Fr(a, 1 - a) for a in (3, 2)] + ["1/0"] + [Fr(a, 1 - a) for a in (0, -1)]
    out["doc_sequence_is_F_at_Q1"] = [str(x) for x in seq]
    out["C1"] = "DeltaF = Q/((Q-n)(Q-n-1)) > 0 at every regular node: no localized source/sink in 1D"
    # C2: F+1 = Q/r, 3D radial Laplacian and flux
    r, Q = sp.symbols("r Q", positive=True)
    phi = Q / r
    lap = sp.simplify(sp.diff(r**2 * sp.diff(phi, r), r) / r**2)
    flux = sp.simplify(4 * sp.pi * r**2 * (-sp.diff(phi, r)))
    assert lap == 0 and sp.simplify(flux - 4 * sp.pi * Q) == 0
    out["C2"] = {"laplacian_off_pole": str(lap), "flux": str(flux)}
    # residues: F at n=Q is -Q ; mirror 1/F at n=0 is +Q ; on the fold circle n=0 == n=Q they cancel
    n, Qs = sp.symbols("n Q", positive=True)
    rF = sp.residue(n / (Qs - n), n, Qs)
    rG = sp.residue((Qs - n) / n, n, 0)
    assert sp.simplify(rF + Qs) == 0 and sp.simplify(rG - Qs) == 0
    out["residues"] = {"F at n=Q": str(rF), "1/F at n=0": str(rG)}
    # C4: 2D plane z = m + i n, F = n/m = tan(theta)
    x, y = sp.symbols("x y", real=True)
    th, lr = sp.atan2(y, x), sp.log(sp.sqrt(x**2 + y**2))
    gth = [sp.diff(th, x), sp.diff(th, y)]
    glr = [sp.diff(lr, x), sp.diff(lr, y)]
    assert sp.simplify(sp.diff(gth[0], x) + sp.diff(gth[1], y)) == 0       # div grad theta = 0
    assert sp.simplify(sp.diff(glr[0], x) + sp.diff(glr[1], y)) == 0       # div grad ln r = 0 off origin
    t = sp.symbols("t", real=True)
    circ = sp.integrate((gth[0] * -sp.sin(t) + gth[1] * sp.cos(t)).subs({x: sp.cos(t), y: sp.sin(t)}), (t, 0, 2 * sp.pi))
    flx = sp.integrate((glr[0] * sp.cos(t) + glr[1] * sp.sin(t)).subs({x: sp.cos(t), y: sp.sin(t)}), (t, 0, 2 * sp.pi))
    assert sp.simplify(circ - 2 * sp.pi) == 0 and sp.simplify(flx - 2 * sp.pi) == 0
    # grad theta is grad ln r turned 90 deg (conjugate pair)
    assert sp.simplify(gth[0] + glr[1]) == 0 and sp.simplify(gth[1] - glr[0]) == 0
    out["C4"] = {"circulation_grad_theta": str(circ), "flux_grad_lnr": str(flx)}
    return out


if __name__ == "__main__":
    res = {"A": part_A(), "B": part_B(), "C": part_C()}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fold_critical_line_results_v1.0_11-09-2026.json")
    with open(path, "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    for k, v in res["B"].items():
        print(f"{k:55s} Q7={v['Q7_deg']:>10}  135@Q7={v['gives_135_at_Q7']!s:5}  Q-set={v['Q_with_135']}")
    print(json.dumps(res["C"], indent=1))
    print("ALL ASSERTS PASSED")
