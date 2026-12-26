"""AF1. Rational polynomial checks. Python 3.9+ standard library, without -O."""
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
h=F(1,2);e=F(147,1000);z=F(1,25)
x=1-t
E=1+w**3
V=w+(1-w)**3
Y=w+(1-w)**4+w**4+8*(1-w)*w**3
W=w+w**4+(1-w)**3+4*(1-w)*w**3
check('K7',W*W-F(3,4)*Y*(1+w),0,0,0,F(1,7))
check('K15',W*W-F(4,5)*Y*(1+w),0,0,0,F(1,15))
# K <= V by Cauchy on the sorted projections. E >= V by u <= 1.
def near(w0,w1,end,label):
    if w1>F(1,7):check('max3',(w+2*t)**2-4*t*x,0,end,w0,w1)
    J=(1+(1-2*t)**4)/2
    d=1-w-4*t
    for a in ([(w+2*t)**2,w*w+4*t*x] if w1<=F(1,7) else [(w+2*t)**2]):
        est=J+a*(1+w-x*x)
        bound=(1+d)*est-(1+w)*d*x*x
        check(label+'-E',(E-est).cancel(),0,end,w0,w1)
        check(label+'-V',((1+w)*V-bound).cancel(),0,end,w0,w1)
        if w1<=F(1,7):
            check(label+'-K',W*W-Y*bound,z,end,w0,w1)
near(F(1,3),F(1,3),z,'near3')
near(0,F(1,7),F(1,10),'near7')
def case(g,a,b,S,u,k,judge,mode,ec=0):
    B=g*S
    R=t if k==0 else P(e)
    f=4*t*x if mode==1 else h
    D=[(1/B-x+t)**2,f] if mode==1 else [h]
    for C in [x*x,x*x+R*t]:
        J=(1+(1-2*t)**4)/2 if mode==1 else C*C+2*e*x*(1-C)
        for A in D:
            est=B*J+A*(1-B*C)
            check('outer-E'+str(S),judge-est,a,b)
            if not u is None:
                caps=[C] if ec else [B*C*C+(1-B*C)*m for m in [(1/B-x)**2+R*t,2*x*R]]
                for U in caps:
                    bound=(1+2*u-f)*U+f*est-(2*u+u*u)*C+u*u/B
                    check('outer-V'+str(g),F(5,9)-bound,a,b)
s=F(3,4)
for a,b,u,k,mode,ec in [(z,e,h,0,1,0),(e,F(1,4),F(1,4),1,0,0),
                         (F(1,4),F(1,3),F(1,10),1,0,0),(F(1,3),h,F(0),1,0,1)]:
    case(1,a,b,s,u,k,F(7,9),mode,ec)
case(2,F(1,3),h,s,F(1,3),1,F(7,9),0)
for S in [F(7,8),F(15,16),F(1)]:
    judge=F(3,4) if S==F(7,8) else F(4,5)
    case(1,F(1,10),e,S,None,0,judge,1)
    case(1,e,h,S,None,1,judge,0)
# K-group size 2, L >= 8. x is between 1/2 and 4/7.
for C in [x*x,x*x+e*t]:
    check('large-g',F(1,8)-(C*C+2*e*x*(1-C)-h*C),F(3,7),h)
# y = 1-s. Loss of the seven-point polynomial in the main block.
loss=(1+w)**4-7*w*(1+w)**3+21*w*w*(1+w)**2-28*w**3*(1+w)+13*w**4
def shifted(a):return (1+w)**4-7*a*(1+w)**3+21*a*a*(1+w)**2-28*a**3*(1+w)+13*a**4
assert loss*(1+w)==W
check('compression',(loss-shifted(w+t)).cancel()-F(9,5),0,z,0,F(1,3))
assert F(6,5)*(21*z+105*z*z+129*z*z/5)+z*z*(7+F(29,5))**2<F(9,5)
print(json.dumps(stats,sort_keys=True))
