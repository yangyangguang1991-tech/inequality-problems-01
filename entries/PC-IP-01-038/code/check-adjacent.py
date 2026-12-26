"""Read only the dual integers from Appendix AM. Independent proof checks with the Python standard library."""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from math import comb, gcd
import json,sys
if not __debug__:raise RuntimeError("Enable assertions")
def bern():
    # A sparse power-basis construction independent of evaluation/interpolation.
    class Poly(dict):
        def __init__(self,x):
            super().__init__(x if isinstance(x,dict) else {(0,0,0,0):F(x)})
        def __add__(self,o):
            z=Poly(self)
            for i,w in Poly(o).items():z[i]=z.get(i,0)+w
            return z
        __radd__=__add__
        def __neg__(self):return self*(-1)
        def __sub__(self,o):return self+(-o)
        def __rsub__(self,o):return -self+o
        def __mul__(self,o):
            z=Poly({})
            for a,u in self.items():
                for b,v in Poly(o).items():
                    j=tuple(x+y for x,y in zip(a,b))
                    z[j]=z.get(j,0)+u*v
            return z
        __rmul__=__mul__
        def __pow__(self,n):return self*self**(n-1) if n else Poly(1)
    y,h,j,m=[Poly({tuple(int(i==k) for k in range(4)):F(1)}) for i in range(4)]
    out=[]
    for s in (0,1):
        t=F(3,20)*y if not s else F(3,20)+F(7,100)*y
        x=1-t;u=h*t;z=j*t;v=m*(F(1,2)+u)
        L=4*x*t if not s else F(1,2)
        r=1-u
        loss=F(4,5)+F(1,5)*(x**4+z**4+6*x*x*z*z)
        loss-=r*(x**3+t**3+(3*x-t)*z*z)+(3*x*x-L*F(1,2))*z*v
        loss-=(F(3,2)-r)*(t**3+3*x*(t*t-z*z))
        loss-=L*F(1,4)*(F(9,2)-(x+r)**2-z*z-v*v)
        if not s:
            assert all(i[0]>0 or c==0 for i,c in loss.items())
            loss=Poly({(i[0]-1,)+i[1:]:c*F(20,3) for i,c in loss.items() if c})
        d=(3+s,2,4,2)
        assert all(all(a<=b for a,b in zip(i,d)) for i,c in loss.items() if c)
        values=[]
        for ind in product(*(range(k+1) for k in d)):
            tot=F()
            for k,c in loss.items():
                if not c:continue
                for a,b,n in zip(k,ind,d):c*=F(comb(b,a),comb(n,a))
                tot+=c
            values.append(tot)
        assert min(values)>0
        out.append([len(values),str(min(values))])
    return out

D=3360
FANO=[[i for i in range(8) if bin(i&mask).count('1')%2==b] for mask in range(1,8) for b in range(2)]
def signature(w,p):
    a,b=w.count(0),w.count(1)
    H=[0]*(5-p);O=[0]*5
    for plane in FANO:
        if any(w[i]==2 for i in plane):continue
        hist=O if p and 0 not in plane else H
        hist[sum(w[i]==1 for i in plane)]+=1
    return a,b,tuple(H),tuple(O)
