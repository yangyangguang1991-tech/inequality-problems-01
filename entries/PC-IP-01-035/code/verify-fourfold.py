"""Independent recheck of E27, the stated comparison. Run with Python 3.9+ without -O.
Uses only the standard library. No optimizer, downloaded mathematics or JS required.
"""
import json
from collections import Counter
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
for bit in singles:
    for v in [bit,U-bit]:
        N=[v^b for b in singles]+[i for i in T if len(i)==len(v) and i!=v]
        assert len(set(N))==7
        for i in T:
            row(total([total(inner(i,j) for j in N),times(membership(i),-1),times(inner(v,v),4)]),4)
        row(total([total(inner(i,j) for i in N for j in N),times(total(membership(i) for i in N),-1),times(inner(v,v),8)]),8)
        if len(v)==3:
            for j in N:
                if len(j)==2:row(membership(j)+times(inner(v,v),3),4)
assert len(rows)==574
zero=(0,)*5
def product_poly(a,b):
    z=Counter()
    for e,v in a.items():
        for f,w in b.items():
            z[tuple(e[j]+f[j] for j in range(5))]+=v*w
    return z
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

        divisor=gcd(*c)
        assert divisor>0
        yield tuple(i//divisor for i in c)
def prism(v):
    def ray(j,k):
        t=(1,)*(3-j)+(2,)*j
        u=(2*k,)
        return (u+t if len(v)==1 else t+u)+(2*LIMIT,)
    left=[ray(i,1) for i in (1,2,3)]
    right=[ray(i,2) for i in (1,2,3)]
    for j in (1,2,3):
        verts=((0,0,0,0,1),*left[:j],*right[j-1:])
        yield from goals_for(v,verts)
def simple(v):
    # Compute each coefficient from the binomial convolution, not from ray substitution.
    unique=v if len(v)==1 else U-v
    others=U-unique
    M=count_planes(len(v))
    for l,h in [(0,1),(1,2),(2,4)]:
        for a in (0,1):
            for b in range(6 if h==4 else 7):
                c=[0]*153
                for i,j in pairs:
                    p=int(unique<=i^v)+int(unique<=j^v)
                    if a<p:continue
                    q=len(others&(i^v))+len(others&(j^v))
                    val=comb(2-p,a-p)*4**(6-q)*sum(comb(q,k)*l**(q-k)*h**k*comb(6-q,b-k) for k in range(min(q,b)+1))
                    c[gram(i,j)]+=(4 if i==j else 8)*val
                    if i==j:
                        c[pos(i)]+=3*val
                        c[152]+=7*M[i]*val
                    if not i and j==U:c[152]+=56*val
                divisor=gcd(*c)
                yield tuple(k//divisor for k in c)
def verify(label,bank,method):
    goals=list(method(T[label]))
    positions=len(goals)
    goals=set(goals)
    assert len(goals)==len(bank)
    strict=maxden=0
    for c,K,Y in bank:
        assert all(type(j)==int for j in c)
        goals.remove(tuple(c))
        assert type(K)==str and K.isdecimal()
        K=int(K)
        assert K>0
        maxden=max(K,maxden)
        residual=[-K*t for t in c[:-1]]
        gap=K*c[-1]
        for i,y in Y:
            assert type(i)==int and type(y)==str and 0<=i<len(rows) and y.isdecimal()
            y=int(y)
            coeffs,t=rows[i]
            gap-=t*y
            for j,a in coeffs.items():residual[j]+=a*y
        assert gap>=0 and min(residual)>=0
        strict+=int(gap>0)
    assert not goals
    return dict(positions=positions,certificates=len(bank),checks=153*len(bank),maxDen=str(maxden),strict=strict)
LIMIT=4
proofs=json.loads(Path(__file__).with_name('duals-fourfold.json').read_bytes())
assert [z[0] for z in proofs]==[1,7]
report=[dict(v=v,equal=verify(v,a,simple),prism=verify(v,b,prism)) for v,a,b in proofs]
print(json.dumps(dict(rows=len(rows),report=report),indent=2))
