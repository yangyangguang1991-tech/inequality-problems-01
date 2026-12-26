# SPDX-License-Identifier: MIT
"""Compare the dimension-five cap rule on one triple with the original tests."""
from itertools import combinations, product
from fractions import Fraction as Q

V = (0, 1, 2)
edges = tuple(combinations(V, 2))
def caps(s, p, z):
    # The three minima under each of the eight pair assignments.
    for which in product(*edges):
        a = list(s)
        for (i, j), h in zip(edges, which):
            a[h] = min(a[h], p[h, i+j-h])
        if sum(a) > -z:
            return None
    c = []
    for i in V:
        j, k = (h for h in V if h != i)
        c.append(min(1, p[j,k]+p[k,j]-z))
    for i in V:
        j, k = (h for h in V if h != i)
        if p[j,i]+p[k,i] > s[i]-z:
            c[j] = min(c[j],s[i]-z-p[k,i])
            c[k] = min(c[k],s[i]-z-p[j,i])
    return tuple(c) if min(c) >= -1 and sum(c) >= z else None

def original_tests():
    # Build every choice of one marked coordinate on every nonempty subset.
    # A slot below is a pair (mask, member).
    tests = []
    for A in range(8):
        T = A ^ 7
        subsets = [x for x in range(1,8) if x&T == x]
        for f in product(*([i for i in V if x>>i&1] for x in subsets)):
            plus = [(A,i) for i in V if A>>i&1]
            groups = [[(A|x,i) for x,y in zip(subsets,f) if i == y]
                      for i in V if T>>i&1]
            tests.append((plus,groups))
    assert len(tests) == 34
    return sorted(tests,key=lambda row:-len(row[0]))
tests = original_tests()

def partial(s,p):
    v = {(1<<i,i):s[i] for i in V}
    v.update({((1<<i)|(1<<j),i):v0 for (i,j),v0 in p.items()})
    return v

def direct(v,t,z):
    for i in V:
        v[7,i] = t[i]
    for lhs,rhs in tests:
        a = sum(v[u] for u in lhs)
        for group in rhs:
            a -= min(v[u] for u in group)
        if a < z:
            return False
    return True

def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    levels = (-1,0,1)
    terminals = list(product(levels,repeat=3))
    slots = [(i,j) for i in V for j in V if i != j]
    for z in (0,1):
        count = feasible = 0
        for w in product(levels,repeat=9):
            s,p = w[:3],dict(zip(slots,w[3:]))
            v = partial(s,p)
            c = caps(s,p,z)
            good = [t for t in terminals if direct(v,t,z)]
            assert (c is not None) == bool(good)
            if good:
                assert c in good
                assert c == tuple(map(max,zip(*good)))
                feasible += 1
            count += 1
        print("z",z,"arrays",count,"terminal vectors",count*len(terminals),"extendible",feasible)
    for den,rows in [(20,((7,-9,-9,19),(7,-9,7,3),(0,14,14,-20))),
                     (30,((0,-26,-16,30),(-3,13,13,-11),(0,8,20,-16)))]:
        s = [Q(row[0],den) for row in rows]
        t = [Q(row[3],den) for row in rows]
        p = {(i,j):Q(rows[i][a],den) for i in V
             for a,j in enumerate([u for u in V if u != i],1)}
        z = Q(1,10)
        c = caps(s,p,z)
        assert direct(partial(s,p),t,z)
        assert c is not None and direct(partial(s,p),c,z)
        assert all(x <= y for x,y in zip(t,c))
        print("denominator",den,"greatest extension",*(str(x) for x in c))

if __name__ == "__main__":
    main()
