"""Navier-Stokes bridge checks (v1.0, 11-09-2026). Run: /opt/miniconda3/bin/python3 <this file>
B1 NS residual scales exactly: R[u_l](x,t) = l^3 R[u](l x, l^2 t) for ANY fields (so solutions map to solutions).
B2 L^3 norm is invariant under that rescaling (the 'chart-free' size); L^2 energy is not.
B3 F(n)=n/(Q-n) in the chart w=n/(Q-1-n) is the pure dilation w -> w/Q, i.e. NS-type scaling with l = 1/Q (time 1/Q^2).
B4 a moving-observer re-chart z -> (z+tau)/(1-tau z) is NOT a similarity (pole at finite z, non-constant |dz'/dz|),
   so it is not an NS symmetry; only its value at one point (a local zoom l = |dz'/dz|) is.
"""
import sympy as sp

x, y, z, t, l, nu = sp.symbols('x y z t lambda nu', positive=True)
X = (x, y, z)


def residual(u, p):
    R = []
    for i in range(3):
        R.append(sp.diff(u[i], t) + sum(u[j] * sp.diff(u[i], X[j]) for j in range(3))
                 + sp.diff(p, X[i]) - nu * sum(sp.diff(u[i], X[j], 2) for j in range(3)))
    return R, sum(sp.diff(u[i], X[i]) for i in range(3))


def B1_B2():
    # arbitrary (non-solution) smooth test fields: the identity must hold for any fields
    U = lambda a, b, c, s: (sp.sin(a) * sp.exp(-s) * b + c ** 2, a * b * s + sp.cos(c), sp.exp(-a ** 2) * s ** 2 + b)
    P = lambda a, b, c, s: a * b * c + sp.sin(s * a)
    u = [l * comp for comp in U(l * x, l * y, l * z, l ** 2 * t)]
    p = l ** 2 * P(l * x, l * y, l * z, l ** 2 * t)
    R_l, div_l = residual(u, p)
    a, b, c, s = sp.symbols('a b c s')
    R0, div0 = residual(list(U(x, y, z, t)), P(x, y, z, t))
    sub = {x: l * x, y: l * y, z: l * z, t: l ** 2 * t}
    for i in range(3):
        assert sp.simplify(R_l[i] - l ** 3 * R0[i].subs(sub, simultaneous=True)) == 0
    assert sp.simplify(div_l - l ** 2 * div0.subs(sub, simultaneous=True)) == 0
    # norms on a radial profile u = l f(l r)
    r = sp.symbols('r', positive=True)
    f = sp.exp(-r ** 2)
    L3 = sp.integrate(4 * sp.pi * r ** 2 * (l * f.subs(r, l * r)) ** 3, (r, 0, sp.oo))
    L3_0 = sp.integrate(4 * sp.pi * r ** 2 * f ** 3, (r, 0, sp.oo))
    assert sp.simplify(L3 - L3_0) == 0
    E = sp.integrate(4 * sp.pi * r ** 2 * (l * f.subs(r, l * r)) ** 2, (r, 0, sp.oo))
    E0 = sp.integrate(4 * sp.pi * r ** 2 * f ** 2, (r, 0, sp.oo))
    assert sp.simplify(E - E0 / l) == 0
    print('B1 PASS: NS residual scales as l^3, divergence as l^2 (exact, arbitrary fields)')
    print('B2 PASS: ||u_l||_L3^3 = ||u||_L3^3 (scale-free); energy scales 1/l')


def B3():
    Q, n = sp.symbols('Q n')
    F = n / (Q - n)
    w = lambda v: v / (Q - 1 - v)
    assert sp.simplify(w(F) - w(n) / Q) == 0
    print('B3 PASS: w(F(n)) = w(n)/Q  -> F is the discrete zoom l=1/Q (fixed points observer 0 and Q-1)')


def B4():
    zz, tau = sp.symbols('z tau')
    M = (zz + tau) / (1 - tau * zz)
    dM = sp.simplify(sp.diff(M, zz))
    assert sp.simplify(dM - (1 + tau ** 2) / (1 - tau * zz) ** 2) == 0
    assert sp.diff(dM, zz) != 0                       # non-constant scale -> not a similarity
    assert sp.limit(M, zz, sp.oo) == -1 / tau         # infinity (hole) is moved: only tau=0 keeps it
    print('B4 PASS: observer re-chart has scale (1+tau^2)/|1-tau z|^2, varies in space; NS symmetry only if tau=0')


if __name__ == '__main__':
    B1_B2(); B3(); B4(); print('ALL PASS')
