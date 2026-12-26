# SPDX-License-Identifier: MIT
"""Central indices from three onward at deficits from 7/10 to 71/100.
Run with Python 3.11 or later, with assertions enabled.
"""
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt
from collections import Counter

S = 10**9
nz=24
angles=384
sub=24
from functools import lru_cache
def local_profiles():
    def atan(x,k):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(k))
    a,b=F(1,5),F(1,239)
    L,U=F(314159,100000),F(314160,100000)
    assert L < 16*atan(a,8)-4*atan(b,9) < 16*atan(a,9)-4*atan(b,8) < U
    def cos(x,k):
        return sum((-1)**i*x**(2*i)/fac(2*i) for i in range(k))
    N=angles
    nodes=[(upper(cos(i*L/N,11)),-upper(-cos(i*U/N,10))) for i in range(N)]
    assert U*(N-1)/N<L
    nodes.append((-S,-S))
    assert F(61,60)*F(71,100)<F(850,1000)**2
    assert F(283,1000)*F(33,10)**2*61*F(71,100)**59<(F(40,10000)*(1-F(850,1000)))**2
    table={}
    for n in (9,17,30):
        P=nz*sub
        def shift(i):
            return isqrt(n*S*S*i*i//(4*P*P))
        values=[]
        for i in range(P):
            l=shift(i)
            h=shift(i+1)+1
            tot=0
            for k in range(N):
                x=max(0,l+nodes[k+1][1])
                y=max(0,-h-nodes[k][0])
                v=6*n*S*x*x//(3*S*S+8*h*x) + 2*n*y*y*(3*S*S+8*l*y)//(3*S**3)
                w=term=S
                for j in range(1,11):
                    term=term*v//(j*S)
                    w+=term
                tot+=(S*S+w-1)//w
            values.append(tot)
        table[n]=[F(max(values[i:i+sub]),S*N)for i in range(0,P,sub)]
        print('Radius squared',n,'maximum in billionths',upper(max(table[n])),flush=True)
    return table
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
    for k in range(1,60):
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
            common=D**m*100**(m-2)
            limits=[common*(j*D-Y+t)**m for t in (-1,1)]
            T.append(enclose(lo,hi,71**(m-2),limits))
        else:
            common=D**(2*m)*B**m*100**(m-2)
            num=[1,1] if m%2==0 else [X-1,X+1]
            T.append((signed(lo*S,71**(m-2)*num[int(lo<0)],common),
                     -signed(-hi*S,71**(m-2)*num[int(hi>0)],common)))
    return T

# The comparator at p=4/5, underestimated by a chord in d.
lo,hi=F(7,10),F(71,100)
r0=F(99,100)
assert r0**2*hi<=lo
E=sum(F(8,5)**k/fac(k) for k in range(18))
def comp(d):
    return (E*((d+F(1,5))**2-F(25,32)*d*d)-1)/d
slope=(comp(hi)-comp(lo))/(hi-lo)
inter=comp(lo)-lo*slope
def bern(a,b,n,i,k):
    return sum(F(comb(i,j)*comb(k,j),comb(n,j))*a**(k-j)*(b-a)**j for j in range(min(i,k)+1))
r=[[bern(r0,F(1),5,i,k) for k in range(6)]for i in range(6)]
def floor(x):return x.numerator//x.denominator
def rat(x):return (x.numerator,x.denominator)
def ceil(n,d):return -((-n)//d)
def matrix_line(t):
    return [(q.numerator,q.denominator,int(q>0)) for q in t]
def moment(z):
    return [-F(1,2),z[1]/3,F(1,8)-z[2]/4,z[3]/5-z[1]/6,
        -z[4]/6+z[2]/8-F(1,48),z[2]/18]
def energy(z,f,n):
    u,w4,v=moment(z)[1:4]
    w=moment(z)[4]+(F(6,5)*z[1]-F(9,25))/18
    a,b=[(0,0),(-40,10),(-50,15),(-55,20),(-60,23),(-60,26)][f]
    a,b=F(a,1000),F(b,1000)
    return (1+F(n*n,4)+n**3*(F(2,5)*u-F(1,25))+n**4*(F(3,50)*w4-F(9,10000))+
            n**5*(2*a*v-a*a)+n**6*(2*b*w-b*b))
profiles=[(990,9,1),(880,119,1),(800,190,10)]
def mass(n):return F(283,1000)*F(2719,1000)**n
scale=10**90
def weights(ps):
    return [1+floor(scale/sum(F(a,1000)*n**k/mass(n) for n,a in zip([9,17,30],ps)))for k in range(7,61)]
W=[weights(ps) for ps in profiles]
def high(T,idx):
    return 1+isqrt(sum(max(abs(a),abs(b))**2*w for (a,b),w in zip(T[7:],W[idx]))//scale)
# Form the two Bernstein bases independently. Each term rounds up in units of 1/S.

grid=[([bern(F(j,nz),F(j+1,nz),4,i,k)for k in range(5)])for j in range(nz)for i in range(5)]
cuts=[matrix_line(moment(z))for z in grid]
zz=[rat(z[1])for z in grid]
# First round the signed T_k times the r multiplier outwards.
rr=[[rat(q)for q in row]for row in r]
base=[upper(F(40,10000)*row[5]-inter-slope*hi*row[2])for row in r]
profile=local_profiles()
def tangent(ps,z,f,i):
    q=F(17,20)
    u=sum(F(w,1000)*(profile[n][i//5]*F(1000,283)-energy(z,f,n)/mass(n))for w,n in zip(ps,[9,17,30]))
    return max(0,(q+u/q)/2)
HH=[[[rat(tangent(ps,z,f,i))for i,z in enumerate(grid)]for f in range(6)]for ps in profiles]
# Allowed positive multipliers of E[Z]-sqrt(lo/lambda).
tilts=(0,10,25,45,75,100,150)
from functools import lru_cache
@lru_cache(None)
def choices(idx,lower):
    return [[ceil(t*(i*S-lower*j),100*j)for i,j in zz]for t in tilts[:1 if idx==2 and lower==0 else 7]]
def low(T,idx,lower,nt):
    H=high(T,idx)
    coef=[]
    for row,v in zip(rr,base):
        T2=[(a*x//y,ceil(b*x,y)) for (a,b),(x,y) in zip(T[2:7],row)]
        T2.append((0,max(0,T2[-1][1])))
        coef.append([v+sum(ceil(q*T2[k][s],b)for k,(q,b,s) in enumerate(line))for line in cuts])
    upper_h=[ceil(H*i,j)for i,j in [row[5]for row in rr]]
    best=10*S
    for f in [3,4,2,0,5,1]:
        c=[max(col[t]+ceil(upper_h[t]*a,b)for t in range(6))
            for col,(a,b) in zip(zip(*coef),HH[idx][f])]
        for tilt in choices(idx,lower):
            ans=max(x+y for x,y in zip(c[:nt],tilt[:nt]))
            if ans<0:return ans
            best=min(best,ans)
    return best
def verify(j,Y,D,X=0,B=1,depth=0):
    T=chart(j,Y,D,X,B)
    lower=isqrt(S*S*7*D//(10*(j*D-Y+1)))if j else 0
    idx=0 if j==3 else 1 if j==4 else 2
    nt=5*(1+isqrt((nz*nz*10*D)//(7*(j*D-Y-1)))) if j else 5*(1+isqrt(nz*nz*10//112))
    ans=low(T,idx,lower,nt)
    if ans<0:
        accepted.append((j,Y,D,X,B,T))
        counts[j]+=1
        levels[j]=max(levels[j],depth)
        margins[j]=max(margins[j],ans)
        return
    if depth>=12:raise AssertionError((j,Y,D,X,B,ans))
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
    for m in range(2,61):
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
        for m in range(2,61):
            if j:
                vals=[0]*(m+1)
                for h in range(min(j,m)+1):
                    t=comb(m,h)*fac(j)//fac(j-h)*D**h
                    for i in range(m-h+1):
                        vals[i]+=t*comb(m-h,i)*(Y-j*D)**(m-h-i)
                c=vals[0]
                radius=sum(map(abs,vals[1:]))
                lo,hi=c-radius,c+radius
                scales=[(71**(m-2),100**(m-2)*D**m*(D*j-Y+o)**m) for o in (-1,1)]
            else:
                lo,hi=ball(high_polys[m],m,Y,D,X,B)
                scales=[((X+o)**(m%2)*71**(m-2),100**(m-2)*D**(2*m)*B**m) for o in (-1,1)]
            left=min(floor_root(S*lo,b,t) for b,t in scales)
            right=max(-floor_root(-S*hi,b,t) for b,t in scales)
            assert (left,right)==intervals[m],(j,Y,X,m)
            count+=1
    assert count==len(accepted)*59
    print('Falling-factorial enclosures verified:',count,flush=True)

accepted=[]
def main():
    if not __debug__:raise RuntimeError("Run without optimization.")
    assert E<5
    for j in list(range(3,17))+[0]:
        D = 64 if j in (3,4) else 8
        for y in range(1-D,D,2):
            if j:verify(j,y,D)
            else:
                for x in range(1,16,2):verify(j,y,D,x,256)
        print(j or '17+',counts[j],levels[j],margins[j],flush=True)
    assert max(margins.values())<0
    explicit_coefficients()
    print('Leaves',sum(counts.values()),'upper bound scaled by 10^9',max(margins.values()))
if __name__=='__main__':main()