def constraints(row,p):
    a,b,H,O=row
    rhs=[comb(b,i)*comb(a,4-p-i)-v for i,v in enumerate(H)]
    rhs+=[v*(a-(4-p-i)-2*(b-i)) for i,v in enumerate(H)]
    T=[[(b-i)*v*D//((28 if p else 56)*comb(4-p,i)) for i,v in enumerate(H)]]
    if p:T.insert(0,[v*D//(7*comb(4,i)) for i,v in enumerate(O)])
    Q=[]
    for R in T:
        Q.append([sum(comb(len(R)-1-k,i)*v for i,v in enumerate(R[:len(R)-k])) for k in range(len(R))])
    assert max(map(abs,rhs))>=0
    # Six, seven and eight points with no more than one occurrence of rank 2q.
    nr=a+b
    def base(n):
        return D*comb(nr,n-p)//comb(8-p,n-p)
    ub=[x+y for R in reversed(T) for x,y in zip(R,R[1:])]+[v for R in reversed(Q) for v in R]
    ub.append(base(6))
    if not p:ub.extend([D*comb(nr-1,5)*a//168 if a else 0,base(7),base(8)])
    ub.append(5*Q[0][3]-Q[0][4])
    return [D*v for v in rhs]+ub,Q
def score(row,p,Q):
    # Multiply the position polynomials, retaining at most two external thresholds.
    a,b,_,_=row
    tmp={(0,0):D}
    for c in [0]*a+[1]*b+[2]*(8-p-a-b):
        new=defaultdict(int)
        for (j,k),v in tmp.items():
            if c==0:new[j+1,k]+=v
            if c!=2:new[j,k]+=v
            if k<2:new[j,k+1]+=v
        tmp=new
    if p:
        for i,m in enumerate(Q[0]):tmp[i,3]+=7*comb(4,i)*m
    for i,m in enumerate(Q[p]):
        v=(56>>p)*m*comb(4-p,i)
        tmp[i,3]+=3*v;tmp[i+1,3]+=2*v;tmp[i,4]+=v
    for r in tmp:tmp[r]*=1000
    if not p:
        if a==8:tmp[8,0]-=D
        if a+b==8:tmp[0,0]-=D
    return tmp
@lru_cache(None)
def multiply(n,j,l,m):
    vals=[1]
    for a,b in [l]*j+[m]*(n-j):
        vals=[a*v+b*u for u,v in zip([0]+vals,vals+[0])]
    return vals
def side(data,p):
    # Directly count all color words, including words omitted by the orbit version.
    words=Counter(signature((3,)*p+w,p) for w in product(range(3),repeat=8-p))
    optimal=Counter()
    for a,b,c,d in product(range(4),repeat=4):
        if p and a:continue
        w=[(0,0,1,2)[a^(b if i&1 else 0)^(c if i&2 else 0)^(d if i&4 else 0)] for i in range(8)]
        if p:w[0]=3
        optimal[signature(tuple(w),p)]+=1
    M={};U={}
    for row in words:
        M[row],Q=constraints(row,p)
        U[row]=score(row,p,Q)
    ne=10-2*p
    targets=[sum(optimal[r]*M[r][i] for r in words) for i in range(len(next(iter(M.values()))))]
    assert targets[:5-p]==[(56 if not p else 28)*comb(4-p,i)*2**(4-p-i)*D for i in range(5-p)]
    assert not any(targets[5-p:ne])
    checks=strict=certs=0;maxmult=0
    for kind,edges,records in data:
        if kind!=p:continue
        x,y,u,v=map(tuple,edges)
        cols=defaultdict(lambda:Counter())
        for row,s in U.items():
            for (j,k),val in s.items():
                if val:
                    for i,aa in enumerate(multiply(8-p,j,(x[0],y[0]),(x[1],y[1]))):
                        for l,bb in enumerate(multiply(4,k,(u[0],v[0]),(u[1],v[1]))):
                            if aa*bb:cols[i,l][row]+=val*aa*bb
        assert set(cols)=={tuple(u[:2]) for u in records}
        assert len(records)==len(cols)
        for i,l,d,weights in records:
            col=cols[i,l];g=gcd(*col.values())
            assert d>0 and all(j>=0 and (j<ne or w>=0) for j,w in weights)
            maxmult=max(maxmult,max(abs(w) for j,w in weights))
            assert sum(targets[j]*w for j,w in weights)*g==d*sum(optimal[r]*v0 for r,v0 in col.items())
            for row,n in words.items():
                gap=g*sum(M[row][j]*w for j,w in weights)-d*col[row]
                assert gap>=0
                checks+=n;strict+=n*(gap>0)
            certs+=1
    return dict(fixed=p,words=sum(words.values()),patterns=len(words),certificates=certs,tests=checks,strict=strict,largestWeight=maxmult)

def sample(s):
    n=1
    while n<len(s):n*=2
    f=s+[0]*(n-len(s))
    total=0
    for d in range(n):
        h=[f[i]*f[d^i] for i in range(n)]
        # Split affine maps into a face and its translate.
        total+=sum(sum(h[i]*h[i^j] for i in range(n))**2 for j in range(n))
    den=sum(x*x for x in f)**4
    return [total,str(F(total,den))]
if __name__=='__main__':
    text='\n'.join((Path(__file__).parent/f'P{j:03}.py').read_text(encoding='utf8') for j in range(109,112))
    data=json.JSONDecoder().raw_decode(text.split('\ncertificates=',1)[1])[0]
    res=[side(data,p) for p in (0,1)]
    examples=[sample(s) for s in [[9,6,3,1],[29,19,10],[34,21,17,9],[15,15,12,5],[14,12,9,9,6,6,3,3],[7,6,5,4]+[3]*4+[2]*4+[1]*4]]
    print(json.dumps(dict(bounds=bern(),sides=res,examples=examples)))
