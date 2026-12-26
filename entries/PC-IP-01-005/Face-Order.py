# SPDX-License-Identifier: MIT
"""Check the finite comparisons in the six-dimensional argument."""
from fractions import Fraction as F
from itertools import combinations_with_replacement,combinations
if not __debug__:raise RuntimeError("Assertions must be enabled")
z=F(7,8)
assert F(1,2)+1/(2*(7+z))==F(71,126)
assert 20*z-16==F(3,2) and (F(3,2)-1)/3==F(1,6)
assert (18-25*z/2-2*(1+3*z/2))/3==F(13,16)
assert (2-z)/2<F(13,16) and 2-2*z<z
assert F(13,16)+(1-z)/3==F(41,48)<z
values=[F(i,8) for i in range(-8,9)]
n=0
for w in combinations_with_replacement(values,4):
    if sum(w)<z:continue
    avg=sum(w)/4
    G=sum(max(0,(z+w[j])/3-w[i]) for j,i in combinations(range(4),2))
    H=3*w[-1]+w[-2]-sum(w)
    assert G<=z+F(2,3)*sum(i*max(0,avg-x) for i,x in enumerate(w))<=z+H
    n+=1
for t in combinations_with_replacement(values,3):
    assert sum(max(0,x-sum(t)/3) for x in t)<=t[-1]-t[0]
    assert sum(max(t[:i]+t[i+1:]) for i in range(3))-sum(t)==t[-1]-t[0]
print("Ordered four-tuples tested",n)
print("Scale and cost comparisons verified")

z=F(17,20)
assert F(1,2)+1/(2*(7+z))==F(177,314)
assert 20*z-16==1 and 2-2*z<z
m=z-(1-z)/3
assert m==F(4,5) and (2-z)/2+1-z<m
assert 18-25*z/2-3*(1+3*z/2)==F(11,20)<3*m
S=12*z-4
jmax=8-2*m-S
assert jmax==F(1,5) and (8-S)/2==F(9,10)
assert S+2*m-6==F(9,5)
assert (z+(z-1)/3-2*jmax)/3==F(2,15)>F(1,10)
assert F(1,10)-(8-S)/2>-z
edges=set(combinations(range(4),2))
cases=0
for w in combinations_with_replacement([F(i,4)for i in range(-4,5)],4):
    if sum(w)<z:continue
    for D in combinations(sorted(edges),2):
        J=(sum(abs(w[i]-w[j])for i,j in edges-set(D))+sum(w)
            -sum(w[i]+w[j]for i,j in D))/2
        common=set(D[0])&set(D[1])
        if common:
            i=next(iter(common))
            l=next(iter(set(range(4))-set(D[0])-set(D[1])))
            v=w[:i]+w[i+1:]
            assert J==max(v)-min(v)+max(0,w[l]-w[i])
        else: assert J>=max(w)-min(w)
        if J<=jmax:assert min(w)>=F(-9,20)
        cases+=1
print("Complementary edge cases tested",cases)
print("Unmarked singleton comparisons verified")
