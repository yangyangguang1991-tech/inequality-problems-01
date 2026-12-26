# SPDX-License-Identifier: MIT
"""Direct checks for the exterior-product cut and the interval constants."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")
for v, level, small in [(7,504,504),(F(34,5),473,482)]:
    cap=v*v
    assert F(6561,64)+(9-F(81,64))*cap < level
    assert 6561+cap**2+(207-cap)*F(81,2)<32*small
    for t in (F(81,2),cap):
        assert 6561+cap**2+2*t*t+(207-cap-2*t)*(81-t)<32*small
for c, low in [(0,473),(F(3,10),482)]:
    assert F(9,2)*(F(1,8)*(29-8*c)**2+72*c-31*c*c)>low
e=F(11,10)
assert (3/e-1)*(7/e-3-7*e*e/48)>F(16,3)
assert F(7,4)*110/400 < 1-F(201,400)
assert F(4,27*90**2)*84*288<1
assert F(4,27*90**2)*84*216<F(4,9)
assert 84*384<256**2 and 84*1536<400**2
assert (F(3,2)-F(10,7))>0 and 2<F(10,7)**2
assert (2*F(10,7)+1)<F(3,2)*5
assert (F(10,7)*F(2,3)-1)*110+F(10,7)+1<0
assert 3*F(10,7)+1 < F(11,2)
print("Moment, leakage, and gap constants verified.")
# Gaussian integers. Components of all individual products and partial
# sums below are integers smaller than 2**53 in absolute value.
# Each matrix entry is a unit or zero. There are at most 16 terms per
# skew entry, 6*16**2 per mixed coordinate, 24 per determinant and at
# most 8 planes per direction. Squares use separate real components.
def norm(t):
    u,v=t.real,t.imag
    assert u==int(u) and v==int(v) and abs(u)+abs(v)<10000
    return int(u)**2+int(v)**2

def planes(n):
    dirs={}
    for a,b,c in combinations(range(n),3):
        d=a^b^c
        if d<=c:continue
        key=tuple(sorted((a^b,a^c,a^d)))
        dirs.setdefault(key,[]).append((a,b,c,d))
    assert sum(map(len,dirs.values()))*4==comb(n,3)
    return list(dirs.values())

def four(h,i,j,k,l):
    return h[i,j]*h[k,l]-h[i,k]*h[j,l]+h[i,l]*h[j,k]

def forms(x,d):
    for u in range(1,d):
        for v in range(1,d):
            if (u&v).bit_count()%2!=1:continue
            w=[(k,k^u,1-2*((k&v).bit_count()%2))for k in range(d)]
            def compress(m):
                return {(i,j):sum(s*x[i][k+m]*x[j][l+m] for k,l,s in w)
                        for i,j in combinations(range(9),2)}
            a,b=compress(0),compress(d)
            yield a,b,{k:a[k]+b[k] for k in a}

def direct(x,groups,cols):
    a,b,c,d=[x[i] for i in cols]
    def edge(t,u,i,j):
        return t[i]*u[j]-t[j]*u[i]
    def determinant(i,j,k,l):
        return (edge(a,b,i,j)*edge(c,d,k,l)-edge(a,b,i,k)*edge(c,d,j,l)
                +edge(a,b,i,l)*edge(c,d,j,k)+edge(a,b,k,l)*edge(c,d,i,j)
                -edge(a,b,j,l)*edge(c,d,i,k)+edge(a,b,j,k)*edge(c,d,i,l))
    return sum(norm(sum(determinant(*t) for t in planes0)) for planes0 in groups)

rng=Random(234901)
for d in (8,16):
    cols=list(combinations(range(9),4))
    groups=planes(2*d)
    x=[[rng.choice([1,-1,1j,-1j,0]) for j in range(2*d)] for i in range(9)]
    v=[direct(x,groups,t) for t in cols]
    scores=[0]*len(cols)
    for a,b,h in forms(x,d):
        for j,t in enumerate(cols):
            pure=four(a,*t)+four(b,*t)
            mixed=four(h,*t)-pure
            scores[j]+=2*norm(pure)+6*norm(mixed)
    assert scores==[3*d*t for t in v]
    print("Cut dimension",2*d,"four-sets",len(cols),"unscaled checksum",sum(v))
# Small dyadic grid: the two losses used in the induction, including zeros.
for n,k,bound in [(8,3,F(11,10)),(9,4,F(1))]:
    for j in range(1,10):
        vals=[F(i,10)for i in range(j+1)]
        for a in vals:
            for b in vals:
                for c in vals:
                    if a+b+c>F(j,10):continue
                    vec=[a,b,c,F(j,10)-a-b-c]
                    total=sum(vec)
                    p=sum(x*y for x,y in combinations(vec,2))
                    assert total<=bound and p<=total*(total-max(vec))
                    if k==3:
                        assert a*a+b*b+c*c>=a*b+b*c+c*a
print("Local deletion and leakage inequalities checked on a rational grid.")
from itertools import combinations_with_replacement
# The layer split of the k coordinates is tested at dyadic eigenvalues.
layers=0
for size in range(8):
    for values in combinations_with_replacement(range(5),size):
        top=[sum(v>h for v in values) for h in range(4)]
        assert sum(j//2+(size-j)//2 for j in top)<=4*(size//2)
        for s,t in combinations(values,2):
            assert s*t<=4*sum(s>h and t>h for h in range(4))
            assert (4-s)*(4-t)<=4*sum(s<=h and t<=h for h in range(4))
        layers+=1
print("Two-sided layer splits",layers)
caps=perfect=0
for k in (5,6):
    for labels in combinations(range(16),k):
        edges=[i^j for i,j in combinations(labels,2)]
        if k==5:
            no_planes=all(i^j^l^m for i,j,l,m in combinations(labels,4))
            assert no_planes==(len(set(edges))==10)
            caps+=int(no_planes)
        else:
            for h in set(edges):
                if edges.count(h)==3:
                    assert all((z in labels)==((z^h) in labels) for z in range(16))
                    perfect+=1
print("Five-label caps and six-label perfect translations",caps,perfect)
