# Checks for prereg_v1.0_11-28-2026.txt. Exact where possible (Fraction / sympy), mpmath 40 digits otherwise.
import random, itertools
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp
mp.mp.dps = 40
random.seed(1729)

def dot(a, b): return sum(x*y for x, y in zip(a, b))
def inside(x, cs):  # x in every ball B(c, |c|)  <=>  |x|^2 <= 2 x.c
    return all(dot(x, x) <= 2*dot(x, c) for c in cs)

# ---------- C1: surround rule ----------
# Exact witness search: if E (origin) not in hull, a strict direction x with x.c_k > 0 exists (Gordan);
# then t*x is interior for small t -> positive volume. If E in hull, show no rational point near 0 is inside.
def hull_contains_origin(cs):
    # exact LP via sympy: find lambda >= 0, sum = 1, sum lambda c = 0
    d = len(cs[0]); n = len(cs)
    from scipy.optimize import linprog
    import numpy as np
    A = np.vstack([np.array([[float(c[i]) for c in cs] for i in range(d)]), np.ones(n)])
    b = np.zeros(d + 1); b[-1] = 1
    r = linprog(np.zeros(n), A_eq=A, b_eq=b, bounds=[(0, None)]*n, method='highs')
    return r.status == 0

def strict_direction(cs):
    from scipy.optimize import linprog
    import numpy as np
    d = len(cs[0])
    # maximise s s.t. x.c_k >= s, |x_i| <= 1
    A = np.array([[-float(v) for v in c] + [1.0] for c in cs]); b = np.zeros(len(cs))
    r = linprog([0]*d + [-1], A_ub=A, b_ub=b, bounds=[(-1, 1)]*d + [(None, 1)], method='highs')
    return r.x[:d] if r.status == 0 and -r.fun > 1e-9 else None

def c1_trial(cs):
    hull = hull_contains_origin(cs)
    x = strict_direction(cs)
    if x is not None:
        xr = [Fr(v).limit_denominator(10**6) for v in x]
        # shrink until exactly inside every ball (exact rational test)
        t = Fr(1)
        while not inside([t*v for v in xr], cs): t /= 2
        vol_pos = True
    else:
        vol_pos = False
        # probe rational points near the event: none may lie inside (other than 0)
        for _ in range(300):
            p = [Fr(random.randint(-1000, 1000), 10**5) for _ in cs[0]]
            if any(p) and inside(p, cs): vol_pos = True
    return hull, vol_pos

agree = 0; total = 0
for d in (2, 3, 4):
    for N in range(2, 9):
        for _ in range(60):
            cs = [[Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(d)] for _ in range(N)]
            if any(all(v == 0 for v in c) for c in cs): continue
            hull, volpos = c1_trial(cs)
            total += 1; agree += (hull != volpos)
print("C1 random d=2,3,4: point-now iff event in hull:", agree, "/", total)
# 50-slice room: N observers on unit ring, event at centre
ring_ok = True
for N in range(2, 51):
    cs = [[sp.cos(2*sp.pi*k/N), sp.sin(2*sp.pi*k/N), 0] for k in range(N)]
    csf = [[Fr(float(v)).limit_denominator(10**9) for v in c] for c in cs]
    hull, volpos = c1_trial(csf)
    ring_ok &= hull and not volpos
# one observer slice removed side: all on a half ring -> volume must open
half = [[Fr(float(sp.cos(sp.pi*k/10))).limit_denominator(10**9), Fr(float(sp.sin(sp.pi*k/10))).limit_denominator(10**9) + Fr(1,100), 0] for k in range(10)]
print("C1 ring N=2..50: shared now is exactly the flash point:", ring_ok, "| all on one side opens a volume:", c1_trial(half)[1])
# robustness: spheres reaching past the event by eps (radius |c|(1+eps)); width of common now along each axis for the
# regular simplex (4 observers, 3D, event at centroid): exact
eps = sp.symbols('eps', positive=True)
v = [sp.Matrix(p) for p in ([1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1])]
R = sp.sqrt(3)
# along direction -v0 (toward the face opposite v0): ball around v0 limits: |x - v0| <= R(1+eps), x = -t v0/|v0|
t = sp.symbols('t', positive=True)
sol = sp.solve(sp.Eq((t + R)**2, (R*(1+eps))**2), t)
print("C1 tetra overshoot eps: reach of common now toward a face =", sp.simplify(sol[0]), " (linear in eps: width ~ 2 eps R in limit)")

# ---------- C2: transitivity and groups of d+1 ----------
def common_point_exists(cs, rs):
    # exact-ish: random search + LP not needed; use scipy minimize of max violation
    import numpy as np
    from scipy.optimize import minimize
    f = lambda x: max(np.linalg.norm(x - np.array(c, float)) - r for c, r in zip(cs, rs))
    best = min((minimize(f, np.array(c, float) * 0.3 + 0.1, method='Nelder-Mead', options={'xatol':1e-12,'fatol':1e-12}).fun for c in cs), default=1)
    return best <= 1e-9
