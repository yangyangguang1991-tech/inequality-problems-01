# SPDX-License-Identifier: MIT
"""Conditional excess and marking checks. Standard library only."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as lists
from math import comb,prod

def tail(a):
    # Integrate the exact polynomial for the survival function of the minimum.
    p=[F(1)]
    for b in a:
        p=[x-y/b for x,y in zip(p+[0],[0]+p)]
    return sum(x*min(a)**(i+1)/(i+1) for i,x in enumerate(p))
def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    z=F(15,16)
    assert min(20*z-12,19*z/2-2)+10*z-16==F(1,8)
    assert (F(1,8)-1)/3==-F(7,24)
    assert (2-z)/2==F(17,32)
    for j in range(2,7):
        assert (18-25*z/2-(1+3*z/2)*j)/3<=F(47,96)<F(17,32)
    assert F(7,24)+F(17,32)+4*(1-z)/3==F(29,32)<z
    scale=lambda v:F(1,2)+1/(2*(7+v))
    assert scale(F(0))==F(4,7) and scale(z)==F(143,254)>F(9,16)
    # Use a separate local grid to check the branches in the pair argument.
    from itertools import product
    grid=[F(i,5) for i in range(-5,6)]
    for a,b,x,y in product(grid,repeat=4):
        p=min(max(0,a-x),max(0,b-y))
        G=1-(x+y)/2-p
        assert G>=abs(x-y)/2
        low=z+a+b-p
        if low>2:continue
        if x+y<=2-z:assert G>=z-1+(x+y)/2
        if low<0 and x<=2+b-z and y<=2+a-z:
            assert G>=(3*z-2-low)/2
    print("Four-coordinate constants and local pair grid checked.")
    print("Dimension six: strictly above 143/254 and at most 4/7.")
    total=0
    for k in range(1,9):
        for a in lists([F(i,4) for i in range(1,9)],k):
            value=tail(a)
            assert 0<value<=F(2,k+1)
            assert (value==F(2,k+1))==(min(a)==2)
            total+=1
    print("Uniform minimum integrals:",total)
    for n,j,q in [(128,22,17),(1024,82,67),(4096,189,158)]:
        t=F(q,2*(n-j+1))
        old=2*((1+t)**j-1)
        new=2*sum(F(comb(j,k),k+1)*F(q,2*(n-j+k))**k for k in range(1,j+1))
        bound=2*((1+t)**(j+1)-1)/((j+1)*t)-2
        assert new<=bound<old
        print(n,j,q,"subtraction rounded up in thousandths:",-((-1000*new)//1))
if __name__=="__main__":main()
