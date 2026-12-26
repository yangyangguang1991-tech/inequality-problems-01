# SPDX-License-Identifier: MIT
"""Binary equality relations, tail losses and exact Pauli tests."""
from itertools import product, permutations
from fractions import Fraction as Q
from math import prod

def linearity():
    for n,expected in [(2,2),(4,24),(8,1344)]:
        accepted=0
        for p in permutations(range(n)):
            if all(p[x]^p[y]^p[x^y]==p[0] for x in range(n) for y in range(n)):
                accepted+=1
        assert accepted==expected
        print('Affine permutations',n,accepted)

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

def lists():
    # The matrices below are mixtures of permutations.
    a=[12,12,5,3,0]
    b=[16,16,7,1,0]
    c=Q(1,3)
    def mix(x,p,t):
        return [u*t+x[i]*(1-t) for i,u in zip(p,x)]
    count=0
    for p,q in product(permutations(range(5)),repeat=2):
        u=mix(a,p,Q(1,4))
        v=mix(b,q,Q(2,3))
        assert dot(a,b)-dot(u,v)>=c/2*(dot(a,a)+dot(b,b)-dot(u,u)-dot(v,v))
        count+=1
    print('Paired diagonal loss:',count,'rational tests OK')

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
    tails=[[Q(a,100),Q(a,100),Q(b,100),0] for a,b in [(4,2),(5,2),(6,3),(7,4)]]
    spectra=[[1+x[0]]+x[1:] for x in tails]
    eta=Q(1,2)
    t=max(map(sum,tails))
    assert t<Q(1,4)
    expected=sum(spectra[0][i]*spectra[1][j]*spectra[2][k]*spectra[3][i^j^k]
                 for i,j,k in product(range(4),repeat=3))
    for choice in product(range(4),repeat=4):
        rows=[table[i] for i in choice]
        pure=[[r[0] for r in row] for row in rows]
        d=1-moment(pure)
        actual=moment([[dot(v,b) for v in row] for row,b in zip(rows,spectra)])
        energy=[sum(q*q for q in col)/4 for col in zip(*pure)]
        strong={j for j,q in enumerate(energy) if q>Q(1,2)}
        def commute(i,j):
            return ((i//4&j%4).bit_count()+(j//4&i%4).bit_count())%2==0
        H=set(strong)
        for i in range(16):
            if all(commute(i,j) for j in H): H.add(i)
        assert len(H)==4 and sum(energy[j] for j in range(16) if j not in H)<=8*d
        V=sum(dot(v,b)**2 for row,b in zip(rows,tails) for j,v in enumerate(row) if j not in H)/4
        assert expected-actual>=(1-16*t*t)*d+(3*eta/2-3*t*t/4)*V
    print('Complex eigenbasis choices and quantitative deficit:',4**4,'OK')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    linearity()
    lists()
    matrix_cases()
