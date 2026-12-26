# SPDX-License-Identifier: MIT
"""Central indices from three onward at deficits from 3/5 to 31/50.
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
    N=128
    nodes=[(cos(lo*i/N,11),cos(hi*i/N,10)) for i in range(N+1)]
    nodes[-1]=(F(-1),F(-1))
    # Truncate the argument down, then take the reciprocal Taylor bound up.
    D=10**7
    nodes=[(F(a*D//1,D),F(-(-b*D//1),D))for a,b in nodes]
    maxima=[]
    for h in range(N):
        row=0
        for i in range(N):
            pos=max(0,nodes[i+1][1]+F(h,N))
            neg=max(0,-nodes[i][0]-F(h+1,N))
            v=min(F(27,4),F(18)*pos*pos/(1+F(8*(h+1),3*N)*pos)+18*neg*neg)
            v=F(v*D//1,D)
            row+=upper(F(1)/sum(F(v)**i/fac(i) for i in range(9)))
        maxima.append(row)
    assert max(maxima)<283*N*S//1000
    print('Circle bound, scaled by 128 times 10^9:',max(maxima))
    assert sum(F(1,fac(i)) for i in range(10))+F(2,fac(10)) < F(2719,1000)
    assert F(50,49)*F(31,50)<F(797,1000)**2
    assert F(283,1000)*F(33,10)**2*49*F(31,50)**47 < (F(1,1000)*(1-F(797,1000)))**2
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
    for k in range(1,48):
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
            common=D**m*50**(m-2)
            limits=[common*(j*D-Y+t)**m for t in (-1,1)]
            T.append(enclose(lo,hi,31**(m-2),limits))
        else:
            common=D**(2*m)*B**m*50**(m-2)
            num=[1,1] if m%2==0 else [X-1,X+1]
            T.append((signed(lo*S,31**(m-2)*num[int(lo<0)],common),
                     -signed(-hi*S,31**(m-2)*num[int(hi>0)],common)))
    return T

blocks=((7,14,9),(15,24,16),(25,35,26),(36,48,40))
def high(T):
    r=S//1000
    for l,h,n in blocks:
        u=sum(max(abs(t) for t in T[k])**2*n**(h-k) for k in range(l,h+1))
        r+=1+isqrt(u*283*2719**n//(1000**(n+1)*n**h))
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
def low(T,H,tilt):
    # Error polynomial in r, degree six. All Bernstein coefficients must be negative.
    worst=-10*S
    for row in rows:
        a=[ceil(num*T[k+2][int(num>0)],den) for k,(num,den)in enumerate(row[:5])]
        u,v=row[5]
        a[4]+=ceil(u*max(0,T[6][1]),v)
        a[0]-=S
        if tilt:
            # The second Bernstein multiplier is Z/3.
            i,j=row[1]
            a[0]+=ceil(3*S*(6*i-j),100*j)
        a[2]-=31*S//100
        a[4]-=31**2*S//(6*50**2)
        a.extend([H,-(31**3*S//(24*50**3))])
        for i in range(7):
            v=sum(ceil(a[k]*comb(i,k),comb(6,k)) for k in range(i+1))
            worst=max(worst,v)

    return worst
def verify(j,Y,D,X=0,B=1,depth=0):
    T=chart(j,Y,D,X,B)
    ans=low(T,high(T),j==3 and (Y-1)*4>=3*D)
    if ans<0:
        accepted.append((j,Y,D,X,B,T))
        counts[j]+=1
        levels[j]=max(levels[j],depth)
        margins[j]=max(margins[j],ans)
        return
    if depth>=13:raise AssertionError((j,Y,D,X,B,ans))
    for t in (-1,1):
        if j:verify(j,2*Y+t,2*D,depth=depth+1)
        else:
            for v in (-1,1):verify(0,2*Y+t,2*D,2*X+v,2*B,depth+1)
counts,levels=Counter(),Counter()
margins={i:-10*S for i in range(18)}
def explicit_coefficients():
    # An independent calculation from falling factorials, without either
    # Charlier recurrence. Index (i,h) stands for y^i x^h.
    high_polys=[{},{}]
    for m in range(2,49):
        result=Counter()
        prod={(0,0):1}
        for j in range(m+1):
            factor=comb(m,j)*(-1)**(m-j)
            nxt=Counter()
            for (i,h),v in prod.items():
                result[i,h]+=v*factor
                nxt[i,h]+=v
                nxt[i+1,h+1]+=v
                nxt[i,h+1]-=j*v
            prod=nxt
        assert all(h>=(m+1)//2 for (i,h),v in result.items() if v)
        high_polys.append({(i,h-(m+1)//2):v for (i,h),v in result.items() if v})


    def ball(p,m,Y,D,X,B):
        # Translate the x variable before translating y.
        tmp=Counter()
        for (i,h),coef in p.items():
            k=coef*D**(m-i)*B**(m//2-h)
            for b in range(h+1):
                tmp[i,b]+=k*comb(h,b)*X**(h-b)
        out=Counter()
        for (i,b),coef in tmp.items():
            for a in range(i+1):
                out[a,b]+=coef*comb(i,a)*Y**(i-a)
        c=out[0,0]
        radius=sum(abs(v) for ind,v in out.items() if ind!=(0,0))
        return c-radius,c+radius
    def floor_root(a,b,d):
        value=F(a*a*b,d)
        q=isqrt(value.numerator//value.denominator)
        if a<0:q=-q-int(q*q<value)
        if a>=0:assert q>=0 and q*q<=value<(q+1)**2
        elif b:assert q<0 and (q+1)**2<value<=q*q
        return q
    count=0
    for j,Y,D,X,B,intervals in accepted:
        for m in range(2,49):
            if j:
                vals=[0]*(m+1)
                for h in range(min(j,m)+1):
                    t=comb(m,h)*fac(j)//fac(j-h)*D**h
                    for i in range(m-h+1):
                        vals[i]+=t*comb(m-h,i)*(Y-j*D)**(m-h-i)
                c=vals[0]
                radius=sum(map(abs,vals[1:]))
                lo,hi=c-radius,c+radius
                scales=[(31**(m-2),50**(m-2)*D**m*(D*j-Y+o)**m) for o in (-1,1)]
            else:
                lo,hi=ball(high_polys[m],m,Y,D,X,B)
                scales=[((X+o)**(m%2)*31**(m-2),50**(m-2)*D**(2*m)*B**m) for o in (-1,1)]
            left=min(floor_root(S*lo,b,t) for b,t in scales)
            right=max(-floor_root(-S*hi,b,t) for b,t in scales)
            assert (left,right)==intervals[m],(j,Y,X,m)
            count+=1
    assert count==792*47
    print('Falling-factorial enclosures verified:',count,flush=True)

accepted=[]
def main():
    if not __debug__:raise RuntimeError("Run without optimization.")
    circle()
    for j in list(range(3,17))+[0]:
        D = 64 if j in (3,4) else 8
        for y in range(1-D,D,2):
            if j:verify(j,y,D)
            else:
                for x in range(1,16,2):verify(j,y,D,x,256)
        print(j or '17+',counts[j],levels[j],margins[j],flush=True)
    assert sum(counts.values())==792 and max(margins.values())==-19692
    explicit_coefficients()
    print('Leaves',sum(counts.values()),'upper bound scaled by 10^9',max(margins.values()))
if __name__=='__main__':main()
