# SPDX-License-Identifier: MIT
"""Integer examples for the half-weight contraction in Section 20."""
from itertools import product, combinations

def require(test):
    if not test:
        raise ArithmeticError("an exterior inequality failed")

def square(x):
    return sum(v*v for v in x)

def test(a,b,x):
    # The compressed two-form is integral in units of 1/130.
    scale=130
    z=[[0]*9 for _ in range(9)]
    for i in range(4):
        z[2*i][2*i+1]=2*a[i]
        z[2*i][8]=b[i]
    for i,j in combinations(range(9),2):
        z[j][i]=-z[i][j]
    q=square(2*y for y in a)
    g=square(sum(x[i]*z[i][j] for i in range(8)) for j in range(8))
    # Compute all 3-form coordinates by contracting the Pfaffians.
    y=[sum(x[i]*z[i][j] for i in range(8)) for j in range(9)]
    d=r=0
    for j,k,l in combinations(range(9),3):
        w=y[j]*z[k][l]-y[k]*z[j][l]+y[l]*z[j][k]
        if l==8:
            r+=w*w
        else:
            d+=w*w
    rhs=(2*g+q*square(x))*scale**2
    require(2*d+r<=rhs)
    return rhs-2*d-r

def main():
    grid=((0,65),(16,63),(25,60),(33,56),(39,52),(60,25),(65,0))
    require(all(a*a+b*b==65**2 for a,b in grid))
    count=0
    for pairs in product(grid,repeat=4):
        a,b=zip(*pairs)
        # Each nonzero component of v uses exactly a quarter of the
        # available inverse diagonal budget. The norm squares of the real
        # and imaginary parts add in this real canonical form.
        for x in ((1,2,-1,3,2,0,2,-1),(3,1,2,1,2,-3,1,1)):
            test(a,b,x)
            count+=1
    require(test((65,65,65,0),(0,0,0,130),(0,0,0,0,0,0,1,0))==0)
    require(36*2048**2*319**2046<324**2046)
    print("Four-block lists",len(grid)**4,"real contractions",count)
    print("Local equality and the single-register probability test verified")
if __name__=="__main__":
    main()
