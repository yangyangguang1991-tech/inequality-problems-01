"""Independent checks for sections 311-320, Python 3.9+, standard library.
Rational interpolation from interior values. Does not read the paper or run AF1/AF2.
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
inverses={n:inv(n) for n in (0,6,10)}
checks=[]
def verify(name,fun,tlim,wlim=(0,0)):
    a,b=map(F,tlim);c,d=map(F,wlim)
    n=6 if a!=b else 0;m=10 if c!=d else 0
    h=lambda x,y:fun(a+(b-a)*x,c+(d-c)*y)
    y=[[h(x,z) for z in grid(m)] for x in grid(n)]
    coeff=mat(mat(inverses[n],y),trans(inverses[m]))
    v=min(map(min,coeff));assert v>0,(name,v)
    x,z=F(11,19),F(17,29)
    assert mat(mat([bern(n,x)],coeff),trans([bern(m,z)]))[0][0]==h(x,z)
    checks.append((name,(m+1)*(n+1),str(v)))
e=F(147,1000);half=F(1,2);p=F(1,25);third=F(1,3)
def g(w,z):
    b=1+w
    return b**4-7*b**3*z+21*b*b*z*z-28*b*z**3+13*z**4
def targets(w):
    # From the overlap counts, including all nontrivial quotient shifts.
    e0=1-w+w*w
    v0=w+(1-w)**3
    y=(w+(1-w)**4+(8-7*w)*w**3)/(1+w)
    b=g(w,w)
    assert (1+w)*b==w+w**4+(1-w)**3+4*(1-w)*w**3
    return e0,v0,y,b
for bound,end in [(F(3,4),F(1,7)),(F(4,5),F(1,15))]:
    def test(t,w):
        _,_,y,b=targets(w)
        return (1+w)**2*(b*b-bound*y)
    verify('threshold',test,(0,0),(0,end))
verify('loss',lambda t,w:(g(w,w)-g(w,w+t))/t-F(9,5),(0,p),(0,third))
verify('max',lambda t,w:(w+2*t)**2-4*t*(1-t),(0,p),(third,third))
assert F(6,5)*(21*p+105*p**2+129*p**2/5)+p**2*(7+29*F(1,5))**2<F(9,5)
for domain,end in [((third,third),p),((0,F(1,7)),F(1,10))]:
    for j in range(1+(end!=p)):
        def near(t,w,key):
            ee,vv,y,b=targets(w)
            x=1-t
            cap=[(w+2*t)**2,w*w+4*x*t][j]
            s=1/(1+w);ell=1-w-4*t
            val=s*(1+(1-2*t)**4)/2+cap*(1-s*x*x)
            v=(1+ell)*val-ell*x*x
            return [(1+w)*(ee-val)/t,(1+w)*(vv-v)/t,(1+w)**2*(b*b-y*v)][key]
        for key in range(2+(end!=p)):
            verify('near'+str(key),lambda t,w:near(t,w,key),(p if key==2 else 0,end),domain)
for high in [0,1]:
    def large(t,w):
        x=1-t;c=x*x+high*e*t
        return F(1,8)+c/2-c*c-2*e*x*(1-c)
    verify('large',large,(F(3,7),half))
def outer(B,interval,typ,judge,u=None,trivial=False):
    for bnd,branch in product(range(2),range(2 if typ==1 else 1)):
        def values(t):
            x=1-t;r=t if typ==1 else e
            c=x*x+bnd*t*r
            f=4*x*t if typ==1 else half
            cap=(1/B+2*t-1)**2 if branch else f
            j=(1+(1-2*t)**4)/2 if typ==1 else c*c+2*e*x*(1-c)
            return x,c,r,f,B*j+(1-B*c)*cap
        verify('outerE',lambda t,w:judge-values(t)[-1],interval)
        if u is None:continue
        for j in range(1 if trivial else 2):
            def test(t,w):
                x,c,r,f,es=values(t)
                M=[2*x*r,(1/B-x)**2+t*r][j]
                ec=c if trivial else B*c*c+M*(1-B*c)
                v=ec+2*u*(ec-c)+u*u*(1/B-c)+f*(es-ec)
                return F(5,9)-v
            verify('outerV',test,interval)
for B,interval,ty,u,flag in [(F(3,4),(p,e),1,half,False),(F(3,4),(e,F(1,4)),2,F(1,4),False),
                             (F(3,4),(F(1,4),third),2,F(1,10),False),(F(3,4),(third,half),2,F(0),True),
                             (F(3,2),(third,half),2,third,False)]:
    outer(B,interval,ty,F(7,9),u,flag)
for s in [F(7,8),F(15,16),F(1)]:
    for interval,ty in [((F(1,10),e),1),((e,half),2)]:
        outer(s,interval,ty,F(3,4) if s==F(7,8) else F(4,5))
assert len(checks)==66
def walsh(v):
    if len(v)==1:return list(v)
    a,b=walsh(v[::2]),walsh(v[1::2])
    return [x+s*y for x,y in zip(a,b) for s in (1,-1)]
arr=[]
for count,cap in [(32,41209),(31,42436),(30,43681),(29,44944),(28,45000),(16,45000)]:
    left=7680000
    v=[]
    for i in range(256):
        v.append(min(left,90000 if i<count else 45000 if i<96 else cap))
        left-=v[-1]
    assert left==0
    est=F(sum(a**3 for a in walsh(v)),90000*len(v)*sum(v)**2)
    assert est<F(554984,10**6)<F(5,9)
    arr.append(str(est))
def affine(d):
    for a,b,c,h in product(range(d),repeat=4):
        yield (a,a^b,a^c,a^b^c,a^h,a^b^h,a^c^h,a^b^c^h)
def asrank(S):
    if not S:return 0
    A={x^min(S) for x in S}
    while len(A)<len({x^y for x in A for y in A}):A={x^y for x in A for y in A}
    return len(A).bit_length()
sets=[set(),set()]
for f in affine(8):sets[bool(f[0])].add(frozenset(i for i in range(1,8) if f[i]))
assert len(sets[0])==16 and len(sets[1])==36
assert [sum(len(a|b)==j for a in sets[0] for b in sets[0]) for j in [0,4,6,7]]==[1,21,105,129]
assert [sum(asrank(a)==j for a in sets[1]) for j in [3,4]]==[7,29]
assert sum(asrank(set(S))==3 for S in combinations(range(1,8),4))==7
examples=[]
for a in [[5]*7+[3]+[1]*8,[7]*6+[4]*2+[2]*8+[1]*16,[7]*6+[4]*10+[1]*16]:
    n=len(a);mass=sum(x*x for x in a)
    q=sum(x**4 for i in range(n) for x in walsh([a[j]*a[i^j] for j in range(n)]))
    direct=sum(a[b]*a[c]*a[d]*a[h]*a[i]*a[j]*a[k]*a[l] for b,c,d,h,i,j,k,l in affine(n))
    assert q==direct*n
    examples.append(str(F(direct,mass**4)))
assert examples==['947477/1179648','706940701/1222830961','2058849181/3049800625']
# Gaussian integer direct matrix checks for P=(13I-zz*)/13. All operations use integer pairs.
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]
def add(xs):
    a=b=0
    for i,j in xs:a+=i;b+=j
    return a,b
def conj(x):return x[0],-x[1]
def real(x):assert x[1]==0;return x[0]
def norm(x):return mul(x,conj(x))[0]
def times(*args):
    A=args[0]
    for B in args[1:]:
        A=[[add(mul(A[i][k],B[k][j]) for k in N) for j in N] for i in N]
    return A
def tr(*args):
    A=times(*args)
    return add(A[i][i] for i in N)
N=range(4);z=[(1,0),(1,1),(2,-1),(1,-2)]
assert sum(map(norm,z))==13
P=[[add([(13*int(i==j),0),mul((-1,0),mul(z[i],conj(z[j])))]) for j in N] for i in N]
Pc=[[conj(x) for x in row] for row in P]
phases=[(1,0),(0,1),(-1,0),(0,-1)]
def pauli(a,b):
    return [[phases[(bin(a&b).count("1")+2*bin(j&b).count("1"))%4] if i==j^a else (0,0)
             for j in N] for i in N]
W=[pauli(i,j) for i,j in product(N,repeat=2)]
T=[real(tr(P,A,P,B)) for A,B in product(W,repeat=2)]
U=[tr(P,A,B) for A,B in product(W,repeat=2)]
Y=F(sum(t**4 for t in T),16)
Z=F(real(add(mul((t**3,0),u) for t,u in zip(T,U))),16)
V=F(sum(real(tr(P,A,P,A))**3 for A in W),4)
Vsame=F(sum(real(tr(P,A,Pc,A))**3 for A in W),4)
assert V==F(sum(t*t*norm(u) for t,u in zip(T,U)),16)
A=list(affine(4))
obs={}
for m in range(3):
    for holes in combinations(range(8),m):
        sel=[i for i in range(8) if i not in holes]
        def vals():
            for f in A:
                for g in A:
                    if any(f[i]!=g[i] for i in holes):continue
                    r=(1,0)
                    for i in sel:
                        r=mul(r,(P if i>=4 else Pc)[f[i]][g[i]])
                        if r==(0,0):break
                    yield r
        goal=[Y,Z,Vsame if m==2 and (holes[0]<4)==(holes[1]<4) else V][m]
        val=real(add(vals()))
        assert val==goal
        obs[str(val)]=obs.get(str(val),0)+1
assert Vsame<V and Z*Z<=Y*V
print(json.dumps(dict(polynomials=len(checks),coefficients=sum(t[1] for t in checks),
                      least=str(min(F(t[2]) for t in checks)),rearranged=arr,examples=examples,
                      complexChecks=obs,same=str(Vsame),opposite=str(V),masks=list(map(len,sets))),indent=2))
