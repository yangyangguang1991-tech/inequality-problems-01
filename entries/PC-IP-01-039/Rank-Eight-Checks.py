# SPDX-License-Identifier: MIT
"""Exact examples for the rank-eight proof. Run with assertions enabled."""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from math import prod

# Gaussian integers represented by pairs. W(a,b) has column j supported at
# row j xor a with value i^popcount(a & b) times the parity sign.
def mul(z,w):
    a,b=z;c,d=w
    return (a*c-b*d,a*d+b*c)
def add(terms):
    a=b=0
    for u,v in terms:a+=u;b+=v
    return a,b
def conj(z):
    return z[0],-z[1]
def sign(x):
    return 1-2*(x.bit_count()%2)
def anticommute(s,t):
    return sign((s[0]&t[1])^(s[1]&t[0]))<0
def plane(J):
    i,j,k,l=J
    return i^j^k^l==0
def basis(D):
    labels=list(product(range(D),repeat=2))
    col={s:[mul(((1,0),(0,1),(-1,0),(0,-1))[(s[0]&s[1]).bit_count()%4],
            (sign(j&s[1]),0)) for j in range(D)]for s in labels}
    return labels,col
def inner_trace(B,s,col):
    a=s[0]
    return add(mul(col[s][j],B[j][j^a]) for j in range(len(B)))
def determinant(B,I,J):
    def term(P):
        h=(1,0)
        for i,j in zip(I,P):h=mul(h,B[i][j])
        inv=sum(x>y for x,y in combinations(P,2))
        return mul(h,((-1)**inv,0))
    return add(term(p)for p in permutations(J))
def trace_test(D):
    R=range(D)
    labels,col=basis(D)
    skew=[s for s in labels if sign(s[0]&s[1])<0]
    planes=[J for J in combinations(R,4)if plane(J)]
    def direction(I):
        return frozenset(i^I[0]for i in I)
    # Neither a projection nor a diagonal matrix. No PSD assumption is used.
    B=[[((i*i+j*j+i*j+7*(i+j)+1)%11-5, (i-j)*((i+j)%3-1)) for j in R]for i in R]
    assert all(B[i][j]==conj(B[j][i]) for i in R for j in R)
    T=sum(x*x+y*y for row in B for x,y in row)
    sq=[[add(mul(B[i][j],B[j][k])for j in R) for k in R]for i in R]
    V=sum(x*x+y*y for row in sq for x,y in row)
    L,im=add(determinant(B,I,J)for I in planes for J in planes if direction(I)==direction(J))
    assert not im
    words={s:inner_trace(B,s,col) for s in labels}
    assert all(not y for x,y in words.values())
    a={s:x*x for s,(x,_) in words.items()}
    assert sum(a.values())==D*T
    J=sum(a[s]*a[t] for s in labels for t in labels if anticommute(s,t))
    Y=0
    for t in skew:
        W=[[add(mul(mul(B[i][j^t[0]],col[t][j]),B[k][j])for j in R)for k in R]for i in R]
        for s in skew:
            x,y=inner_trace(W,s,col)
            Y+=x*x if anticommute(s,t) else y*y
    assert D*sum(q*q for q in a.values())==D*D*(3*T*T-2*V+24*L)-2*J-8*Y
    assert J and Y and L
    print('Trace identity',D,'T, V, L, scaled J and scaled Y squared:',T,V,L,J,Y)

def scalar():
    theta=F(23,24)
    A=(12+theta/5)*10/21
    B=15*(12+theta)/128
    assert 144**2/(672*A)<F(16,3)
    assert 144**2/(672*B)<F(61,3)
    assert F(168,20)**2/(4*15*theta/128)<158
    assert 4*F(3,17)>(1-F(2,17)-F(1,20))**2
    assert 4*F(3,17)>(1-F(3,17))**2
    assert F(61,3)*F(4,81)<F(7,6)
    assert min(2*x*(1-2*x)for x in [F(1,10),F(8,21)])>=F(4,25)
    assert F(5,17)-F(9,80)*F(49,100)<F(51,100)**2
    assert F(5,17)-F(9,80)*F(1,6)<2*F(1,6)*F(5,6)
    print('Retained defect and endpoint inequalities verified.')
def small_tail():
    t=F(1,10**7)
    from math import comb
    assert F(192,32768*25)>F(1,5000)
    assert 384*sum(comb(8,k) for k in range(3,8))<100000
    assert 128*F(22,14)**2*sum(comb(8,k) for k in range(5,8))<100000
    assert 1024*t+(32768+5*10**9)*t*t<F(1,5000)
    assert F(1,2)+10**5*t<F(14,8)
    # Extract the ninth-label coefficients directly from the binary cube.
    levels=[8,7,6,5,4,3,2,1,1]+[0]*7
    poly=[0]*9
    for x,u,v,w in product(range(16),repeat=4):
        V=[x^i^j^k for i in (0,u) for j in (0,v) for k in (0,w)]
        poly[V.count(8)]+=prod(levels[j]for j in V)
    assert poly[4]==14*sum(j**4 for j in levels[:8])
    assert poly[8]==1 and sum(poly[1:4]+poly[5:8])==0
    print('Rank-nine absorption, coordinate fourth and eighth terms:',poly[4],poly[8])

def orbit():
    # All descending assignments with ties, modulo affine labeling by
    # canonical images of the 14 planes.
    R=range(8)
    planes=[I for I in combinations(R,4) if plane(I)]
    systems={tuple(sorted(tuple(sorted(p[i] for i in I))for I in planes))
             for p in permutations(R)}
    assert len(systems)==30
    for mask in range(128):
        a=[1+sum((mask>>k)&1 for k in range(i,7)) for i in R]
        def profile(P):
            return tuple(sorted(tuple(sorted(a[i]for i in I)) for I in P))
        def score(P):
            return sum(prod(a[i]for i in I)for I in P)
        top=score(planes)
        for P in systems:
            assert score(P)<=top
            if score(P)==top:assert profile(P)==profile(planes)
    for r in range(1,9):
        S=range(r)
        b={1<<i for i in range((r-1).bit_length())}
        for p in permutations(S):
            if p[0]!=0:continue
            if any(not plane(tuple(p[i] for i in I))for I in planes if max(I)<r):continue
            for i in S:
                x=0
                for j in b:
                    if i&j:x^=p[j]
                assert x==p[i]
    print('Plane counts, 30 labeled systems, 128 tie patterns and prefix maps verified.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for d in [8,16]:trace_test(d)
    scalar()
    small_tail()
    orbit()
