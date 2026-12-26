"""Independent checks for sections 240-246 and 249. Python 3.9+, no dependencies."""
from itertools import combinations, product
from functools import reduce
from operator import xor
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
import json
if not __debug__: raise RuntimeError('Enable assertions.')
def mask(indices):
    return sum(1 << j for j in indices)
def idx(v):
    while v:
        b=v&-v
        yield b.bit_length()-1
        v^=b
def count(v):return bin(v).count('1')
def wedge_sign(s,t):
    return (-1)**sum(count(t&((1<<i)-1)) for i in idx(s))
def fock(labels):
    n=len(labels)
    planes={}
    for q in combinations(range(n),4):
        a=[labels[i] for i in q]
        if not reduce(xor,a):
            planes[mask(q)]=tuple(sorted(x^a[0] for x in a))
    flat={p|q for p,q in combinations(planes,2) if planes[p]==planes[q]}
    defects=[(p,h) for p in planes for h in flat if count(p&h)%2]
    if defects:
        p,h=defects[0]
        assert count(p&h)==1
        return dict(size=n,obstruction=[list(idx(p)),list(idx(h))])
    # Solve sign transport by graph traversal. No choice of code basis needed.
    code={m for m in range(1<<n) if all(count(m&a)%2==0 for a in planes)}
    phase={}
    comp={}
    for start in sorted(code):
        if start in phase:continue
        phase[start]=1;comp[start]=start
        todo=[start]
        while todo:
            i=todo.pop()
            for h in flat:
                j=i^h
                assert j in code
                val=phase[i]*wedge_sign(h,i)
                if j in phase:
                    assert val==phase[j] and comp[j]==start
                else:
                    phase[j]=val;comp[j]=start;todo.append(j)
    # Explicit annihilation on the Fock basis followed by a Gram product.
    stats=[]
    for k in range(1,5):
        vec=defaultdict(list)
        for t in code:
            for s in combinations(idx(t),k):
                b=t
                val=phase[t]
                for i in s:
                    val*=(-1)**count(b&((1<<i)-1))
                    b^=1<<i
                vec[comp[t],b].append((mask(s),val))
        gram=Counter()
        for z in vec.values():
            for (p,u),(q,v) in product(z,repeat=2):
                gram[p,q]+=u*v
        expected=Counter()
        for s in combinations(range(n),k):
            p=mask(s)
            expected[p,p]+=len(code)//2**k
        if k==4:
            for p,q in product(planes,repeat=2):
                if planes[p]==planes[q]:expected[p,q]+=len(code)//16
        assert {k:v for k,v in gram.items() if v}==dict(expected)
        stats.append(len(expected))
    return dict(size=n,planes=len(planes),flats=len(flat),code=len(code),components=len(set(comp.values())),
                minus=sum(t<0 for t in phase.values()),nonzero=stats)
def mixed():
    # Sample every placement deterministically, using rational probabilities.
    dist=defaultdict(Fraction)
    parts=[range(3),range(3,9),range(9,16)]
    for a,b,c,w in [(0,0,0,10),(0,1,7,9),(0,5,3,15),(0,6,2,6),(1,3,4,120)]:
        u=Fraction(w,320*comb(3,a)*comb(6,b)*comb(7,c))
        for x,y,z in product(*(combinations(p,k) for p,k in zip(parts,[a,b,c]))):
            m=mask(x+y+z);dist[m]+=u;dist[65535^m]+=u
    z=[dist.get(i,0) for i in range(65536)]
    for i in range(16):
        for b in range(0,65536,2<<i):
            for j in range(b,b+(1<<i)):
                k=j+(1<<i)
                z[j],z[k]=z[j]+z[k],z[j]-z[k]
    assert z[0]==1
    for s in range(1,len(z)):
        if count(s)<=3:assert z[s]==0
        if count(s)==4:assert z[s]>=0
    v=sum(z[mask((0,i,j,k))] for i in (1,2) for j,k in product(range(3,9),repeat=2) if j!=k)
    assert v==12
    return dict(words=len(dist),coefficient=int(v))
def embed(z,axes):
    return sum(1<<axes[i] for i in idx(z))
two=sorted([embed(z,[6,4,2]) for z in range(8)]+[1+embed(z,[5,3,1]) for z in range(8)])
checks=[fock(list(range(16))),fock(list(range(11))),fock(two),fock(list(range(8))+[8,16,24])]
assert [r['flats'] for r in checks[:3]]==[30,1,2]
assert 'obstruction' in checks[3]
print(json.dumps(dict(fock=checks,mixed=mixed()),indent=2))
