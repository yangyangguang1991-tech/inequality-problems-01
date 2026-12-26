"""Independent recheck of E27, the stated comparison. Run with Python 3.9+ without -O.
Uses only the standard library. No optimizer, downloaded mathematics or JS required.
"""
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd
from pathlib import Path
if not __debug__:
    raise RuntimeError('Enable Python assertions.')
U=frozenset('abcd')
T=[frozenset(s) for s in ('','a','b','ab','c','ac','bc','abc','d','ad','bd','abd','cd','acd','bcd','abcd')]
singles=[frozenset(c) for c in 'abcd']
pairs=list(combinations_with_replacement(T,2))
def pos(i):return T.index(i)
D={(i,j):k+16 for k,(i,j) in enumerate(pairs)}
def gram(i,j):return D[i,j] if (i,j) in D else D[j,i]
def membership(i):return Counter({pos(i):1})
def inner(i,j):return Counter({gram(i,j):1})
def total(cs):
    a=Counter()
    for c in cs:a.update(c)
    return a
def times(c,x):return Counter({j:x*a for j,a in c.items()})
rows=[]
def row(c,rhs=0):rows.append((c,rhs))
for i in T:
    for b in singles:
        for flag in (False,True):
            row(total([total(inner(i,j) for j in T if (b<=j)==flag),times(membership(i),-1)]))
    p=len(i)
    if p<4:
        row(times(membership(i),4-p)+total(membership(i|b) for b in singles if not b<=i),comb(4,3-p))
    if p>0:
        row(times(membership(i),p)+total(membership(i-b) for b in singles if b<=i),comb(4,5-p))
    if p==2:
        for b in singles:
            if b<=i:row(membership(i)+membership(b),2)
assert len(rows)==170
for single in singles:
    B=[b for b in singles if b!=single]
    V=[i for i in T if i.isdisjoint(single)]
    def both(i):return (i,i|single)
    def w(i):return total(membership(k) for k in both(i))
    def d(i,j):return total(inner(a,b) for a,b in product(both(i),both(j)))
    for i in V:
        for v in [frozenset(),U-single]:
            row(total([total(d(i,j) for j in V if len(j^v)==1),times(w(i),-1),times(d(v,v),4)]),4)
    for i,j in product(B,repeat=2):
        if i==j:continue
        x=i|j
        row(w(i)+w(x),4)
        row(times(w(i),2)+times(w(x),3),10)
        if pos(i)<pos(j):row(times(w(x),3)+times(d(x,x),2),10)
        row(w(x)+d(x,x)+d(x,i),4)
    for v in V:
        if len(v)!=2:continue
        N=[i for i in V if len(i^v)==1]
        R=w(v)+d(v,v)
        for i in V:
            row(total([total(d(i,j) for j in N),times(w(i),-1),times(R,4)]),16)
        row(total([total(d(i,j) for i in N for j in N),times(total(w(i) for i in N),-1),times(R,8)]),32)
assert len(rows)==426
# Construct the relaxed witness as a rational Gram matrix.
F=Fraction
x=[F(0)]*152
x[5],x[7],x[13]=F(6,5),F(1),F(3,5)
p,q,r=F(17,10),F(23,50),F(7,50)
assert p*r>q*q
parts={T[5]:(F(6,11),0),T[7]:(F(5,11),0),T[13]:(0,1)}
for i,(a,b) in parts.items():
    for j,(c,d0) in parts.items():
        x[gram(i,j)]=p*a*c+q*(a*d0+b*c)+r*b*d0
for c,t in rows:assert sum(a*x[j] for j,a in c.items())<=t
def excess(vals):
    z=[]
    for i in T:
        v=F(1)
        for b,n in zip(singles,vals):
            if b<=i^T[7]:v*=F(n,1000)
        z.append(v)
    quad=sum(x[gram(i,j)]*z[pos(i)]*z[pos(j)] for i,j in product(T,repeat=2))
    return 4*quad+3*sum(s*s*w for s,w in zip(z,x))-7*sum(s*s for s in z[1:-1])-56*z[0]*z[-1]
