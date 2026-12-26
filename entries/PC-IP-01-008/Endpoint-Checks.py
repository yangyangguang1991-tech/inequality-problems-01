# SPDX-License-Identifier: MIT
"""Exact examples for the supplementary bounds. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, ceil, factorial

def shifts():
    # For a fixed set U test the blocker rule directly on every threshold cell.
    # The direct method uses limiting points from below at each upper boundary.
    tested=0
    for n in (2,3):
        labels=list(range(n))
        subsets=[frozenset(i for i in labels if (s>>i)&1) for s in range(1<<n)]
        U=frozenset(labels)
        for seed in range(46):
            b={(s,i):(((sum((1<<k) for k in s)+11)*(i+seed+1)+seed*seed)%7)-3
               for s in subsets for i in s}
            if seed==0:b={key:0 for key in b}
            for A in subsets:
                T=sorted(U-A)
                X=[s for s in subsets if s and s.isdisjoint(A)]
                best=-100
                for choices in product(*(tuple(s) for s in X)):
                    caps=[min(b[A|s,i] for s,y in zip(X,choices) if y==i) for i in T]
                    best=max(best,sum(caps))
                levels=[{b[A|s,i] for s in X if i in s} for i in T]
                # At each cell supremum b the strict cap test holds just below b.
                direct=max(sum(q) for q in product(*levels)
                           if all(any(q[T.index(i)]<=b[A|s,i] for i in s) for s in X))
                assert best==direct
                tested+=1
    assert F(1,2)+F(1,2)/(6+F(21,34))==F(259,450)
    print("005  threshold cells against blocker choices",tested)

def blocks():
    tests=0
    for k in range(24):
        for b in range(1,21):
            for a in range(b+1):
                u=F(a,b)
                direct=sum(k*(k+1)+h<(k+u)*(k+u+1) for h in range(2*k+2))
                assert direct==ceil((2*k+1)*u+u*u)
                tests+=1
    print("008  strict phase counts",tests)

def conv(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(3)]

def probabilities(ps,mean):
    # Divide out exp(-mean) in the entire calculation.
    v=[mean**k/factorial(k) for k in range(3)]
    for p in ps:v=conv(v,[1-p,p,0])
    return v

def transfer():
    n=0
    tied=0
    for i,j,k,l in combinations(range(1,14),4):
        # Test strict orders and ties in the two perturbed variables.
        p=F(l,13)
        if p<=F(1,2):continue
        for b,c in ((F(k,13),F(j,13)),(F(k,13),F(k,13))):
            for a in (F(0),F(1,7),F(2,5)):
                t=F(i,13)
                if a+p+b+c+t>3:continue
                r=probabilities([p,t],a)
                d=3*r[1]-3*r[0]-r[2]
                assert d>0
                db=1/(2*b)
                dc=-1/(2*c)
                da=-db-dc
                # Product rule for the mass at two, including the exponential factor.
                v=conv(r,[-da,da,0])
                u=[1-b,b,0]
                w=[1-c,c,0]
                derivative=(conv(conv(v,u),w)[2]+conv(conv(r,[-db,db,0]),w)[2]
                            +conv(conv(r,u),[-dc,dc,0])[2])
                assert derivative==(b-c)*d/2
                n+=1
                tied+=int(b==c)
    print("017  transfer derivatives, including ties",n,tied)

def two_trials():
    checks=0
    for i in range(1,13):
        for k in range(i+1):
            p,q=F(i,12),F(k,12)
            x=(p+q)/2
            w=(p-q)**2/4
            Z=x*x+w
            for d in (F(3,5),F(31,50),F(7,10),F(4,5),F(9,10)):
                L=2*Z/d
                if L<2*x:continue
                a=L-2*x
                R=2*probabilities([p,q],a)[2]/L**2
                G=2*(x*(1+d-x))**2-d*d
                P=2*x*x*Z**2-(8*d*x**3+d*d*(1-2*x*x))*Z+4*d*d*x**3*(1+x)
                assert G/(2*x*x)-R==w*P/(2*x*x*Z**2)
                if x>=F(1,2):assert P>0
                for j in (3,4):
                    direct=(1-p)*(1-q)*a**j+j*(p+q-2*p*q)*a**(j-1)
                    direct+=j*(j-1)*p*q*a**(j-2)
                    Y=Z-x*d
                    J=((1-x)**2-w)*Y**j+j*(x-x*x+w)*d*Y**(j-1)
                    J+=F(j*(j-1),4)*(x*x-w)*d*d*Y**(j-2)
                    assert direct/L**j==J/Z**j
                checks+=1
    print("017  two-trial polynomial substitutions",checks)

def field():
    n=0
    for m in range(2,21):
        for p in range(2,10):
            for c in range(1,p):
                a=F(c,p)
                b=F(1,2*p)
                r=min(abs(F(j)+a-F(m,2)) for j in range(m))
                # A monotone cubic with derivative 1-(x-1/2)^2 on [0,1].
                def f(x):return x-(x-F(1,2))**3/3
                dist=max(f((j+a+b)/m)-f((j+a-b)/m) for j in range(m))
                assert dist==2*b/m*(1-(r*r+b*b/3)/m**2)
                n+=1
    print("019  exact cubic field corrections",n)

def signs():
    tests=0
    for r in (8,9):
        k=r-7
        for s in range(11):
            v=[F((i*s+3*i*i)%17-8,4) for i in range(r)]
            cost=min(r-sum(a*b for a,b in zip(sig,v))/2 for sig in product((1,-1),repeat=r)
                     if k<=sig.count(1)<=r-k)
            assert cost==min(r+sum(v)/2-sum(sorted(v,reverse=True)[:m])
                             for m in range(k,r-k+1))
            tests+=1
    print("033  prescribed sign counts",tests)

def displacements():
    count=0
    for d in (2,4,8):
        for w in range(1,d):
            pairs={tuple(sorted((x,x^w))) for x in range(d) if x not in (0,w)}
            assert len(pairs)==d//2-1
            for tup in product(pairs,repeat=4):
                assert len(set(tup))<4
                count+=1
    assert len({tuple(sorted((x,x^1))) for x in range(16) if x not in (0,1)})==7
    print("037  repeated-pair tuples",count)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Keep assertions enabled.")
    for test in (shifts,blocks,transfer,two_trials,field,signs,displacements):test()
