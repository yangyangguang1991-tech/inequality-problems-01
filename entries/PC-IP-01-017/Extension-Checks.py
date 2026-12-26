# SPDX-License-Identifier: MIT
"""Integer certificate for the fixed-deficit interval through three fifths.
Run with Python 3.11 or later, with assertions enabled.
"""
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt
from collections import Counter

S = 10**9
def circle():
    # Machin's formula with alternating remainders.
    def atan(x,k):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(k))
    a,b = F(1,5),F(1,239)
    lo,hi = F(314159,100000),F(314160,100000)
    assert lo < 16*atan(a,8)-4*atan(b,9) < 16*atan(a,9)-4*atan(b,8) < hi
    def cos(x,k):
        return sum((-1)**i*x**(2*i)/fac(2*i) for i in range(k))
    N=64
    nodes=[(cos(lo*i/N,11),cos(hi*i/N,10)) for i in range(N+1)]
    nodes[-1]=(F(-1),F(-1))
    maxima=[]
    for h in range(N):
        row=0
        for i in range(N):
            pos=max(0,nodes[i+1][1]+F(h,N))
            neg=max(0,-nodes[i][0]-F(h+1,N))
            v=F(18)*pos*pos/(1+4*pos)+18*neg*neg
            row+=upper(F(1)/sum(F(v)**i/fac(i) for i in range(9)))
        maxima.append(row)
    assert max(maxima)<315*N*S//1000
    print('Circle bound, scaled by 64 times 10^9:',max(maxima))
    assert sum(F(1,fac(i)) for i in range(10))+F(2,fac(10)) < F(2719,1000)
    assert F(37,36)*F(3,5)<F(786,1000)**2
    assert F(315,1000)*F(33,10)**2*36*F(3,5)**34 < (F(9,1000)*(1-F(786,1000)))**2

# A separate index-two test. The polynomial is multiplied by A^3 B^3.
def polynomial(B,v,t):
    A=1-B
    m=B+v
    M=B*m
    N=1-3*B+2*M
    C=1-6*B+3*B*B+8*M-6*M*m
    J=1-10*B+15*B*B+20*M-20*B*M-30*M*m+24*M*m*m
    R=N*N-A*C
    P=sum(B**i/i for i in range(1,10))
    return ((P+t)*A**3*B**3-t*A**3*B**2+F(499,500)*t*B**2*A*A*N
            +F(53,100)*t**2*B*A*R+F(21,200)*t**3*(A*A*J-N**3+3*N*R))

from itertools import product
def inverse(n):
    # Inverse of the matrix of Bernstein basis values on the uniform grid.
    a=[]
    for i in range(n+1):
        x=F(i,n)
        a.append([comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)]
                 +[F(i==k) for k in range(n+1)])
    for i in range(n+1):
        u=a[i][i]
        assert u
        a[i]=[v/u for v in a[i]]
        for j in range(n+1):
            if i!=j:
                a[j]=[v-a[j][i]*w for v,w in zip(a[j],a[i])]
    return [row[n+1:] for row in a]
deg=(15,3,3)
def indices(fix=-1):
    return product(*(range(n+1) if j!=fix else [0] for j,n in enumerate(deg)))
def lines(a,h,op):
    out=[]
    for I in indices(h):
        keys=[I[:h]+(i,)+I[h+1:] for i in range(deg[h]+1)]
        vals=op([a[k] for k in keys])
        if not out:out=[{} for _ in vals]
        for r,v in zip(out,vals):r.update(zip(keys,v))
    return out
def halve(x):
    left,right=[],[]
    while x:
        left.append(x[0])
        right.append(x[-1])
        x=[(v+w)/2 for v,w in zip(x,x[1:])]
    return left,right[::-1]
