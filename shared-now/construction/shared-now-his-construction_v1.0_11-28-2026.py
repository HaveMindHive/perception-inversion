"""Shared now on his construction. Exact (sympy). Model lines: see prereg_v1.0_11-28-2026.txt."""
from itertools import combinations
from sympy import sqrt, Rational as R, Matrix, symbols, solve, simplify, tan, pi, nsimplify, cos, sin, Eq
x, y, z = symbols('x y z', real=True)
half = R(1, 2)

def d2(a, b): return simplify(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))
def common(points, r):
    eqs = [Eq((x-p[0])**2 + (y-p[1])**2 + (z-p[2])**2, r**2) for p in points]
    return solve(eqs, [x, y, z], dict=True)

out = []
def say(*a): out.append(' '.join(str(s) for s in a))

# his 3: O hinge, now axis = x, operator swung +-30 (M1-M4)
O = (0, 0, 0); P = (1, 0, 0)
Pf = (sqrt(3)/2, half, 0); Pp = (sqrt(3)/2, -half, 0)
H = (1/sqrt(3), 0, sqrt(R(2, 3))); Hm = (1/sqrt(3), 0, -sqrt(R(2, 3)))
Om = (sqrt(3), 0, 0)
say('P4 |Pp Pf|^2 =', d2(Pp, Pf), ' short leg =', Pf[1], ' |O Pf|^2 =', d2(O, Pf), ' |H x|^2 to O,Pp,Pf =', [d2(H, q) for q in (O, Pp, Pf)])

# P1/P2 pair A=O, B=P, generic r
r = symbols('r', positive=True)
sol = solve([Eq(x**2+y**2+z**2, r**2), Eq((x-1)**2+y**2+z**2, r**2)], [x, y], dict=True)
say('P1/P2 pair overlap: x =', sol[0][x], ' ring radius^2 =', simplify(r**2 - half**2), '(r=1 ->', R(3,4), ', r=1/2 -> 0 single point M=(1/2,0,0); r<1/2 none)')
say('P1 ring meets now axis (y=z=0) only if radius 0, i.e. r=1/2 ->', solve(Eq(r**2 - R(1,4), 0), r))

# P3 swing ring at a: centre cos a, radius sin a; overlap ring r: centre 1/2, radius sqrt(r^2-1/4)
a = symbols('a', positive=True)
say('P3 2a = 180 - a ->', solve(Eq(2*a, 180 - a), a), '; swing ring at 60: centre', cos(pi/3), 'radius', sin(pi/3))
for rv in (R(3,4), 1, R(3,2), 2):
    say('   r =', rv, ' overlap ring radius', sqrt(rv**2 - R(1,4)), ' equals 60-swing ring radius sqrt3/2 ?', simplify(sqrt(rv**2-R(1,4)) - sqrt(3)/2) == 0)

# P4 past/future operator pair
say('P4 r=1/2 tangency of Pp,Pf =', tuple(R(1,2)*(pi_ + fi) for pi_, fi in zip(Pp, Pf)), '(on now axis), |O X| = sqrt3/2')
Xc = (sqrt(3)/2, 0, 0)
say('P4 points on the r=1 ring of Pp,Pf (dist^2 to Pp and Pf both 1):', {n: (d2(q, Pp), d2(q, Pf)) for n, q in (('O', O), ('H', H), ("H'", Hm), ("O'", Om))})

# P5 N mutually 1 lss (his build: pair, triangle, triangle pyramid)
sets = {2: [O, P], 3: [O, Pp, Pf], 4: [O, Pp, Pf, H]}
for N, pts in sets.items():
    assert all(d2(p, q) == 1 for p, q in combinations(pts, 2))
    c = common(pts, 1)
    tang = {tuple(simplify((pi_ + qi)/2) for pi_, qi in zip(p, q)) for p, q in combinations(pts, 2)}
    say(f'P5 N={N}: r=1 common points: {"ring (1-dim)" if N == 2 else c}; r=1/2 tangency 0-points: {len(tang)}')
cen = tuple(sum(p[i] for p in sets[4])/4 for i in range(3))
say('P5 N=4 centre distance^2 to vertices =', d2(cen, O), '(not 1, so no common point; known circumradius sqrt(3/8))')

# P6 N/2 diameters of the C=pi sphere (radius 1/2, centre M)
M = Matrix([half, 0, 0]); import random
random.seed(1); ok = True
for k in range(6):
    u = Matrix([R(random.randint(-9, 9)), R(random.randint(-9, 9)), R(random.randint(1, 9))]); u = u / sqrt(u.dot(u))
    A, B = M + u/2, M - u/2
    ok &= simplify((A-B).dot(A-B)) == 1 and simplify((A+B)/2 - M) == Matrix([0, 0, 0])
say('P6 every diameter pair is 1 lss apart and its now axis passes through M:', ok)
say('P6 can-fail: a mutual-1 triangle as diameters of one radius-1/2 sphere? circumradius 1/sqrt3 vs 1/2 ->', simplify(1/sqrt(3) - half) == 0)

# P7 perception of the same swing ring from both ends
ok = True
for av in (R(30), R(45), R(105, 2), R(60), R(15), R(80)):
    aa = av*pi/180
    thO = 2*aa
    Rp = Matrix([cos(aa) - 1, sin(aa)])           # ring point seen from P=(1,0), P faces -x
    thP = 2*(pi/2 - aa/2)                         # base angle of isosceles O,P,ring point
    from sympy import atan2
    assert abs((atan2(Rp[1], -Rp[0]) - (pi/2 - aa/2)).evalf(50)) < 1e-40  # exact identity, checked to 50 digits
    ok &= simplify(thO + 2*thP - 2*pi) == 0 and simplify(tan(thO/4)*tan(thP/2) - 1) == 0
    say(f'P7 a={av}: observer sees {simplify(thO*180/pi)}, far end sees {simplify(thP*180/pi)}; tan(thO/4)tan(thP/2) = {simplify(tan(thO/4)*tan(thP/2))}; signed (opposite facing) = {simplify(tan(thO/4)*tan(-thP/2))}')
say('P7 invariant holds for all tested a:', ok)

# P8 Reichenbach with no lag
eps, t1 = symbols('epsilon t1')
say('P8 tB = t1 + eps*(t2 - t1) at t2 = t1 ->', simplify(t1 + eps*(t1 - t1)), '(eps drops out)')
print('\n'.join(out))
