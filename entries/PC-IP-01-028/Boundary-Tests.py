"""Additional examples for Volume I. Run with Python 3.11 or later.
Integer arithmetic is used for signs and arc constraints. The cycle and
entropy diagnostics use floating point and do not certify the proofs.
"""
from fractions import Fraction as Q
from itertools import product
from math import cos, log, pi


def deleted_corners():
    # Coordinates in units of 1/(2d-1). A missing corner is at zero
    # after reflecting the other coordinates. Its small box has coordinates
    # in [1,2]. The first position is the common facet coordinate.
    count = 0
    for d in range(5, 61):
        n = 2*d-1
        u = [-(d-3)] + [1]*(d-1)
        assert all(c <= 1 and c+n-2 >= 2 for c in u)
        for first, k in product((0, 1), range(d)):
            if first+k == 1:
                continue
            drop = sum(2-v if bit else v for v, bit in
                       zip(u, [first]+[1]*k+[0]*(d-1-k)))
            # Same-facet cuts hold by membership in the original hull.
            if not first:
                assert drop == 2
            else:
                dist = (first+k)*(n-2)+(d-first-k)
                assert dist >= n-2+drop
            count += 1
    print("005 facet cuts and coordinate bounds", count)


def marked_signs():
    rows = [(-2048,-2048,-1024,0), (1024,2048,-2048,0),
            (2048,-1024,1024,0), (-1024,2048,2048,64),
            (0,-1024,0,-64)]
    tail = [1215,-897,127,-897,447]
    count = 0
    # Large first summands include the unsplit column and a strictly
    # subcritical tail. The last three cases straddle the cutoff by one unit.
    for weights in [(2430,), (2429,1), (2240,190), (2239,191),
                    (2238,192), (365,1842,112,111), (2160,30,60,90,90)]:
        assert sum(weights) == 2430
        cols = [tuple(2430*v for v in column) for column in zip(*rows)]
        cols += [tuple(w*v for v in tail) for w in weights]
        for signs in product([-1,1], repeat=len(weights)):
            mass = sum(w for w,s in zip(weights,signs) if s == -1)
            ok = False
            for free in product([-1,1], repeat=4):
                z = [tuple(s*v for v in col) for s,col in zip(free+signs,cols)]
                x = list(map(sum,zip(*z)))
                if any(all(y <= max(2048*2430,2*v) for y,v in zip(x,mark))
                       for mark in z):
                    ok = True
                    break
            assert ok == (mass >= 191)
            count += 1
    print("006 prescribed reversed sets", count)


def integrated_bound():
    # Work in the local variable t with b=t+t^2/2. Hold the centered
    # periodic primitive fixed, and check the sixth coefficient.
    def multiply(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(7)]
    b = [0,1,Q(1,2),0,0,0,0]
    p = [[1]+[0]*6]
    for _ in range(6):
        p.append(multiply(b,p[-1]))
    for a in range(25):
        x = Q(a,24)
        g = x*x/2-x**3/3-x/6
        u = [2*(b[j-2] if j>=2 else 0)-Q(2,3)*p[3][j]+Q(1,2)*p[4][j]
             -Q(1,3)*p[5][j]+(Q(2,9)-2*g)*p[6][j] for j in range(7)]
        assert u[3:] == [Q(4,3),Q(1,2),Q(1,6),Q(1,18)-2*g]
    print("008 periodic coefficient identities", 25)


def partitions(n,start=1):
    if n == 0:
        yield ()
    for k in range(start,n+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


def recover(vals):
    n = len(vals)
    a = [0]*(n+1)
    def old(j):
        if j == 0:
            return n
        return sum(k*a[k]*(-1)**(j//k) for k in range(1,j+1) if j%k == 0)
    even0 = [1.0]*n
    t = [2*x*x-1 for x in vals]
    a[1] = round(-sum(t))
    even = t
    for m in range(2,n+1):
        score = sum((1-x*x)*y for x,y in zip(vals,even))
        a[m] = round((4*score-2*old(m-1)+old(m)+old(m-2))/m)
        even0,even = even, [2*r*y-z for r,y,z in zip(t,even,even0)]
    return tuple(k for k in range(1,n+1) for _ in range(a[k]))


def cycles():
    tests = 0
    for n in range(1,18):
        for part in partitions(n):
            x = [cos(pi*(2*j+1)/(2*k)) for k in part for j in range(k)]
            for u in [-1,1]:
                y = [min(1,max(-1,t+u*(-1)**j/(17*n))) for j,t in enumerate(x)]
                assert recover(sorted(y)) == part
                tests += 1
    print("019 recovery under matched cosine errors", tests)


def quantum():
    count = 0
    for i in range(1,65):
        delta = i/128
        b = 4*delta*(1-delta)
        def entropy(p):
            return -p*log(p) if p else 0
        target = (entropy(1-b)+entropy(b))/2
        for angle in range(33):
            u = b*cos(pi*angle/64)**2
            excess = (entropy(u)+entropy(b-u)+entropy(1-b))/2-target
            assert excess >= -1e-13
            if angle == 16:
                assert abs(excess-b*log(2)/2) < 1e-13
            if angle in (0,32):
                assert abs(excess) < 1e-13
            count += 1
    print("027,029,030,032,034,039 entropy and phase samples",count)
    count = 0
    for i in range(120):
        a = Q(i,120)
        for w,t2,y in [(0,0,a*a*(1-a)), (1-a*a,0,2*a**4),
                       (1-a*a,1-a*a,2*(1-2*a*a)**2)]:
            b = 1-w/(1-a)
            assert a*a*(1-a*b)+2*t2-6*a*a*t2-a*a*w == y >= 0
            count += 1
    print("028,031,035,036,038 compression triangle vertices",count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use the standard interpreter with assertions enabled.")
    for case in [deleted_corners, marked_signs, integrated_bound, cycles, quantum]:
        case()
