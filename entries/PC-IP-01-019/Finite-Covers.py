# SPDX-License-Identifier: MIT
"""Exhaust two permutations on small sheet sets, including fixed points."""
from itertools import permutations
if not __debug__:raise RuntimeError("Enable assertions.")
for n in range(2,6):
    identity=tuple(range(n))
    allp=list(permutations(identity))
    paths=stars=large=0
    for p in allp:
        for q in allp:
            if p==identity or q==identity:continue
            edges=[(k,i,t) for k,perm in enumerate((p,q)) for i,t in enumerate(perm) if i!=t]
            seen={0}
            for i in identity:
                for k,x,y in edges:
                    if x in seen or y in seen:seen.update((x,y))
            if len(seen)!=n:continue
            centers=[x for x in seen if p[x]!=x and q[x]!=x]
            assert centers
            for x in centers:
                star=[e for e in edges if x in e[1:]]
                assert len(star)==4
                if n<=3:
                    stars+=1
                    continue
                v=set(i for e in star for i in e[1:])
                allowed=[e for e in edges if e not in star and v.intersection(e[1:])]
                assert allowed
                for e in allowed:
                    leaves=v.union(e[1:])-{x}
                    rem=sum(not set(e[1:]).intersection(s[1:]) for s in star)
                    assert rem<=3 and 4-rem>0 and len(leaves)<=5
                    large+=1
            paths+=1
    print("Sheets",n,"connected pairs",paths,"small stars",stars,"five-edge selections",large)
# The pinned-terminal identity is polynomial before division by the trace.
from itertools import product
checked=0
for a,b,c,d in product(range(-2,3),repeat=4):
    z=complex(a,b)
    w=complex(c,d)
    F=z+w+z.conjugate()+w.conjugate()
    uv=z-w+z.conjugate()-w.conjugate()
    u=z+w-z.conjugate()-w.conjugate()
    v=z-w-z.conjugate()+w.conjugate()
    assert F*uv-u*v==4*(a*a+b*b-c*c-d*d)
    checked+=1
print("Terminal determinant identities",checked)
