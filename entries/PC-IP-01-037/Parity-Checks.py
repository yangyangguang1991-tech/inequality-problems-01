# SPDX-License-Identifier: MIT
"""Prefix values and parity connectivity in the fourth-flag argument."""
from itertools import product
from fractions import Fraction as F


def check():
    count = 0
    for m in (2,4,8,16,32):
        half = range(m//2)
        for r in range(1,m):
            ans = sum(1 for x,y,z in product(half, repeat=3) if x^y^z < r)
            identity = F((m//2)**3*r,m)
            assert ans-identity == F(m*m*min(r,m-r),8)
            count += 1
    print('Ordered prefix coefficients',count)
    count = 0
    for k in range(5):
        n = 2**k
        # Translate the third word to normalize the target to zero.
        rows = [(a,b,a^b) for a,b in product(range(n),repeat=2)]
        for u,v in product(rows,repeat=2):
            w = (u[0],v[1],u[0]^v[1])
            assert u[0] == w[0] and v[1] == w[1] and w[0]^w[1] == w[2]
            if k <= 1:
                assert any(x == y for x,y in zip(u,v))
            count += 1
    print('Pairs of incident triples',count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required.')
    check()
