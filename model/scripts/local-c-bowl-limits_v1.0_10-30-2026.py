# Round 40: what the 10-21 "bowl" synchrony (lag = d(Q-d)/(cQ)) forces, and one cosmic-scale reading of it.
import sympy as sp
d, Q, c, H, q0, tL, x = sp.symbols('d Q c H q0 t_L x', positive=True)
# 1. Bowl as a clock setting: T = t + f(d), f = d^2/(cQ). A clock setting is legal (no effect before cause) only while |f'(d)| <= 1/c.
f = d**2 / (c*Q)
print('legal while d <=', sp.solve(sp.Eq(sp.diff(f, d), 1/c), d))   # -> Q/2: inbound becomes instant there
lag = d/c - f
assert sp.simplify(lag - d*(Q-d)/(c*Q)) == 0
# 2. Cosmic reading (uses expansion = SM scaffolding, flagged): comoving distance vs lookback time to third order.
#    a(tau) = 1 + H tau - q0 H^2 tau^2 / 2 ; D/c = integral_{-tL}^{0} da/a
tau = sp.symbols('tau')
a = 1 + H*tau - q0*H**2*tau**2/2
Dc = sp.integrate(sp.series(1/a, tau, 0, 3).removeO(), (tau, -tL, 0))
# invert D/c = x for tL(x) to third order
al, be = sp.symbols('al be')
trial = x + al*x**2 + be*x**3
eq = sp.expand(sp.series(Dc.subs(tL, trial), x, 0, 4).removeO() - x)
sol = sp.solve([eq.coeff(x, 2), eq.coeff(x, 3)], [al, be], dict=True)[0]
print('lookback tL(x=D/c) = x +', sol[al], 'x^2 +', sp.factor(sol[be]), 'x^3')
# Bowl lag in the same units: x - x^2 c/Q  (no x^3 term). Match x^2: Q = 2c/H. Then x^3 term must vanish:
print('bowl needs q0 =', sp.solve(sp.Eq(sol[be], 0), q0))
