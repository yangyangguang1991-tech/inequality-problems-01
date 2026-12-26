# SPDX-License-Identifier: MIT
"""Supplementary checks for the covering, phase, and compression calculations."""
from fractions import Fraction as Q
from itertools import product
from math import comb,ceil

def construction():
    cases=0
    for d in range(4,101):
        s=Q(d+2,2*d+2)
        h,t=s-Q(1,2),1-s
        assert Q(1,2)+Q(d-1,2*(2*d*d-5*d+5))<=s
        assert 0<t<Q(1,2)<s<1 and s+t==1
        # Counts in the disjoint strata [0,1/2], (1/2,s] and (s,1].
        for large in range(d+1):
            for middle in range(d+1-large):
                if not large:
                    assert 1>=s
                elif large==1:
                    assert s>=t and s+t==1
                else:
                    k=large+middle
                    assert s-h==Q(1,2)
                    assert large*s+middle*Q(1,2)>=s+k*t-(d-k)*h
                cases+=1
    print('Truncated cube strata, dimensions 4 through 100:',cases)
def counts():
    tested=0
    for k in range(64):
        for i in range(65):
            # The comparison of the squared phase endpoints is exact.
            u=Q(i,64)
            expected=ceil((2*k+1)*u+u**2)
            got=sum((2*k+1)**2+4*j<(2*k+1+2*u)**2 for j in range(2*k+2))
            assert expected==got and abs(got-(2*k+2)*u)<=1
            tested+=1
    print('Exact phase counts:',tested)
def patterns():
    # Coordinates in units of pi. Use a monotone test map with derivative
    # ranging from zero to two and modulus 2/m on a block of length 1/m.
    def grid(parts):
        return sorted(Q(2*i+1,2*p) for p in parts for i in range(p))
    def gap(parts,f):
        return max(abs(f(a)-f(b)) for a,b in zip(grid(parts),grid([sum(parts)])))
    n=0
    for a in range(1,6):
        for b in range(a,9):
            D=(a+b)*gap([a,b],lambda x:x)
            for m in range(1,13):
                p=[m*a,m*b]
                assert sum(p)*gap(p,lambda x:x)==D
                err=sum(p)*gap(p,lambda x:x*x)
                assert (2-Q(2,m))*D<=err<=2*D
                n+=1
    print('Repeated two-cycle field tests:',n)
def compression():
    n=0
    for i,j in product(range(21),range(-20,21)):
        a,b=Q(i,20),Q(j,20)
        w=min((1-a)*(1-b),(1+a)*(1+b))
        assert 0<=w<=1-a*a
        for weight in (0,w/2,w):
            assert 2*weight<=(1-a*a)*(1-a*b+weight)
            for p in range(5):
                h=Q(p**p,(p+1)**(p+1))
                assert 2*a**(2*p+2)*weight<=h*a*a*(1-a*b+weight)
                n+=1
    assert Q(1,2)**2*Q(1,2)==Q(1,8)
    print('Planar compression comparisons:',n)
def walsh():
    for d in (2,4,8,16):
        def character(i,j):return (-1)**((i&j).bit_count())
        for z in range(1,d):
            for sign in (1,-1):
                K=[j for j in range(d) if character(j,z)==sign]
                for y in range(d):
                    ave=Q(sum(character(j,y) for j in K),len(K))
                    assert ave==(1 if y==0 else sign if y==z else 0)
    print('Conditional Walsh identity verified through 16 syndromes')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled.')
    construction()
    counts()
    patterns()
    compression()
    walsh()
