# SPDX-License-Identifier: MIT
"""Algebra in the boundary term and the cancellation. No simulation."""
from fractions import Fraction as F
from math import comb,factorial

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    t=0
    for j in range(3):
        for l in range(3-j):
            beta=sum(F((-1)**i*comb(j,i),l+i+1) for i in range(j+1))
            assert beta==F(factorial(l)*factorial(j),factorial(l+j+1))
            t+=1
    print("Beta integrals:",t)
    for i in range(50,101):
        p=F(i,100)
        k=p
        H=p**2
        M={j:factorial(j)*p**j*(1-p) for j in (1,2,3)}
        N=lambda a,b:F(factorial(a)*factorial(b),factorial(a+b+1))*M[a+b+1]
        assert k-H==M[1]
        jump=(1-N(0,1)/H)*(M[1]/k+M[2]/H)
        positive=(N(1,1)+N(0,2))/H
        assert jump==positive==3*p*(1-p)
    print("First-order cancellation at 51 rational parameters.")
    count=0
    for k in range(1,21):
        for a in range(21):
            for b in range(1,13):
                x,y=F(1,k),F(a,b)
                err=x+y-1+1/((1+x)*(1+y))
                assert 0<=err<=(x+y)**2
                count+=1
    print("Reciprocal-product remainders:",count)
if __name__=="__main__":main()
