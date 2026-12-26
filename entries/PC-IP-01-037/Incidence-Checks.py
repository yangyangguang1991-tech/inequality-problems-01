# SPDX-License-Identifier: MIT
"""Integer checks for the rank rules, independent of Pauli diagonalization."""
from itertools import product, combinations_with_replacement as multisets
from collections import Counter

def xorcount(a,b,c,e):
    return sum((i^j^k)<e for i in range(a) for j in range(b) for k in range(c))

def case(d,ranks):
    m=d//2
    odd=sum(h>m for h in ranks)%2 and m not in ranks
    a,b,c,e=sorted(min(h,d-h) for h in ranks)
    if odd:return 0,0
    offsets={i^j for i in range(a) for j in range(b)}
    overlaps=[sum((k^x)<e for k in range(c))for x in sorted(offsets)]
    if min(overlaps)==c:return 1,a*b*c
    if c==e and c%2 and all(v==c-1 for v in overlaps[1:]):return 2,(c-1)*a*b+a
    return 3,None

def transformed(d,ranks):
    n=d//2
    flip=[r>n for r in ranks]
    if sum(flip)%2 and n in ranks:flip[ranks.index(n)]=True
    S=[range(r,d) if f else range(r) for r,f in zip(ranks,flip)]
    return sum((x^y^z)in S[3] for x,y,z in product(*S[:3]))

def admitted(k,d):
    r=min(k,d-k)
    return (r&(r-1))==0 or (r&(r+1))==0

def main():
    if not __debug__:raise RuntimeError('Use assertions.')
    for d in (2,4,8,16):
        c=Counter()
        seq=range(1,d) if d<=8 else [i for i in range(1,d) if admitted(i,d)]
        rows=product(seq,repeat=4) if d<=8 else multisets(seq,4)
        for ranks in rows:
            tag,value=case(d,ranks)
            assert tag<3 and value==transformed(d,ranks)
            c[tag]+=1
        print(d,sum(c.values()),'orthogonal, inclusion, odd:',*[c[i] for i in range(3)])
    for k in range(1,8):
        d=2**k
        for i in range(1,d):
            assert admitted(i,d)==(case(d,(i,)*4)[0]<3)
    print('Equal-rank test through dimension 128 verified')
    for move in product(range(2),repeat=3):
        S=[{0,1+move[0]},{0,1,2,3+move[1]},set(range(8))-{7-move[2]}]
        for take in product(range(2),repeat=3):
            X,Y,Z=[u if b else {0} for u,b in zip(S,take)]
            value=sum(x^y in Z for x in X for y in Y)
            assert xorcount(1,len(X),len(Y),len(Z))-value==int(all(take) and all(move))
    print('All dimension-eight label choices in the sharpness example verified')

if __name__=='__main__':main()
