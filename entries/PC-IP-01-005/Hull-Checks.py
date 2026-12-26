# SPDX-License-Identifier: MIT
"""Exact tests of the proposed translates on closed coordinate boxes."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

def check(d):
    s = Q(14,23) if d==3 else Q((4*d-6)*(d-2)+4, (7*d-11)*(d-2)+6)
    t = 1-s
    a = (2-3*s)/(d-2)
    b = (3-5*s+a)/(d-3) if d>=4 else 0
    copies = [[t/3 if d==3 else Q(0)]*d]
    for word in product(range(2), repeat=d):
        m = sum(word)
        if m == 0:
            continue
        shift = a if m==2 else b if m==3 else 0
        copies.append([t if i else -shift for i in word])
    assert len(copies)==2**d and all(len(v)==d for v in copies)
    breaks = sorted({Q(0),Q(1)} | {z for row in copies for x in row
                                    for z in [x,x+s] if 0<z<1})
    # Symmetry makes a sorted multiset of intervals sufficient.
    cells = list(zip(breaks,breaks[1:]))
    count = 0
    for box in combinations_with_replacement(cells,d):
        if sum(h for l,h in box)<1:
            continue
        mass = max(1,sum(l for l,h in box))
        assert any(s+sum(v)<=mass and
                   all(u<=l and h<=u+s for (l,h),u in zip(box,v))
                   for v in copies), (d,box)
        count += 1
    print("Dimension",d,"scale",s,"closed cells",count)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    for n in range(3,7):
        check(n)
