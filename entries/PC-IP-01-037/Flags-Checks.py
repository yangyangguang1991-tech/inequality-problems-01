# SPDX-License-Identifier: MIT
"""Two tied spectra and a one-sided drop comparison."""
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
    # First two residuals have large trace. The second spectrum has a repeated bottom.
    tails = [[Q(a,b) for a in row] for row,b in (
        ([3,3,1,0],1),([4,4,0,0],1),([1,1,1,0],20000),([1,1,0,0],20000))]
    spectra = [[1+x[0]]+x[1:] for x in tails]
    t = [sum(x[:2])-sum(x[2:]) for x in tails]
    a,e=Q(1,512),Q(1,2)
    for i,h in ((1,a),(2,e)):
        assert all(tails[0][j]-tails[0][j+1]>=h*(tails[i][j]-tails[i][j+1]) for j in range(3))
    m,n,p,r=t
    c=1-4*(a*n*n+e*p*p)
    b=m*r*32
    L2=max((p*p*r*r+m*m*r*r+m*m*p*p)/a,(m*r)**2/e)
    assert c>0 and b<1 and c*(1-b)>4*L2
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
        V=sum(h*dot(v,B)**2 for row,B,h in zip(rows[1:3],tails[1:3],(a,e))
              for j,v in enumerate(row) if j not in H)/4
        G=expected-actual
        assert G>=0
        short=c*delta+(1-b)*V/2-G
        assert short<=0 or short**2<=8*L2*delta*V
    print("One-sided comparisons and mixed residual norms:",4**4,"exact checks")

def flags():
    d=8
    r=range(d)
    a=[d-1-i for i in r]
    b=[x*x for x in a]
    def conv(c,h):
        return [sum(c[i]*h[i^j] for i in r) for j in r]
    tests=[((1,),(1,)),((1,2),(1,4)),((1,4),(1,2,4)),
           ((1,3,5),(1,2,7)),((1,2,3,6),(1,4,5,7)),(tuple(range(1,d)),)*2]
    for I,J in tests:
        c=[sum(k>i for k in I) for i in r]
        h=[sum(k>i for k in J) for i in r]
        target=dot(conv(a,b),conv(c,h))
        count=0
        for tail in permutations(range(1,d)):
            f=(0,)+tail
            inv=[f.index(i) for i in r]
            aa,bb,cc,hh=([v[i] for i in inv] for v in (a,b,c,h))
            value=dot(conv(aa,bb),conv(cc,hh))
            valid=all((cc[f[i]^f[j]],hh[f[i]^f[j]])==(c[i^j],h[i^j]) for i in r for j in r)
            assert value<=target and valid==(value==target)
            count+=int(valid)
        if len(I)==len(J)==1:assert count==5040
        if set(I+J)==set(range(1,8)):assert count==168
        print('Strict cuts',I,J,'maximizers',count,'of 5040')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without optimization.")
    matrix_cases()
    flags()
