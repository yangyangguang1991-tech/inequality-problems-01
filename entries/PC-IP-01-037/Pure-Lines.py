# SPDX-License-Identifier: MIT
"""Check the discrete counts in the sharpness examples independently."""
from itertools import product
from fractions import Fraction as Q
if not __debug__:raise RuntimeError("Enable assertions.")
def deficit(A,B,C):
    return len(A)*len(B)-sum(x^y in C for x in A for y in B)
def moved(A,i,j,b):
    return (A-{i})|{j} if b else A
def prob(mask):
    return Q(1,9)**sum(mask)*Q(8,9)**(len(mask)-sum(mask))
for d in [4,8,16,32,64,128]:
    m=d//2
    result=0
    for bit in product([0,1],repeat=2):
        a=moved(set(range(m)),m-1,m,bit[0])
        b=moved(set(range(m+1)),m,m+1,bit[1])
        for i in range(1,m):
            assert set(range(i))<=b
            assert set(range(i))<=a
        assert len(a-b)==int(all(bit))
        result+=prob(bit)*len(a-b)
    assert result==Q(1,81)
    print("Two pure inputs, dimension",d,"normalized loss",result)
    if d<8:continue
    result=0
    for bit in product([0,1],repeat=3):
        a,b,c=[moved(set(range(s)),s-1,s,t) for s,t in zip((2,4,7),bit)]
        assert a<=b<=c
        for x in ({0},a):
            for y in ({0},b):
                assert deficit(x,y,c)==int(x==a and y==b and all(bit))
        result+=prob(bit)*deficit(a,b,c)
    assert result==Q(1,729)
    print("One pure input, dimension",d,"normalized loss",result)
for k in [1,2,3]:
    for h in [4,8,16,32,64,128]:
        # If each retained placement has weight h^-1, the product is 2p.
        p=Q(1,2*h**k)
        assert Q(1,h)**k>p
print("Product probability comparisons passed.")
