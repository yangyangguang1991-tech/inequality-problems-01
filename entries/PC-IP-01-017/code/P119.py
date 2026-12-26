"""Check the full central strip for a binomial plus a Poisson variable.

All branches are closed. No first-order condition is tested. Python 3.10+.
"""
# SPDX-License-Identifier: MIT
from fractions import Fraction as R
from functools import lru_cache
from math import comb, factorial

D = 1 << 16
E = 10**54

def check(b):
    if not b:
        raise ArithmeticError("uncertified comparison")

@lru_cache(maxsize=16384)
def exp_bounds(t):
    # Alternating Taylor through degrees 23 and 24 at t/(64 D).
    # Evaluate the two partial sums with a common denominator.
    check(0 <= t <= 100*D)
    q = 64*D
    num = den = 1
    for k in range(1,25):
        den *= q*k
        num = num*q*k + (-t)**k
        if k == 23:
            low = num*E//den
    high = -(-num*E//den)
    for k in range(6):
        low = low*low//E
        high = -(-high*high//E)
    return low, high

def hbounds(x):
    # Enclose h(x)^2 for x on the grid. Remainder from term 36.
    t = s = R(1)
    for k in range(1,36):
        t *= x*x/(4*k*k)
        s += t
    r = x*x/(4*36**2)
    check(2*r<1 and (x*D).denominator==1)
    l,u = exp_bounds(int(2*x*D))
    return x*l*s*s/E, x*u*(s+2*t*r)**2/E

def test():
    # h decreases on [1,infinity) by the differential equation and this test.
    check(hbounds(R(3,4))[0] > hbounds(R(1))[1])
    cuts = [(int(c*D), hbounds(c)[1]) for c in
            (R(5,4),R(3,2),R(7,4),R(2),R(5,2),R(3),R(4),R(6),R(10))]
    total = points = pairs = 0
    for j in range(1,50):
        lo,hi = max(1,j-1)*D,(j+1)*D
        fact = factorial(j)
        @lru_cache(maxsize=32768)
        def weight(t):
            # Lower bound on D E^2 lambda pi_lambda(j)^2.
            return t*(exp_bounds(t)[0]*t**j//(fact*D**j))**2
        limit = R(47**2*min(weight(lo),weight(hi)),40**2*D*E**2)
        cap = next((c for c,h in cuts if h<limit),hi)
        for m in range(1,7*(j+1)+1):
            M = m*D
            # u=m*p, a=Poisson parameter. v>=a and v>=lambda-u^2/m.
            l,r = max(M//7,lo-cap),min(M,hi)
            b,c = max(0,lo-r),min(cap,hi-l)
            if l>r or b>c:
                continue
            if lo*M-r*r>M*cap:
                continue
            pairs += 1
            scale = M**m*fact*D**j
            ks = [comb(m,i)*(fact//factorial(j-i))*D**i for i in range(min(j,m)+1)]
            @lru_cache(maxsize=2048)
            def poly(u):
                return tuple(k*u**i*(M-u)**(m-i) for i,k in enumerate(ks))
            @lru_cache(maxsize=16384)
            def difference(u,a):
                # Upper bound for 1600 M D E^2 times the gap.
                s = 0
                for t in poly(u):
                    s = a*s+t
                s *= a**(j+1-len(ks))
                p = -(-s*exp_bounds(a)[1]//scale)
                return 1600*(M*(u+a)-u*u)*p*p-2209*M*weight(u+a)
            stack = [(l,r,b,c)]
            while stack:
                l,r,b,c = stack.pop()
                total += 1
                l,r = max(l,lo-c),min(r,hi-b)
                b,c = max(b,lo-r),min(c,hi-l)
                if l>r or b>c:
                    continue
                if M*b+min(l*(M-l),r*(M-r))>cap*M:
                    continue
                if M*max(lo,l+b)-r*r>cap*M:
                    continue
                w,h = r-l,c-b
                # Curvature loss 20/8 times the sum of squared side lengths.
                error = 4000*m*E**2*(w*w+h*h)
                if max(w,h)<=D//4 and max(difference(l,b),difference(l,c),
                                          difference(r,b),difference(r,c)) < -error:
                    continue
                if max(w,h)<=1:
                    raise ArithmeticError((j,m,l,r,b,c))
                if w>=h:
                    t = (l+r)//2
                    stack.extend(((l,t,b,c),(t,r,b,c)))
                else:
                    t = (b+c)//2
                    stack.extend(((l,r,b,t),(l,r,t,c)))
            points += difference.cache_info().misses
            difference.cache_clear()
            poly.cache_clear()
        if j in (1,2,5,10,15,20,25,30,35,40,45,49):
            print("Through",j,"pairs",pairs,"rectangles",total,"corners",points,flush=True)
    print("Central strip verified without a stationarity test.")

if __name__=="__main__":
    test()
