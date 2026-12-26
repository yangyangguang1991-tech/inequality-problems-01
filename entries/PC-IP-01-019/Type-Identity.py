# SPDX-License-Identifier: MIT
"""Check support separation by vertex subsets of small graphs, and the parallel identity."""
from fractions import Fraction as F
from itertools import combinations
if not __debug__:raise RuntimeError("Assertions must be enabled")
def component(E,U,a):
    C={a}
    while True:
        D=C|{v for x,y in E if x in U and y in U and (x in C or y in C) for v in (x,y)}
        if C==D:return C
        C=D
def support(E,e,V):
    x,y=e
    return {i for i in range(1<<len(V)) if (i>>x)&1 and
            y in component(E-{e},{v for v in V if (i>>v)&1},x)}
counts=[]
for n in (3,4,5):
    V=set(range(n));L=list(combinations(sorted(V),2))
    seen=0
    for mask in range(1<<len(L)):
        E={e for j,e in enumerate(L) if mask>>j&1}
        if len(E)<n+1:continue
        S={e:support(E,e,V) for e in E}
        for e,f in combinations(E,2):
            if component(E-{e,f},V,0)!=V:continue
            assert S[e]!=S[f]
            seen+=1
    counts.append(seen)
def sinh(x):return (x-1/x)/2
for a,b in combinations(map(F,range(2,17)),2):
    for X,Y in [(3,2),(2,3),(4,4)]:
        assert sinh(a)*(b*X-Y/b)-sinh(b)*(a*X-Y/a)==sinh(a/b)*(X-Y)
print("Eligible edge pairs by order",counts)
print("Parallel-edge identities verified")
