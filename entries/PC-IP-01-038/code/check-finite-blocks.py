"""Check the four- and five-color certificates without running manuscript code.
Only Python 3.9+ standard libraries are needed. Use the default assertion mode.
"""
import json,re,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations_with_replacement as multi
from math import prod,comb,gcd,factorial
from collections import Counter,defaultdict
from functools import lru_cache
from operator import itemgetter
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
s='\n'.join((root/f'P{j:03}.py').read_text(encoding='utf8') for j in range(101,105))
def data(label):
    return json.loads(s.split("\n"+label+"=json.loads(r'''",1)[1].split("''')",1)[0])
I=range(8)
planes=[itemgetter(*(i for i in I if bin(i&u).count('1')%2==b)) for u in range(1,8) for b in [0,1]]
def signatures(m):
    # Count parallel sections in all 7 directions, without quotienting by the affine group.
    codes={h:i for i,h in enumerate(multi(range(m),4))}
    ids={h:codes[tuple(sorted(h))] for h in product(range(m),repeat=4)}
    def key(h):return tuple(sorted(h)),tuple(sorted(ids[f(h)] for f in planes))
    frequency=Counter(map(key,product(range(m),repeat=8)))
    parts=list(codes)
    def feature(k,d):
        h,q=k
        # All four-subsets less the fourteen planes give the information sets.
        counts=tuple(h.count(i) for i in range(m))
        row=[prod(comb(counts[i],p.count(i)) for i in range(m)) for p in parts]
        row.extend([0]*(len(row)*(m-1)))
        for u in q:
            row[u]-=1
            j=len(parts)+u*(m-1)
            for a in range(m-1):
                row[j+a]+=d//4*(counts[a]-parts[u].count(a))-1
        assert sum(row[:len(parts)])==56
        return row
    return frequency,feature,key
def standard(m,d,key):
    result=Counter()
    for o,x,y,z in product(range(d),repeat=4):
        h=tuple(min(m-1,o^(x if v&4 else 0)^(y if v&2 else 0)^(z if v&1 else 0)) for v in I)
        result[key(h)]+=1
    return result
@lru_cache(None)
def count(h,r):
    # Assign actual threshold occurrences in order of decreasing site color.
    if not r:return 1
    a=h[-1]
    return sum(r.count(k)*count(h[:-1],r[:r.index(k)]+r[r.index(k)+1:]) for k in set(r) if a<k)
def lines(m,d):
    if d==4:
        return [[(1,r)] for r in multi(range(1,5),8)]
    def row(n,i,j):return tuple([1]*i+[2]*j+[3]*(n-i-j)+[4]*(8-n))
    special=[(4,1,1),(5,1,1),(5,1,2),(5,2,1),(7,1,1)]
    if m==5:return [[(1,row(*v))] for v in special]
    result=[[(1,row(4,0,2))]]
    for n in [6,7,8]:
        for i,j in sorted([(p,q) for p in range(5) for q in range(5) if 2<=p+q<=4 and (n,p,q) not in special],key=lambda a:(sum(a),a[0])):
            result.append([(1,row(n,i,j))])
    for n in (7,8):
        for x,y in ((1,0),(0,1)):
            result.extend([[(4,row(n,x,y)),(1,row(n,0,0))],[(1,row(n,x,y)),(1,row(n,x*2,y*2))]])
    return result
