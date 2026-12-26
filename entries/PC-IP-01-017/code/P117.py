"""Integer certificate for the global square-root constant. Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as R
from functools import lru_cache
from math import factorial, comb

def require(ok):
    if not ok:
        raise ArithmeticError("Failed comparison")

G = 2**24
F = 2**80
E = 2**180
N = 2**48
def up(x, y):
    return (x+y-1)//y

@lru_cache(maxsize=8192)
def exponential(t, upper):
    # Enclose exp(-t/G) using (1-z/N)^N and (1+z/N)^(-N).
    require(0 <= t <= 50*G)
    b = (up(E*G*N,G*N+t) if upper else E*(G*N-t)//(G*N))
    for _ in range(48):
        b = up(b*b,E) if upper else b*b//E
    return b

@lru_cache(maxsize=65536)
def poisson(t, r, upper):
    a = exponential(t, upper)*F*t**r
    b = E*G**r*factorial(r)
    return up(a,b) if upper else a//b

def h2(p,q):
    # Enclose exp(-2v) at the neighboring dyadic grid points.
    v = R(p,q)
    r = v*v/4
    term = s = R(1)
    for n in range(1,30):
        term *= r/(n*n)
        s += term
    require(r/900 < R(1,2))
    hi = s+2*term*r/900
    loe = R(exponential(up(2*p*G,q),False), E)
    hie = R(exponential(2*p*G//q,True), E)
    return v*s*s*loe, v*hi*hi*hie

def constants():
    eta = R(46882,100000)
    require(h2(79,100)[0] > eta**2)
    require(R(2)*R(314159,100000)*eta**2 > R(47,40)**2)
    # Machin identity. The first arctangent uses a lower partial sum.
    lo = 16*sum(R((-1)**i,(2*i+1)*5**(2*i+1)) for i in range(6))-R(4,239)
    require(lo > R(314159,100000))
    for j,p,q in [(6,3,1),(12,8,5),(50,57,100),(50,11,10)]:
        cost = R(1,12*j)+R(3,8)/(j-R(1,2))
        require(h2(p,q)[1] < (eta*(1-cost))**2)
    for p in (68,93):
        require(h2(p,100)[1] < (eta*(1-R(108,1000*50)))**2)
    require(R(494,1000)**2*R(68,100)**2*R(82,100)>R(89,1000))

def run(j,m):
    # Integer coordinates represent u=m*p and lambda, in units of 1/G.
    L = max(G, j*G-G//2)
    H = j*G+G//2
    cap = 8*G//5+1 if j >= 12 else 3*G if j >= 6 else H+1
    M = m*G
    if (L-M >= cap or L*(M-H) >= cap*M):
        return (0,0,0)
    low = max(M//7,L-cap,0)
    high = min(M,H)
    if high < low:
        return (0,0,0)
    @lru_cache(maxsize=4096)
    def binomial(t,i):
        return up(F*comb(m,i)*t**i*(M-t)**(m-i),M**m)
    todo = [(low,high,L,H,0)]
    boxes = exact = depth = 0
    while todo:
        l,r,b,c,k = todo.pop()
        boxes += 1
        depth = max(k,depth)
        r = min(r,c)
        b = max(l,b)
        if l>r or b>c:
            continue
        al,ah = max(0,b-r), c-l
        # The stationary identity is (lambda-j+1/2)*m*v = u*a.
        mn = max(0,M*b-r*r)
        mx = M*c-l*l
        if mn >= M*cap or (b-G*j+G//2)*mn > G*r*ah or (c-G*j+G//2)*mx < G*l*al:
            continue
        # For lambda <= j+1/2 the scaled denominator sqrt(lambda)*pi_lambda(j)
        # increases. Here we use the smaller endpoint of pi_lambda itself.
        den = min(poisson(b,j,False),poisson(c,j,False))
        require(den>0)
        def good(numer):
            # numer/F^2 is an upper bound for the point mass.
            return (40*numer)**2*mx < (47*F*den)**2*M*c
        if good(F*F):
            continue
        exact += 1
        p = 0
        for i in range(min(j,m)+1):
            t = min(r,max(l,i*G))
            b0 = min(ah,max(al,(j-i)*G))
            p += binomial(t,i)*poisson(b0,j-i,True)
        if good(p):
            continue
        if max(r-l,c-b)<=1:
            raise ArithmeticError(("Unresolved",j,m,l,r,b,c,k))
        if r-l >= c-b:
            t=(l+r)//2
            todo.extend(((l,t,b,c,k+1),(t,r,b,c,k+1)))
        else:
            t=(b+c)//2
            todo.extend(((l,r,b,t,k+1),(l,r,t,c,k+1)))
    binomial.cache_clear()
    return boxes,exact,depth

def certify():
    constants()
    totals=[0,0,0,0]
    for j in range(1,50):
        for m in range(1,7*j+4):
            n,p,k=run(j,m)
            totals[0]+=int(n>0)
            totals[1]+=n
            totals[2]+=p
            totals[3]=max(totals[3],k)
        if j in (1,3,6,12,20,30,40,49):
            print("Through", j, "active pairs, boxes, mass bounds, depth", *totals,flush=True)
    print("All stationary boxes excluded.")
if __name__=="__main__":
    certify()
