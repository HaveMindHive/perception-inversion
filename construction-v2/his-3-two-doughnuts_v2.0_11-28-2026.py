"""His 3 built from his words (11-28-2026): two horn-torus pulses 1 lss apart sharing the diameter of now.
Exact sympy; numeric (mpmath) only for the overlap volume, labelled. See prereg_v2.0_11-28-2026.txt."""
from sympy import (symbols, sqrt, Rational as Q, simplify, acos, deg, solve, Matrix, pi, N,
                   factor, expand, cos, sin, nsimplify)
import mpmath as mp

x, y, z, t = symbols('x y z t', real=True)
h = Q(1, 2)
S = x**2 + y**2 + z**2
FA = S**2 - (x**2 + z**2)                                   # O's doughnut, axis = y through O
FB = ((x-1)**2 + y**2 + z**2)**2 - ((x-1)**2 + z**2)        # placement A: axis x=1 parallel y
FBx = ((x-1)**2 + y**2 + z**2)**2 - ((x-1)**2 + y**2)       # placement B: axis x=1 parallel z
on = lambda F, p: simplify(F.subs(dict(zip((x, y, z), p)))) == 0
inside = lambda F, p: simplify(F.subs(dict(zip((x, y, z), p)))) <= 0   # solid: S^2 <= rho^2
ang = lambda u, v: simplify(acos(Matrix(u).dot(Matrix(v)) / (Matrix(u).norm()*Matrix(v).norm())))
out = []
def say(*a): out.append(' '.join(str(s) for s in a)); print(*a)

O, Op = (0, 0, 0), (1, 0, 0)
say('sanity: O on A', on(FA, O), '| O on B', on(FB, O), '| Op on A', on(FA, Op), '| Op on B', on(FB, Op))

# P1: factor the difference of the two surfaces
SA, SB = S, S - 2*x + 1
say('P1  FA-FB =', factor(expand(FA - FB)))
say('    (expected (2x-1)(SA+SB-1) form): x=1/2 plane, or sphere SA+SB=1 =', expand(SA + SB - 1))
sph = expand(SA + SB - 1)                    # 2(x^2-x+y^2+z^2): the C=pi sphere on the now diameter
say('    on the sphere S=x, FA becomes', expand(FA.subs(y**2, x - x**2 - z**2).subs(S, x)) if False else simplify((x**2 - (x**2+z**2))), '-> z=0: the circle of one')
spiric = expand(FA.subs(x, h))
say('    mirror-plane curve x=1/2:', spiric, '= 0   [spiric section of Perseus]')
# normals along the circle of one
gA, gB = [Matrix([F.diff(v) for v in (x, y, z)]) for F in (FA, FB)]
cpt = {x: h + cos(t)/2, y: sin(t)/2, z: 0}
cr = simplify(gA.subs(cpt).cross(gB.subs(cpt)))
say('    normals cross product along circle of one =', cr.T, '-> tangent (kissing) all along it')

# P2/P3/R projection readings
s3 = sqrt(3)/2
P = [(h, 0, s3), (h, 0, -s3)]; Qp = [(1, 0, 1), (1, 0, -1)]; R = [(cos(1), 0, sin(1))]
say('P2  P+- on A,B:', [(on(FA, p), on(FB, p)) for p in P])
say('P3  Q+- on A,B:', [(on(FA, p), on(FB, p)) for p in Qp], '| |OQ| =', sqrt(2))
say('    R (arc 1) on A,B:', on(FA, R[0]), on(FB, R[0]), '| |R O\'| =', simplify(sqrt((cos(1)-1)**2 + sin(1)**2)))
say('    |P+P-| =', sqrt(3), '| angle P+ O P- =', deg(ang(P[0], P[1])), '| angle at O to P+ from axis =', deg(ang(P[0], (1, 0, 0))))
nA, nB = gA.subs(dict(zip((x, y, z), P[0]))), gB.subs(dict(zip((x, y, z), P[0])))
say('    doughnuts cross at P+ at angle', deg(ang(list(nA), list(nB))))
top = (h, h, 0)
say('    top of circle of one on spiric curve:', on(spiric.subs(x, h) if False else FA, top) and on(FB, top),
    '| angle from O off axis =', deg(ang(top, (1, 0, 0))))

# Cassini check: product of distances to foci F+-=(1/2,0,+-1/2) squared, on the mirror plane
cas = expand(((y**2 + (z-h)**2)*(y**2 + (z+h)**2)) - Q(1, 4))
say('    Cassini: |XF+|^2|XF-|^2 - 1/4 minus curve =', simplify(cas - spiric), '-> foci (1/2,0,+-1/2), product of distances 1/2 = c*sqrt2 squared: convex borderline (flat vertices)')
say('    foci = centres of squares O,O\',Q+-; angle from O =', deg(ang((h, 0, h), (1, 0, 0))))
# spiric curve: y^2 = sqrt(1/4+z^2) - 1/4 - z^2 ; distance r from now axis
u = sqrt(Q(1, 4) + z**2) - Q(1, 4) - z**2
say('    check y^2 form:', simplify(spiric.subs(y, sqrt(u))) == 0, '| r^2 = y^2+z^2 =', simplify(u + z**2))
say('    angular half-width from O: time', deg(acos(h/1)), ' up', deg(ang(top, (1, 0, 0))))
say('    series of y^2 near z=0:', (u).series(z, 0, 6))
L = mp.quad(lambda zz: mp.sqrt(1 + mp.diff(lambda w: mp.sqrt(mp.sqrt(0.25+w*w)-0.25-w*w), zz)**2), [-mp.sqrt(3)/2+1e-12, 0, mp.sqrt(3)/2-1e-12])
Ar = 2*mp.quad(lambda zz: mp.sqrt(mp.sqrt(0.25+zz*zz)-0.25-zz*zz), [-mp.sqrt(3)/2, mp.sqrt(3)/2])
say('    [numeric] spiric curve area', mp.nstr(Ar, 12), ' perimeter', mp.nstr(2*L, 10))

