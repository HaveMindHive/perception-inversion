"""Exact enumeration of closed connected plaquette sets in Z^4 containing a fixed plaquette.
closed = every link lies in >= 2 plaquettes of the set. Complete generation:
  open state  -> branch on the 5 other plaquettes through the first deficient link
  closed state-> branch on every plaquette sharing a link with the set
"""
import sys, time
from itertools import combinations
K = int(sys.argv[1]) if len(sys.argv) > 1 else 10

def plaq_links(p):
    x, mu, nu = p
    def shift(x, d):
        y = list(x); y[d] += 1; return tuple(y)
    return frozenset([(x, mu), (x, nu), (shift(x, mu), nu), (shift(x, nu), mu)])

def plaqs_of_link(l):
    x, mu = l
    out = []
    for nu in range(4):
        if nu == mu: continue
        a, b = min(mu, nu), max(mu, nu)
        y = list(x); y[nu] -= 1
        out.append((x, a, b)); out.append((tuple(y), a, b))
    return out

p0 = ((0, 0, 0, 0), 0, 1)
count = {}
seen = set()
nodes = 0

def rec(S, mult):
    global nodes
    nodes += 1
    key = frozenset(S)
    if key in seen: return
    seen.add(key)
    deficient = sorted(l for l, m in mult.items() if m == 1)
    if not deficient:
        count[len(S)] = count.get(len(S), 0) + 1
    if len(S) == K: return
    if deficient:
        cands = [q for q in plaqs_of_link(deficient[0]) if q not in S]
    else:
        cands = set()
        for l in mult:
            for q in plaqs_of_link(l):
                if q not in S: cands.add(q)
    for q in cands:
        S.add(q)
        for l in plaq_links(q): mult[l] = mult.get(l, 0) + 1
        rec(S, mult)
        for l in plaq_links(q):
            mult[l] -= 1
            if mult[l] == 0: del mult[l]
        S.remove(q)

t = time.time()
S = {p0}; mult = {l: 1 for l in plaq_links(p0)}
rec(S, mult)
print("K =", K, "nodes", nodes, "time %.1fs" % (time.time() - t))
for k in sorted(count): print("N_%d = %d" % (k, count[k]))
print("sizes < 6 found:", [k for k in count if k < 6])
