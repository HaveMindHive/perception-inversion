# tUrUq 11-09-2026: "the same gap is also between 1723 and 1733"
from sympy import isprime, prevprime, nextprime
from math import log
fold = lambda n: (n % 7, n % 13, n % 19)
lo, hi = prevprime(1729), nextprime(1729)
assert (lo, hi) == (1723, 1733) and not any(isprime(k) for k in range(1724, 1733))
print("consecutive primes:", lo, hi, "gap", hi-lo, "| midpoint", (lo+hi)//2, "= 12^3:", (lo+hi)//2 == 12**3)
print("137/139 midpoint 138 | 1723/1733 midpoint 1728 ; 1729 = midpoint + 1")
print("1729 offsets: -6 from 1723, +4 to 1733")
for n in (1723, 1728, 1729, 1733): print(n, "fold", fold(n), "mod 8", n % 8)
print("avg gap near 1729 ~ ln(1729) =", round(log(1729), 2))
# generic test: how many cubes k^3 are the exact midpoint of the prime gap around them?
hits = [k for k in range(2, 400) if not isprime(k**3) and (prevprime(k**3) + nextprime(k**3)) == 2*k**3]
print("cubes k^3 (k<400) that are exact prime-gap midpoints:", hits)
mids = sum(1 for n in range(1000, 400**3, 997) if not isprime(n) and prevprime(n)+nextprime(n) == 2*n)
print("baseline: share of composite n that are exact gap midpoints ~", round(mids/len(range(1000, 400**3, 997)), 4))