# P4/P5 hidden thirds above the axis
Hf, Hp, T = (h, sqrt(6)/3, sqrt(3)/6), (h, sqrt(6)/3, -sqrt(3)/6), (h, s3, 0)
dist = lambda a, b: simplify(sqrt(sum((ai-bi)**2 for ai, bi in zip(a, b))))
say('P4  Hf dists to O,O\',P+:', dist(Hf, O), dist(Hf, Op), dist(Hf, P[0]), '| inside A?', inside(FA, Hf), ' inside B?', inside(FB, Hf))
say('    T=(1/2,sqrt3/2,0) inside A?', inside(FA, T), ' inside B?', inside(FB, T))
around = lambda p: simplify(acos(Matrix([p[1], p[2]]).dot(Matrix([0, 1])) / Matrix([p[1], p[2]]).norm()))
say('P5  around now axis from P+: Hf', deg(around(Hf)), N(deg(around(Hf)), 8), ' Hp', deg(around(Hp)), N(deg(around(Hp)), 8))
say('    Hf-Hp around axis', simplify(around(Hp) - around(Hf)), '=', N(deg(around(Hp) - around(Hf)), 8), 'deg; cos =', simplify(cos(around(Hp)-around(Hf))))
say('    |HfHp| =', dist(Hf, Hp), ' angle Hf O Hp =', deg(ang(Hf, Hp)), N(deg(ang(Hf, Hp)), 8))
say('    ring closure with mirror below: 4*arccos(1/3)+2*arccos(7/9) =', simplify(N(4*acos(Q(1, 3)) + 2*acos(Q(7, 9)), 30) - N(2*pi, 30)))

# P6/P10 placement B
say('P6  P+- on crossed B:', [on(FBx, p) for p in P])
ts = solve(FA.subs({x: h, z: y}), y)
say('P10 crossed-B fixed points (1/2,t,t), t =', ts, '| angle off axis from O:', [N(deg(ang((h, tt, tt), (1, 0, 0))), 8) for tt in ts if tt.is_real])
say('    on crossed B too:', [on(FBx, (h, tt, tt)) for tt in ts if tt.is_real])

# P7 hemisphere: B solid lies in x>=0, touching x=0 only at O
say('P7  min x over B solid: rho_B<=1 gives (x-1)^2<=1 -> x>=0; FB at (0,y,z):', factor(FB.subs(x, 0)))

# P9 overlap volume (numeric): slice at height y, each solid is an annulus rho in [1/2-w, 1/2+w], w=sqrt(1/4-y^2)
def lens(r1, r2, d=1):
    if d >= r1 + r2: return mp.mpf(0)
    if d <= abs(r1 - r2): return mp.pi*min(r1, r2)**2
    a = r1*r1*mp.acos((d*d + r1*r1 - r2*r2)/(2*d*r1)) + r2*r2*mp.acos((d*d + r2*r2 - r1*r1)/(2*d*r2))
    return a - mp.sqrt((-d+r1+r2)*(d+r1-r2)*(d-r1+r2)*(d+r1+r2))/2
def ov(yy):
    w = mp.sqrt(0.25 - yy*yy); a, b = 0.5 + w, 0.5 - w        # outer, inner radii
    return lens(a, a) - 2*lens(a, b) + lens(b, b)             # annulus-annulus overlap (inclusion-exclusion)
mp.mp.dps = 20
V = mp.quad(ov, [-0.5, 0, 0.5]); VT = mp.pi**2/4
say('P9  [numeric] overlap volume', mp.nstr(V, 12), ' one doughnut', mp.nstr(VT, 12), ' fraction', mp.nstr(V/VT, 10))
say('    y=0 slice = vesica of unit disks, exact area', simplify(2*pi/3 - sqrt(3)/2))

# generic: separation d instead of 1 (doughnut size fixed, reach 1)
d = symbols('d', positive=True)
FBd = ((x-d)**2 + y**2 + z**2)**2 - ((x-d)**2 + z**2)
say('GEN FA-FBd factor:', factor(expand(FA - FBd)))
yt = solve(FA.subs({x: d/2, z: 0}), y)
say('    top point y at x=d/2:', yt, '-> off-axis angle 45 only if d=1; time points z^2 =', solve(FA.subs({x: d/2, y: 0}), z))

open(__file__.replace('.py', '_results.txt').replace('his-3-two-doughnuts_v2.0_11-28-2026_results', 'results_v2.0_11-28-2026'), 'w').write('\n'.join(out) + '\n')
