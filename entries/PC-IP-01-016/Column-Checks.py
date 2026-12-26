# SPDX-License-Identifier: MIT
"""Rational certificate for the singular value squared bound 19/100, extending 3/16."""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
from functools import lru_cache
S=10**8
R=F(19,50)
c=F(53,40)
def upward(x):
    return F(-(-x.numerator*S//x.denominator),S)
def root(x):
    return F(1+isqrt(x.numerator*S*S//x.denominator),S)
def logs(t,n=30):
    lo=sum(t**i/i for i in range(1,n+1))
    return lo, lo+t**(n+1)/((n+1)*(1-t))

def expup(v):
    assert 0 <= v < 1
    t=a=F(1)
    for i in range(1,11):
        t=t*v/i
        a+=t
    return upward(a+t*v/(11*(1-v)))
G=upward(R/(1-R)-logs(R)[0])
inv=[F(355,226),F(2),F(1065,452),F(8,3)]
tot=Counter()
largest=F(-1)
@lru_cache(None)
def cost(t):
    return upward(logs(t,45)[1]-t)
@lru_cache(None)
def params(n,l,h):
    ts=([F(i,n)for i in range(1,11*n//20+1)] if n else
        [F(i,100)for i in (18,20,22,24,26,28,30,31,32,33,34,35,36,38,40,42,44)])
    b=1+14*(1-h)/15+(1-h)**2/2
    b0=1+2*(1-h)/3+(1-h)**2/2
    A=[cost(t)-t*(1-h)/2+(0 if n else (1-l)**2/(8*(l-t)**2)) for t in ts]
    assert min(A)>0 and l>F(1,2)
    assert any(c*(a+Q*t*(1-l)/3)<1*(l*t*b-c*Q)for t,a in zip(ts,A))
    vs=[(i,cost(i*(1-l))-i*(1-l)**2/2)for i in range(2,min(7,n//2 if n else 7)+1)]
    g=upward(G/l)
    return ts,b,b0,A,vs,g
def cell(n,l,h,m,M,k):
    global largest
    ts,b,b0,A,vs,g=params(n,l,h)
    W=[upward((M+a/Q+t*(1-l)/3)/b) for a,t in zip(A,ts)]
    B=[upward((M+a/q0+t*(1-l)/3)/b) for a,t in zip(A,ts)]
    U=min(w/t for w,t in zip(W,ts))
    if m*l>c*Q*U or any(M<4*l*t*(1-a)for t,a in zip(ts,B)):
        tot['cut']+=1
        return
    V0=upward(min(a/t for a,t in zip(B,ts)))
    L=[max(w,z*a)for w,a in zip(W,B)]
    V=min(w/t for w,t in zip(L,ts))
    s=[F(0),F(1)]
    u=[root(M*w/(t*l))for w,t in zip(W,ts)]
    for i,v in enumerate(inv[:min(4,n-2) if n else 4],2):
        s.append(min(i,V,min(max(2*a,v*b1) for a,b1 in zip(L,u))))
    s.append(V)
    K=upward(sum((a-b1)**2 for a,b1 in zip(s[1:],s)))
    H=upward(min((M+a/q0)/b0*max(M/b0,V0/i) for i,a in vs))
    v=g*V0
    A1=upward(2*G*(expup(v)-1)/(v*R**2)-1)
    B1=upward(G*g*expup(g+(g+g*g*expup(g)/2)*V0)/R**2)
    t=Q/R
    e=4*q0*(1-t*t)*(1-h)/(3*(2*h-1))
    assert 0<1-B1*t**3-e and B1>0 and A1>0 and t<=F(1,2)
    est=((1-t**3*B1-e)*K+t**3*(A1+B1)*U+4*Q*(1-t*t)*H/(3*(2*l-1))
        +Q**2*(1-t)*(K*K+2*K)/(4*(2*l-1)*(3*l-2)))
    gap=Q*est/l-m*(1+m*q0/4+(m*q0)**2/24)
    if gap<0:
        tot[k]+=1
        largest=max(largest,upward(gap))
        return
    assert k<8,(n,l,h,m,M,gap,K,U,H)
    a=(l+h)/2
    y=(m+M)/2
    for i,j in ([(l,a),(a,h)] if l<h and k<3 else [(l,h)]):
        for v1,w in [(m,y),(y,M)]:cell(n,i,j,v1,w,k+1)

def four():
    # The partial sum bound uses log(3)<11/10, as exp(11/10)>3.
    assert sum(F(11,10)**i/__import__('math').factorial(i)for i in range(7))>3
    assert F(3,4)/F(31,20)>F(12,25)
    x=F(3,4)
    b=F(241,200)
    assert sum(F(2,i*4**(i-2)) for i in range(2,14))>b
    def val(u):
        return sum(F(2,i*(i-1))*u**(i-1)for i in range(2,14))
    base=val(F(1,4))
    def loglower(t):
        return sum((-1)**(i-1)*t**i/i for i in range(1,41))
    corr=4*loglower(F(1,2))+6*loglower(F(1,3))-4
    def part(q0,Q,l,h,k):
        nonlocal best,count
        m=max(F(12,25),(val((1+q0*l)/4)-base)/q0,(2*val((1+q0*l)/4)+corr)/Q)
        K=h//1+(h-h//1)**2
        assert 1>Q*Q/x*8/3*h/b
        cap=min(x,m/b)
        gap=Q/x*(K+8*Q*(h*cap-K/4)/3+10*x*Q**2)-m*(1+q0*m/4+(q0*m)**2/24)
        if gap>=0:
            assert k<14,(k,l,h,q0,Q,gap)
            c=(l+h)/2
            part(q0,Q,l,c,k+1)
            part(q0,Q,c,h,k+1)
        else:
            count+=1
            best=max(best,upward(gap))
    count,best=0,-1
    for j in range(300,304):
        part(F(j,1600),F(j+1,1600),F(1),F(3),0)
    print('Order four leaves',count,'margin',best,flush=True)
def main():
    global q0,Q,z
    if not __debug__:raise RuntimeError("Assertions must be enabled.")
    four()
    top=F(19,100)
    assert 2*(top/(1-top)-logs(top)[0])<c*top**2
    for n in range(2,4):
        assert F(n-1,n)*sum(F(2,i*n**(i-2))for i in range(2,13))>c*n*top
    print("Small orders and scalar constants verified",flush=True)
    for q0,Q in [(F(i,800),F(i+1,800)) for i in range(150,152)]:
        params.cache_clear()
        z=root(q0/Q)
        boxes=[(n,F(n-1,n),F(n-1,n)) for n in range(5,25)]
        boxes+=[(0,F(j,200),F(j+1,200))for j in range(192,200)]
        for n,l,h in boxes:
            for j in range(6,20):
                cell(n,l,h,F(j,20),F(j+1,20),0)
        print("Through",Q,"cumulative leaves",sum(tot.values()),flush=True)
    print("Excluded",tot['cut'],"accepted by depth",[tot[i]for i in range(12)])
    print("Largest rounded upper bound",largest)
if __name__=='__main__':main()
