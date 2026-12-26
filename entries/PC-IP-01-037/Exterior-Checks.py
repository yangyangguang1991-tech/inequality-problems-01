# SPDX-License-Identifier: MIT
"""Independent exact checks of odd exterior powers and binary interval optimizers."""
from random import Random
from functools import lru_cache
from itertools import combinations


def dot(x,y):
    # Gaussian integers, conjugating the first input.
    return (sum(a*c+b*d for (a,b),(c,d) in zip(x,y)),
            sum(a*d-b*c for (a,b),(c,d) in zip(x,y)))


def gram_det_sq(u,v):
    M = [[dot(x,y) for y in v] for x in u]
    @lru_cache(None)
    def det(indices):
        if not indices:
            return (1,0)
        re = im = 0
        row = len(u)-len(indices)
        for k,j in enumerate(indices):
            a,b = M[row][j]
            c,d = det(indices[:k]+indices[k+1:])
            re += (-1)**k*(a*c-b*d)
            im += (-1)**k*(a*d+b*c)
        return re,im
    x,y = det(tuple(range(len(u))))
    return x*x+y*y


def transform(cols,s,t):
    # The global phase is irrelevant in the squared determinant.
    return [[tuple((-1)**((j&t).bit_count())*v for v in x[j^s])
             for j in range(len(x))] for x in cols]


def exterior():
    rng = Random(9627)
    count = 0
    for d in (2,4,8):
        for r in range(1,d,2):
            def draw():
                return [[(rng.randrange(-2,3),rng.randrange(-2,3))
                         for j in range(d)] for i in range(r)]
            for trial in range(3):
                u = draw()
                v = draw() if trial else u
                g = gram_det_sq(u,u)*gram_det_sq(v,v)
                assert g > 0
                total = sum(gram_det_sq(u,transform(v,s,t))
                            for s in range(d) for t in range(d))
                # Divide by the Gram determinants only after squaring.
                assert total**2 <= d*d*g
                count += 1
    print('Exact Gaussian-integer determinant tests:',count)


def score(A,B,C,d):
    w = [0]*d
    for i in A:
        for j in B:
            for k in C:
                w[i^j^k] += 1
    return w


def intervals():
    count = 0
    for d in (2,4,8):
        allsets = [list(combinations(range(d),r)) for r in range(d+1)]
        # Translating A and B only permutes the output list. With one
        # nonzero difference normalize it to 1, with two distinct ones
        # normalize to 1 and 2 using an invertible binary linear map.
        pairs = [((0,),(0,)),((0,),(0,1)),((0,1),(0,1))]
        if d > 2:
            pairs += [((0,2),(0,1))]
        for A,B in pairs:
            for c,choices in enumerate(allsets):
                initial = score(range(len(A)),range(len(B)),range(c),d)
                for C in choices:
                    row = sorted(score(A,B,C,d),reverse=True)
                    for e in range(d+1):
                        assert sum(row[:e]) <= sum(initial[:e])
                        count += 1
        for p in (2,4,8):
            if p > d:
                continue
            for m in range(0,d,p):
                for a in range(min(d,p)+1):
                    for b in range(min(d,p)+1):
                        for u in (0,1):
                            for v in (0,1):
                                vals = score(range(a),range(b),range(m+u),d)
                                assert sum(vals[:m+v]) == m*a*b+u*v*min(a,b)
    print('Binary top sums through dimension eight:', count)
    print('Augmented-block corner identities through dimension eight OK')


def three_qubits():
    # All sorted integer rank tuples, recording an analytic route.
    from itertools import combinations_with_replacement, permutations
    totals = []
    for d in (1,2,4,8):
        count = 0
        for ranks in combinations_with_replacement(range(d+1),4):
            a,b,c,e = ranks
            opt = sum(score(range(a),range(b),range(c),d)[:e])
            passed = False
            for order in sorted(set(permutations(ranks))):
                i,j,k,l = order
                for mask in (0,3,5,6,9,10,12,15):
                    q = [d-u if (mask >> n)&1 else u for n,u in enumerate(order)]
                    A,B,C,E = q
                    if A > B:
                        continue
                    target = sum(score(range(A),range(B),range(C),d)[:E])
                    if A <= B <= 2 and B <= C <= E:
                        assert target == (A*(2*C-1) if B==2 and C==E and C%2 else A*B*C)
                        passed = True
                    elif d>=4 and B <= d//2 and d//2-1<=C<=E<=d//2+1:
                        m = d//2
                        assert target == (A*B*min(m,C) if C<=m<=E else
                                          (m-2)*A*B+A if E<m else m*A*B+A)
                        passed = True
                    if passed:
                        break
                if passed:
                    break
            assert passed and 0 <= opt <= a*b*c
            count += 1
        totals.append(count)
    assert totals == [5,15,70,495]
    print('Complete rank cases in dimensions 1, 2, 4, 8:',totals)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    exterior()
    intervals()
    three_qubits()
