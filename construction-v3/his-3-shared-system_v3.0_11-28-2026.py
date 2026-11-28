"""His 3 as ONE shared system (11-28-2026). His correction: "its a shared system not two individual systems overlapping.
its shared reality, not cocurrent individual realities". One circle of one (diameter 1 lss), the stationary observer O and the
observer/operator O' at the two ends of its diameter; one doughnut (the circle turned about the tangent at O). Exact sympy checks."""
from sympy import Rational, sqrt, simplify, cos, sin, pi
T = lambda p: (p[0]**2 + p[1]**2 + p[2]**2)**2 - (p[0]**2 + p[2]**2)   # 0 on the doughnut, > 0 outside
d = lambda a, b: sqrt(sum((ai - bi)**2 for ai, bi in zip(a, b)))
O, Op = (0, 0, 0), (1, 0, 0)
Pp, Pm = (Rational(1, 2), 0, sqrt(3)/2), (Rational(1, 2), 0, -sqrt(3)/2)
H = (Rational(1, 2), sqrt(6)/3, sqrt(3)/6)
assert T(O) == 0 and T(Op) == 0 and d(O, Op) == 1                       # O focal point, O' on the outer reach, now = 1 lss diameter
assert all(simplify(T((cos(a), 0, sin(a)))) == 0 for a in (pi/6, pi/3, pi/2))  # the operator's past/future path is the outer reach
assert all(simplify(d(P, q)) == 1 for P in (Pp, Pm) for q in (O, Op))   # projected operator 1 lss from both observers
assert [simplify(d(H, q)) for q in (O, Op, Pp)] == [1, 1, 1] and simplify(T(H)) > 0   # hidden third: 1 lss from all, outside
assert d(Pp, Pm) == sqrt(3)
print("all checks True")
