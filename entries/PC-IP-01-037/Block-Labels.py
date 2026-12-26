# SPDX-License-Identifier: MIT
"""Finite checks on the change of block labels and the one-list obstruction."""
from itertools import combinations, product
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
count=relations=0
for n in [2,4,8]:
    for plus in combinations(range(n),n//2):
        f=[1 if x in plus else -1 for x in range(n)]
        def sign(a):
            c=f[0]*f[a]
            return c if all(f[x^a]==c*f[x] for x in range(n)) else 0
        if any(sign(a)==1 for a in range(1,n)):
            continue
        count+=1
        shifts=[a for a in range(n) if sign(a)==-1]
        assert len(shifts)<=1
        minus=[x for x in range(n) if f[x]<0]
        order=list(plus)+([x^shifts[0] for x in plus] if shifts else minus)
        assert sorted(order)==list(range(n))
        pi={x:j for j,x in enumerate(order)}
        e=n//2
        for a,b,s,t in product(range(n),range(n),range(2),range(2)):
            for u in [0]+shifts:
                z=a^b^u
                flip=int(sign(u)<0)^s^t
                for x in range(n):
                    assert f[x^a]*(-1)**s==f[x^z^b]*(-1)**(t+flip)
                    assert pi[x^a]^(s*e) == pi[x^z^b]^(t*e)^(flip*e)
                relations+=1
print("Balanced functions without a period:",count)
print("Relations tested:",relations)
for d in (4,8,16,32):
    m=d//2
    for t in (F(1,3),F(1,2),F(3,4)):
        for i in range(1,m+1):
            for j in (1,m+1):
                A=[int(k<i) for k in range(d)]
                B=[int(k<j) for k in range(d)]
                if i==m:
                    A[m-1]-=t*t
                    A[m]+=t*t
                if j==m+1:
                    B[m]-=t*t
                    B[m+1]+=t*t
                loss=min(i,j)-sum(x*y for x,y in zip(A,B))
                assert loss==(t**4 if i==m and j==m+1 else 0)
print("Every active diagonal deficit checked in four dimensions of the register")