def two():
    assert 4*F(1,500)*(F(1,3)-F(21,100))>(F(53,100)-F(1,2))**2
    assert 12*F(53,100)>30*F(21,100)
    table={(i,j,k):polynomial(F(1,6)+F(13,30)*i/15,F(j,12),F(1,2)+F(k,30))
           for i,j,k in indices()}
    for h in range(3):
        mat=inverse(deg[h])
        table,=lines(table,h,lambda x:[[sum(a*b for a,b in zip(row,x)) for row in mat]])
    result=[]
    def certify(a,k):
        m=min(a.values())
        if m>0:
            result.append((k,m))
            return
        assert k<10,(k,m)
        family=[a]
        for h in range(3):
            family=[y for x in family for y in lines(x,h,halve)]
        for child in family:certify(child,k+1)
    certify(table,0)
    print('Index two: terminal boxes, maximum depth, minimum times 10^12 rounded down',
          len(result),max(k for k,m in result),min(m for k,m in result)*10**12//1)
def upper(v):
    return -(-v.numerator*S//v.denominator)
def signed(a,b,c):
    # Sqrt of b/c times integer a, rounded down.
    v=a*a*b
    m=isqrt(v//c)
    return m if a>=0 else -m-int(m*m*c!=v)
def enclose(lo,hi,num,den):
    # Positive scale between sqrt(num/den[1]) and sqrt(num/den[0]).
    return signed(lo*S,num,den[0 if lo<0 else 1]), -signed(-hi*S,num,den[0 if hi>=0 else 1])

def chart(j,Y,D,X=0,B=1):
    # y=(Y+u)/D, |u|<=1. For j=0 use x=1/lambda=(X+v)/B.
    # Integer Taylor arrays for N_k D^k or Q_k D^k B^floor(k/2).
    old={(0,0):1}
    cur={(0,0):Y,(1,0):1}
    T=[None,None]
    for k in range(1,35):
        nex=Counter()
        for (i,h),c in cur.items():
            a=(Y-k*D)*c
            if not j and k%2:
                nex[i,h]+=X*a
                nex[i+1,h]+=X*c
                nex[i,h+1]+=a
                nex[i+1,h+1]+=c
            else:
                nex[i,h]+=a
                nex[i+1,h]+=c
        for (i,h),c in old.items():
            if j:
                nex[i,h]-=k*D*(j*D-Y)*c
                nex[i+1,h]+=k*D*c
            else:
                nex[i,h]-=k*D**2*B*c
        old,cur=cur,nex
        m=k+1
        center=cur[0,0]
        radius=sum(map(abs,cur.values()))-abs(center)
        lo,hi=center-radius,center+radius
        if j:
            common=D**m*5**(m-2)
            limits=[common*(j*D-Y+t)**m for t in (-1,1)]
            T.append(enclose(lo,hi,3**(m-2),limits))
        else:
            common=D**(2*m)*B**m*5**(m-2)
            num=[1,1] if m%2==0 else [X-1,X+1]
            T.append((signed(lo*S,3**(m-2)*num[int(lo<0)],common),
                     -signed(-hi*S,3**(m-2)*num[int(hi>0)],common)))
    return T

blocks=((7,14,9),(15,23,16),(24,29,26),(30,35,32))
def high(T):
    r=9*S//1000
    for l,h,n in blocks:
        u=sum(max(abs(t) for t in T[k])**2*n**(h-k) for k in range(l,h+1))
        r+=1+isqrt(u*315*2719**n//(1000**(n+1)*n**h))
    return r
def ceil(n,d):
    return -((-n)//d)
def basis(l,b):
    # Bernstein coefficients of x^k on [l/b,(l+1)/b], degree 4.
    for i in range(5):
        u=[sum(F(comb(k,s)*comb(i,s)*l**(k-s),comb(4,s)*b**k)
               for s in range(min(k,i)+1))for k in range(5)]
        yield (F(-1,2),u[1]/3,F(1,8)-u[2]/4,u[3]/5-u[1]/6,
               -u[4]/6+u[2]/8-F(1,48),u[2]/18)
brows=list(v for l in range(8) for v in basis(l,8))
rows=[[(x.numerator,x.denominator) for x in row] for row in brows]
def low(T,H):
    # Error polynomial in r, degree six. All Bernstein coefficients must be negative.
    worst=-10*S
    for row in rows:
        a=[ceil(num*T[k+2][int(num>0)],den) for k,(num,den)in enumerate(row[:5])]
        u,v=row[5]
        a[4]+=ceil(u*max(0,T[6][1]),v)
        a[0]-=S
        a[2]-=3*S//10
        a[4]-=3*S//50
        a.extend([H,-(9*S//1000)])
        for i in range(7):
            v=sum(ceil(a[k]*comb(i,k),comb(6,k)) for k in range(i+1))
            worst=max(worst,v)

    return worst
def verify(j,Y,D,X=0,B=1,depth=0):
    T=chart(j,Y,D,X,B)
    ans=low(T,high(T))
    if ans<0:
        counts[j]+=1
        levels[j]=max(levels[j],depth)
        margins[j]=max(margins[j],ans)
        return
    if depth>=8:raise AssertionError((j,Y,D,X,B,ans))
    for t in (-1,1):
        if j:verify(j,2*Y+t,2*D,depth=depth+1)
        else:
            for v in (-1,1):verify(0,2*Y+t,2*D,2*X+v,2*B,depth+1)
counts,levels=Counter(),Counter()
margins={i:-10*S for i in range(18)}
def obstruction():
    p=F(3,4)
    for j in (61808,61809):
        d=F(j,100000)
        x=2*p-d
        assert 0<x<1
        lo=sum(x**k/fac(k) for k in range(12))
        hi=lo+2*x**12/fac(12)
        factor=(p*d+(p-d)**2/8)/(2*p**2)
        assert (hi*factor<1 if j==61808 else lo*factor>1)
    print('Obstruction crossing strictly between 0.61808 and 0.61809')

def main():
    if not __debug__:raise RuntimeError("Run without optimization.")
    obstruction()
    circle()
    two()
    for j in list(range(3,17))+[0]:
        D = 64 if j in (3,4) else 8
        for y in range(1-D,D,2):
            if j:verify(j,y,D)
            else:
                for x in range(1,16,2):verify(j,y,D,x,256)
        print(j or '17+',counts[j],levels[j],margins[j],flush=True)
    assert sum(counts.values())==382 and max(margins.values())==-398835
    print('Leaves',sum(counts.values()),'upper bound scaled by 10^9',max(margins.values()))
if __name__=='__main__':main()