def run(m,d,cert,parts):
    freq,vector,key=parts
    ref=standard(m,d,key)
    hist=sorted({h for h,p in freq})
    M={k:vector(k,d) for k in freq}
    # Right sides are computed here from all affine maps, not an analytic multiplicity formula.
    actual=[sum(M[k][i]*v for k,v in ref.items()) for i in range(len(next(iter(M.values()))))]
    assert not any(actual[comb(m+3,4):])
    if m==4 and d==8:
        den,w=data('pseudo')
        sums=[0]*len(actual);value=0
        for word,a in w.items():
            h=tuple(map(int,word))
            assert a>0 and key(h) in M
            for j,v in enumerate(M[key(h)]):sums[j]+=a*v
            value+=a*count(tuple(sorted(h)),(1,3,3,3,3,3,3,3))
        assert sums==[den*w for w in actual] and F(value,den*40320)==F(32391,2141)
    tests=lines(m,d)
    assert len(tests)==len(cert)
    strict=0;coverage=0
    for (b,dual),mix in zip(cert,tests):
        cost={h:sum(a*count(h,r) for a,r in mix) for h in hist}
        scale=gcd(*cost.values()); coeff={int(j):v*scale for j,v in dual.items()}
        assert b>0 and scale>0 and all(0<=j<len(actual) for j in coeff)
        assert sum(actual[i]*v for i,v in coeff.items())==b*sum(cost[h]*val for (h,p),val in ref.items())
        for k,z in M.items():
            slack=sum(z[j]*u for j,u in coeff.items())-cost[k[0]]*b
            assert slack>=0
            coverage+=freq[k];strict+=freq[k]*(slack>0)
    return [m,d,len(tests),len(freq),coverage,strict]
C4=signatures(4)
certs=[run(4,4,data('cert'),C4),run(4,8,data('cert4'),C4),run(5,8,data('cert5'),signatures(5))]
def values(v):
    u=[x**2 for x in v]
    a=sum(x**4 for x in u)+14*sum(x**2*y**2 for i,x in enumerate(u) for y in u[:i])+168*prod(u)
    b=0
    for h,k in product(range(4),repeat=2):
        b+=sum(v[x]*v[h^x]*v[k^x]*v[h^k^x] for x in range(4))**2
    assert a==b
    return [sum(u),str(F(a,sum(u)**4))]
examples=[values(v) for v in [(9,6,3,1),(26,26,25,0),(52,51,50,0),(77,76,75,25)]]
# Independently bound the functions of t using interval arithmetic.
class R:
    def __init__(self,u,v=None):
        if isinstance(u,R):self.lo,self.hi=u.lo,u.hi
        else:self.lo,self.hi=F(u),F(v) if v is not None else F(u)
    def __neg__(self):return R(-self.hi,-self.lo)
    def __add__(self,y):return R(self.lo+R(y).lo,self.hi+R(y).hi)
    __radd__=__add__
    def __sub__(self,y):return self+(-R(y))
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        u=R(y)
        a=[self.lo*u.lo,self.lo*u.hi,self.hi*u.lo,self.hi*u.hi]
        return R(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,n):return self*F(1,n)
    def __pow__(self,k):return prod([self]*k)
def endpoint(t,case,e):
    x=1-t
    if case==1:
        C=x*x+e*t*t
        L=t*t
        y=F(1,3)+t
        B=max((y*y/2+L).hi,(F(1,9)+L).hi,(2*t*x).hi)
        M=y*y+L
        Ec=F(3,4)*C*C+B*(1-F(3,4)*C)+F(3,4)*M*R(0,max(0,M.hi-B))
        f=4*t*x
        E=F(1,2)+F(3,4)*(C*C+2*t*x*(1-C)-C/2)
        return ((2-f)*Ec+f*E-F(5,4)*C+F(1,3)).hi
    C=x*x+e*t*F(147,1000)
    B=max(((F(2,3)-x)**2+t*F(147,1000)).hi,(2*x*F(147,1000)).hi)
    Ec=F(3,2)*C*C+B*(1-F(3,2)*C)
    return (F(1,4)+F(4,3)*(Ec-C/2+F(1,24))).hi
def intervals(a,b,case):
    # Use both endpoints of the convex C dependence on each subinterval.
    todo=[(a,b)];ans=0;best=F(0)
    while todo:
        x,y=todo.pop()
        h=max(endpoint(R(x,y),case,e) for e in (0,1))
        if h<F(536,1000):ans+=1;best=max(h,best)
        else:
            assert y-x>F(1,10**7)
            todo.extend(((x,(x+y)/2),((x+y)/2,y)))
    return [ans,str(best)]
sweep=[intervals(F(1,20),F(7,100),1),intervals(F(1,3),F(1,2),2)]
print(json.dumps(dict(certificates=certs,sweeps=sweep,examples=examples)))
