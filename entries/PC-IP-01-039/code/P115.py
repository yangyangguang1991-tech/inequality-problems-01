"""AN4. Rank-eight open sets. Check a whole interval around a simple spectrum with integer bounds."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod
import json
if not __debug__:raise RuntimeError('Enable assertions')
v=[910,890,720,680,510,490,5,2]
planes=[s for s in combinations(range(8),4) if not s[0]^s[1]^s[2]^s[3]]
def check(L,U):
    assert L[-1]>0 and all(L[i]>U[i+1] for i in range(7))
    m=sum(i*i for i in L);n=sum(i*i for i in U)
    for k,r in [(2,902),(4,1602),(8,2104)]:
        assert 310*sum(U[:k])**2*10000<4*r*r*m
    assert 155*sum(i*i for i in U[:4])<131*m
    a=[i*i for i in L];V=sum(i**4 for i in U)
    P=sum(t**4 for t in a)+14*sum(x*x*y*y for x,y in combinations(a,2))
    P+=168*sum(prod(a[i] for i in s) for s in planes)
    den=n**4
    val=Q(P+1344*prod(L),den)
    assert val>Q(301,500)
    gains=[]
    for i,t in enumerate(a):
        p=4*t**3+28*t*(sum(x*x for x in a)-t*t)
        p+=168*sum(prod(a[j] for j in s if j!=i) for s in planes if i in s)
        gains.append(Q(p,n**3)-Q(1323*V,500*m*m))
    assert min(gains)>Q(9,10)
    return str(val),str(min(gains))
print(json.dumps([check(v,v),check([100*x-1 for x in v],[100*x+1 for x in v])]))
