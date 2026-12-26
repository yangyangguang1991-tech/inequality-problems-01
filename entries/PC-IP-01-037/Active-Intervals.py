# SPDX-License-Identifier: MIT
"""Check the interval dichotomy and the rank-by-rank fourth-order witnesses."""
from itertools import product

def cases(d):
    flags=[{1}|{j+2 for j in range(d-2) if b>>j&1} for b in range(1<<(d-2))]
    counts=[0,0]
    for A,B in product(flags,repeat=2):
        marks=sorted({0,d}|(A&B))
        switch=any(any(l<i<h for i in A) and any(l<j<h for j in B)
                   for l,h in zip(marks,marks[1:]))
        separated=all(any(min(i,j)<=k<=max(i,j) for k in marks) for i,j in product(A,B))
        assert separated!=switch
        counts[int(switch)]+=1
        if separated:
            continue
        both=sorted(A|B)
        p,q=next((p,q) for p,q in zip(both,both[1:]) if
                 ((p in A-B and q in B-A) or (q in A-B and p in B-A)))
        if p in B:
            A,B=B,A
        assert p>=2 and q<d
        # Multiply both diagonals by 25 and take the sine to be 3/5.
        for i,j in product(A,B):
            x=[25*int(k<i) for k in range(d)]
            y=[25*int(k<j) for k in range(d)]
            if i==p:
                x[p-1]-=9
                x[p]+=9
            if p<j<=q:
                assert j==q
                y[p]-=9
                y[q]+=9
            loss=625*min(i,j)-sum(a*b for a,b in zip(x,y))
            assert loss==(81 if (i,j)==(p,q) else 0)
    assert sum(counts)==4**(d-2)
    print("Dimension",d,"square root",counts[0],"fourth root",counts[1])

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for d in (2,4,8):
        cases(d)
