"""A separate rational audit of the bounds in sections 396-407. No imports from the paper."""
import json
from fractions import Fraction as Q
from math import isqrt, comb, prod
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
def root(v):
    # directed lower square root
    return Q(isqrt(max(0,v.numerator)*10**24//v.denominator),10**12)
def upper_root(v):return root(v)+Q(1,10**12)
def limit(case,a,b,l,u):
    x=1-a
    g=Q(1,2) if case in (3,4) else Q(1)
    r=min(Q('0.14645'),b)
    if case in (1,2):
        r=min(r,(Q('21.04')-root(310*(1-b)))**2/310)
    if case==4:
        w=Q('21.04')
        U=w/2+root(155*(1-b)-(w/2)**2)
        V=w-U
        z=Q('.70711')-(U*U-V*V)/310
        r=min(r,max(b/2,V*V/310,(Q('16.02')-U)*Q('16.02')/155,z+(Q('18.04')-U)**2/155))
    whole=int(b/r)
    u=min(u,b*r,whole*r**2+(b-whole*r)**2)
    if u<l:return Q(0)
    e3=b**3-3*a*l+2*r*u
    slope=(8*b*r-6*r*r if r*3<=2*b else 8*b*b/3)
    e4=b**4-6*a*a*l+3*u*u+slope*u
    R=min(b*u-l*l/b,2*r*(Q('.14645')*b-l),e3)
    if e4<0 or R<0:return Q(0)
    F0=g*(x**4+6*x*x*u+4*x*R)+(1-g)*(x*x+u)/2
    if g<1:
        gain=max(Q(0),root((1-b)**2-g)-b)
        F0-=gain**2*(1-x*x-u)/2
    return F0+8*x*x*u+24*x*R+b**4+4*upper_root(x*e3*e4)
target=Q('.602')
def rec(i,a,b,l,u,depth=0):
    m=limit(i,a,b,l,u)
    if m<target:return 1,m
    assert depth<65,(i,a,b,l,u,m)
    if b-a>4*(u-l):
        t=(a*2+b)/3
        n,A=rec(i,a,t,l,u,depth+1);k,B=rec(i,t,b,l,u,depth+1)
    else:
        h=(l+u*2)/3
        n,A=rec(i,a,b,l,h,depth+1);k,B=rec(i,a,b,h,u,depth+1)
    return n+k,max(A,B)
cert=[]
for i,(l,h) in enumerate([(250,500),(180,250),(172,180),(153,500),(90,153)]):
    n,v=rec(i,Q(l,1000),Q(h,1000),Q(0),Q('.0106') if i==2 else Q(h,1000)*Q('.14645'))
    cert.append([i,n,int((target-v)*10**10)])
def quarter(a,b):
    if a>=Q('.5'):return 0
    x=1-a
    lows=(1-b)**2
    R=min(b,Q('.14645'))
    highs=x*x+b*R
    upper=(highs**2+2*x*R*(1-lows))/4+3*highs/8+min(Q('.5'),4*b*x)*(1-lows)
    if b<=Q('.016'):upper-=Q('.01375')
    if upper<target:return 1
    assert b-a>Q(1,10**8)
    c=(a+b)/2
    return quarter(a,c)+quarter(c,b)
parts=quarter(Q('.006'),Q('.016'))+quarter(Q('.016'),Q('.5'))
# Independent checks of the final plane and of the block examples.
for j in range(2600):
    a=Q(5800+j,100000);b=a+Q(1,100000)
    z=(Q('.0106')-b*b)/(Q('.18')-a)
    assert z>Q('.036') and a+z>Q('.117') and a*z>Q('.003')
def val(v):
    # Direct Walsh calculation of the bipartite Pauli expectations
    n=len(v)
    f=sum(sum(v[i]*v[i^a]*(-1)**(bin(i&b).count('1')) for i in range(n))**4 for a in range(n) for b in range(n))
    return Q(f,n*sum(x*x for x in v)**4)
samples=[[9,7,5,0],[225,175,125,1],[900,705,500,1],[898,700,500,0]]
block=[str(val(v)) for v in samples]
v=[910,890,720,680,510,490,5,2]
# Coefficients of all affine cubical maps into three bits, omitting bijections.
maps=[]
for a,b,c,d in product(range(8),repeat=4):
    T=[a^i^j^k for i in [0,b] for j in [0,c] for k in [0,d]]
    if len(set(T))<8:maps.append(T)
assert len(maps)==4096-1344
def audit(v,w):
    m=sum(x*x for x in v);n=sum(x*x for x in w)
    for l,s in [(2,902),(4,1602),(8,2104)]:
        assert Q(sum(w[:l])**2,m)<Q(4*s*s,310*10000)
    assert Q(sum(x*x for x in w[:4]),m)<Q(131,155)
    P=0;D=[0]*8
    for T in maps:
        z=prod(v[i] for i in T);P+=z
        for i in set(T):D[i]+=(T.count(i)//2)*z//(v[i]**2)
    assert Q(P+1344*prod(v),m**4)==val(v)
    value=Q(P+1344*prod(v),n**4)
    gate=Q(min(D),n**3)-Q(1323,500)*Q(sum(x**4 for x in w),m**2)
    assert value>target and gate>Q('.9')
    return [str(value),str(gate)]
r8=[audit(v,v),audit([x*100-1 for x in v],[x*100+1 for x in v])]
print(json.dumps(dict(branches=cert,quarter=parts,plane=2600,block=block,rank8=r8),indent=2))
