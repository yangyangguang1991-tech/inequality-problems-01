# SPDX-License-Identifier: MIT
"""Bounded exact tests of the short translation count."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def check_bits(D):
    tests=0
    for A in range(1,D+1):
        H=1<<(A.bit_length()-1)
        for C in range(1,D+1):
            for v in range((C+1)//2):
                for a in range(1,A+1):
                    for b in range(max(a,C),D+1):
                        z=[x for x in range(a) if (x^v)<b]
                        assert len(z)*C>=a*(C-v)
                        assert 2*sum(x<H for x in z)>=len(z)
                        tests+=1
                if v>=H:
                    assert C>A and all((x^v)<C for x in range(H))
    return tests

def counts(D):
    tests=0
    pairs=[(i,j) for j in range(1,D+1) for i in range(1,j+1)]
    for R in product(pairs,repeat=4):
        if R[-1][0]<max(a for a,b in R): continue
        A,B=R[-1]
        for sign in (0,1):
            C=min([b for a,b in R[:-1]]+[A if sign else B])
            total=0
            for v in range((C+1)//2):
                table={0:1}
                for a,b in R[:-1]:
                    nxt=Counter()
                    for i in range(a):
                        if (i^v)<b:
                            for z,w in table.items():nxt[z^i]+=w
                    table=nxt
                m=sum(w for z,w in table.items()
                      if (z^(sign*v))<A and (z^((1-sign)*v))<B)
                assert 2*m*C**3>=R[0][0]*R[1][0]*R[2][0]*(C-v)**3
                total+=m
            assert total>=F(15,128)*C*R[0][0]*R[1][0]*R[2][0]
            tests+=1
    return tests

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("Single choices through dimension 16:",check_bits(16))
    print("Four-pair rank lists in dimension 4, both signs:",counts(4))