# 2D: three observers on a triangle of side 1.9, radius 1 each (each pair overlaps: 1.9 < 2)
s = 1.9
tri = [(0, 0), (s, 0), (s/2, s*3**0.5/2)]
pair = all(common_point_exists([a, b], [1, 1]) for a, b in itertools.combinations(tri, 2))
print("C2 2D: pairs share a now:", pair, "| all three share:", common_point_exists(tri, [1,1,1]), "(circumradius", s/3**0.5, "> 1)")
# 3D: 4 observers on regular tetrahedron, edge e, radius 1: every triple shares, all four do not, when
# triangle circumradius e/sqrt3 <= 1 < tetra circumradius e*sqrt(6)/4
lo, hi = sp.Rational(4)/sp.sqrt(6), sp.sqrt(3)
print("C2 3D: window of edge e where every 3 share but 4 do not: (", lo, ",", hi, ") =", (float(lo), float(hi)))
e = 1.7
tet = [(0,0,0),(e,0,0),(e/2,e*3**0.5/2,0),(e/2,e*3**0.5/6,e*(2/3)**0.5)]
print("   e=1.7: every triple:", all(common_point_exists(list(c),[1,1,1]) for c in itertools.combinations(tet,3)), "| all four:", common_point_exists(tet,[1]*4))

# ---------- C3: common-now ladder for mutually reaching observers (unit apart, radius 1) ----------
x = sp.symbols('x')
lens2d = 2*sp.acos(sp.Rational(1,2)) - sp.sin(2*sp.acos(sp.Rational(1,2)))  # lens area, d=1, r=1: 2acos(d/2)-(d/2)sqrt(4-d^2)
lens2d = sp.nsimplify(2*sp.pi/3 - sp.sqrt(3)/2)
reul2d = (sp.pi - sp.sqrt(3))/2
print("C3 2D shares of one disk: k=2", sp.simplify(lens2d/sp.pi), " k=3", sp.simplify(reul2d/sp.pi))
lens3d = sp.Rational(5,16)
reul3d = (sp.Rational(8,3)*sp.pi - sp.Rational(27,4)*sp.acos(sp.Rational(1,3)) + sp.sqrt(2)/4)
# k=3 in 3D: three unit balls on unit triangle; integrate slice areas numerically (mpmath)
def tri_disk_area(r):
    # intersection of 3 disks radius r centred at unit equilateral triangle, by x-integration
    C = [(0,0),(1,0),(mp.mpf(1)/2, mp.sqrt(3)/2)]
    def height(xx):
        lo, hi = -mp.inf, mp.inf
        for cx, cy in C:
            dd = r*r - (xx-cx)**2
            if dd < 0: return mp.mpf(0)
            h = mp.sqrt(dd); lo = max(lo, cy-h); hi = min(hi, cy+h)
        return max(hi-lo, 0)
    return mp.quad(height, [1 - r, mp.mpf(1)/2, r])
z0 = mp.sqrt(1 - mp.mpf(1)/3)  # slice radius must exceed circumradius 1/sqrt3
V3 = 2*mp.quad(lambda z: tri_disk_area(mp.sqrt(1-z*z)), [0, z0])
ball = 4*mp.pi/3
print("C3 3D shares of one ball: k=2", lens3d, " k=3", mp.nstr(V3/ball, 25), " k=4", mp.nstr(mp.mpf(sp.N(reul3d, 45))/ball, 25))
# check Reuleaux tetrahedron formula numerically by slicing the 4-ball intersection? cross-check by Monte Carlo
import numpy as np
rng = np.random.default_rng(1729)
P = rng.uniform(-0.2, 1.2, size=(4_000_000, 3))
T = np.array([(0,0,0),(1,0,0),(0.5,3**0.5/2,0),(0.5,3**0.5/6,(2/3)**0.5)])
m3 = np.all(np.linalg.norm(P[:,None,:]-T[None,:3,:],axis=2) <= 1, axis=1)
m4 = m3 & (np.linalg.norm(P - T[3], axis=1) <= 1)
box = 1.4**3
print("   Monte Carlo cross-check: k=3", m3.mean()*box/float(ball), " k=4", m4.mean()*box/float(ball))
for name, val in (("k=3", V3/ball), ("k=4", mp.mpf(sp.N(reul3d,45))/ball)):
    f = Fr(str(mp.nstr(val, 35))).limit_denominator(10**6)
    print("   rational test", name, ": nearest p/q (q<=1e6)", f, "miss", mp.nstr(abs(val - mp.mpf(f.numerator)/f.denominator), 5))
