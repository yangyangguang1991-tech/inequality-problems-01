# SPDX-License-Identifier: MIT
"""Exact rational checks for the one-eighth argument."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial

def rbound(t):
    return sum(t**j/j for j in range(2,21))+t**21/(21*(1-t))

def main():
    c=Q('1.194')
    q0=Q(1,8)
    xmin=Q(7,8)
    high=sum((1-Q(1,j))*q0**j for j in range(2,21))+q0**21/(1-q0)
    g=high/xmin
    assert 2*high/q0**2<c and g<Q('.0107')
    assert c/(1-g)<Q('1.208')
    assert 1-Q('3.2')*g/(1-g)>Q('.93')
    for n in range(2,6):
        assert c*n*n*q0<n-1
    for n in (6,7):
        x=1-Q(1,n)
        b=1+Q(2,3*n)
        den=2*b/n-c*q0/x
        u=Q('.073') if n==6 else Q('.051')
        assert den>0 and rbound(Q(2,n))<u
        assert c/x*(u-Q(2,3*n*n))/den<(Q('.42') if n==6 else Q('.38'))
        logmax=Q('1.61') if n==6 else Q('1.8')
        assert sum(logmax**j/factorial(j) for j in range(21))>n-1
        assert x/(1+logmax/2)>Q('.44')
    R=Q('0.03769')
    assert rbound(Q(1,4))<R
    A=lambda x:R-(1-x)/12+Q('.32')*(1-x)**2
    b=lambda x:1+2*(1-x)/3
    for x in (xmin,Q(1)):
        den=x*b(x)/4-c*q0
        assert den>0 and c*A(x)/den<Q('.45')
    assert Q('0.3') < xmin*(1-Q('.3')-R/Q('.108'))
    assert Q('0.45')+R/Q('.108')<Q('.80')
    grid=list(map(Q,['.875','.89','.91','.94','.97','1']))
    for l,h,cap in zip(grid,grid[1:],[8,11,9,10,6]):
        vals=[]
        for D,q in product((Q('.30'),Q('.45')),(Q('.108'),q0)):
            V=(D+A(h)/q)/b(h)
            f=q/l*(4*Q('1.208')*V-Q('.93')*(2-Q('2.47')*D/l-V)*(4*V-1))-D
            vals.append(f)
        assert max(vals)<-Q(cap,1000)
        print('Corner maximum on',l,h,'is',max(vals))

def permanent(a):
    from math import prod
    return sum(prod(row[j] for row,j in zip(a,p)) for p in permutations(range(len(a))))

def rounding():
    # Walsh eigenvectors of order four, direct permanent evaluation.
    q=Q(1,8)
    signs=[(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]
    def value(ls):
        G=[[1+q*sum(t*u[i]*u[j] for t,u in zip(ls,signs))
            for j in range(4)] for i in range(4)]
        return permanent(G)/24
    for a,b in product(range(9),repeat=2):
        t=Q(a,8)
        v=Q(b,8)
        exact=value((1,t,v))
        avg=sum((t if i else 1-t)*(v if j else 1-v)*value((1,i,j)) for i,j in product([0,1],repeat=2))
        assert avg-exact>=Q(2,3)*q*q*(t*(1-t)+v*(1-v))
    print('Independent exact spectral rounding examples: 81 OK')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    main()
    rounding()
