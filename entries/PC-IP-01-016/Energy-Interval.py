# SPDX-License-Identifier: MIT
"""Rational certificate for the singular value squared bound 5309/25600, extending 1327/6400."""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
from functools import lru_cache
S=10**8
R=F(9,20)
c=F(34,25)
def upward(x):
    return F(-(-x.numerator*S//x.denominator),S)
def root(x):
    return F(1+isqrt(x.numerator*S*S//x.denominator),S)
def logs(t,n=30):
    lo=sum(t**i/i for i in range(1,n+1))
    return lo, lo+t**(n+1)/((n+1)*(1-t))

def expup(v):
    assert 0 <= v < 2
    t=a=F(1)
    for i in range(1,11):
        t=t*v/i
        a+=t
    return upward(a+t*v/(11*(1-v/12)))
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
    assert any(c*(a+Q*t*(1-l)/3)<F(3,2)*(l*t*b-c*Q)for t,a in zip(ts,A)),(n,l,h)
    vs=[(i,cost(i*(1-l))-i*(1-l)**2/2)for i in range(2,min(12,n//2 if n else 12)+1)]
    g=upward(G/l)
    return ts,b,b0,A,vs,g
@lru_cache(None)
def tangent(n,j):
    t=F(7,5*n)
    g=sum(F(2,i*(i-1))*t**(i-1) for i in range(2,16))
    slope=sum(F(2,i)*t**(i-2) for i in range(2,16))
    def loglower(k):
        return sum(F((-1)**(i-1),i*k**i) for i in range(1,41))
    corr=sum(2*k*loglower(k)-2 for k in range(n-j,n))
    return 1/slope, -((g+slope*(F(1,n)-t))*j+corr)/slope
def cell(n,l,h,m,M,k):
    global largest
    ts,b,b0,A,vs,g=params(n,l,h)
    W=[upward((M+a/Q+t*(1-l)/3)/b) for a,t in zip(A,ts)]
    B=[upward((M+a/q0+t*(1-l)/3)/b) for a,t in zip(A,ts)]
    L=[max(w,z*a)for w,a in zip(W,B)]
    if n:
        for idx,t in enumerate(ts):
            a0, b2=tangent(n,idx+1)
            upper=upward(a0*Q*M+b2)
            if upper<=0:
                tot['cut']+=1
                return
            W[idx]=min(W[idx],upward(upper/Q))
            B[idx]=min(B[idx],upward(upper/q0))
            L[idx]=min(L[idx],z*upward(upper/q0))
    U=min(w/t for w,t in zip(W,ts))
    if m*l>c*Q*U or any(M<4*l*t*(1-a)for t,a in zip(ts,B)):
        tot['cut']+=1
        return
    V0=upward(min(a/t for a,t in zip(B,ts)))
    V=min(w/t for w,t in zip(L,ts))
    bound=V0**2*(1-l)+(F(1,25) if not n else F(1,100))
    if high:
        var=max(F(0),bound-V0**2*(1-l))
        if var:
            disp=root(var)-F(1,S)
            V0=min(V0,upward(min(a/t for a,t in zip(B,ts) if 2*t<=1)-disp))
            U=min(U,min(a/t for a,t in zip(W,ts) if 2*t<=1)-q0/Q*disp)
            V=min(V,min(a/t for a,t in zip(L,ts) if 2*t<=1)-q0/Q*disp)
            if V<q0/Q or V0<1 or U<q0/Q:
                tot['cut']+=1
                return
    s=[F(0),F(1)]
    u=[root(M*w/(t*l))for w,t in zip(W,ts)]
    for i,v in enumerate(inv[:min(4,n-2) if n else 4],2):
        s.append(min(i,V,min(max(2*a,v*b1) for a,b1 in zip(L,u))))
    s.append(V)
    K=upward(sum((a-b1)**2 for a,b1 in zip(s[1:],s)))
    K=min(K,upward(V//1+(V-V//1)**2))
    if n:K=min(K,n-1)
    assert 2*K+2-72*(1-h)**3*K**2>0
    loss=24*K**3*(1-h)**3
    cap=min(h, upward(2*M/(b0+root(b0*b0+4*q0*M/3)-F(1,S))))
    if n: cap=min(cap,B[0])
    bounds=[]
    for i,a in vs:
        w=upward(2*(M+a/q0)/(b0+root(b0*b0+4*q0*(M+a/q0)/(3*i))-F(1,S)))
        if n:w=min(w,B[i-1])
        low=max(0,m*l/(c*Q)-w)*(1-h)/(1-i*(1-h))
        bounds.append(cap*w+max((V0-i*cap)*low,(V0-i*cap)*w/i))
    H=upward(min(bounds))
    if n:
        for u in (F(1,3),F(3,10),F(1,4),F(1,5),F(3,20),F(1,10),F(1,15),F(1,20)):
            loss=max(loss, 24*(3*u*u*(K-H)-2*u**3*(n-K)))
    if n==6:
        # A convex loss as a function of the off-diagonal row energy.
        for u in (F(1,3),F(8,25),F(3,10)):
            slope=u*u*(3-4*u)/(1-2*u)
            loss=max(loss,24*(slope*(K-H)+n*(u*u-slope)*u*(1-u)))
    if 5<=n<=14:
        # Joint lower support for the scaled diagonal and row energy.
        for u,T in [(F(1,3),F(3,20)),(F(11,50),F(3,40)),(F(11,50),F(3,50)),(F(1,4),F(2,25)),(F(7,25),F(1,10)),(F(9,50),F(1,25))]+[(F(i,1000),F(j,1000)) for i,j in [(232,70),(232,68),(230,66),(229,64),(228,62),(226,60),(223,57),(220,53),(217,49)]]:
            s0=(u*u*(3-4*u)-2*u*T)/(1-2*u)
            b2=(s0-u*u)*u*(1-u)+T*u*u
            assert 0<T<s0<=F(11,27)
            if cap*cap*T<=b2:
                assert b2/u**2+(1-2*u)*cap-cap**2>=0
                loss=max(loss,24*(s0*(K-H)+T*q0/Q*H-b2*n))
    if (not n or n>=20) and not high: H=min(H,bound)
    v=g*V0
    A1=upward(2*G*(expup(v)-1)/(v*R**2)-1)
    B1=upward(G*g*expup(g+(g+g*g*expup(g)/2)*V0)/R**2)
    t=Q/R
    e=4*q0*(1-t*t)*(1-h)/(3*(2*h-1))
    assert 0<1-B1*t**3-e and B1>0 and A1>0 and t<=F(1,2)
    est=((1-t**3*B1-e)*K+t**3*(A1+B1)*U+4*Q*(1-t*t)*H/(3*(2*l-1))
        +Q**2*(1-t)*(K*K+2*K-loss)/(4*(2*l-1)*(3*l-2)))
    if n:
        slope=24*(F(5,9) if n==6 else F(11,27))-2-2*q0/Q
        assert 1-B1*t**3-e>Q**2*slope/(4*(2*l-1)*(3*l-2))
    if n>=6 or n==0:
        e5=4*q0*(1-t**3)*(1-h)/(3*(2*h-1))
        assert 1-B1*t**4-e5>=0
        if n:assert 1-B1*t**4-e5>Q**2*slope/(4*(2*l-1)*(3*l-2))
        cubic=4*Q*(1-t**3)*H/(3*(2*l-1))
        fourth=Q**2*(1-t*t)*(K*K+2*K-loss)/(4*(2*l-1)*(3*l-2))
        if H<1-h:
            tot["cut"]+=1
            return
        top5=root(F(24,5)*cap**2*H)
        low5=root((V0/3+2)*(H-(1-h))+H-(1-h))
        fifth=2*Q**3*(1-t)*(top5+low5)**2/((2*l-1)*(3*l-2)*(4*l-3))
        est=min(est,(1-t**4*B1-e5)*K+t**4*(A1+B1)*U+cubic+fourth+fifth)
    if n and n<=8:
        assert 1-4*q0*(1-h)/(3*(2*h-1))>=0
        assert 1-4*q0*(1-h)/(3*(2*h-1))>Q**2*slope/(4*(2*l-1)*(3*l-2))
        from math import comb,factorial
        def coeff(k):
            return sum(F((-1)**(k-i)*comb(n-i,k-i)*n**i,factorial(i)) for i in range(k+1))
        tail=sum(coeff(k)*Q**(k-2) for k in range(5,n+1))
        est=min(est,(1-4*q0*(1-h)/(3*(2*h-1)))*K+4*Q*H/(3*(2*l-1))
            +Q**2*(K*K+2*K-loss)/(4*(2*l-1)*(3*l-2))+2*l*tail)
    gap=Q*est/l-m*(1+m*q0/4+(m*q0)**2/24)
    if gap<0:
        tot[k]+=1
        largest=max(largest,upward(gap))
        return
    assert k<14,(n,l,h,m,M,float(gap),float(K),float(U),float(H))
    a=(l+h)/2
    y=(m+M)/2
    for i,j in ([(l,a),(a,h)] if l<h and k<2 else [(l,h)]):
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
        cap=min(x,upward(2*m/(b+root(b*b+4*q0*m/3)-F(1,S))))
        gap=Q/x*(K+8*Q*(h*cap-K/4)/3+2*x*Q**2*min(5,1+4*(h-1)))-m*(1+q0*m/4+(q0*m)**2/24)
        if gap>=0:
            assert k<14,(k,l,h,q0,Q,gap)
            c=(l+h)/2
            part(q0,Q,l,c,k+1)
            part(q0,Q,c,h,k+1)
        else:
            count+=1
            best=max(best,upward(gap))
    count,best=0,-1
    for j in range(5308,5309):
        part(F(j,25600),F(j+1,25600),F(1),F(3),0)
    print('Order four leaves',count,'margin',best,flush=True)
def main():
    global q0,Q,z,high
    if not __debug__:raise RuntimeError("Assertions must be enabled.")
    four()
    top=F(5309,25600)
    assert 2*(top/(1-top)-logs(top)[0])<c*top**2
    for n in range(2,4):
        assert F(n-1,n)*sum(F(2,i*n**(i-2))for i in range(2,13))>c*n*top
    print("Small orders and scalar constants verified",flush=True)
    for q0,Q in [(F(i,25600),F(i+1,25600)) for i in reversed(range(5308,5309))]:
        params.cache_clear()
        z=root(q0/Q)
        boxes=[(n,F(n-1,n),F(n-1,n)) for n in [9,10,8,7,6,5]+list(range(11,50))]
        boxes+=[(0,F(j,300),F(j+1,300))for j in range(294,300)]
        for n,l,h in boxes:
            for high in ([False] if n and n<20 else [False,True]):
                for j in range(6,30):
                    cell(n,l,h,F(j,20),F(j+1,20),0)
        print("Interval",q0,Q,"cumulative leaves",sum(tot.values()),flush=True)
    print("Excluded",tot['cut'],"accepted by depth",[tot[i]for i in range(15)])
    print("Largest rounded upper bound",largest)
if __name__=='__main__':main()
