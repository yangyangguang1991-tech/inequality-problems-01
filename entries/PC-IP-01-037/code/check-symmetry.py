"""Exact Pauli and exterior checks of the cross-term inequalities.
Python 3.9+ standard library. All calculations use Gaussian integers and rationals.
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

def col(d,j,side,rotate):
    e=[(int(i==j),0) for i in range(d)]
    if not rotate:return e,1
    v=[[(1,0),(0,1),(1,1),(1,-1)][(i+side*(1+2*(i//3)))%4] for i in range(d)]
    n=sum(map(norm,v))
    return [sub(scal(z,n),scal(mul(w,conj(v[j])),2)) for z,w in zip(e,v)],n*n
def frame(d,r,side,rotate):
    C=[col(d,i,side,rotate) for i in range(r)]
    s=C[0][1]
    assert all(x[1]==s for x in C)
    V=[x[0] for x in C]
    for i,c in enumerate(V):
        for j,e in enumerate(V):
            assert reduce(add,[mul(x,conj(y)) for x,y in zip(c,e)])==(s*int(i==j),0)
    return V,s
def matrix(V,m):
    D=range(len(V[0]))
    return [[reduce(add,[scal(mul(c[i],conj(c[j])),w) for c,w in zip(V,m)]) for j in D] for i in D]
def walsh(values):
    a=list(values)
    n=len(a)
    s=1
    while s<n:
        for i in range(0,n,2*s):
            for j in range(i,i+s):
                a[j],a[j+s]=add(a[j],a[j+s]),sub(a[j],a[j+s])
        s*=2
    return a
def pauli(C):
    psi=sum(C,[])
    n=len(psi)
    return sum(sum(norm(z)**2 for z in walsh(mul(conj(psi[i^s]),psi[i]) for i in range(n))) for s in range(n))
def cross(A,B):
    # X from the two real Pauli expectation arrays, Y from |Tr(APBQ)|^4.
    a=sum(A,[]);b=sum(B,[])
    n=len(a)
    X=Y=R=0
    for s in range(n):
        aa=walsh(mul(conj(a[i^s]),a[i]) for i in range(n))
        bb=walsh(mul(conj(b[i^s]),b[i]) for i in range(n))
        ab=walsh(mul(conj(a[i^s]),b[i]) for i in range(n))
        X+=sum(norm(f)*norm(g) for f,g in zip(aa,bb))
        Y+=sum(norm(z)**2 for z in ab)
        R+=sum(x**4+y**4 for x,y in ab)
    return X,Y,R
def raw(C):
    D=range(len(C))
    return [z for s in D for z in walsh(C[i^s][i] for i in D)]
def minors(V):
    return [[sub(mul(f[i],g[j]),mul(f[j],g[i])) for f,g in combinations(V,2)]
            for i,j in combinations(range(len(V[0])),2)]
def mixed(V,W,m,n):
    # Build each mixed direction from an unordered pair in each half.
    d=len(V[0])
    edges=list(combinations(range(d),2))
    vv=minors(V);ww=minors(W)
    x=[a*b*c*e for a,b in combinations(m,2) for c,e in combinations(n,2)]
    rows={}
    for (i,j),f in zip(edges,vv):
        for (p,q),g in zip(edges,ww):
            if i^j!=p^q:continue
            h=i^j
            key=h,min(i^p,i^q)
            row=rows.setdefault(key,[(0,0)]*len(x))
            rows[key]=[add(z,mul(u,v)) for z,(u,v) in zip(row,((u,v) for u in f for v in g))]
    assert len(rows)==d*(d-1)//2
    cols=list(zip(*rows.values()))
    b=sum(sum(map(norm,col))*w*w for col,w in zip(cols,x))
    a=sum(norm(reduce(add,[mul(conj(y),z) for y,z in zip(f,g)]))*s*t
          for f,s in zip(cols,x) for g,t in zip(cols,x))
    return a,b
def inv(m):return 7*sum(x**4 for x in m)**2-6*sum(x**8 for x in m)
def planes(m):
    return sum(prod(m[i]**2 for i in a) for a in combinations(range(min(len(m),8)),4) if reduce(xor,a)==0)
def check(d,k,l,rotate):
    r=k+l
    mu=list(range(r,0,-1))
    m,n=(mu[:4]+mu[8:],mu[4:8]) if l==4 else (mu[:k],mu[k:])
    V,s=frame(d,k,0,rotate); W,t=frame(d,l,1,rotate)
    A=matrix(V,m);B=matrix(W,n)
    if rotate:assert any(z[1] for row in A for z in row) and any(z[1] for row in B for z in row)
    C=[[scal(x,t) for x in row]+[(0,0)]*d for row in A]+[[(0,0)]*d+[scal(x,s) for x in row] for row in B]
    assert sum(map(norm,sum(C,[])))==(s*t)**2*sum(w*w for w in mu)
    F=Fraction(pauli(C),4*d*d*(s*t)**8)
    FA=Fraction(pauli(A),d*d*s**8); FB=Fraction(pauli(B),d*d*t**8)
    X,Y,R=[Fraction(w,d*d*(s*t)**4) for w in cross(A,B)]
    L=Fraction(sum(norm(f)*norm(g) for f,g in zip(raw(matrix(V,[w*w for w in m])),raw(matrix(W,[w*w for w in n])))),d*(s*t)**2)
    a,b=mixed(V,W,m,n)
    a=Fraction(a,(s*t)**4);b=Fraction(b,(s*t)**2)
    T=sum(w**4 for w in m)*sum(w**4 for w in n)
    assert F==FA+FB+6*X+8*R and R<=Y
    assert max(X,Y)<=L+8*a and L<=T+4*b
    D=prod(mu[:8]);D0=prod(m[:4])*prod(n[:4]) if l==4 else 0
    assert a-b<=12*D0 and b+planes(m)+planes(n)<=planes(mu)
    assert FA<=inv(m)+168*planes(m)+1344*(prod(m) if k==8 else 0)
    assert FB<=inv(n)+168*planes(n)
    target=inv(mu)+168*planes(mu)+1344*D
    assert F<=target-1344*(D-D0 if k!=8 else D-prod(m))
    if not rotate and l==4:
        assert F==target and a-b==12*D and X==R==Y==L+8*a and L==T+4*b
    den=sum(w*w for w in mu)**4
    return dict(d=d,k=k,l=l,rotated=rotate,paulis=(2*d)**4,normalizedF=str(F/den),gap=str((target-F)/den),
                LSlack=str(T+4*b-L),XSlack=str(L+8*a-X),YSlack=str(L+8*a-Y),
                abDifference=str(a-b),abUpper=12*D0,overlapSlack=str(planes(mu)-b-planes(m)-planes(n)))
samples=[check(8,k,l,True) for k,l in [(4,4),(5,3),(6,2),(7,1),(5,4),(6,3),(7,2),(8,1)]]
samples.extend([check(8,k,4,False) for k in (4,5)])
samples.append(check(16,5,4,True))
print(json.dumps(samples,indent=2))
