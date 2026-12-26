# SPDX-License-Identifier: MIT
"""Rational certificate for the singular value squared bound 1/6."""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
S=10**8
Q=F(1,6)
q0=F(4,25)
c=F(127285,100000)
def upward(x):
    return F(-(-x.numerator*S//x.denominator),S)
def root(x):
    return F(1+isqrt(x.numerator*S*S//x.denominator),S)
def logs(t,n=30):
    lo=sum(t**i/i for i in range(1,n+1))
    return lo, lo+t**(n+1)/((n+1)*(1-t))
def small():
    assert 2*(Q/(1-Q)-logs(Q)[0]) < c*Q**2
    def atan(a,k):
        return sum((-1)**j*a**(2*j+1)/(2*j+1) for j in range(k))
    assert 16*atan(F(1,5),9)-4*atan(F(1,239),8)<F(355,113)
    for n in range(2,7):
        x=F(n-1,n)
        b=1+F(2,3*n)+F(1,2*n*n)
        if n<=4:
            assert b*x>c*Q*n
        else:
            D=F('.46')
            assert x>D*(1+logs(1-F(1,n-1),75)[1]/2)
            w=(1+x*D/c)/n
            lower=2*sum(2*w**(i-1)/(i*(i-1)) for i in range(2,18))
            lower+=sum(2*m*logs(F(1,m+1))[0]-2 for m in range(n-2,n))
            assert lower>Q*D and 2*x>n*c*Q
    print("Orders 2 to 6 and rounding constants verified")
ts=[F(i,100)for i in [20,24,28,30,32,33,34,36,38,40]]
R={t:upward(logs(t)[1]-t)for t in ts}
z=root(q0/Q)
inverse=[F(355,226),F(2),F(1065,452),F(8,3)]
tot=Counter()
largest=[-1,-1]
def cell(l,h,m,M,k):
    b=1+14*(1-h)/15+(1-h)**2/2
    A=[R[t]-t*(1-h)/2+(1-l)**2/(8*(l-t)**2) for t in ts]
    assert min(A)>0
    W=[(M+a/Q+t*(1-l)/3)/b for a,t in zip(A,ts)]
    B=[(M+a/q0+t*(1-l)/3)/b for a,t in zip(A,ts)]
    U=min(w/t for w,t in zip(W,ts))
    if m*l>c*Q*U or any(M<4*l*t*(1-a)for t,a in zip(ts,B)):
        tot['cut']+=1
        return
    V0=min(a/t for a,t in zip(B,ts))
    L=[max(w,z*a)for w,a in zip(W,B)]
    V=min(w/t for w,t in zip(L,ts))
    s=[F(0),F(1)]
    u=[root(M*w/(t*l))for w,t in zip(W,ts)]
    for i,v in enumerate(inverse,2):
        s.append(min(i,V,min(max(2*a,v*b1) for a,b1 in zip(L,u))))
    s.append(V)
    K=sum((a-b1)**2 for a,b1 in zip(s[1:],s))
    g=c*Q**2/(2*l)
    eta=1-(V0+c/2)*g/(1-g)
    gap=Q*((c-eta)*U+eta*K)/l-m
    if eta>0 and gap<0:
        tot[k]+=1
        largest[0]=max(largest[0],upward(gap))
        largest[1]=max(largest[1],upward(V0))
        return
    assert k<10,(l,h,m,M,V0,gap)
    a=(l+h)/2
    y=(m+M)/2
    for i,j in [(l,a),(a,h)]:
        for v,w in [(m,y),(y,M)]:cell(i,j,v,w,k+1)
def main():
    if not __debug__:raise RuntimeError("Assertions must be enabled.")
    small()
    assert 4*F(6,7)*ts[0]*(1-F('.30')-7*(R[ts[0]]+F(1,49)/(8*(F(6,7)-ts[0])**2)))>F('.30')
    for i in range(16):
        l,h=F(96+i,112),F(97+i,112)
        t=F(36,100)
        A=R[t]-t*(1-h)/2+(1-l)**2/(8*(l-t)**2)
        b=1+14*(1-h)/15+(1-h)**2/2
        assert c*(A+Q*t*(1-l)/3)<F('.9')*(l*t*b-c*Q)
        for j in range(12):
            cell(l,h,F(6+j,20),F(7+j,20),0)
    print("Leaves",sum(tot.values()),"excluded by cuts",tot['cut'])
    print("Accepted by depth",[tot[i]for i in range(11)])
    print("Residual and normalized trace upper bounds",*largest)
if __name__=='__main__':main()
