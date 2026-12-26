# SPDX-License-Identifier: MIT
"""Integer checks for the simultaneous flag argument in study 037."""
from itertools import product
from functools import lru_cache
from fractions import Fraction as F

@lru_cache(None)
def prefixes(m):
    if m==1:return {()}
    n=m//2
    return {()}|{a+(n,)+tuple(n+x for x in b) for a,b in product(prefixes(n),repeat=2)}

@lru_cache(None)
def moment(r):
    a,b,c,d=r
    return sum((i^j^k)<d for i in range(a)for j in range(b)for k in range(c))

def verify(m):
    n=m//2
    ps=prefixes(m)
    for ranks in ps:
        if not ranks:continue
        assert n in ranks
        assert tuple(r for r in ranks if r<n) in prefixes(n)
        assert tuple(r-n for r in ranks if r>n) in prefixes(n)
    parity=[b for b in product(range(2),repeat=4) if sum(b)%2==0]
    for flip in parity:
        assert sorted(tuple(x^y for x,y in zip(flip,b))for b in parity)==sorted(parity)
    # Tuple counts, including all constant terms in the two blocks.
    tests=active=0
    for r in product(range(1,m),repeat=4):
        parts=[(min(n,j),max(0,j-n))for j in r]
        rows=[tuple(a[x]for a,x in zip(parts,b))for b in parity]
        assert sum(moment(t) for t in rows)==moment(r)
        mobile=[t for t in rows if min(t)>0 and max(t)<n]
        assert len(mobile)==int(n not in r and sum(j>n for j in r)%2==0)
        if mobile:assert mobile[0]==tuple(j%n for j in r)
        active+=len(mobile)
        tests+=1
    assert moment((n,n,n,n))==m**3//8
    # A rational rotation on one of the middle planes.
    cosine,sine=F(3,5),F(4,5)
    assert cosine**2+sine**2==1
    pair_trace=cosine**2-sine**2
    coefficient=(m-2+2*pair_trace)/m
    assert F(m**3,16)*(1-coefficient)==m*m*sine**2/4
    print('Dimension',m,'patterns',len(ps),'tuples',tests,'mobile terms',active)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    for m in (2,4,8,16):verify(m)
    print('Block counts, parity reversals and rotation coefficients verified.')
