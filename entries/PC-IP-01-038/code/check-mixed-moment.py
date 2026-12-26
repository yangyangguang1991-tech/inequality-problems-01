"""Independent arithmetic tests for the mixed fourth moment, using standard libraries."""
from itertools import combinations,product
from fractions import Fraction as F
import json
if not __debug__:raise RuntimeError("Enable assertions")
V=range(8)
def subgroups(n):
    for c in combinations(range(1,8),n-1):
        H=frozenset((0,*c))
        if all(x^y in H for x in H for y in H):yield H
def equality(A,B,G):
    for h in G:
        a={i^A[0] for i in A};b={i^B[0] for i in B}
        if not (a<=h and b<=h):continue
        S=h-b
        if not S:return True
        c=min(S)
        if all({i^x^c for i in a}==a for x in S):return True
    return False
def pairs(a,b):
    return sum((u^v^x) in b for u,v,x in product(a,a,b))
cases=[]
for p in (1,2,4):
    G=list(subgroups(2*p))
    for r in range(p,2*p+1):
        n=eq=0
        for A in combinations(V,p):
            for B in combinations(V,r):
                z=pairs(A,B);M=p*(p*p+(r-p)**2)
                assert z<=M and (z==M)==equality(A,B,G)
                n+=1;eq+=z==M
        cases.append([p,r,n,eq])
# Conjugate integer diagonal eigenvalues by exact reflections and fourth-root phases.
def make(spec,seed):
    vals=[(1,-1,1j,-1j)[(i*i+seed*i+seed//3)%4] for i in V]
    R=[[(8*(i==j)-2*vals[i]*vals[j].conjugate()) for j in V] for i in V]
    return [[sum(R[i][k]*spec[k]*R[j][k].conjugate() for k in V) for j in V] for i in V]
def pauli(A):
    arr=[]
    for u,v in product(V,repeat=2):
        z=(1j**bin(u&v).count('1'))*sum(A[i][i^u]*(-1)**bin(i&v).count('1') for i in V)
        assert z.imag==0 and abs(z)<2**30 and int(z.real)==z.real
        arr.append(int(z.real))
    return arr
# All the complex arithmetic above is integer-valued in each component, below 2**30.
def spec(m):
    return [max(0,min(4,m-4*i)) for i in V]
count=eq=0
for p in (1,2,4):
    for m in range(4*p,8*p+1):
        for j in range(4):
            X=pauli(make(spec(4*p),j))
            Y=pauli(make(spec(m),j+2))
            r=F(m,4)
            assert X[0]==256*p and Y[0]==256*r
            val=F(sum(a*a*b*b for a,b in zip(X,Y)),8*256**4)
            top=p*(p*p+(r-p)**2)
            assert val<=top
            count+=1;eq+=val==top
assert pairs((0,1,2,4),tuple(range(7)))==100
print(json.dumps(dict(cases=cases,extra=count,extraEquality=eq,nonAffine=100)))
