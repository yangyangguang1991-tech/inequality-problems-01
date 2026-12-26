"""AI1. Rational polynomial checks. Python 3.9+ standard library, without -O."""
from fractions import Fraction as F
from math import comb
from itertools import product
import json
if not __debug__: raise RuntimeError("Enable assertions")
class P(dict):
    def __init__(self,p):
        if isinstance(p,dict): super().__init__((i,x) for i,x in p.items() if x)
        elif p:super().__init__({(0,0):F(p)})
        else:super().__init__()
    def __add__(self,b):
        out=dict(self)
        for i,v in P(b).items():out[i]=out.get(i,0)+v
        return P(out)
    __radd__=__add__
    def __neg__(self):return P({i:-v for i,v in self.items()})
    def __sub__(self,b):return self+(-P(b))
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        out={}
        for (i,j),p in self.items():
            for (k,l),q in P(b).items():
                u=i+k,j+l
                out[u]=out.get(u,0)+p*q
        return P(out)
    __rmul__=__mul__
    def __pow__(self,n):
        a=P(1)
        for _ in range(n):a=a*self
        return a
    def __truediv__(self,x):return self*F(1,x)
    def cancel(self):
        assert all(i>0 for i,j in self)
        return P({(i-1,j):v for (i,j),v in self.items()})
t,w=P({(1,0):F(1)}),P({(0,1):F(1)})
stats={}
def cols(n,a,b):
    return [[sum(F(comb(i,k)*comb(j,k),comb(n,k))*a**(i-k)*(b-a)**k
            for k in range(min(i,j)+1)) for j in range(n+1)] for i in range(n+1)]
def check(name,p,lo,hi,u=0,v=0):
    p=P(p);lo,hi,u,v=map(F,(lo,hi,u,v))
    n,m=map(max,zip(*p))
    A=cols(n,lo,hi);B=cols(m,u,v)
    result=[[sum(x*A[i][k]*B[j][l] for (i,j),x in p.items())
               for l in range(m+1)] for k in range(n+1)]
    low=min(map(min,result))
    assert low>0,(name,str(low),str(lo),str(hi),str(u),str(v))
    r=stats.setdefault(name,[0,0,10**18])
    r[0]+=1;r[1]+=(n+1)*(m+1);r[2]=min(r[2],int(low*10**12))
def D(i):return F(i,1000)
s=F(3,4);B=F(3,8);h=F(1,2);e=D(147);x=1-t
def ck(name,f,l,r):check(name,f,D(l),D(r))
def upper_ec(C,X,L,N):
    m=1/s-X;M=m*m+L
    for b in [m*m/2+L,F(1,9)+L,N]:
        y=s*C*C+b*(1-s*C)
        yield y
        yield y+s*M*(M-b)
def Z(target,U,C,a,s=s):
    return (target-a)*(1-a)-U+2*a*C-a*a/s
def V(U,C,E,f,p):
    return (1+2*p-f)*U+f*E-(2*p+p*p)*C+p*p/s
def E0(C,R):return h+s*(C*C+2*x*R*(1-C)-h*C)
# First group, g=1
for L,R,U,p,goal in [(70,90,0,500,535),(90,100,0,500,515),(100,147,0,400,535),
                    (147,185,0,375,535),(185,270,0,270,515),(270,310,0,150,515),
                    (310,370,0,0,515),(370,500,1,0,515)]:
    r=t if R<=147 else P(e)
    f=4*t*x if R<=147 else P(h)
    for C in [x*x,x*x+t*r]:
        for u in ([C] if U else upper_ec(C,x,t*r,2*x*r)):
            ck('V'+str(L),D(goal)-V(u,C,E0(C,r),f,D(p)),L,R)
for L,R,mode,goal in [(70,90,1,578),(90,100,2,584),(100,147,2,578),(147,185,2,578),
                      (185,305,2,584),(305,500,3,584)]:
    r=t if R<=147 else P(e)
    f=4*t*x if R<=147 else P(h)
    for C in [x*x,x*x+t*r]:
        if mode==3:ck('ZE',D(goal)-E0(C,r),L,R);continue
        for u in upper_ec(C,x,t*r,2*x*r):
            if mode==1:
                for y in [P(0),x]:
                    ck('ZL',D(goal)-u+(F(2,3)-4*t)**2*(1/s-y)-f*f*(1-y),L,R)
            else:ck('Z'+str(L),Z(D(goal),u,C,f*f),L,R)
# Double group, g=2
for C in [x*x,x*x+e*t]:
    for M in [(F(2,3)-x)**2+e*t,2*x*e]:
        u=2*s*C*C+M*(1-2*s*C)
        check('double',Z(F(5,9),u,C,F(1,4),2*s),F(1,3),h)
# Extension: t stands for tau, w for c
for m,T,goal in [(670,80,595),(680,60,587),(675,100,591),(684,120,589),(695,140,F(1181,2))]:
    r=(1-w)/2;X=1-r-t;L=r*r+t*t
    for C in [X*X,X*X+L]:
        for u in upper_ec(C,X,L,2*r*X):
            check('ext'+str(m),Z(D(goal),u,C,(1-w*w)**2),0,D(T),D(m),D(708))
# Original group of half size
C=x*x+t*t
J3=(1+(1-2*t)**3)/2
J4=(1+(1-2*t)**4)/2
def E(c):return B*J4+D(c)**2*(1-B*C)
H=F(5,9)+4*t/3
for l,r,b,target,Q in [(0,40,500,744,D(670)**2),(0,40,500,751,h),
                        (40,60,500,740,h),(60,80,550,750,h),(80,100,601,761,h)]:
    a=D(b)
    ck('flip',a*a-4*t*x,l,r)
    ck('third',H-a,l,r)
    ck('three'+str(l),D(target)-B*J3-H*(1-B*C),l,r)
    ck('two'+str(l),D(target)-B*J3-a*(1-B*C)-B*Q*((F(4,3)+2*t if l==0 else D(1416))-2*a),l,r)
for l,r,target,g,p in [(40,60,600,740,D(85)),(60,80,595,750,D(65))]:
    ck('tangent'+str(l),D(target)-E(670)+2*p*(x*x-D(g))-p*p*(1/B-D(g)),l,r)
for l,r,c,goal in [(80,100,675,591),(100,120,684,589),(120,140,695,F(1181,2))]:
    ck('energy'+str(l),D(goal)-E(c),l,r)
for T,c in [(80,670),(60,680),(100,675),(120,684),(140,695)]:
    assert D(c)**2>4*D(T)*(1-D(T))
# t>=.14, x>=1/2
for l,r,R in [(140,147,t),(147,500,P(e))]:
    for C in [x*x,x*x+R*t]:
        J=C*C+2*x*R*(1-C)
        ck('far',F(1533,2000)-F(70711,100000)*(1-B*C)-B*(F(11,20)*J+F(5,11)*C),l,r)
# Local t<=.07, a=sqrt(t)<=.265
for k in [5,6]:
    y=t*t
    if k==5:
        d=F(7,3)-F(37,3)*y-16*y*y
        e1=F(17,27)-y-14*y**2-125*y**3
        b=4+2*t+12*y+47*t**3
    else:
        d=F(5,3)-13*y-31*y*y
        e1=F(5,9)-13*y*y-205*y**3
        b=4+18*y+81*t**3
    for f in (d,e1,d*e1-y**2*b**2):ck('local',f,0,265)

assert (sum(x[0] for x in stats.values()),sum(x[1] for x in stats.values()))==(259,3797)
print(json.dumps(stats,sort_keys=True))
