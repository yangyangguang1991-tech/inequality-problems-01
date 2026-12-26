# SPDX-License-Identifier: MIT
"""Exact endpoint comparisons, followed by floating-point consistency tests."""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random
from math import sqrt

def endpoints():
    a=F(4,27*28*20)
    b=F(256,3125*28**3*20)
    assert 21*25*16<144**2 and 21*80*F(72,71)**4<72**2
    assert 21*320*b*F(49,2)**2*F(32,31)**4<1
    for x,start,cols in [(2,1,(81,792,863)),(4,1,(16,433,241)),(2,2,(706,711,775))]:
        for y,r,h in zip(map(F,[start,24,24]),[2,2,1],cols):
            L2=(x*y+x+1)**2/x
            if start==2:
                C=21*25*x*(1+1/y)/(1-1/y)**4
            elif x==2:
                C=21*33*x*(1+1/y)/(x-1)**4
            else:
                C=F(21*198*x,(x-1)**4)
            assert C*L2**r*(a if r==1 else b)/y**2<F(h,1000)<1
    print("Twelve strict rational comparisons passed.")

def ip(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))

def normal(x,base):
    for _ in range(2):
        for u in base:
            t=ip(u,x)
            x=[a-t*b for a,b in zip(x,u)]
    d=sqrt(ip(x,x).real)
    return [a/d for a in x] if d>1e-8 else None

def density(cols):
    k=len(cols)
    orth=[]
    for row in zip(*cols):
        # Z is skew, so its column space is the span of its rows as vectors.
        v=normal([x.conjugate() for x in row],orth)
        if v:orth.append(v)
    n=k-len(orth)
    assert n>0 and n%2==1
    return [[(int(i==j)-sum(u[i]*u[j].conjugate() for u in orth))/n
             for j in range(k)]for i in range(k)],n

def test(k,mode,mixed):
    D=16
    m=D//2
    I=range(D)
    J=range(k)
    sig=lambda x,y:(-1)**((x&y).bit_count())
    rng=Random(9300+k)
    U=[]
    for i in range(k+4):
        x=[int(i==j) for j in I] if not mode else [rng.uniform(-1,1)+
            (1j*rng.uniform(-1,1) if mode==2 else 0) for j in I]
        U.append(normal(x,U))
    if not mode:U=U[2:k+2]+U[:2]+U[k+2:]
    Y=U[:k]
    pairs=[(U[k],U[k+1],1)]
    if mixed:pairs=[(U[k],U[k+1],.6),(U[k+2],U[k+3],.8j)]
    P=[(l,(-1)**sum(l[i]>l[j] for i,j in combinations(range(4),2)))
       for l in permutations(range(4))]
    B=[0.0]*k
    V=0
    for i,j in combinations(J,2):
        A={}
        for a,b,c,d in combinations(I,4):
            if a^b^c^d:continue
            v=tuple(sorted((a^b,a^c,a^d)))
            f=0
            for x,y,u in pairs:
                rows=(x,y,Y[i],Y[j])
                f+=u*sum(s*rows[l[0]][a]*rows[l[1]][b]*rows[l[2]][c]*rows[l[3]][d]
                         for l,s in P)
            A[v]=A.get(v,0)+f
        mass=sum(abs(x)**2 for x in A.values())
        V+=mass
        B[i]+=mass
        B[j]+=mass
    labels=[(a,b)for a in I for b in I if sig(a,b)<0]
    w,h=[],[]
    r=0
    G=[[0j]*k for i in J]
    weights=0
    avg=[0.0]*k
    N=[[[[0j for l in J]for j in J]for i in J]for v in I]
    for a,b in labels:
        W=lambda x:[1j*sig(v^a,b)*x[v^a].conjugate() for v in I]
        t=sum(u.conjugate()*ip(x,W(y))for x,y,u in pairs)
        Yw=[W(y) for y in Y]
        Z=[[ip(x,y) for y in Yw] for x in Y]
        R,n=density(Z)
        assert max(abs(sum(Z[i][j]*R[j][l] for j in J))for i in J for l in J)<1e-7
        R=[[n*x for x in row]for row in R]
        r+=abs(t)**2*n/m
        if n==1: weights+=abs(t)**2/m
        for i in J:
            avg[i]+=abs(t)**2*sum(abs(Z[j][i])**2 for j in J)/m
            for j in J:G[i][j]+=abs(t)**2*R[i][j]/m
        w.append([t*Yw[l][v]for l in J for v in I])
        h.append([t*sum(Yw[j][v]*R[j][l]for j in J)for l in J for v in I])
        for v in I:
            for i in J:
                c=t.conjugate()*Yw[i][v]/m
                for j in J:
                    for l in J:
                        N[v][i][j][l]+=c*R[j][l].conjugate()
    lhs=sw=norm=0
    for v in I:
        for i in J:
            for j in J:
                norm+=ip(N[v][i][j],N[v][i][j]).real
                sw+=ip(N[v][i][j],N[v][j][i]).real
    Dloss=[0.0]*k
    quad=probe=0
    for s,(a,b) in enumerate(labels):
        chi=[sig(a,e)*sig(b,d)for d,e in labels]
        quad+=sum(t*ip(h[s],g)for t,g in zip(chi,h))/m**2
        Lw=[f-sum(t*x for t,x in zip(chi,col))/m for f,col in zip(w[s],zip(*w))]
        probe+=ip(h[s],Lw)/m
        for i in J:
            v=Lw[i*D:(i+1)*D]
            Dloss[i]+=(ip(v,v).real-sum(abs(ip(y,v))**2 for y in Y))/(3*m)
    err=1e-7
    lhs=sum(Dloss)
    assert abs(probe-r)<err and abs(lhs-k+2*V)<err and abs(quad-sw)<err
    tr2=sum(abs(x)**2 for row in G for x in row)
    assert abs(sum(G[i][i]for i in J)-r)<err
    assert r>=3-2*weights-err and tr2>=r*r/k-err
    assert norm<=2*(r-tr2)+err and lhs*(r-sw)>=r*r-err
    assert lhs*(3*r-2*tr2)>=r*r-err
    if mode!=2:assert lhs*(2*r-tr2)>=r*r-err
    for i in J:
        h=G[i][i].real
        assert abs(B[i]+Dloss[i]-1)<err
        assert B[i]<=3*avg[i]+err and avg[i]<=1-h+err
        assert Dloss[i]>=h/3-err
        assert lhs-Dloss[i]>=(r-h)/3-err
        assert V-4*B[i]/9<=(k-1)/2+err
    if not mode:assert abs(V-k//2)<err
    print("Dimension",D,"odd size",k,"frame",mode,"mixed form",mixed,"passed")

def estimates():
    gamma=F(2,225)
    assert F(5,9)+gamma==F(127,225) and 11*gamma<F(1,10)
    assert 1200*F(7,4)*gamma*F(11,10)<21 and 50*gamma==F(4,9)
    assert (F(33,2)*F(35,44)-1-F(27,4))**2>27
    for k in range(1,32,2):
        assert F(3*k,k+2)**2*(1+F(2,k))==3*F(3*k,k+2)
        assert F(2*k,k+1)**2*(1+F(1,k))==2*F(2*k,k+1)
    assert 3-2*F(1,3)==F(7,3) and 3-2*F(5,8)==F(7,4)
    print("Matrix thresholds and marked-column constants passed.")

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Assertions are required.")
    endpoints()
    estimates()
    for k in (3,5,7):
        for mode in (0,1,2):
            test(k,mode,False)
            if mode:test(k,mode,True)
