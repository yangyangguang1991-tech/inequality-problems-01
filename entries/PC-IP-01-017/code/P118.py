"""Second exclusion of small central indices by interpolation in two variables.

Only integers are used. This check is independent of the grid and mass bounds
in P117. See the article for the analytic stationary conditions it assumes.
"""
# SPDX-License-Identifier: MIT
from math import factorial, comb
from functools import lru_cache

D = 10**7
S = 10**50

def ceil_div(n,d):
    return -(-n//d)

@lru_cache(maxsize=8192)
def exp_limits(c):
    # Taylor at c/(64 D) for exp(+x), followed by inversion and six squares.
    assert 0 <= c <= 50*D
    term_l = term_h = lo = hi = S
    for r in range(1,26):
        term_l = term_l*c//(64*D*r)
        term_h = ceil_div(term_h*c,64*D*r)
        lo += term_l
        hi += term_h
    hi += term_h
    lo,hi = S*S//hi,ceil_div(S*S,lo)
    for _ in range(6):
        lo,hi = lo*lo//S,ceil_div(hi*hi,S)
    return lo,hi

def cover(j,n):
    # Variables f = n*(1-p), a = Poisson mean. Closed endpoints in units of D.
    M = n*D
    lo,hi = max(D,j*D-D//2), j*D+D//2
    cap = (8*D//5 if j >= 12 else 3*D if j >= 6 else hi)
    f0,f1 = max(0,M-hi), min(6*M//7+1,7*cap,M+cap-lo)
    a0,a1 = max(0,lo-M), min(cap,hi-M+f1)
    if f0>f1 or a0>a1:
        return 0,0,0
    stack = [(f0,f1,a0,a1)]
    jfac = factorial(j)
    bs = [comb(n,i)*(jfac//factorial(j-i))*D**i for i in range(min(n,j)+1)]
    denom = M**n*jfac*D**j
    @lru_cache(maxsize=8192)
    def upper(f,a):
        # One polynomial convolution with a common denominator.
        u = M-f
        s = sum(k*u**i*f**(n-i)*a**(j-i) for i,k in enumerate(bs))
        return ceil_div(s*exp_limits(a)[1],denom)
    @lru_cache(maxsize=2048)
    def scaled(t):
        # Lower bound for S^2 * t * pi_(t/D)(j)^2
        z = t**j*exp_limits(t)[0]//(D**j*jfac)
        return t*z*z
    count = depth = 0
    while stack:
        l,r,b,c = stack.pop()
        count += 1
        l,r = max(l,M+b-hi),min(r,M+c-lo)
        b,c = max(b,lo+l-M),min(c,hi+r-M)
        if l>r or b>c:
            continue
        L,U = max(lo,M+b-r),min(hi,M+c-l)
        bottom = M*b+min(l*(M-l),r*(M-r))
        peak = max(l,min(r,M//2))
        top = M*c+peak*(M-peak)
        if bottom > M*cap:
            continue
        # d = 1/2 - a*p/v, or (lambda+1/2-j)*v = a*p.
        if (L+D//2-j*D)*bottom > D*c*(M-l):
            continue
        if (U+D//2-j*D)*top < D*b*(M-r):
            continue
        # Bilinear interpolation of the point mass. Second pure derivatives
        # are at most two in absolute value. The other coordinate is held fixed.
        rhs = 47**2*M*scaled(L)
        if 40**2*top*S*S < rhs:
            continue
        err = ceil_div(((r-l)**2+(c-b)**2)*S,4*D*D)
        if 40**2*top*err**2 < rhs:
            bound = err + max(upper(l,b),upper(l,c),upper(r,b),upper(r,c))
            if 40**2*top*bound**2 < rhs:
                continue
        if max(r-l,c-b)<2:
            raise ValueError(("Undecided",j,n,l,r,b,c))
        if r-l>c-b:
            t = (l+r)//2
            stack += [(l,t,b,c),(t,r,b,c)]
        else:
            t = (b+c)//2
            stack += [(l,r,b,t),(l,r,t,c)]
        depth=max(depth,len(stack))
    result=count,depth,upper.cache_info().misses
    upper.cache_clear()
    scaled.cache_clear()
    return result

def proof():
    if not __debug__:
        raise RuntimeError("Use standard Python without optimization")
    total = peak = values = 0
    for j in range(1,50):
        for n in range(1,(14*j+7)//2+1):
            cnt,dep,vals = cover(j,n)
            total += cnt
            peak = max(dep,peak)
            values += vals
        if j in (1,5,10,20,30,40,49):
            print("Index",j,"rectangles",total,"peak stack",peak,"mass evaluations",values,flush=True)
    print("Interpolation check passed for indices 1 to 49.")

if __name__ == "__main__":
    proof()
