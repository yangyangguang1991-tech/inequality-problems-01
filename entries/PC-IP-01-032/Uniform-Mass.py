# SPDX-License-Identifier: MIT
"""Independent finite checks for the analytic uniform extension at rank nine."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
b = F(3, 25)
assert b/112 >= F(1, 1000)
assert F(1, 16) - b/2 >= b/48
assert comb(16, 4) <= 29*64
assert 1 - F(1, 14) - F(29, 14**2) > F(1, 16)
assert 7 - F(36, 14) >= 4 and F(25, 8)+F(33, 64)<4
for K, bound in zip((540, 288, 1536), (324, 162, 1600)):
    assert 7*16*1600*K < bound*4*100000
assert (F(4, 3)+F(7*54, 4))/100000 < F(1, 1000)
assert F(1, 1152)>F(1, 1600)
assert 4 <= 3*F(8, 5)*F(47, 50)
print("Uniform losses and three projection charges verified")
maxima = {}
for k in (8, 9):
    for S in combinations(range(16), k):
        planes = sum(a^b^c^d == 0 for a,b,c,d in combinations(S,4))
        missing = 8 - sum(x<8 for x in S)
        key = k,missing
        maxima[key] = max(maxima.get(key,0),planes)
        assert planes<=14
        if missing == 1:
            assert planes==7 if k==8 else planes<=10
print("Eight-sets and nine-sets tested:", comb(16,8)+comb(16,9))
print("One missing point:", maxima[8,1], maxima[9,1])
n = 0
for h in product(range(6), repeat=4):
    u = [F(a,5) for a in h]
    q = sum(u)
    P = [prod(u[:j]+u[j+1:]) for j in range(4)]
    for y in [(0,0,0,0)]+[tuple(int(i==j) for i in range(4)) for j in range(4)]+[(F(1,4),)*4]:
        v = [(1-a)*x for a,x in zip(u,y)]
        R = sum(b*(q-a) for a,b in zip(u,v))
        pf = sum(a*b for a,b in zip(v,P))
        assert q*q-16*prod(u)-8*pf >= R*R/9
        assert pf <= q*R/9
        n += 1
print("Pointwise skew-block tests:", n)

# One-step cutoff. Check the numerical square-root comparison by squaring.
e=F(29,100)
m=7/e-21-e*e/12
assert m>0 and m*m>F(4*14,6)
assert 9-2*e==F(421,50)
# Compare pair-weighted losses for coordinate frames, including a concentrated
# leakage and a diffuse one, without using any spectral approximation.
patterns=([e]+[F(0)]*8,[e/9]*9,[F(i,200) for i in range(9)])
tested=0
for base in [list(range(9)),[0,1,2,3,4,6,9,11,12],[0,1,2,4,8,9,10,12,14]]:
    planes=[I for I in combinations(range(9),4)
            if base[I[0]]^base[I[1]]^base[I[2]]^base[I[3]]==0]
    for v in patterns:
        for j in range(9):
            delta=v[j:]+v[:j]
            leak=sum(delta)
            p=sum(a*b for a,b in combinations(delta,2))
            retained=sum(prod(1-delta[k] for k in I) for I in planes)
            assert leak*(len(planes)-retained)>=(len(planes)-7)*p
            tested+=1
print("Nearly fixed qubit cutoff and loss examples:",tested)
