"""Independent checks for the stated comparison, Python 3.9+, standard library.
Rational interpolation from interior values. Does not read the paper or run AI1/AI2.
"""
from fractions import Fraction as F
from math import comb
from itertools import product,combinations
import json
if not __debug__:raise RuntimeError("Use Python without -O")
def grid(n):return [F(i+1,n+2) for i in range(n+1)]
def bern(n,x):return [comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)]
def inv(n):
    a=[bern(n,x)+[F(i==j) for j in range(n+1)] for i,x in enumerate(grid(n))]
    for i in range(n+1):
        f=a[i][i];a[i]=[y/f for y in a[i]]
        for j in range(n+1):
            if i==j:continue
            k=a[j][i];a[j]=[y-k*x for x,y in zip(a[i],a[j])]
    return [line[n+1:] for line in a]
def mat(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def trans(m):return list(zip(*m))
inverses={n:inv(n) for n in (0,12,10)}
checks=[]
def verify(name,fun,tlim,wlim=(0,0)):
    a,b=map(F,tlim);c,d=map(F,wlim)
    n=12 if a!=b else 0;m=10 if c!=d else 0
    h=lambda x,y:fun(a+(b-a)*x,c+(d-c)*y)
    y=[[h(x,z) for z in grid(m)] for x in grid(n)]
    coeff=mat(mat(inverses[n],y),trans(inverses[m]))
    v=min(map(min,coeff));assert v>0,(name,v)
    x,z=F(11,19),F(17,29)
    assert mat(mat([bern(n,x)],coeff),trans([bern(m,z)]))[0][0]==h(x,z)
    checks.append((name,(m+1)*(n+1),str(v)))
def f(i):return F(str(i))
def test(a,b,g,cat='one'):
    verify(cat,lambda x,y:g(x),(f(a),f(b)))
s=F(3,4)
def bound(x,C,L,flip,index):
    d=F(4,3)-x
    m0=d*d+L
    m=[L+F(1,9),L+d*d/2,flip][index//2]
    out=s*C*C
    first=m0 if index%2 else 0
    return out+s*first*first+m*(1-s*(C+first))
def threshold(z,E,C,a,b=s):
    return (z-a)*(1-a)-(E+a*(a/b-2*C))
for k in (5,6):
    def matrix(a,j):
        H=F(4,3);q=F(1,3)+a*a
        main=H**3-k*H**2*q+comb(k,2)*H*q*q-(7 if k==5 else 13)*q**3
        u,v,w=([6*a**4+23*a**6,4*a**3+2*a**4+12*a**5+47*a**6,
                a**2+14*a**4+125*a**6] if k==5 else
               [6*a**4+44*a**6,4*a**3+18*a**5+81*a**6,13*a**4+205*a**6])
        T=F(17,27) if k==5 else F(5,9)
        return ((T-main-u)/a**2,T-w,((T-main-u)*(T-w)-v*v)/a**2)[j]
    for j in range(3):test(0,'.265',lambda a:matrix(a,j),'local')
for a,b,l,v in [('.07','.09','.5','.535'),('.09','.10','.5','.515'),('.10','.147','.4','.535'),
                ('.147','.185','.375','.535'),('.185','.27','.27','.515'),('.27','.31','.15','.515'),
                ('.31','.37',0,'.515'),('.37','.5',0,'.515')]:
    for corner,j in product(range(2),range(1 if a=='.37' else 6)):
        def moment(t):
            x=1-t;r=min(t,f('.147'))
            C=x*x+corner*r*t
            e=C*C+2*x*r*(1-C)
            whole=s*e+(1-s*C)/2
            central=C if a=='.37' else bound(x,C,t*r,2*x*r,j)
            weight=4*x*t if f(b)<=f('.147') else F(1,2)
            return f(v)-(central+2*f(l)*(central-C)+f(l)**2*(1/s-C)+weight*(whole-central))
        test(a,b,moment,'V')
for a,b,z in [('.07','.09','.578'),('.09','.10','.584'),('.10','.147','.578'),
              ('.147','.185','.578'),('.185','.305','.584'),('.305','.5','.584')]:
    for corner,j,m in product(range(2),range(1 if a=='.305' else 6),range(2 if a=='.07' else 1)):
        def single(t):
            x=1-t;r=min(t,f('.147'));C=x*x+t*r*corner
            if a=='.305':return f(z)-s*(C*C+2*x*r*(1-C))-(1-s*C)/2
            U=bound(x,C,t*r,2*x*r,j)
            h=4*t*x if f(b)<=f('.147') else F(1,2)
            if a=='.07':
                return f(z)-U+(F(2,3)-4*t)**2*(1/s-x*m)-h*h*(1-x*m)
            return threshold(f(z),U,C,h*h)
        test(a,b,single,'Z')
for i,j in product([0,1],repeat=2):
    def twice(t):
        x=1-t;r=f('.147');C=x*x+i*t*r
        m=[2*x*r,(F(2,3)-x)**2+t*r][j]
        return threshold(F(5,9),2*s*(C*C+m*(1/(2*s)-C)),C,F(1,4),2*s)
    test(F(1,3),F(1,2),twice,'double')
for low,high,y in [('.67','.08','.595'),('.68','.06','.587'),('.675','.10','.591'),
                   ('.684','.12','.589'),('.695','.14','.5905')]:
    for i,j in product(range(2),range(6)):
        def extension(t,c):
            x=(1+c)/2-t;L=(1-c)**2/4+t*t
            C=x*x+i*L
            return threshold(f(y),bound(x,C,L,(1-c)*x,j),C,(1-c*c)**2)
        verify('extend',extension,(0,f(high)),(f(low),f('.708')))
B=s/2
def energy(t,m):
    j=1-2*t;c=f(m)
    return c*c+B*((1-c*c)+j*j*(j*j-c*c))/2
def base(t,h):
    j=1-2*t
    return h+B*(1-h+j*j*(j-h))/2
for low,hi,b,g,Q in [(0,'.04','.5','.744',f('.67')**2),(0,'.04','.5','.751',F(1,2)),
                    ('.04','.06','.5','.740',F(1,2)),('.06','.08','.55','.75',F(1,2)),
                    ('.08','.10','.601','.761',F(1,2))]:
    def small(t):
        H=(F(5,3)+4*t)/3
        L=F(4,3)+2*t if not low else 2*f('.708')
        return [f(b)**2-4*t*(1-t),H-f(b),f(g)-base(t,H),f(g)-base(t,f(b))-B*Q*(L-2*f(b))]
    for i in range(4):test(low,hi,lambda t:small(t)[i],'small')
for lo,hi,z,g,h in [('.04','.06','.6','.74','.085'),('.06','.08','.595','.75','.065')]:
    test(lo,hi,lambda t:f(z)-energy(t,'.67')-f(h)**2/B+2*f(h)*(1-t)**2-(2-f(h))*f(h)*f(g))
for lo,hi,z,c in [('.08','.10','.591','.675'),('.10','.12','.589','.684'),('.12','.14','.5905','.695')]:
    test(lo,hi,lambda t:f(z)-energy(t,c))
for low,hi in [('.14','.147'),('.147','.5')]:
    for corner in range(2):
        def far(t):
            x=1-t;r=min(t,f('.147'));C=x*x+corner*r*t
            return f('.7665')-(1-B*C)*f('.70711')-B*((C*C+2*x*r*(1-C))*F(11,20)+C*F(5,11))
        test(low,hi,far)
assert len(checks)==259

# A direct XOR sum on integer arrays. Independent of the Walsh transform.
def tri(a,unit,last):
    scale=3000000
    q=[int(x*scale) for x in a]
    s=unit*8*scale//3
    cap=int(last*scale)
    while sum(q)<s:q.append(min(cap,s-sum(q)))
    return str(F(sum(x*y*q[i^j] for i,x in enumerate(q) for j,y in enumerate(q) if (i^j)<len(q)),s*s*scale))
tops={}
for c,b in [(670,625),(680,625),(708,625),(670,670),(680,680)]:
    tops[str((c,b))]=tri([F(1)]+[min(F(1,2),F(c,1000)**2)]*2,1,F(b,1000)**2)
tails={str(p):tri([F(1)]*p,256,F(1,2)) for p in [217,199,181,164,148,133]}
points=set(range(8))
def m(w,k):
    return {3:1-w+w*w,5:w+(1-w)**3,6:1-3*w*(1-w)**2,7:1-4*w+10*w*w-6*w**3}[k]
from functools import lru_cache
scalar=[tuple((bin(i&v).count('1')+b)%2 for v in range(8)) for i in range(8) for b in range(2)]
@lru_cache(None)
def direct(d,A):
    if d==1:return 1
    h=d//2
    total=0
    for y in scalar:
        if all(A[i]>h for i in range(8) if y[i]):
            total+=direct(h,tuple(a-h if b else min(a,h) for a,b in zip(A,y)))
    return total
def greedy(A):
    S={0};n=1
    for i in sorted(points,key=A.__getitem__):
        if 8+i not in S:
            S.update([j^(8+i) for j in S]);n*=A[i]
    assert len(S)==16
    return S,n
def formula(d,A):
    n=greedy(A)[1]
    exc=[a for a in A if a&(a-1)]
    if not exc:return n
    r=max(exc);D=1<<r.bit_length();q=D-r;w=F(q,r)
    small=[i for i,v in enumerate(A) if v<r]
    assert not small or max(A[i] for i in small)<=q
    if len(small)>=3:
        B=tuple(v if v<r else d for v in A)
        u=formula(d,B)
        a,b,c=small[:3];plane={a,b,c,a^b^c}
        if set(small)<=plane:return F(u*min(A[i] for i in points-plane),d)
        return u
    if len(small)==2:
        h=small[0]^small[1]
        occupied={min(i,i^h) for i,a in enumerate(A) if a==r}
        return n*(m(w,3) if len(occupied)==3 else 1)
    S=[i for i,v in enumerate(A) if v<=r]
    if len(S)<=3:return n
    if len(S)==4 and S[0]^S[1]^S[2]^S[3]:return n
    return n*m(w,3 if len(S)<=5 else len(S)-1)

def sample(a):
    n=len(a)
    def walsh(u):
        if len(u)==1:return u
        r=walsh(u[::2]);s=walsh(u[1::2])
        return [i+y*j for i,j in zip(r,s) for y in (1,-1)]
    total=sum(z**4 for x in range(n) for z in walsh([a[y]*a[x^y] for y in range(n)]))
    norm=sum(x*x for x in a)
    weights={i:a[i-1]-(a[i] if i<n else 0) for i in range(1,n+1) if i==n or a[i-1]>a[i]}
    vals=[i for i,k in weights.items() if k]
    raw=hits=0;groups={}
    for row in product(vals,repeat=8):
        num=direct(n,row)
        assert formula(n,row)==num
        term=num
        for i in row:term*=weights[i]
        raw+=term
        flags=[]
        for r in vals:
            if r&(r-1)==0 or r==min(vals):continue
            big=tuple((i,j) for i,j in enumerate(row) if j>r)
            small=[j for j in row if j<r]
            if len(big)>1 or len(small)>2:continue
            flags.append(r)
            key=(r,big)
            if key not in groups:groups[key]=[0]*3
            groups[key][len(small)]+=1
            hits+=1
            check=F(5,9)*r**4
            if small:check=check*small[0]/r
            if len(small)==2:check=check*small[1]*7/(r*5)
            assert num==check
        assert len(flags)<=1
    for (r,big),lst in groups.items():
        b=sum(j<r for j in vals)
        assert lst==[comb(8-len(big),i)*b**i for i in range(3)]
    assert total==raw*n
    direct.cache_clear()
    return [[sum(a),norm,str(F(raw,norm**4))],[len(vals)**8,len(groups),hits]]
runs=[sample(a) for a in [[8,5]+[3]*4+[1]*2,[7,5,5]+[2]*9+[1]*4,[19,7,7]+[4]*9+[1]*36+[0]*16]]
print(json.dumps(dict(conditions=len(checks),coefficients=sum(t[1] for t in checks),
  least=str(min(F(t[2]) for t in checks)),tops=tops,tails=tails,examples=[r[0] for r in runs],
  counts=[r[1] for r in runs]),indent=2))
