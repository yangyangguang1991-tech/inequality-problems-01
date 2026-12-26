"""Recompute examples in sections 336-342. No imports from the manuscript.
Python 3.9+, integers and fractions only.
"""
from fractions import Fraction as F
from math import gcd
from itertools import combinations,product
import json
if not __debug__:raise RuntimeError("Keep assertions enabled")
def walsh(a):
    if len(a)==1:return list(a)
    w=len(a)//2
    b=walsh(a[:w]);c=walsh(a[w:])
    return [x+s*y for s in (1,-1) for x,y in zip(b,c)]
def mixed(a):
    return str(F(sum(i**4 for i in walsh(a)),len(a)*sum(a)**4))
four=list(map(mixed,[[9,5,3,3,3,3,2,2],[9]+[6]*3+[5]*8+[2]*4,
    [8,6,6]+[3]*21+[1]*8]))
def cube(a):
    n=range(len(a))
    return str(F(sum(sum(a[z]*a[z^x]*a[z^y]*a[z^x^y] for z in n)**2 for x,y in product(n,repeat=2)),sum(i*i for i in a)**4))
def rank3q(q):
    raw=0
    for x,y in product(range(4),repeat=2):
        base=q*sum(3 not in (u,u^x,u^y,u^x^y) for u in range(4))
        for a,b,w in [(0,0,1),(0,1,q-1),(1,0,q-1),(1,1,q-1),(1,2,(q-1)*(q-2))]:
            if not w:continue
            h=[0,q*x+a,q*y+b,q*(x^y)+(a^b)]
            gain=sum(2**h.count(i)-1 for i in set(h) if max(i^j for j in h)<3*q)
            raw+=w*(base+gain)**2
    return raw,str(F(raw,(3*q+3)**4))
for q in [1,2,4,8,16,32,64,128,256,512,1024,2048]:
    r,v=rank3q(q)
    assert r==((((45*q+120)*q+196)*q+210)*q+149)
    if q<=8:assert v==cube([2]+[1]*(3*q-1)+[0]*q)
# Diagonal test at d=16. Directly count triples by the intermediate pair.
diag={}
for r in [12,13,14,15,16]:
    ne=nf=allsets=0
    m=r*r-r*(16-r)+(16-r)**2
    for missing in combinations(range(16),16-r):
        S=set(range(16))-set(missing)
        u=[sum((z^a) in S for z in S) for a in range(16)]
        T=[sum(u[x^a] for a in S) for x in range(16)]
        assert max(T)<=m
        ne+=max(T)==m
        nf+=all(T[x]==m for x in S)
        assert all(T[x]==m for x in S)==(not missing or
                all(i^j^k in missing for i,j,k in product(missing,repeat=3)))
        allsets+=1
    diag[r]=[allsets,ne,nf]
# Matrix entry arithmetic in Z[i]. A is the numerator in units of 1/50.
def mul(a,b):
    x,y=a;u,v=b
    return (x*u-y*v,x*v+y*u)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def scale(n,a):return (n*a[0],n*a[1])
def star(a):return (a[0],-a[1])
def psd(H):
    n=len(H)
    assert all(H[i][j]==star(H[j][i]) for i,j in product(range(n),repeat=2))
    a=[[H[i%n][j%n][0] if i//n==j//n else (1 if i>=n else -1)*H[i%n][j%n][1]
            for j in range(2*n)] for i in range(2*n)]
    while a:
        p=a[0][0]
        assert p>=0
        if p==0:
            assert not any(a[0]);a=[row[1:] for row in a[1:]];continue
        a=[[p*t-b[0]*u for t,u in zip(b[1:],a[0][1:])] for b in a[1:]]
        g=gcd(*(abs(v) for row in a for v in row)) or 1
        a=[[u//g for u in row] for row in a]
phases=[(1,0),(0,1),(-1,0),(0,-1)]
def check(k,signs):
    d=8;n=range(d);A=[[(0,0)]*d for i in n]
    for i,l in enumerate([2,2,2,k]):
        A[i][i]=(9*l,0);A[i+4][i+4]=(16*l,0)
        A[i][i+4]=scale(12*l,phases[signs[i]])
        A[i+4][i]=star(A[i][i+4])
    def rem(X,cap):return [[add((cap*(i==j),0),scale(-1,X[i][j])) for j in n] for i in n]
    psd(A);psd(rem(A,50))
    N=sum(A[i][i][0] for i in n);Q=4*50-N
    assert 150<=N<=200
    K=[[(0,0)]*d for i in n]
    for h,b in product(n,repeat=2):
        s=(0,0)
        for u in n:
            e=(bin(h&b).count('1')+2*bin(b&u).count('1'))%4
            s=add(s,mul(A[u][u^h],phases[e]))
        assert s[1]==0
        for u in n:
            e=(bin(h&b).count('1')+2*bin(b&u).count('1'))%4
            K[u^h][u]=add(K[u^h][u],scale(s[0]**3,phases[e]))
    for x,y in product(n,repeat=2):
        h=x^y;s=(0,0)
        for i,j in product(n,repeat=2):
            v=x^i^j
            s=add(s,mul(mul(A[i][i^h],A[j][j^h]),A[v][v^h]))
        assert scale(d,s)==K[y][x]
    psd(K);psd(rem(K,d*50*(N*N-N*Q+Q*Q)))
matrices=0
for k in range(3):
    for row in product(range(4),repeat=2):
        check(k,[0,1,*row]);matrices+=1
# OR closure of pairs of scalar even-parity words with a common offset.
b=[i for i in range(16) if bin(i).count('1')%2==0]
M={0}
for i in b:
    for j in (i,15-i):M.update([z|i|(j<<4) for z in M])
marks=[[0]*5 for _ in range(3)]
def pc(x):return bin(x).count('1')
for z in M:
    a=z&1;c=(z>>4)&1
    if a>c:continue
    u=z&14;v=(z>>4)&14
    s=max(pc((i^j)&(u|v))+pc(i&j&u)+pc(i&j&v) for i,j in product((6,10,12),repeat=2))
    marks[a+c][s]+=1
print(json.dumps(dict(mixed=four,rank1536=rank3q(512)[1],testedPowers=12,marks=marks,
    diagonal=diag,matrices=matrices,rank32=cube([202]*3+[201]*21+[1]*8)),indent=2))
