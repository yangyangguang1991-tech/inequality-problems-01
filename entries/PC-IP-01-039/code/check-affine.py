"""Exact checks for the affine moment paper. Python 3.9+, no external libraries."""
from fractions import Fraction as Q
from math import comb
from collections import Counter
import json
if not __debug__:
    raise RuntimeError("Run without -O.")

def polynomial(t):
    y=Q(14,15)
    z=1-2*t
    return (t-Q(1,15))*(y**4-z**4)/(y-z)-(2*t-t*t)/2

# Finite differences at five equally spaced points, followed by a basis change.
def bernstein():
    data=[polynomial(Q(1,9)+Q(i,4)*(Q(21,50)-Q(1,9))) for i in range(5)]
    # Expand the Newton basis binom(4z,i).
    mono=[Q(0)]*5
    term=[Q(1)]
    for i in range(5):
        for j,c in enumerate(term):
            mono[j]+=c*data[0]
        term=[(u*4-v*i)/(i+1) for u,v in zip([Q(0)]+term,term+[Q(0)])]
        data=[y-x for x,y in zip(data,data[1:])]
    b=[sum(mono[j]*comb(i,j)/comb(4,j) for j in range(i+1)) for i in range(5)]
    assert min(b)>0
    return [str(i) for i in b]

def projected_bound():
    y=Q(6,7)
    e=4*Q(1,2**11)/(1-3*y**23)
    c=8*e*4/24+Q(213,10)*Q(867,1000)**23+Q(549,10)*Q(687,1000)**23
    assert y+Q(41,10)*e<Q(867,1000) and Q(2,3)+9*e<Q(687,1000)
    assert c<Q(82,100)<Q(947,1000)<1-24*e
    return dict(e24=str(e),cost=str(c),roundedCost=str(c+Q(32,24)*(Q(22,10000)-e)))

def powersum(u,y,m):
    if u==y:return m*y**(m-1)
    return (y**m-u**m)/(y-u)

def bootstrap():
    ans=[]
    for t,y,m in [(Q(1,9),Q(14,15),4),(Q(17,100),Q(6,7),14),(Q(135,1000),Q(6,7),14)]:
        s=powersum(1-2*t,y,m)
        r=min(Q(1,2),1-(1-2*t)**2)
        ans.append([str((1-(1-t)**2)*r**(m//2-1)/s),str(r/y**2)])
    return ans

def matrices(D,q,h,l,logical,leak):
    # Return a Gaussian integer matrix. Columns 0,D-1 are mixed by [[3,4i],[4i,3]]/5.
    # Independently column 1 rotates out of the initial code with sine 40/401.
    R=2*D
    w=[h]*(D-q)+[l]*q
    tmp={}
    for idx,weight in enumerate(w):
        if not weight:continue
        col={idx:(1,0)}
        den=1
        if logical and idx in (0,D-1):
            col={idx:(3,0),D-1-idx:(0,4)}
            den=5
        if leak and idx==1:
            col={idx:(399,0),D:(0,40)}
            den=401
        assert sum(x*x+y*y for x,y in col.values())==den**2
        scale=weight*((401*5)//den)**2
        for i,(x,y) in col.items():
            for j,(r,s) in col.items():
                re,im=tmp.get(R*i+j,(0,0))
                tmp[R*i+j]=(re+scale*(x*r+y*s),im+scale*(y*r-x*s))
    return {j:z for j,z in tmp.items() if z!=(0,0)}

def hadamard(a):
    s=1
    while s<len(a):
        for i in range(0,len(a),2*s):
            for j in range(i,i+s):
                a[j],a[j+s]=a[j]+a[j+s],a[j]-a[j+s]
        s*=2

def paulis(D,psi,orders):
    R=2*D
    G=R*R
    norm=sum(x*x+y*y for x,y in psi.values())
    # For a translation with no intersecting support all the characters vanish.
    shifts={i^j for i in psi for j in psi}
    hist=Counter()
    group=Counter()
    for d in shifts:
        a=[0]*G
        b=[0]*G
        for i,(x,y) in psi.items():
            r,s=psi.get(i^d,(0,0))
            a[i]=x*r+y*s
            b[i]=x*s-y*r
        hadamard(a)
        hadamard(b)
        logical=(d//R==d%R and d%R<D)
        for j,(x,y) in enumerate(zip(a,b)):
            if not (x or y):continue
            assert x*y==0
            z=abs(x)+abs(y)
            hist[z]+=1
            if logical and (j//R)%D==j%D:
                group[z]+=1
    assert max(hist)==norm
    assert sum(z*z*n for z,n in hist.items())==G*norm**2
    tr=sum(psi.get((R+1)*i,(0,0))[0] for i in range(D))
    t=1-Q(tr**2,D*norm)
    assert 0<=t<Q(1,2) and sum(group.values())<=G
    def sums(c):
        return {m:Q(sum(z**m*n for z,n in c.items()),G*norm**m) for m in orders}
    return sums(hist),sums(group),t

def examples():
    rows=[]
    orders=(4,6,14,24,32)
    for D,q,h,l in [(4,1,3,2),(4,1,3,1),(4,1,1,0),(8,2,1,0),(8,1,2,1),
                    (8,1,1,0),(16,4,4,3),(16,2,1,0),(16,1,2,1),(16,1,1,0)]:
        L=D//q
        N=(D-q)*h*h+q*l*l
        f=Q(1,L)
        beta=Q(q*(h-l)**2,N)
        v=Q(2*q*h*(h-l),N)
        w=Q(q*(h*h-l*l),N)
        y=1-beta
        t0=(1-f)*beta
        (cb,g0,tcb),(Y,gY,tY),(M,gM,t)=(
            paulis(D,matrices(D,q,h,l,x,z),orders) for x,z in [(False,False),(True,False),(True,True)])
        assert tcb==tY==t0<t
        delta=t-t0
        d=Q(2*h*h,N)*Q(40**2,401**2)
        factor=d/delta
        if beta<=Q(1,7):assert factor<=Q(5,4)
        flags=[]
        for m in orders:
            B=f+(1-f)*y**m
            assert cb[m]==B+f*(L-1)*w**m+(1-f)*(L//2-1)*v**m
            assert g0[m]==B and gY[m]<=B
            assert gM[m]+delta*powersum(1-2*t,y,m)<=B
            assert M[m]<Y[m]<cb[m]
            # Use the inequalities before AC11. The factor 5/4 needs the small-t assumption.
            rhs=-(y-d)**(m-1)+factor*((m-1)*d/2+4*(t0+t)*(v+2*d)**(m-3)+Q(2,m)*(4*d)**(m//2-1))
            assert (M[m]-Y[m])/(m*delta)<=rhs
            if rhs<0:flags.append(m)
        rows.append(dict(D=D,q=q,ratio=str(Q(l,h)),negative=flags,dOverDelta=str(factor),
                         calibration4=str(cb[4]),rotation4=str(Y[4]),leakage4=str(M[4])))
    return dict(orders=orders,tests=len(rows)*len(orders),matrices=3*len(rows),
                strictlyNegative=sum(len(r['negative']) for r in rows),rows=rows)
print(json.dumps(dict(coeff=bernstein(),bounds=bootstrap(),projection=projected_bound(),pauli=examples()),indent=2))
