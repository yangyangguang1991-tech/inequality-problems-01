# SPDX-License-Identifier: MIT
"""Check a partly repeated list and the two unrestricted residual lists."""
from itertools import product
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
    # First two residuals have large trace. The last two have disjoint drops.
    tails = [[Q(a,b) for a in row] for row,b in (
        ([3,3,1,0],1),([4,4,2,0],1),([1,1,0,0],4000),([1,1,1,0],2000))]
    spectra = [[1+x[0]]+x[1:] for x in tails]
    t = [sum(x[:2])-sum(x[2:]) for x in tails]
    alpha,eta = Q(1,128),Q(1,2)
    m,n,p,r = t
    kappa=max(p*r,n*r,m*p)
    c=1-4*alpha*m*n
    h=alpha*eta-p*r
    assert c>0 and h>0 and c*h>8*kappa**2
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
        V=sum(dot(v,b)**2 for row,b in zip(rows[:2],tails[:2])
              for j,v in enumerate(row) if j not in H)/4
        G=expected-actual
        assert G>=0
        short=c*delta+h*V/2-G
        assert short<=0 or short**2<=16*kappa**2*delta*V
    print("Two-list condition and mixed residual norms:",4**4,"exact checks")

def ties():
    # Convolution with two leading coordinate vectors is diagonal dephasing.
    # Rotate coordinates i,j on side one, k,l on side four. Only diagonal labels survive
    # because sides two and three are diagonal. A squared sine is rational by the tangent half-angle.
    count=0
    for d in (4,8):
        a=list(reversed(range(d)))
        last=[5]+[2]*(d-2)+[0]
        g4=3
        weight=[sum(a[k]*a[i^k] for k in range(d)) for i in range(d)]
        def score(b,c):
            return sum(x*y*weight[i^j] for i,x in enumerate(b) for j,y in enumerate(c))
        maximum=score(a,last)
        pairs=[(i,j) for j in range(d) for i in range(j)]
        for (i,j),(k,l),z in product(pairs,pairs,(1000,2000)):
            s2=Q(4*z*z,(z*z+1)**2)
            def turn(b,i,j):
                v=list(b)
                y=s2*(b[i]-b[j])
                v[i]-=y
                v[j]+=y
                return v
            b,c=turn(a,i,j),turn(last,k,l)
            u=Q(maximum-score(b,c),g4)
            assert 0<=u<Q(1,40) and s2<=6*u
            mis=2*s2*(last[k]-last[l])**2
            assert mis<=2*u*g4*sum(last)+36*u*dot(last,last)
            count+=1
    print("Simple leading eigenvalue with a repeated lower block:",count,"exact checks")

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Assertions must be enabled.")
    matrix_cases()
    ties()