assert excess([0,1000,0,400])==F(81,625)
interior=excess([1,999,2,400])
assert interior==F(24212198059713005653,189062500000000000000)
# Recover the integer objective of each retained monomial, using formal polynomials.
zero=(0,)*5
def product_poly(a,b):
    z=Counter()
    for e,v in a.items():
        for f,w in b.items():
            z[tuple(e[j]+f[j] for j in range(5))]+=v*w
    return z
def grids(v):
    k=len(v)
    for large in combinations(range(4),k):
        upper=iter('abcd'[:k])
        lower=iter('abcd'[k:])
        order=[next(upper) if j in large else next(lower) for j in range(4)]
        def point(n):
            return tuple(int(ch in order[4-n:]) for ch in 'abcd')+(1,)
        O,A,B,C,E=map(point,range(5))
        H=tuple(i+j for i,j in zip(O,B))
        if k!=2:
            yield (O,A,H,C,E)
            yield (H,A,B,C,E)
        else:
            K=tuple(i+j for i,j in zip(A,C))
            yield (O,A,B,K,E)
            yield (O,K,H,C,E)
            yield (H,K,B,C,E)
# Count affine planes directly, for the exception positions in sorted binary order.
def count_planes(k):
    special=list(range(k))+list(range(k+4,8))
    counts=Counter()
    for a,b,c,d0 in combinations(range(8),4):
        if not a^b^c^d0:
            counts[frozenset(ch for ch,j in zip('abcd',special) if j in (a,b,c,d0))]+=1
    assert sum(counts.values())==14
    return counts
@lru_cache(None)
def expand(vertices):
    # Vertices are already reordered by the chosen permutation.
    coords=[{tuple(int(i==j) for i in range(5)):x for j,x in enumerate(col) if x} for col in zip(*vertices)]
    polys={}
    for i in T:
        poly={zero:1}
        for j,b in enumerate(singles):poly=product_poly(poly,coords[j if b<=i else 4])
        polys[i]=poly
    return {pair:product_poly(polys[pair[0]],polys[pair[1]]) for pair in pairs}
def goals_for(v,verts):
    totals={}
    counts=count_planes(len(v))
    polynomials=expand(verts)
    for i,j in pairs:
        a,b=sorted((i^v,j^v),key=pos)
        for e,n in polynomials[a,b].items():
            if e not in totals:totals[e]=[0]*153
            c=totals[e]
            c[gram(i,j)]+=(4 if i==j else 8)*n
            if i==j:
                c[pos(i)]+=3*n
                c[152]+=7*counts[i]*n
            if not i and j==U:c[152]+=56*n
    assert len(totals)==495 and all(sum(e)==8 for e in totals)
    for e,c in totals.items():
        # The same largest coordinate is shared by the nonzero rays.
        if not sum(n*(w[-1]-max(w[:-1])) for n,w in zip(e,verts)):continue
        divisor=gcd(*c)
        assert divisor>0
        yield tuple(i//divisor for i in c)
def verify(label,bank):
    goals=set()
    positions=cones=0
    for vertices in grids(T[label]):
        cones+=1
        for c in goals_for(T[label],vertices):
            positions+=1
            goals.add(c)
    assert len(goals)==len(bank)
    strict=maxden=0
    for c,K,Y in bank:
        assert all(type(j)==int for j in c)
        goals.remove(tuple(c))
        assert type(K)==int and K>0
        maxden=max(K,maxden)
        residual=[-K*t for t in c[:-1]]
        gap=K*c[-1]
        for i,y in Y:
            assert type(i)==int and type(y)==int and 0<=i<len(rows) and y>=0
            coeffs,t=rows[i]
            gap-=t*y
            for j,a in coeffs.items():residual[j]+=a*y
        assert gap>=0 and min(residual)>=0
        strict+=int(gap>0)
    assert not goals
    return dict(v=label,cones=cones,positions=positions,certificates=len(bank),checks=153*len(bank),maxDen=maxden,strict=strict)
proofs=json.loads(Path(__file__).with_name('duals-paired.json').read_bytes())
assert [z[0] for z in proofs]==[0,15,3]
report=[verify(*pair) for pair in proofs]
print(json.dumps(dict(rows=len(rows),report=report,witness='81/625'),indent=2))
