# SPDX-License-Identifier: MIT
"""Lower spectral ties and a joint comparison of residual drops."""
from itertools import product, permutations
from fractions import Fraction as Q
from math import prod

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

def matrix_cases():
    # Each integer array defines a unitary after division by its column norm.
    bases=[
        [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]],
        [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],
        [[1,1,1,1],[1,1j,-1,-1j],[1,-1,1,-1],[1,-1j,-1,1j]],
        [[3,4,0,0],[4,-3,0,0],[0,0,3,4],[0,0,-4,3]]]
    # Exact integer complex arithmetic below stays far below 2^53.
    def coefficients(base):
        s=int(sum(v.conjugate()*v for v in base[0]).real)
        assert all(sum(u.conjugate()*v for u,v in zip(a,b))==(s if i==j else 0)
                   for i,a in enumerate(base) for j,b in enumerate(base))
        for x,y in product(range(4),repeat=2):
            z=(1j)**((x&y).bit_count())
            values=[z*sum(row[k^x].conjugate()*row[k]*(-1)**((y&k).bit_count())
                          for k in range(4)) for row in base]
            assert all(v.imag==0 and v.real==int(v.real) for v in values)
            yield [Q(int(v.real),s) for v in values]
    table=[list(coefficients(base)) for base in bases]
    def moment(c):
        return sum(prod(v) for v in zip(*c))/4
    # Neither of the first two residuals covers both lower drops.
    tails = [[Q(a,b) for a in row] for row,b in (
        ([1,1,0,0],1),([1,1,1,0],1),([2,2,1,0],1000),([2,2,1,0],1000))]
    spectra = [[1+x[0]]+x[1:] for x in tails]
    t = [sum(x[:2])-sum(x[2:]) for x in tails]
    a=e=Q(128)
    for i,h in ((2,a),(3,e)):
        assert all(sum(v[j]-v[j+1] for v in tails[:2])>=h*(tails[i][j]-tails[i][j+1]) for j in range(3))
    m,n,p,r=t
    c=1-4*(a*p*p+e*r*r)
    b=2*m*n/a
    L2=max((n*n*r*r+m*m*r*r+m*m*n*n)/a,m*m*n*n/e)
    assert c>0 and b<1 and c*(1-b)>8*L2
    expected=sum(spectra[0][i]*spectra[1][j]*spectra[2][k]*spectra[3][i^j^k]
                 for i,j,k in product(range(4),repeat=3))
    for choice in product(range(4),repeat=4):
        rows=[table[i] for i in choice]
        pure=[[r[0] for r in row] for row in rows]
        delta=1-moment(pure)
        actual=moment([[dot(v,b) for v in row] for row,b in zip(rows,spectra)])
        energy=[sum(q*q for q in col)/4 for col in zip(*pure)]
        def commute(i,j):
            return ((i//4&j%4).bit_count()+(j//4&i%4).bit_count())%2==0
        H={j for j,q in enumerate(energy) if q>Q(1,2)}
        for i in range(16):
            if all(commute(i,j) for j in H): H.add(i)
        assert len(H)==4 and all(commute(i,j) for i in H for j in H)
        V=sum(h*dot(v,B)**2 for row,B,h in zip(rows[2:],tails[2:],(a,e))
              for j,v in enumerate(row) if j not in H)/4
        G=expected-actual
        assert G>=0
        short=c*delta+(1-b)*V/4-G
        assert short<=0 or short**2<=8*L2*delta*V
    print("Joint comparisons and mixed residual norms:",4**4,"exact checks")

def blocks():
    r=range(4)
    perms=[(0,)+p for p in permutations(range(1,4))]
    cuts=[(1,),(1,2),(1,3),(1,2,3)]
    cases=list(product(cuts,repeat=4))
    ranks=list(product((1,2,3),repeat=4))
    mask=[sum(1<<k for k,u in enumerate(ranks) if all(j in s for j,s in zip(u,c))) for c in cases]
    def conv(a,b):
        return [sum(a[i]*b[i^j] for i in r) for j in r]
    def lists(p):
        return [tuple(sum(k>p.index(i) for k in C) for i in r) for C in cuts]
    def values(p,q):
        return [conv(a,b) for a,b in product(lists(p),lists(q))]
    def pairs(p,q):
        return [conv([int(p.index(i)<k) for i in r],[int(q.index(i)<l) for i in r])
                for k,l in product((1,2,3),repeat=2)]
    val={(p,q):values(p,q) for p,q in product(perms,repeat=2)}
    cnt={(p,q):pairs(p,q) for p,q in product(perms,repeat=2)}
    def table(T,x,y):
        return [dot(a,b) for a,b in product(T[x],T[y])]
    zero=(perms[0],)*2
    top=table(val,zero,zero)
    best=table(cnt,zero,zero)
    ok=0
    for x,y in product(cnt,repeat=2):
        deficit=[a-b for a,b in zip(best,table(cnt,x,y))]
        assert min(deficit)>=0
        fail=sum(1<<j for j,v in enumerate(deficit) if v)
        for q,s,t in zip(mask,top,table(val,x,y)):
            assert s>=t and (s==t)==(q&fail==0)
            ok+=int(s==t)
    print('Dimension four, fixed leading labels: optimal cases',ok,'of',len(cases)*len(perms)**4)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization.")
    matrix_cases()
    blocks()
