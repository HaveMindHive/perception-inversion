"""Is the fold map F(n)=n/(Q-n) an inversion rR=a^2 in disguise? Exact check with fractions."""
from fractions import Fraction as Fr
for Q in (1729, 30, 7*13, 1001):
    F = lambda n: Fr(n)/(Q-n)
    ns = [n for n in range(-50, Q-1) if n != Q]
    # 1) inversion form: r*R = Q with R = Q-n (distance from the pole) and r = F(n)+1
    assert all((F(n)+1)*(Q-n) == Q for n in ns)
    # 2) fixed points of F: exactly n=0 and n=Q-1
    fixed = [n for n in range(-5*Q, Q) if n != Q and F(n) == n]
    assert fixed == [0, Q-1], fixed
    # 3) Gilinsky-type visual-space map d' = A d/(A+d) is Q*F(d) when A = -Q
    A = -Q
    assert all(Fr(A*n)/(A+n) == Q*F(n) for n in ns if n != Q)
    print(f"Q={Q}: r*R=Q holds, fixed points {fixed}, Gilinsky(A=-Q) = Q*F")
