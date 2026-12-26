"""AH. Exact checks for the plane bound and the four-block sum.
Python 3.9+ standard library. Keep assertions enabled.
"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
import json
if not __debug__:raise RuntimeError("Enable assertions")
def F0(y):return y*y*max(0,y-F(1,2))
def R(c):return c*c-48*c-3072
def gap5(x):
    c=72+4*x
    return 18*(160-24*(9-x)-(9-x)**2+c-45-7*x)-R(c)
def gap4(c):return 108*(c-84)-R(c)
def table(f,l,r):
    rows=[f(l),f((F(l)+r)/2),f(r)]
    assert 2*rows[1]>rows[0]+rows[2]
    return [rows[0],rows[2]]
gaps=[table(gap4,84,86),table(gap5,3,5),[18*(240-24*3-9)-R(96),-R(84)]]
assert gaps==[[48,20],[12,104],[1326,48]]
assert 4*F(48*576+3072-12,24**4)==F(10,27)-F(1,6912)
assert F(3,4)*F(1,6912)==F(1,9216)
x=F(1,3);C=x*x+F(1,8)+(F(1,2)-x)**2
assert C==F(19,72)
caps=[F(1,4),F(1,4)+F0(F(21,25))/2,(F(1,2)+F0(F(5,6)))/2,
      F(5,16),2*(C*C+(1-C)/8+(x-F(1,4))*x*(1-x)),F(13,36)]
assert max(caps)<F(10,27)-F(1,6912)
t=F(2,25)
assert 49*t<4 and 2-7*t-F(1,2)==F(94,100)
assert F(7,9)-3*t-22*t*t-F(1,8)>F(27,100)
assert 36*t*t<F(94,100)*F(27,100)
points=(1,2,3)
basis=[set(i) for i in combinations(points,2)]
marks=[set(),set(),set()]
for a,b,c,h in product(range(16),repeat=4):
    y=(a^b^c,a,b,c)
    i,j=int(y[0]!=0),int(y[0]!=h)
    if i>j:continue
    marks[i+j].add((tuple(v for v in points if y[v]),tuple(v for v in points if y[v]!=h)))
def score(S,T):
    return max(len((I^J)&(S|T))+len(I&J&S)+len(I&J&T) for I,J in product(basis,repeat=2))
rows=[]
for row in marks:
    z=Counter(score(set(S),set(T)) for S,T in row)
    rows.append([z[i] for i in range(5)])
assert rows==[[1,0,0,0,4],[0,0,0,4,7],[0,0,3,0,22]]
def triple(r,D):return str((r**2-r*(D-r)+(D-r)**2)/r**3)
conv=[triple(r,16) for r in (F(12),F(25,2),F(13))]
assert conv==['7/108','998/15625','139/2197']
def phi(a):
    z=sum(a[i]*a[j]*a[k]*a[i^j^k] for i,j,k in product(range(len(a)),repeat=3))
    return str(F(z,sum(a)**4))
spec=[[9,5]+[3]*4+[2]*2,[9]+[6]*3+[5]*8+[2]*4,[8]+[6]*2+[3]*21+[1]*8]
mixed=list(map(phi,spec))
assert mixed==['289/2250','664643/10546875','167565/5274997']
a=F(1,5);t=a*a
for k in (5,6):
    if k==5:
        D0=F(7,3)-F(37,3)*t-16*t*t
        D1=F(17,27)-t-14*t**2-125*t**3
        b=4+2*a+12*a*a+47*a**3
    else:
        D0=F(5,3)-13*t-31*t*t
        D1=F(5,9)-13*t*t-205*t**3
        b=4+18*a*a+81*a**3
    assert D0>1 and D1>F(1,2) and b<6 and 36*t*t<F(1,2)
    for z in map(F,[0,1,2,3]):
        u=F(4,3);y=F(1,3)+z
        p=u**3-k*u*u*y+k*(k-1)//2*u*y*y-(7 if k==5 else 13)*y**3
        loss=(F(17,27) if k==5 else F(5,9))-p-6*z*z-(23 if k==5 else 44)*z**3
        assert loss==z*(F(7,3)-F(37,3)*z-16*z*z if k==5 else F(5,3)-13*z-31*z*z)
V=F(111,200);Z=F(658,1000)
assert F(5,9)-V==F(1,1800) and V*F(7,9)<Z*Z
assert max(F(1,4)+F(3,4)*F(324,1000),F(554984,10**6),F(5,9)-F(89,10000))<V
margin=F(1,1800)-F(8,1500)*(Z-F(5,9))
assert margin>0
# AH22. Select vertices receiving the extra unit. Each low bit is free
# to be any affine function vanishing on those vertices.
verts=range(8)
fs=[tuple(bin((8+v)&a).count('1')%2 for v in verts) for a in range(16)]
coef=[0]*5
for mask in range(256):
    ok=[f for f in fs if all(not f[v] for v in verts if (mask>>v)&1)]
    n=len(ok);k=n.bit_length()-1
    assert n==1<<k
    coef[k]+=sum(all(not(a[v] and b[v]) for v in verts) for a,b in product(ok,repeat=2))
assert coef==[149,210,196,120,45]
q=512
anchor=F(sum(z*q**i for i,z in enumerate(coef)),(3*q+3)**4)
assert str(anchor)=='1036178022791/1869963909147'
print(json.dumps(dict(caps=list(map(str,caps)),gaps=gaps,marks=rows,convolution=conv,
                      mixed=mixed,margin=str(margin),coefficients=coef,rank1536=str(anchor))))
