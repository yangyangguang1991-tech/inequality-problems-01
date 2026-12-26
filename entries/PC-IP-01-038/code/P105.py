"""Finite checks illustrating the proof. No sampling is used in the theorem."""
import json
from fractions import Fraction as F
from itertools import combinations
if not __debug__:raise RuntimeError("Use Python with assertions enabled.")
def par(i):return bin(i).count("1")%2
def spectrum(S):
    return [sum((-1)**par(i&j) for j in S) for i in range(8)]
def classes(p):
    return [(s,spectrum(s)) for s in combinations(range(8),p)]
def good(A,B,p,r):
    # The differences of both sets must fit in one 2p subgroup.
    H={0}
    for S in (A,B):
        for x in S:H|={h^x^S[0] for h in H}
    if len(H)>2*p:return False
    if len(H)<2*p:
        assert len(H)==p and p==r
        return True
    missing=H-{x^B[0] for x in B}
    return all(a^x^y in A for a in A for x in missing for y in missing)
cases=[]
for p in (1,2,4):
    for r in range(p,2*p+1):
        top=8*p*(p*p+(r-p)**2);hits=total=0
        for a,s in classes(p):
            for b,t in classes(r):
                v=sum(x*x*y*y for x,y in zip(s,t))
                assert v<=top and (v==top)==good(a,b,p,r)
                hits+=v==top;total+=1
        cases.append((p,r,total,hits))
s=F(147,1000)
assert 2*(1-2*s)**2<1
def H(c,x):return c*c+2*s*x*(1-c)
values=[]
for g in (2,4):
    x=F(1,g);c=x*x+s*(1-x)
    val=g*max(H(0,x),H(c,x))/2
    assert val<F(7,32)
    values.append(str(val))
assert (F(1,8)+2*s)/2<F(7,32)
u=F(67,1000)
assert 2*u*(1-u)>F(1,8)
assert (F(1,2)+u/2)**2+6*u<(1-2*u)**2
assert 6*u<1 and F(1,2)/(1-u)<F(2,3)
print(json.dumps(dict(cases=cases,bounds=values,checked=sum(z[2] for z in cases),sharp=sum(z[3] for z in cases))))
