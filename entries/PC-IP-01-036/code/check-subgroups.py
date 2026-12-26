"""Second calculation for AE1 (interpolation) and AE2 (rational bounds).
Only Python 3.9+ standard library. Do not run with -O.
"""
import json
from fractions import Fraction as Q
from math import comb,isqrt,lcm
from functools import lru_cache
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions.")
H=Q(1,2)
def limits(m):return (Q(3,10),Q(83,1000)) if m==4 else (Q(11,50),Q(8,125))
def value(m,cap,j,r,k,z):
    c,l=(k*r,r) if cap else (r,k*r)
    b=1-c
    n=(3+c*c)/4
    R=1-b/4-l
    Z=b*(2-b)/4+l*z
    U=b/2+2*l
    K=H if cap else U
    def row(t,y):
        return (1-t)**m+y**(m-2)*(2*c*(1+c)*(1-R)+t*(1-c*(2+c)-t))
    if j<0:
        def slope(t,u,w):
            if u!=t:return (row(u,w)-row(t,t))/(u-t)
            return -m*(1-t)**(m-1)+t**(m-2)*(1-c*(2+c)-2*t)
        return (H-Z)*(slope(H,U,H)-slope(Z,H,H))
    standard=(n**m+3*(((1+c)/2)**m+(1-n)**m+(b/2)**m))/4
    var=[z*z,z*z,3*z*z-8*z+6,z*z/2][j]
    stayed=standard
    if z:stayed-=var*(n**m-(1-Z)**m-m*l*z*(1-Z)**(m-1))/(z*z)
    stayed-=(n*n-(1-Z)**2)*(4*l*(n-l))**(m//2-1)
    if cap and m==4 and j in (1,2):scale=1;P=c*l+b*c/4
    else:scale=2-c;P=l*(2-z)/scale
    neg=P+l*(z-1-c)
    ave=(1-Z)**2-(R-c*(1-R))**2
    delta=K**(m-2)-Z**(m-2)
    correction=(ave*K**(m-2)+delta*(2*neg+c*P) if j==0 else
                ave*Z**(m-2)+delta*(2*P+c*neg))
    return scale*((U-Z)*(stayed-correction-row(U,K))-(1-R)**2*(row(Z,Z)-row(U,K)))
@lru_cache(None)
def lagrange(n):
    # Multiply each Lagrange basis by n! (1+t)^n, then substitute v=t/(1+t).
    mat=[]
    for i in range(n+1):
        u=[(-1)**(n-i)*comb(n,i)]
        for j in range(n+1):
            if j!=i:u=[(n-j)*v-j*w for v,w in zip([0]+u,u+[0])]
        mat.append(u)
    return list(zip(*mat))
def polynomial(m,cap,j):
    # Bounds on total degree in (c,l) and degree in z, including the scale.
    N=2*m+3;Z=m+1
    C,L=limits(m)
    zs=[0,H,1,Q(6,5),2]
    def points(d,a,b):return [(a*(d-i)+b*i)/d for i in range(d+1)]
    axes=[points(N,Q(0),L if cap else C),
          points(N,Q(2 if cap and j==0 else 0),Q(4) if cap else Q(1,4)),
          points(Z,*([Q(0),Q(2)] if j<0 else list(map(Q,zs[j:j+2]))))]
    vals=[value(m,cap,j,*w) for w in product(*axes)]
    scale=lcm(*(v.denominator for v in vals))
    out=[int(v*scale) for v in vals]
    for d in (Z,N,N):
        mat=lagrange(d)
        out=[sum(a*b for a,b in zip(row,out[i:i+d+1]))
             for row in mat for i in range(0,len(out),d+1)]
    assert min(out)>=0 and min(out[-(Z+1)*((N+1) if cap else 1):])>0
    return [m,int(cap),j,len(vals),out.count(0)]
def polynomials():
    return [polynomial(m,f,j) for m in (4,6) for f in (False,True) for j in range(-int(f),4)]
rad=Q(147,1000)
def lo(a):
    r=10**9
    return Q(isqrt(max(0,a.numerator*r*r//a.denominator)),r)
def hi(a):return lo(a)+Q(1,10**9)
@lru_cache(None)
def spectral(m,i,j):
    d=(3+i*i)/4;D=(3+j*j)/4
    a=(3+i)/4;A=(3+j)/4
    L=2*(A-limits(m)[1])
    benchmark=(1+3*((1-(1-i)**2/(4*d))**m+(1/D-1)**m+((1-j)/(2*D))**m))/4
    return d,D,a,A,L,benchmark
def prob(m,J):
    h=H**(m//2-1)
    g=Q(1,J or 1)
    def attempt(i,j,s,t):
        d,D,a,A,L,benchmark=spectral(m,i,j)
        x,y=1-t,1-s
        if J==0:
            cap=2*rad*y
            loss=max(0,*[v*v-(cap+h)*v+cap for v in (x*x,y*y+rad*t)])
            return benchmark-h-loss
        if J>=16 or J==8 and m==6:return benchmark-h-(1-h)*g
        r=min(rad,t)
        V=2*d*x;T=2*A
        if J==1:
            bounds=[]
            if 2*V<=L*L:
                u=lo(V/2)
                bounds.append(max((1-u)**2,hi(D*y)*(A-u))/d)
            if V<=1:
                u=lo(V)
                bounds.append(max((L-u)**2,1-u,(T-u)**2/4)/(2*d))
            if not bounds:return None
            r=min(r,max(bounds))
        if J==2 and 2*V>T*L:
            if V>1+(L-1)**2:return None
            p=lo(V-1)
            U=(2*(a-limits(m)[1])+lo(2*V-L**2))/2
            v=L-U;M=T-1-p
            assert 0<=U<=1 and M>=0
            r=min(r,max(M*M,(1-U)**2+v*v,2*(1-U)*(1-p),1-U+v*M)/(2*d))
        if J==4 and V>max(1+2*(L-1)**2,1+(T-1)*(L-1),T*T/2):return None
        if J==8 and j<=Q(1,10) and t<=Q(1,100):return None
        assert 0<=r<=rad
        c=min(h,(1-(x-r)**2)**(m//2-1))
        def bound(q):
            S=q*t
            R=2*r*t*(rad-q)
            if m==4:
                B=y**4+6*y*y*S+(4*y-2*r)*R+2*r*rad*(t*t-q*s)+S*S
            else:
                B=y**6+15*y**4*S+20*y**3*R+S*sum(comb(6,j)*y**(6-j)*t**(j-2) for j in range(4,7))
            return g*B+c+max((h*(1-g)-c)*w for w in (x*x+q*s,y*y+S))
        return benchmark-max(bound(Q(0)),bound(r))
    tally=[0,0,0,10**12]
    def visit(a,b,s,t,l):
        delta=attempt(a,b,s,t)
        if delta is None or delta>0:
            tally[0]+=1
            if delta is None:tally[1]+=1
            else:tally[3]=min(tally[3],int(10**12*delta))
            tally[2]=max(tally[2],l)
            return
        assert l<38,(a,b,s,t,J,m)
        if (l%2==0 and J!=16 and (J!=8 or m==4)):
            visit(a,b,s,(s+t)/2,l+1)
            visit(a,b,(s+t)/2,t,l+1)
        else:
            visit(a,(a+b)/2,s,t,l+1)
            visit((a+b)/2,b,s,t,l+1)
    visit(Q(0),limits(m)[0],Q(0) if J else H,H if J else Q(1),0)
    return [m,J]+tally
if __name__=="__main__":
    p=polynomials()
    b=[prob(m,j) for m in (4,6) for j in (0,1,2,4,8,16)]
    print(json.dumps(dict(coefficients=sum(r[3] for r in p),boxes=sum(r[2] for r in b),
                         interpolation=p,probability=b)))
