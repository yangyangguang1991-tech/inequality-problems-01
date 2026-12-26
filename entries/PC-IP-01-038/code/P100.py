"""AI2. V by rearrangement; simultaneous bounds; affine counts. Python 3.9+."""
from fractions import Fraction as F
from itertools import product
import json
if not __debug__:raise RuntimeError("Enable assertions")
def walsh(a):
    w=1
    while w<len(a):
        for i in range(0,len(a),2*w):
            for j in range(i,i+w):
                a[j],a[j+w]=a[j]+a[j+w],a[j]-a[j+w]
        w*=2
    return a
def trilinear(heights):
    den=3*10**6
    res=den*8*len(heights)//3 if len(heights)==256 else den*8//3
    total=res
    a=[]
    for cap in heights:
        assert res>=cap
        a.append(cap);res-=cap
    while res>0:
        w=min(res,a[-1]);a.append(w);res-=w
    n=1<<(len(a)-1).bit_length()
    return F(sum(x**3 for x in walsh(a+[0]*(n-len(a)))),n*total**2*den)
tops={}; tails={}
for c,b,goal in [(670,625,502),(680,625,508),(708,625,532),(670,670,516),(680,680,528)]:
    cap=min(1500000,3*c*c)
    v=trilinear([3000000,cap,cap,3*b*b])
    assert v<F(goal,1000)
    tops[str((c,b))]=str(v)
for t,p,goal in [(40,217,536),(60,199,519),(80,181,503),(100,164,488),(120,148,476),(140,133,464)]:
    assert max(F(1,2),(1-2*F(t,1000))**2)<=F(p,256)
    v=trilinear([3000000]*p+[1500000]*(256-p))
    assert v<F(goal,1000)
    tails[str(p)]=str(v)
b=F(5,8);u=F(2,3)+F(1,25)
assert 3*b>F(5,3)+F(4,25) and 3*b*b>1
assert 2*b*b>(2*u-b)**2 and b*b+(b+u-1)**2>u*u
assert (1-2*F(14,100))**2>F(1,2)
assert F(70711,100000)**2>F(1,2)
assert F(70711,100000)+(1-F(70711,100000))*F(3,16)<F(1533,2000)
assert F(1,4)+F(3,4)*F(324,1000)<F(5,9)
assert F(265,1000)**2>F(7,100)
# Table in units of 10^-4. G means G <= sqrt(Z); Z means Z <= sqrt(V G).
rows=[(5020,7440,6112,'Z'),(5080,7510,5950,''),(5320,7510,5870,''),
      (5160,7400,6000,''),(5280,7400,5950,''),(5360,7400,5870,''),
      (5190,7500,5950,''),(5030,7610,5910,''),(4880,7680,5890,'G'),
      (4760,7685,5905,'G'),(4640,7665,5965,'Z'),(5350,7610,5780,'G'),
      (5150,7650,5840,'G')]
gaps=[]
for v,g,z,key in rows:
    v,g,z=[F(y,10000) for y in (v,g,z)]
    if key=='Z':assert z*z>v*g
    if key=='G':assert g*g>z
    assert v<F(5,9) and g<F(7,9) and F(5,9)<z<F(17,27)
    gap=F(12,7)*(F(5,9)-v)*(F(7,9)-g)-(z-F(5,9))**2
    assert gap>0
    gaps.append(str(gap))
# All choices of a small pair with zero or one hole. Check both possible plane anchors.
checks=0
for m in (7,8):
    for slots in ([set(range(8))] if m==8 else [set(range(8))-{j} for j in range(8)]):
        for a,b in product(slots,repeat=2):
            if a>=b:continue
            rest=slots-{a,b}
            pairs=[{x,x^a^b}&rest for x in rest if x<(x^a^b) or (x^a^b) not in rest]
            assert len(pairs)==3 and all(pairs)
            assert {i^j^k for i,j,k in product(*pairs)}=={a,b}
            checks+=1
assert checks==196
def cube(a):
    n=range(len(a))
    raw=sum(sum(a[z]*a[z^x]*a[z^y]*a[z^x^y] for z in n)**2 for x,y in product(n,repeat=2))
    return [sum(a),sum(x*x for x in a),str(F(raw,sum(x*x for x in a)**4))]
examples=[cube(a) for a in [[8,5]+[3]*4+[1]*2,[7]+[5]*2+[2]*9+[1]*4,
                      [19]+[7]*2+[4]*9+[1]*36+[0]*16]]
print(json.dumps(dict(tops=tops,tails=tails,slacks=gaps,pairs=checks,examples=examples)))
