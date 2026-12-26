# SPDX-License-Identifier: MIT
"""Independent transfer and graph checks for a weak-edge extremum."""
from itertools import combinations_with_replacement, permutations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def matching(edges, vertices, x):
    """Matching polynomial evaluated by direct subset enumeration."""
    total=0
    for seq in product((0,1),repeat=len(edges)):
        ends=[u for j,edge in zip(seq,edges) if j for u in edge]
        if len(set(ends))==len(ends):
            total+=(-1)**sum(seq)*x**(vertices-len(ends))
    return total

n=0
for leaves in combinations_with_replacement(range(1,5),4):
    if sorted(set(leaves))!=list(range(1,max(leaves)+1)):
        continue
    edges=[(0,j)for j in leaves]
    r=max(leaves)+1
    assert matching(edges,r,2)==0
    for a in range(r):
        for b in range(a+1,r+1):
            assert matching(edges+[(a,b)],r+int(b==r),2)<0
            n+=1
print("Strict five-edge selections:",n)

def connected(r,edges):
    seen={0}
    for _ in range(r):
        seen|={b for a,b in edges if a in seen}
    return len(seen)==r

count=cycles=0
for r in range(2,6):
    for x,y in product(permutations(range(r)),repeat=2):
        edges=[(i,p[i]) for p in (x,y) for i in range(r) if i!=p[i]]
        if not connected(r,edges):
            continue
        count+=1
        deg=[sum(i in pair for pair in edges) for i in range(r)]
        assert all(v>=2 and v%2==0 for v in deg)
        if max(deg)==2:
            assert x==tuple(range(r)) or y==tuple(range(r))
            cycles+=1
        else:
            k=deg.index(max(deg))
            assert r<=3 or len(edges)>=5
            assert sum(k in edge for edge in edges)>=4
print("Connected two-type lifts:",count,"single cycles:",cycles)

# Independent spin expansion of a two-site cell. Fields have factors
# 1 + i*t*sigma. Use x=1/4 and rational t so complex arithmetic below
# is exact in binary64 at these small sizes.
for t in (0,0.25,0.5,1):
    pairs=list(product((-1,1),repeat=2))
    def w(a,b):
        return (1+0.5*a*b)*(1+1j*t*a)*(1+1j*t*b)
    f,u,v,p=[sum(w(a,b)*a**i*b**j for a,b in pairs)
             for i,j in ((0,0),(1,0),(0,1),(1,1))]
    tr=f+0.25*p
    det=0.25*(f*p-u*v)
    a,b=2,tr
    for r in range(2,6):
        a,b=b,tr*b-det*a
        direct=0j
        for state in product(pairs,repeat=r):
            value=1
            for k,(s,z) in enumerate(state):
                value*=w(s,z)*(1+0.25*s*state[(k+1)%r][1])
            direct+=value
        assert direct==b
print("Spin sum versus transfer recurrence: 16 cases")
