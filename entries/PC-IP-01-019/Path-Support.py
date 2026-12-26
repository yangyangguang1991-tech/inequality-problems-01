# SPDX-License-Identifier: MIT
"""Exhaust the four-site pinned determinants with rational edge factors."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations,product
from math import prod
V=range(4)
E=list(combinations(V,2))
def path(edges,allowed):
    seen={0} & allowed
    for _ in V:
        for i,j in edges:
            if i in seen and j in allowed:seen.add(j)
            if j in seen and i in allowed:seen.add(i)
    return 1 in seen

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    words=list(product([-1,1],repeat=4))
    total=hits=0
    for flags in product([0,1],repeat=6):
        edges={e for e,on in zip(E,flags)if on}
        if not path(edges,set(V)):continue
        def wt(s):
            return prod(1+F(s[i]*s[j],i+j+2) for i,j in edges)
        c=defaultdict(F)
        for a,b in product(words,repeat=2):
            if a[0]!=1 or b[0]!=-1 or a[1]==b[1]:continue
            c[tuple((x+y)//2 for x,y in zip(a,b))]+=a[1]*wt(a)*wt(b)
        allowed=set()
        for j in product([-1,0,1],repeat=4):
            D={i for i in V if not j[i]}
            assert c[j]>=0
            assert (c[j]>0)==path(edges,D)
            assert c[j]==c[tuple(-v for v in j)]
            if c[j]>0:allowed.add(j)
        for fields in [(1,1,1,1),(2,3,4,5),(9,3,1,27)]:
            h=lambda j:sum(a*b for a,b in zip(j,fields))
            degree=max(map(h,allowed))
            assert degree==sum(fields)-min(sum(fields[i]for i in D)
                for n in range(2,5) for D in combinations(V,n)if path(edges,set(D)))
            hits+=1
        total+=1
    print("Graphs with a terminal path:",total)
    print("Exact degree checks:",hits)
if __name__=="__main__":main()
