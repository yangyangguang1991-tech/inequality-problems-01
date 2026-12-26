# SPDX-License-Identifier: MIT
"""Coordinate illustrations of midpoint inclusions with more than one target."""
from itertools import combinations

def main():
    whole=frozenset(range(8))
    targets=[frozenset((0,1,2,3)),frozenset((0,1,4,5))]
    low=targets[0]&targets[1]
    high=targets[0]|targets[1]
    count=0
    for r in range(1,8):
        for points in combinations(whole,r):
            p=frozenset(points)
            left=all((r>4 or p<=q) and (r<4 or q<=p) for q in targets)
            right=(r<4 and p<=low) or (r>4 and high<=p)
            if left!=right:
                raise ValueError("inconsistent inclusion")
            count+=1
    if not low<high or len(low)!=2 or len(high)!=6:
        raise ValueError("wrong rank")
    print("Coordinate prefix comparisons",count)
    print("Ranks 2 and 6 are compatible despite distinct middle targets")
if __name__=="__main__":
    main()
