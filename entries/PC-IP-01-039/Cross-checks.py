"""Supplementary exact arithmetic checks for selected derivations.
Run with python -I -B Cross-checks.py. No third-party modules are required.
The point tests do not replace any argument over a continuum.
"""
# SPDX-License-Identifier: MIT
# Copyright (c) Yang-Guang Yang
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from math import factorial as fac, comb
from collections import Counter

def check(condition):
    if not condition:
        raise ArithmeticError("A comparison failed.")

def bernoulli():
    for t,i,e,u in [(Q(4,5),11665,22256,Q(15,32)),
                    (Q(3,2),16468,44816,Q(451,1000)),
                    (Q(153,100),16767,46181,Q(4492,10000))]:
        b=[(t/2)**(2*j)/fac(j)**2 for j in range(6)]
        ex=[t**j/fac(j) for j in range(11)]
        low,hi=sum(b[:-1]),sum(b)+b[-1]
        elo,ehi=sum(ex[:-1]),sum(ex)+ex[-1]
        if t<1:
            check(low>Q(i,10000) and ehi<Q(e,10000) and t*Q(i,e)**2>u*u)
        else:
            check(hi<Q(i,10000) and elo>Q(e,10000) and t*Q(i,e)**2<u*u)
    check(Q(451,1000)<Q(15,32)*Q(35,36))
    check(Q(4492,10000)<Q(15,32)*Q(23,24))
    check(Q(11,8)<2*Q(314,100)*Q(15,32)**2)
    co=[5,3,-40,76,-48]
    result=[sum(co[j]*7**j*10**(4-j)*comb(4-j,k-j) for j in range(k+1))
            for k in range(5)]
    check(result==[50000,221000,167000,131680,20432])
    for h,l,m in product(range(1,17),range(1,17),(1,2)):
        p,v=Q(h,17),Q(l,5)
        q=1-p
        a=v-m*p*q
        j=a+m*p+Q(1,2)-a*p/v
        first=q*a+p*j
        B=[1,first,first**2-p*p*j]
        trial=2*v*(B[m]-a*B[m-1])-p*B[m]
        c=1+2*p-4*p*p
        expected=[0,c*v-2*p*p*q,
                  (2*c*v-p*(64*p**3-84*p**2+16*p+7))*v**2
                  +16*p**3*q*((2-p-2*p**2)*v-p*p*q)]
        check((2*v)**m*trial==p*p*expected[m])
        g=sum(co[j]*p**j for j in range(5))
        check(g==2*c*(Q(5,2)-2*p*p)-p*(64*p**3-84*p**2+16*p+7))
        k=j-(m*p+a)
        check((m-j)*p*p==k*(v*(1+p)-p*p)-v*q/2)
    for h,l in product(range(1,21),repeat=2):
        u,r=Q(h,8),Q(l,21)
        s=u+1
        # Differentiate r/(1-r^2) = f(s)/m by the quotient rule.
        invm=2*(2*s-1)*r/(s*u*(1-r*r))
        df=((2*s-1)**2-2*s*u)/(2*(2*s-1)**2)
        dr=invm*df*(1-r*r)**2/(1+r*r)
        z=s*s*(1-r*r)/4
        dz=(s*(1-r*r)-s*s*r*dr)/2
        M=(s-Q(1,2))*(1-r)/2
        dM=(1-r-(s-Q(1,2))*dr)/2
        variance=z*(1-M*invm)-M*M
        check(variance==(1-r*r)*(s-Q(1,4))/4-r*(s-Q(1,2))**2*(1-r)/(2*u))
        check(dz/z==2/(1+r*r)*(1/s-r*r/(u*(2*s-1))))
        lhs=8*s*(1+r*r)*u*u*(2*u+1)*(dM-dz*variance/z)/(1-r)
        rhs=(u*u*(2*u+1)*(1+r)+r*r*u*(4*u*u+3*u+1)
             -r**3*(u+1)*(4*u*u+5*u+2))
        check(lhs==rhs)
        if r<=u/s:
            check(lhs>=u*(2*u+1)*(u*(1+r)-r*r)>0)
        y=Q(h,80)
        t=2*y*(1-9*y/10)
        check(18*(1-2*t)-10*(1-t)*(1-9*y/5)
              ==8-34*y+Q(54,5)*y*y+Q(162,5)*y**3>0)
    for y in (Q(1,4),Q(1,2)):
        check(6*y*(1-y)>1+y/4)
    print("017: series bounds, transformed coefficients, 512 off-diagonal and 400 differential comparisons match.")

