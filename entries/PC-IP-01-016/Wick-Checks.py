# SPDX-License-Identifier: MIT
"""Independent checks on the fifth coefficient. Python 3.11+."""
from collections import Counter
from itertools import permutations,combinations,product
from math import prod

def require(b):
    if not b:
        raise ArithmeticError("identity failure")

def main():
    patterns = Counter()
    for perm in permutations(range(5)):
        patterns[sum(j<2 for j in perm[:2])] += 1
    require(patterns == {0:36,1:72,2:12})
    count=0
    for front in product(range(-2,3),repeat=5):
        x=front+(-sum(front),)
        e=sum(prod(s) for s in combinations(x,5))
        p=lambda i:sum(v**i for v in x)
        require(30*e==6*p(5)-5*p(2)*p(3))
        count+=1
    print("Pairing counts", sorted(patterns.items()))
    print("Centered integer lists",count)
    for v in [[(1,0),(0,1),(-1,-1)],[(1,1),(1,-2),(-2,1),(0,0)],
              [(1,-3),(2,1),(2,2),(-2,4),(-3,-4)]]:
        ids=range(len(v))
        def t(i,j):return sum(a*b for a,b in zip(v[i],v[j]))
        def t2(i,j):return sum(t(i,r)*t(r,j) for r in ids)
        def t3(i,j):return sum(t2(i,r)*t(r,j) for r in ids)
        k=sum(t2(i,i) for i in ids)
        rhs=sum(12*k*t(i,j)**3+72*t3(i,j)*t(i,j)**2+
                36*t2(i,i)*t(i,j)*t2(j,j) for i,j in product(ids,repeat=2))
        lhs=0
        for i,j,a,b in product(ids,repeat=4):
            rr=(a,a,b,b,b)
            matrix=[[t(g,h) for h in rr] for g in (i,i,j,j,j)]
            lhs+=sum(prod(matrix[n][p] for n,p in enumerate(perm))
                     for perm in permutations(range(5)))
        require(lhs==rhs)
        print("Gram size",len(v),"Wick sum",lhs)
if __name__=="__main__":
    main()
