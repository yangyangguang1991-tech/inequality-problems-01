"""AG1. Rational polynomial checks. Python 3.9+ standard library, without -O."""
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
h=F(1,2);e=F('0.147');b=F('0.08');r=F(1,7);x=1-t
z=F('0.615');J=(1+(1-2*t)**4)/2;J3=(1+(1-2*t)**3)/2
def split(label,p,l,u,a=0,d=0,N=1):
    l,u=F(l),F(u)
    for i in range(N):
        check(label,p,l+(u-l)*i/N,l+(u-l)*(i+1)/N,a,d)
# G, g = 1, 0.08 through 0.1. Multiply by 1+w.
for cap in [(w+2*t)**2,4*t*x]:
    check("G",(1+w)*(1-w+w*w)**2-J-cap*(1+w-x*x),b,F('.1'),0,r)
# V_rho, g = 1. Multiply EC by 1+w.
Y=1-4*w+10*w*w-6*w**3
check('Y',Y-z,0,0,0,r)
for lo,hi,mode in [(b,'.115',0),('.115',e,1),(e,'.35',2)]:
    R=e if mode==2 else t
    f=h if mode==2 else 4*t*x
    M0=(w+t)**2+t*R
    for M,C in product([M0,2*x*R],[x*x,x*x+R*t]):
        U=C*C+M*(1+w)*(1-C)+M0*w*C
        if mode==0:
            for v in [0,x]:
                p=(1+w)*(Y+(1-w-4*t)**2*(1+w-v)-f*f*(1-v))-U
                split('central-low',p,lo,hi,0,r,2)
        else:
            a=f**2
            p=(1+w)*((Y-a)*(1-a)+2*a*C-(1+w)*a*a)-U
            split('central-high',p,lo,hi,0,r,2)
# Small group g=1/2, s=7/8.
B=F(7,16)
for C in (x*x,x*x+e*t):
    split("small-far",z-h-B*(C*C+2*e*x*(1-C)-h*C),'.14',h,N=3)
check("flip",z-B*J-4*t*x*(1-B*x*x),0,F('.14'))
def line(v,g0,lam):return z-v+2*lam*x*x-lam*lam/B-(2*lam-lam*lam)*g0
for upper,T,lam in [('.605','0','.16'),('.630','.025','.10'),('.650','.04','.10'),('.658','.05','.10')]:
    u,l=F(upper),F(lam)
    p=line(B*J+u*u*(1-B*x*x),B*J3+u*(1-B*x*x),l)
    split("rough",p,T,'.14',N=2)
for low,high,c0,T in [('.605','.630','.546','.025'),('.630','.650','.535','.04'),
                      ('.650','.658','.527','.05')]:
    a,c,b0,T=map(F,(low,high,c0,T))
    d=b0+2*t;u=F(4,7)+t
    assert b0+2*T<a and 2*b0*b0>c*c and 2*c*c+b0*b0>1
    assert b0>F(8,7)-a
    check("anti",d*d-u*u+(a+u-1)**2,0,T)
    check("anti",d*d-4*t*x,0,T)
    A=B*J+d*d*(1-B*x*x)+2*B*c*c*(c*c-d*d)
    G=B*(x*x+t*t)*(1-d)+d+B*c*c*(c-d)
    split("sharp",line(A,G,F('.16')),0,T,N=2)
# Enlarge the group. Variable t now denotes the difference of the two main probabilities.
B=F(7,8);u=(1+w)/2-t;R=(1-w)/2
a=(1-w*w)**2;M0=(1/B-u)**2+(1-u)*R
for C,M in product([u*u,u*u+R*(1-u)],[M0,2*u*R]):
    U=B*C*C+M*(1-C)+M0*(1-B)*C
    p=(z-a)*(1-a)+2*a*C-a*a/B-U
    split('extension',p,0,'.14',F('.658'),F('.708'),N=4)
# Local calculation. t now denotes sqrt(trace fraction outside).
def main(k,y):
    v=1+w
    if k==3:return v*v-3*y*v+3*y*y
    return v**3-k*y*v*v+comb(k,2)*y*y*v-{5:7,6:13,7:21}[k]*y**3
table={3:([0,4],[4,7],[3,0,22]),
       5:([0,6,0,23],[4,2,12,47],[1,14,0,125]),
       6:([0,6,0,44],[4,0,18,81],[0,0,13,0,205]),
       7:([0,14,0,42],[7,0,21,77],[0,0,7,0,174])}
def term(row,p):return sum(c*t**(p+i) for i,c in enumerate(row))
for k,target,start,stop in [(3,3,0,'.283'),(5,5,0,'.283'),(6,6,0,'.283'),
                            (7,7,0,'.224'),(6,7,'.223','.283')]:
    a1,b1,c1=table[k]
    U=main(target,w)
    delta=U-main(k,w+t*t)-term(a1,3)
    gap=U-term(c1,2)
    det=delta*gap-term(b1,3)**2
    if not start:
        delta=delta.cancel().cancel()
        det=det.cancel().cancel()
    for p in [delta,gap,det]:
        split('local'+str(k)+str(target),p,start,stop,0,r,N=2)
assert F('.223')**2<F('.05')<F('.224')**2 and b<F('.283')**2
print(json.dumps(stats,sort_keys=True))
