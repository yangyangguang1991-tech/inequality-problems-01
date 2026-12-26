# SPDX-License-Identifier: MIT
"""Examples and algebraic identities for the IP-01 inequalities.

Run with Python 3.11 or later, without -O. These finite checks do not
replace any argument about limiting, continuous or unbounded cases.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, factorial


def corners():
    vertices = list(product(range(2),repeat=3))
    dist = lambda x,y: sum(abs(a-b) for a,b in zip(x,y))
    side = 12
    grid = list(product(range(side+1), repeat=3))
    cases = count = 0
    for k in range(1,5):
        for missing in combinations(vertices,k):
            if any(dist(x,y)<2 for x,y in combinations(missing,2)):
                continue
            cases += 1
            t = side//(4 if k==4 else 3)
            images = [v for v in vertices if v not in missing]
            for x in grid:
                sums = [dist(x,tuple(side*j for j in m)) for m in missing]
                if min(sums)<side:
                    continue
                count += 1
                def works(v):
                    return (all(t*j<=a<=t*j+side-t for j,a in zip(v,x)) and
                            all(a>=side+t*(dist(m,v)-1) for m,a in zip(missing,sums)))
                assert any(works(v) for v in images)
    assert cases==34
    print('005 independent deletions and grid incidences:',cases,count)


def weights():
    count = 0
    cutoff = Q(191,2430)
    for n in range(2,12):
        total = n*(n+1)//2
        w = [Q(i,total) for i in range(n,0,-1)]
        target = next(k for k in range(n+1) if sum(w[:k])>=cutoff)
        actual = n
        for mask in product((0,1),repeat=n):
            u = sum(a*b for a,b in zip(mask,w))
            t = 1-2*u
            success = all(t*i<=j for i,j in zip(
                (1215,-897,127,-897,447),(1024,1024,2048,7232,960)))
            assert success==(u>=cutoff)
            if success:
                actual=min(actual,sum(mask))
            count+=1
        assert actual==target
    print('006 split-column masks and upper witnesses:',count)


def coefficients():
    # The stopping correction through degree five, leaving both of the
    # next Taylor coefficients of the upper endpoint unspecified.
    def mul(a,b):
        return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(6)]
    def power(a,n):
        y = [1,0,0,0,0,0]
        for _ in range(n):
            y=mul(a,y)
        return y
    t = [0,1,0,0,0,0]
    for x,y in product(range(-4,5),repeat=2):
        a = [0,1,Q(1,2),x,y,0]
        ans = [2*p-Q(2,3)*u+Q(1,2)*v-Q(1,3)*w for p,u,v,w in
               zip(mul(power(t,2),a),power(a,3),power(a,4),power(a,5))]
        assert ans==[0,0,0,Q(4,3),Q(1,2),Q(1,6)]
    assert 2+Q(1,6)-Q(8,3)==Q(-1,2)
    print('008 coefficients of the integrated bound: 81 formal substitutions OK')


def switches():
    # Recompute the needed quotient derivatives before setting H'/H.
    for i in range(61,90):
        z=Q(i,100)
        h=[1,-1/(2*z)]
        for j in range(4):
            h.append(-((2*z+j+1)*h[j+1]+(2*j+1)*h[j])/z)
        _,a,b,c,u,v=h
        der=lambda x,x1:x1-x*a
        bp,cp,up=der(b,c),der(c,u),der(u,v)
        bpp=cp-der(a,b)*b-a*bp
        A3=1/z**3+c-3*b*a+2*a**3
        Dp=-(der(a,b)/z-(1+a)/z**2)/2
        jp=(a+b)/z-(1+a)/z**2
        jpp=(b+c)/z-2*(a+b)/z**2+2*(1+a)/z**3
        mp=b/2+z*bp/2-z*jp/2-z*z*der(jp,jpp)/4
        f0=Q(-1,24)
        f1=-(2*z+1)/(16*z)
        f2=-(2*b+4*z*bp+z*z*bpp)/4
        g0=Q(1,72)-z/24-z*z/32
        g1=(f1/12+3*z**2/8*(b+4*c/3)+z**3/8*(bp+4*cp/3)
            +z**3/4*(u+c)+z**4/16*(up+cp))
        assert A3==(z+1)/(2*z**3) and Dp==(4*z-3)/(8*z**3)
        assert mp==3/(16*z) and f2==(2*z-1)/(8*z)
        assert g1==(12*z**3-17*z**2-10*z+1)/(192*z)
        y=-z/(4*(2*z-1))
        r0=-(6*z+1)/12
        p1=(-y/(4*z*z)+Dp*y**2+mp*y/z+y/(8*z*z)
            +(g1-f0*f1)/z**2-2*(g0-f0**2/2)/z**3)
        p2=f2/(2*z)-f1/z**2+f0/z**3
        P=lambda r:p1*r+p2*r*r+A3*r**3/6
        coeff=-4*z*z*(P(r0+Q(1,2))-P(r0-Q(1,2)))
        assert coeff==(z-1)*(120*z**3-176*z**2+59*z-5)/(288*z*(2*z-1)**2)
    for x in (Q(3,4),Q(4,5)):
        terms=[(x/2)**(2*j)/factorial(j)**2 for j in range(6)]
        deriv=[a*2*j/x for j,a in enumerate(terms)]
        low=(1-2*x)*(sum(terms[:5])+2*terms[5])+2*x*sum(deriv[:5])
        high=(1-2*x)*sum(terms[:5])+2*x*(sum(deriv[:5])+2*deriv[5])
        assert (low>0 if x==Q(3,4) else high<0)
    print('017 switch derivative identities: 29 rational inputs and both Bessel signs OK')


def recovery():
    tests=0
    for m in range(1,101):
        a=1 if m==1 else m-1 if m%2==0 else m-2
        assert a%2==1 and gcd(a,m)==1 and 3*a>=m and a<=m
        for k in range(1,101):
            multiplicity=sum(a*k==j*m for j in range(1,2*k,2))
            assert multiplicity==int(k%m==0 and k//m%2==1)
            tests+=1
    print('019 central-angle multiplicities:',tests)


def moments():
    # For a one-qubit real arc, x^2+y^2=1. Expectations in Pauli
    # order I,X,Y,Z and the real parts of tangent overlaps are exact.
    for j in range(121):
        u=Q(j,50)
        x,y=(1-u*u)/(1+u*u),2*u/(1+u*u)
        a=[1,2*x*y,0,x*x-y*y]
        b=[1,-2*x*y,0,y*y-x*x]
        t=[0,x*x-y*y,0,-2*x*y]
        S=sum((p*q)**2 for p,q in zip(a,t))/2
        R=sum(p**3*q for p,q in zip(a,b))/2
        F=sum(p**4 for p in a)/2
        assert R>=S>=0 and R**2+2*S*S<=F*(1-F)
        assert 3*(48*S+8*R)**2<=28**2
    for j in range(126):
        delta=Q(j,1000)
        A=1-delta
        assert delta**2+8*A*delta-8*A**2<=-4
    print('027-039 real Pauli arcs and small-leakage constants: 121 and 126 inputs OK')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    corners()
    weights()
    coefficients()
    switches()
    recovery()
    moments()
