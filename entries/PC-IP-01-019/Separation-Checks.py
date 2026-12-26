# SPDX-License-Identifier: MIT
"""Brute force over all cycle types. Units of angle are pi / N."""
from fractions import Fraction as Q
from math import lcm

def partitions(n,cap):
    if n==0:
        yield ()
    for a in range(min(n,cap),0,-1):
        for other in partitions(n-a,a):
            yield (a,)+other

def check(n):
    den = 2*lcm(*range(1,n+1))
    grid = [tuple((2*j+1)*den//(2*k) for j in range(k)) for k in range(1,n+1)]
    def score(parts):
        v = sorted(x for k in parts for x in grid[k-1])
        return max(abs(x-y) for x,y in zip(v,grid[-1]))
    # Ordered matching is optimal since a crossing pair of matches
    # can be uncrossed without increasing the maximum distance.
    best = den
    winners = []
    count = 0
    for parts in partitions(n,n-1):
        q = score(parts)
        count += 1
        if n & (n-1)==0:
            good = all(sum((2*m*k+n)//(2*n) for k in parts)>=m for m in range(1,n+1))
            assert good == (2*n*q==den)
        if q < best:
            best = q
            winners.clear()
        if q == best:
            winners.append(parts)
    p = next((x for x in range(3,n+1,2) if n%x==0),None)
    result = Q(n*best,den)
    if p is None:
        assert result==Q(1,2)
    else:
        assert result==Q(p-1,2*(p+1))
        assert all(2*p*w[0]==n*(p+1) for w in winners)
        assert (n*(p+1)//(2*p),n*(p-1)//(2*p)) in winners
        predicted = {(n*(p+1)//(2*p),n*(p-1)//(2*p))}
        if p & (p+1)==0:
            predicted.add(tuple((n//p)*(1<<i) for i in reversed(range(p.bit_length()))))
        assert set(winners)==predicted
    if n==7:
        assert set(winners)=={(4,3),(4,2,1)}
    print(n,count,result,len(winners))
    return count

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    print("Sheets, disconnected types, scaled distance, minimizing types")
    print("Total types",sum(check(n) for n in range(2,33)))
