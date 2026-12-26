# SPDX-License-Identifier: MIT
"""Transfer determinants as exact Laurent coefficients for Ising triangles."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
if not __debug__:raise RuntimeError("Enable assertions.")
edges=[(0,1),(1,2),(0,2)]
def convolution(a,b):
    c=Counter()
    for i in a:
        for j in b:c[i+j]+=a[i]*b[j]
    return c
def transfer(weights,fields,idx):
    P,Q,R,S=(Counter() for _ in range(4))
    a,b=edges[idx]
    for x in product([-1,1],repeat=3):
        z=sum(i*j for i,j in zip(x,fields))
        w=F(1)
        for j,(u,v)in enumerate(edges):
            if j!=idx:w*=1+weights[j]*x[u]*x[v]
        P[z]+=w
        Q[z]+=w*x[a]
        R[z]+=w*x[b]
        S[z]+=w*x[a]*x[b]
    trace={j:P[j]+weights[idx]*S[j]for j in P}
    A=convolution(P,S)
    B=convolution(Q,R)
    det={i:weights[idx]*(A[i]-B[i])for i in A if A[i]!=B[i]}
    return trace,det
count=0
for fields in [(1,1,1),(1,2,5),(0,1,0),(2,1,1)]:
    frequencies={2*sum(i*j for i,j in zip(x,fields)) for x in product([-1,0,1],repeat=3)}
    for weights in product([F(1,5),F(1,2),F(2,3)],repeat=3):
        vals=[transfer(weights,fields,j)for j in range(3)]
        assert all(t==vals[0][0] for t,d in vals)
        for k,(t,d) in enumerate(vals):
            h=fields[3-sum(edges[k])]
            assert set(d)<={-2*h,0,2*h}
            assert sum(d.values())>0 and set(d)<=frequencies
        for i,j in [(0,1),(1,2),(0,2)]:
            a,b=vals[i][1],vals[j][1]
            frequencies=set()
            for k in [i,j]:
                h=fields[3-sum(edges[k])]
                frequencies.update([-2*h,0,2*h])
            assert len(frequencies)<=5
            if max(fields)==min(fields):assert len(frequencies)<=3
            coeff={k:a.get(k,0)-b.get(k,0)for k in frequencies}
            same=all(sum(c*k**l for k,c in coeff.items())==0 for l in range(len(coeff)))
            assert same==(a==b)
            count+=1
print("Reduced frequency sets and moment tests passed:",count)
