"""AN3. Cardinalities and values from affine maps and exact rational spectra."""
from itertools import product,combinations
from fractions import Fraction as F
import json
if not __debug__:raise RuntimeError("Enable assertions")
def cube(a,b,c,d):return (a,a^b,a^c,a^b^c,a^d,a^b^d,a^c^d,a^b^c^d)
maps=[(cube(*t),t[3]==0) for t in product(range(8),repeat=4)]
counts=[]
for h in (1,2,3):
    m=1<<h
    hits=[f for w,f in maps if set(w)==set(range(m))]
    counts.append([len(hits),sum(hits)])
assert counts==[[14,6],[168,24],[1344,0]]
def indep(t):return len(set(t))==4 and t[0]^t[1]^t[2]^t[3]!=0
pairs=[s for s in combinations(range(8),4) if 0 in s and indep(s)]
assert len(pairs)==28 and all(indep(tuple(sorted(set(range(8))-set(s)))) for s in pairs)
def value(a):
    n=sum(x*x for x in a)
    def term(w):
        x=1
        for j in w:
            if j>=4:return 0
            x*=a[j]
        return x
    return F(sum(term(w) for w,f in maps),n**4)
def example(v):
    a,b,c,d=v
    n=sum(x*x for x in v)
    for x,y in zip([a,a+b,a+b+c+d],[902,1602,2104]):assert 155*x*x*10000<=y*y*n
    z=value(v)
    assert z>=F('.602') and z==value((a+b,a-b,c+d,c-d))
    return [v,str(z)]
out=[example(x) for x in [[9,7,5,0],[225,175,125,1],[900,705,500,1],[898,700,500,0]]]
print(json.dumps(dict(counts=counts,bases=len(pairs),examples=out)))
