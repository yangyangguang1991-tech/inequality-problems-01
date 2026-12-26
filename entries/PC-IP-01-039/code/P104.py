from fractions import Fraction as F
from math import comb
from itertools import product, combinations
import json
if not __debug__:raise RuntimeError('Enable assertions')
def ext(t,u,w,h):
    x=1-t;s=F(3,4);f=4*t*x
    C=x*x+u*t*t
    b=[(F(1,3)+t)**2/2+t*t,F(1,9)+t*t,2*t*x][w]
    M=(F(1,3)+t)**2+t*t
    Ec=s*C*C+b*(1-s*C)+h*s*M*(M-b)
    E=F(1,2)+s*(C*C+2*x*t*(1-C)-C/2)
    V=(2-f)*Ec+f*E-F(5,4)*C+F(1,3)
    return F(536,1000)-V
def double(t,u,w):
    x=1-t;r=F(147,1000);B=F(3,2);C=x*x+u*t*r
    b=[(F(2,3)-x)**2+r*t,2*x*r][w]
    Ec=B*C*C+(1-B*C)*b
    return F(536,1000)-F(1,4)-(Ec-C/2+F(1,24))*F(4,3)
def bern(fun,p,a,b,n):
    # Newton differences at equally spaced points in [a,b].
    f=[fun(a+(b-a)*i/n,*p) for i in range(n+1)]
    z=[F(0)]*(n+1);poly=[F(1)]
    for i in range(n+1):
        for k,x in enumerate(poly):z[k]+=f[0]*x
        f=[v-u for u,v in zip(f,f[1:])]
        poly=[(n*x-i*y)/(i+1) for x,y in zip([F(0)]+poly,poly+[F(0)])]
    q=F(2,13)
    assert sum(x*q**k for k,x in enumerate(z))==fun(a+(b-a)*q,*p)
    return [sum(z[k]*comb(i,k)/comb(n,k) for k in range(i+1)) for i in range(n+1)]
cases=[]
for fun,indices,a,b,deg in [(ext,product(range(2),range(3),range(2)),F(1,20),F(7,100),6),
                              (double,product(range(2),repeat=2),F(1,3),F(1,2),4)]:
    for p in indices:
        v=bern(fun,p,a,b,deg)
        assert min(v)>0
        cases.append(v)
m=F(5,9);L=F(7,9);N=F(17,27);t=F(1,20);a=F(1,4)
d5=F(7,3)-37*t/3-16*t**2;e5=N-t-14*t**2-125*t**3;b5=4+2*a+12*t+47*a**3
d6=F(5,3)-13*t-31*t**2;e6=m-13*t**2-205*t**3;b6=4+18*t+81*a**3
loss=[(1-t)*d+e-2*t*b for d,e,b in [(d5,e5,b5),(d6,e6,b6)]]
assert min(loss)>F(1,2) and d5>0 and d6>0
tail=[4+2*(4+7*a)+3+22*t,6+23*t+2*b5+1+14*t+125*t**2,
      6+44*t+2*b6+13*t+205*t**2,14+42*t+2*(7+21*t+77*a**3)+7*t+174*t**2]
assert max(tail)<40
def sumk(n,i,j):return sum(comb(n,k)*D**k for k in range(i,j+1))
D=F(1,25)
v=F(536,1000);e=F(733,1000)
assert v<e**2
near=F(1,2)-40*t*sumk(8,2,4)
far=[L-e-6*D**2*F(4,9),N-v-sumk(6,2,4)*F(4,9)]
for n in (7,8):
    far.append(m-v-n*D*F(2,3)*(N-m)-comb(n,2)*D**2*F(6,81)-sumk(n,3,4)*F(8,81))
assert min(far+[near])>0
cubes=[(a,b,c,a^b^c,d,a^b^d,a^c^d,b^c^d) for a,b,c,d in product(range(4),repeat=4)]
nb=0
for n in [7,8]:
    for holes in combinations(range(8),8-n):
        for p,q in combinations(sorted(set(range(8))-set(holes)),2):
            for i,j in product((1,2),repeat=2):
                T=[4 if k in holes else 3 for k in range(8)];T[p]=i;T[q]=j
                r=sum(all(x<y for x,y in zip(f,T)) for f in cubes)
                assert r==7*i*j-3*(i*j-min(i,j))
                nb+=1
def examples(v):
    den=sum(i*i for i in v)
    return [den,str(F(sum(prod1(v[i] for i in x) for x in cubes),den**4))]
from math import prod as prod1
print(json.dumps(dict(branches=len(cases),coefficients=sum(map(len,cases)),minimum=str(min(map(min,cases))),loss=list(map(str,loss)),tail=list(map(str,tail)),near=str(near),far=list(map(str,far)),pairs=nb,
    examples=[examples(v) for v in [(9,6,3,1),(26,26,25,0),(52,51,50,0),(77,76,75,25)]])))
