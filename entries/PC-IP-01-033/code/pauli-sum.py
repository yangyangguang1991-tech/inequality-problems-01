"""Exact Pauli checks of (Z1) and selected instances of (Z4), without dependencies.
Run with Python 3.9+ and assertions enabled. These are finite samples only.
"""
from itertools import combinations
from functools import reduce
from fractions import Fraction
from math import prod
from operator import xor
import json
if not __debug__:raise RuntimeError('Enable assertions.')
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def conj(x):return (x[0],-x[1])
def scal(x,t):return (x[0]*t,x[1]*t)
def norm(x):return x[0]**2+x[1]**2
D=range(16)
def frame(mode):
    M=[[(int(j==i),0) for j in D] for i in D]
    scale=1
    if mode=='complex11':
        # Gaussian integer Householder reflection confined to eleven labels.
        h=[(1,(i%3)-1) if i<11 else (0,0) for i in D]
        den=sum(map(norm,h))
        M=[[sub(scal(M[i][j],den),scal(mul(h[i],conj(h[j])),2)) for j in D] for i in D]
        scale=den**2
    if mode=='real16':
        # Two real block rotations joined by a Walsh transform.
        M=[[((-1)**bin(i&j).count('1'),0) for j in D] for i in D]
        for shift in [1,5]:
            for i in D:
                j=i^shift
                if i<j:
                    a,b=M[i],M[j]
                    M[i]=[add(scal(x,3),scal(y,4)) for x,y in zip(a,b)]
                    M[j]=[sub(scal(y,3),scal(x,4)) for x,y in zip(a,b)]
        scale=16*25**2
    for i in D:
        for j in D:assert reduce(add,[mul(M[k][i],conj(M[k][j])) for k in D])==(scale*int(i==j),0)
    return M,scale
def pauli(M,scale,weights):
    psi=[reduce(add,[scal(mul(M[i][k],conj(M[j][k])),w) for k,w in enumerate(weights)]) for i in D for j in D]
    assert sum(map(norm,psi))==scale**2*sum(x*x for x in weights)
    total=0
    for shift in range(256):
        v=[mul(conj(psi[i^shift]),psi[i]) for i in range(256)]
        for i in range(8):
            t=1<<i
            for j in range(256):
                if not j&t:
                    v[j],v[j+t]=add(v[j],v[j+t]),sub(v[j],v[j+t])
        total+=sum(norm(z)**2 for z in v)
    return Fraction(total,256*scale**8)
def det(M,A,B):
    if len(A)==1:return M[A[0]][B[0]]
    return reduce(add,[scal(mul(M[A[0]][j],det(M,A[1:],B[:k]+B[k+1:])),(-1)**k) for k,j in enumerate(B)])
groups={}
for A in combinations(D,4):
    if reduce(xor,A)==0:groups.setdefault(tuple(sorted(i^A[0] for i in A)),[]).append(A)
def ab(M,scale,weights):
    Q=list(combinations(range(len(weights)),4))
    x=[prod(weights[i] for i in A) for A in Q]
    T=[[reduce(add,[det(M,P,A) for P in g]) for g in groups.values()] for A in Q]
    AA=0;BB=0
    for i,t in enumerate(T):
        BB+=sum(map(norm,t))*x[i]**2
        for j,u in enumerate(T):
            AA+=norm(reduce(add,[mul(conj(z),w) for z,w in zip(t,u)]))*x[i]*x[j]
    return Fraction(AA,scale**8),Fraction(BB,scale**4)
def check(weights):
    t=[x*x for x in weights]
    c=sum(prod(t[i] for i in A) for A in combinations(range(8),4) if reduce(xor,A)==0)
    d=prod(weights[:8])
    iv=7*sum(x*x for x in t)**2-6*sum(x**4 for x in t)
    opt=iv+168*c+1344*d
    denom=sum(t)**4
    out=dict(weights=weights,maximum=str(Fraction(opt,denom)),checks=[])
    for mode in ['standard','complex11','real16']:
        M,s=frame(mode)
        f=pauli(M,s,weights)
        a,b=ab(M,s,weights)
        assert f<=iv+96*a+72*b<=opt
        assert a-b<=14*d and b<=c
        if mode=='standard':assert f==opt and b==c and a-b==14*d
        if mode!='standard':assert f<opt
        out['checks'].append(dict(mode=mode,purity=str(f/denom),spectralSlack=str((c-b)/denom),
                                  determinantSlack=str((14*d+b-a)/denom),defect=str((iv+96*a+72*b-f)/denom)))
    return out
print(json.dumps([check([9,8,7,6,5,4,3,2]),check([9,8,7,6,5,4,3,2,1])],indent=2))
