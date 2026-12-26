"""AE1. Exact Bernstein checks for the row chord and compression loss.
Python 3.9+ with assertions enabled. No external packages.
"""
import json
from fractions import Fraction as F
from math import comb, lcm
if not __debug__: raise RuntimeError("Enable assertions")
class P(dict):
    def __init__(self,v):
        if isinstance(v,dict):super().__init__((k,vv) for k,vv in v.items() if vv)
        else:super().__init__({(0,0,0):F(v)} if v else {})
    def __add__(self,b):
        ans=dict(self)
        for k,v in P(b).items():ans[k]=ans.get(k,0)+v
        return P(ans)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.items()})
    def __sub__(self,b):return self+-P(b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        ans={}
        B=P(b)
        for (i,j,k),v in self.items():
            for (u,w,t),q in B.items():
                key=(i+u,j+w,k+t)
                ans[key]=ans.get(key,0)+v*q
        return P(ans)
    __rmul__=__mul__
    def __pow__(self,d):
        ans=P(1)
        for _ in range(d):ans=ans*self
        return ans
    def __truediv__(self,b):return self*F(1,b)
c,l,z=[P({k:F(1)}) for k in [(1,0,0),(0,1,0),(0,0,1)]]
def build(m,cap,part):
    n=(3+c*c)/4
    R=(3+c)/4-l
    V=n-l*z
    Z,H=1-V,2*(1-R)
    K=P(F(1,2)) if cap else H
    def row(h,k):return (1-h)**m+k**(m-2)*((1+c)**2*(1-h)-2*c*(1+c)*R+c*c-(1-h)**2)
    if part==-1:
        # Chord test, c=kl. Remove H-1/2 via divided differences.
        D=F(1,2)
        right=-sum((1-H)**j*D**(m-1-j) for j in range(m))+D**(m-2)*(1-H+D-(1+c)**2)
        return [(D-Z)*right-row(P(D),P(D))+row(Z,Z)]
    J=(n**m+3*((n-(1-c)**2/4)**m+(1-n)**m+((1-c)/2)**m))/4
    var=[z*z,z*z,2*(z-1)**2+(2-z)**2,z*z/2][part]
    B=l*l*var*sum(comb(m,i)*V**(m-i)*(l*z)**(i-2) for i in range(2,m+1))
    D=l*z*(2*n-l*z)*(4*l*(n-l))**(m//2-1)
    gap=H-Z
    base=gap*(J-B-D)-(H-1+R*R)*row(Z,Z)-(V-R*R)*row(H,K)
    avg=V*V-((1+c)*R-c)**2
    k0,k1=Z**(m-2),K**(m-2)
    if cap and m==4 and part in (1,2):p,scale=c*(l+(1-c)/4),P(1)
    else:p,scale=l*(2-z),2-c
    q=p+(z-1-c)*l*scale
    if part==0:err=k1*avg*scale+(k1-k0)*(2*q+c*p)
    else:err=k0*avg*scale+(k1-k0)*(2*p+c*q)
    return [scale*base-gap*err]
def change(p,cap):
    # World coordinates (c,l,z) become (l,k,z) with c=lk or (c,k,z) with l=ck.
    t={(i+j,i if cap else j,k):v for (i,j,k),v in p.items()}
    assert len(t)==len(p)
    return t
def lines(shape,axis):
    a,b,d=shape
    s=[b*d,d,1][axis]
    for base in range(0,a*b*d,s*shape[axis]):
        for off in range(s):yield [base+off+s*i for i in range(shape[axis])]
def bernstein(polys,box):
    deg=[max(u[j] for p in polys for u in p) for j in range(3)]
    shape=[d+1 for d in deg]
    a,b,d=shape
    arrays=[]
    for p in polys:
        den=lcm(*(v.denominator for v in p.values()))
        x=[0]*(a*b*d)
        for (i,j,k),v in p.items():x[(i*b+j)*d+k]=int(v*den)
        arrays.append(x)
    for axis,n in enumerate(deg):
        lo,hi=box[axis]
        # Bernstein coefficient j of (lo+(hi-lo)t)^i in degree n
        M=[[sum(F(comb(i,k)*comb(j,k),comb(n,k))*lo**(i-k)*(hi-lo)**k
                  for k in range(min(i,j)+1)) for i in range(n+1)] for j in range(n+1)]
        den=lcm(*(v.denominator for row in M for v in row))
        M=[[(i,int(v*den)) for i,v in enumerate(row) if v] for row in M]
        for ids in lines(shape,axis):
            for x in arrays:
                r=[x[j] for j in ids]
                for j,row in zip(ids,M):x[j]=sum(val*r[i] for i,val in row)
    return shape,arrays
def verify(m,cap,part):
    L=F(83 if m==4 else 64,1000)
    C=F(30 if m==4 else 22,100)
    zone=[0,F(1,2),1,F(6,5),2]
    box=[(0,L if cap else C),(2 if cap and part==0 else 0,4 if cap else F(1,4)),
         (zone[part],zone[part+1]) if part>=0 else (0,2)]
    box=[tuple(map(F,pair)) for pair in box]
    polys=[change(p,cap) for p in build(m,cap,part)]
    shape,A=bernstein(polys,box)
    x=A[0]
    # The upper endpoint basis function has positive weight when the variable
    # is positive. For cap=True the second coordinate is allowed to vanish.
    last=shape[2]*(shape[1] if cap else 1)
    assert min(x)>=0 and min(x[-last:])>0,(m,cap,part)
    return dict(m=m,cap=cap,part=part,shape=shape,count=len(x),zero=x.count(0))
if __name__=="__main__":
    results=[verify(m,cap,p) for m in (4,6) for cap in (False,True)
             for p in range(-int(cap),4)]
    print(json.dumps(dict(total=sum(x["count"] for x in results),
                          zeros=sum(x["zero"] for x in results),rows=results)))
