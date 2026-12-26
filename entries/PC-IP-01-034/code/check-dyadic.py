"""Independent checks for the dyadic stability paper. Python 3.9+, no dependencies."""
from fractions import Fraction
from functools import reduce
from math import comb
import json
if not __debug__: raise RuntimeError('Enable assertions.')
def sign(i):return (-1)**bin(i).count('1')
def phase():
    out=[]
    for r in (8,16,32):
        rows={m:[0]*(2*m+1) for m in range(4,13,2)}
        for h in range(1,r):
            for w in range(r):
                # Walsh transform of the diagonal shifted against itself.
                a,b,c,d=0,0,0,0
                for x in range(r):
                    y=x^h
                    z=sign(w&x)
                    ysign=z*(-1 if x==7 or y==7 else 1)
                    if x*y==0:a+=z;c+=ysign
                    else:b+=z;d+=ysign
                for m,f in rows.items():
                    for k in range(m+1):
                        f[m+k]+=comb(m,k)*(a**(m-k)*b**k-c**(m-k)*d**k)
        for m,f in rows.items():
            assert all(x%r==0 and x>=0 for x in f)
            first=next(i for i,v in enumerate(f) if v)
            assert first==m+3
            out.append(dict(R=r,m=m,first=first,lead=str(f[first]//r),terms=[str(x//r) for x in f[first:]]))
    return out
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def conj(x):return x[0],-x[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sq(x):return x[0]**2+x[1]**2
def walsh(a):
    l=1
    while l<len(a):
        for b in range(0,len(a),l*2):
            for i in range(b,b+l):a[i],a[i+l]=add(a[i],a[i+l]),sub(a[i],a[i+l])
        l*=2
    return a
def rotate(z,p):
    if p&1:z=(-z[1],z[0])
    return (-z[0],-z[1]) if p&2 else z
def frame(d,seed):
    v=[((i*seed+2)%5-2,(i*i+seed)%7-3) for i in range(d)]
    n=sum(map(sq,v))
    C=[[sub((n*int(i==j),0),mul((2,0),mul(v[i],conj(v[j])))) for i in range(d)] for j in range(8)]
    for i,a in enumerate(C):
        for j,b in enumerate(C):
            assert reduce(add,(mul(x,conj(y)) for x,y in zip(a,b)))==(n*n*int(i==j),0)
    return C,n
def tensor(a,b,s):
    return [reduce(add,(mul(a[k][i],conj(b[k][j])) for k in range(s)))
            for i in range(len(a[0])) for j in range(len(b[0]))]
def coefficients(x,y,real=False):
    D=len(x);values=[]
    for h in range(D):
        row=walsh([mul(conj(x[i^h]),y[i]) for i in range(D)])
        for w,z in enumerate(row):
            r=rotate(z,bin(h&w).count('1'))
            if real:assert not r[1]
            values.append(r[0] if real else r)
    return values
def energy(C,n,s):
    d=len(C[0]);B=tensor(C,C,s)
    return Fraction(sum(sq(x)**2 for h in range(d)
       for x in walsh([B[(i^h)*d+i] for i in range(d)])),n**8*d*s**3)
def mixed():
    U,a=frame(8,2);V,b=frame(16,3)
    D=128;G=(a*b)**2;ranks=(1,2,4,8)
    psi={s:tensor(U,V,s) for s in ranks}
    assert all(sum(map(sq,psi[s]))==s*G for s in ranks)
    p={s:coefficients(psi[s],psi[s],True) for s in ranks}
    base={s:Fraction(sum(z**4 for z in p[s]),D*(s*G)**4) for s in ranks}
    E={s:min(energy(U,a,s),energy(V,b,s)) for s in ranks}
    gap={}
    count=nonreal=0
    for s in ranks:
        assert sum(z*z for z in p[s])==D*(s*G)**2
        for t in ranks:
            if s>=t:
                z=coefficients(psi[s],psi[t])
                assert sum(map(sq,z))==D*s*t*G**2 and max(map(sq,z))<=(t*G)**2
                B=[u**3 for u in p[s]]
                Z=z
            for m in (4,6,8):
                den=D*G**m*s**3*t**(m-3)
                if s>=t:
                    top,imag=reduce(add,((r*w[0],r*w[1]) for r,w in zip(B,Z)))
                    nonreal+=int(imag!=0)
                    Z=[mul(mul(v,w),w) for v,w in zip(Z,z)]
                    target=base[s]
                else:
                    top=sum(x*x*y**(m-2) for x,y in zip(p[s],p[t]))
                    imag=0
                    target=E[s]
                squared=Fraction(top**2+imag**2,den**2)
                assert 0<=squared<=target<=1
                count+=1
                gap[m]=min(gap.get(m,Fraction(1)),target-squared)
    return dict(checks=count,nonreal=nonreal,pauliPairs=D**2,minSlack={str(k):str(v) for k,v in gap.items()})
def flag_test(groups,orders):
    # Within each block use a different phase-twisted 4 by 4 Walsh basis.
    n=4*len(groups)
    vec=[(0,0)]*(n*n)
    vals=[]
    for f,weights in enumerate(groups):
        vals.extend(weights+[0]*(4-len(weights)))
        for i in range(4):
            for j in range(4):
                v=sum(w*sign((i^j)&k) for k,w in enumerate(weights))
                vec[(4*f+i)*n+4*f+j]=rotate((v,0),((f+1)*(i-j)+i*i-j*j)%4)
    # Further apply a genuine non-Clifford rotation to the exceptional block.
    if len(groups[0])>2:
        U=[[5*int(i==j) for j in range(n)] for i in range(n)]
        U[0][:2]=[3,4];U[1][:2]=[-4,3]
        W=vec
        vec=[reduce(add,(mul((U[i][k]*U[j][l],0),W[k*n+l]) for k in range(n) for l in range(n)
                         if U[i][k] and U[j][l])) for i in range(n) for j in range(n)]
        scale=100
    else:scale=4
    assert sum(map(sq,vec))==scale**2*sum(x*x for x in vals)
    def diagonal(u):
        return [(scale*u[i]*int(i==j),0) for i in range(len(u)) for j in range(len(u))]
    def values(v):
        C=coefficients(v,v,True)
        return [Fraction(sum(z**m for z in C),len(v)*scale**(2*m)) for m in orders]
    before,inside,after=values(vec),values(diagonal(vals)),values(diagonal(sorted(vals,reverse=True)))
    core=[vec[i*n+j] for i in range(4) for j in range(4)]
    raw=values(core);opt=values(diagonal(vals[:4]))
    rows=[]
    for m,x,y,z,r,c in zip(orders,before,inside,after,raw,opt):
        assert x-y<=r-c<=0 and y<=z
        rows.append(dict(m=m,rank=sum(map(len,groups)),raw=str(x),block=str(y),sorted=str(z),coreSlack=str(c-r)))
    return rows
flags=flag_test([[12,6,5,1],[11,3],[8,4],[7]],(4,))+flag_test([[12,6],[10,4],[5,3],[8,1]],(4,6,8,10,12))
print(json.dumps(dict(phases=phase(),mixed=mixed(),flags=flags),indent=2))
