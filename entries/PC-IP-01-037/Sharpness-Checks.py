# SPDX-License-Identifier: MIT
"""Check every active-prefix choice in the sharp stability examples."""
from itertools import product

def number(sets):
    return sum((a ^ b ^ c ^ e) == 0 for a,b,c,e in product(*sets))

def check(data):
    n = len(data)
    for active in product((0,1),repeat=n):
        for moves in product((0,1),repeat=n):
            sets = [{0} for _ in range(4-n)]
            for (k,a,b),take,move in zip(data,active,moves):
                s = set(range(k))
                assert 0 < a < k <= b
                if move:
                    s = (s-{a}) | {b}
                sets.append(s if take else {0})
            ordered = number([range(len(s)) for s in sets])
            loss = ordered-number(sets)
            assert loss == int(all(active) and all(moves))
    print(2**n,"dimensions:",4**n,"cases, only the joint move loses one")
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check([(2,1,2),(3,2,3)])
    check([(2,1,2),(4,3,4),(7,6,7)])