def rounding():
    B=[(-2,-2,-1),(1,2,-2),(2,-1,1),(-1,2,2),(0,-1,0)]
    x=(2,7,1)
    A=[[1024*h for h in row]+[d,-64*sum(i*j for i,j in zip(row,x))-1,0]
       for row,d in zip(B,(0,0,0,64,-64))]
    def score(row,s):
        return sum(r*y for r,y in zip(row,s))
    def slack(s,i):
        return max(score(row,s)-max(2048,2*row[i]*s[i]) for row in A)
    signs=[(*w,1,1)for w in product((-1,1),repeat=4)]
    check([min(slack(s,i)for s in signs) for i in range(6)]==[63,63,63,127,127,127])
    rows=(0,2,1,1,0,2,3,2)
    vals=[]
    for a,row in enumerate(rows):
        h=tuple(1 if a&(1<<j) else -1 for j in range(3))
        vals.append(min(score(A[row],(*h,b,1,1))for b in (-1,1)))
    check(vals==[6335,2175,2175,4223,4287,4223,4159,2175])
    check([score(row,(1,-1,-1,-1,-1,1))for row in A]==[-191,1921,1921,-4287,641])
    print("006: all retained-sign roundings and six mark types checked.")

def cubes():
    counts=Counter()
    for z,a,b,c in product(range(8),repeat=4):
        counts[frozenset(z^i^j^k for i,j,k in product((0,a),(0,b),(0,c)))]+=1
    check(Counter((len(s),v)for s,v in counts.items())==Counter({(1,1):8,(2,14):28,(4,168):14,(8,1344):1}))
    for i in range(8):
        if i==4:
            check(not any(i in p and len(p)==4 and max(p)<5 for p in counts))
            continue
        check(any(i in p and len(p)==4 and p-{i}<=set(range(5))for p in counts))
    print("027, 032, 039: 4096 affine cubes checked, including the exceptional fifth position.")

def graphs():
    for n in range(1,6):
        vertices=range(n)
        edges=list(combinations(vertices,2))
        for mask in range(1<<len(edges)):
            E={e for i,e in enumerate(edges)if mask>>i&1}
            faces=[]
            for i in vertices:
                f={('private',i):0}
                for j,k in E:
                    if i in (j,k):
                        f[(j,k)]=int(i==k)
                faces.append(f)
            for i,j in edges:
                a,b=faces[i],faces[j]
                check(any(b.get(k,u)!=u for k,u in a.items())==((i,j)in E))
                check(not a.items()<=b.items() and not b.items()<=a.items())
    print("005: all 1099 labeled graphs of orders one through five checked.")

def permanent():
    def per(A):
        n=len(A)
        def term(p):
            z=Q(1)
            for i,j in enumerate(p):
                z*=A[i][j]
            return z
        return sum(term(p) for p in permutations(range(n)))
    def tr(A):return list(zip(*A))
    def mm(A,B):return [[sum(x*y for x,y in zip(r,c))for c in tr(B)]for r in A]
    for n in range(2,6):
        P=list(permutations(range(n)))
        for k in range(1,min(7,len(P))):
            A=[[Q(2,n*5)+Q(2*(i==j)+(P[k][i]==j),5)for j in range(n)]for i in range(n)]
            T=[[Q(int(P[-k][i]==j))for j in range(n)]for i in range(n)]
            V=sum((x-Q(1,n))**2 for row in A for x in row)
            for X,Y in product((A,tr(A)),repeat=2):
                B=mm(mm(X,T),Y)
                check(sum(abs(x-Q(1,n))**3 for row in B for x in row)<=sum(abs(x-Q(1,n))**3 for row in A for x in row))
                check(sum((x-Q(1,n))**2 for row in B for x in row)<=V)
                check(per(A)>=per(B))
    print("016: sample stochastic sandwiches and centered moment comparisons checked.")

if __name__=="__main__":
    rounding()
    graphs()
    permanent()
    bernoulli()
    cubes()
