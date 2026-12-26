"""Independent checks for sections 323-334, Python 3.9+, standard library.
Rational interpolation from interior values. Does not read the paper or run AG1/AG2.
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
def walsh(v):
    if len(v)==1:return list(v)
    a,b=walsh(v[::2]),walsh(v[1::2])
    return [x+s*y for x,y in zip(a,b) for s in (1,-1)]
examples=[]
def folded(a):
    n=len(a)
    total=sum(x**4 for d in range(n) for x in walsh([a[i]*a[i^d] for i in range(n)]))
    cubes=0
    for d in range(n):
        b=[a[j]*a[j^d] for j in range(n)]
        for u in range(n):
            cubes+=sum(b[i]*b[i^u] for i in range(n))**2
    assert n*cubes==total
    return str(F(cubes,sum(x*x for x in a)**4))
for a in [[7,5]+[3]*12+[1,1],[6]*3+[2]*25+[0]*4,[7]+[5]*6+[2]*49+[1]*8]:
    examples.append(folded(a))
assert examples==['5093201/8954912','9862/28561','12097502197/26376683281']
points=set(range(8))
def independent(S):
    sums={0}
    for i in S:
        if i in sums:return False
        sums.update([j^i for j in sums])
    return True
def cuts(k):
    M={1,2,3} if k==3 else set(range(8-k,8))
    holes=points-M-{0}
    d=2 if k==3 else 3
    codes=[tuple((b+bin(v&p).count("1"))%2 for v in range(8)) for p in points for b in range(2)]
    # A nonzero label has a 1 in at least one output bit.
    # OR over all pairs of scalar affine functions agreeing at the holes.
    order=[0]+sorted(M)
    S={0}
    for f,g in product(codes,repeat=2):
        if any(f[h]!=g[h] for h in holes):continue
        pair=sum(1<<i for i,v in enumerate(order) if f[v])+sum(1<<(8+i) for i,v in enumerate(order) if g[v])
        S|={x|pair for x in S}
    bases=[set(b) for b in combinations(sorted(M),d) if independent(b)]
    def score(rows):
        ones={j for j in range(2*k) if all(row[j] for row in rows)}
        left={order[j+1] for j in ones if j<k}
        right={order[j-k+1] for j in ones if j>=k}
        return max(sum((i in left)+(i in right) if i in a&b else int(i in left|right)
                       for i in a|b) for a,b in product(bases,repeat=2))
    outputs=[];raw=[]
    for a,b in [(0,0),(0,1),(1,1)]:
        R=sorted(tuple((z>>j)&1 for j in list(range(1,k+1))+list(range(9,k+9)))
              for z in S if (z&1)==a and ((z>>8)&1)==b)
        raw.append(len(R))
        coeff=[0]*(2*d+1)
        todo=[(0,len(R),0)]
        while todo:
            lo,hi,pos=todo.pop()
            j=score(R[lo:hi])
            if hi-lo==1 or (k!=3 and j==6):coeff[j]+=1;continue
            while R[lo][pos]==R[hi-1][pos]:pos+=1
            h=next(l for l in range(lo,hi) if R[l][pos])
            todo.extend([(lo,h,pos+1),(h,hi,pos+1)])
        outputs.append(coeff)
    assert outputs[0][0]==1 and not outputs[1][0] and not outputs[2][0]
    return outputs,raw
tables={};full={}
for i in [3,5,6,7]:tables[i],full[i]=cuts(i)
# All orientations and all subsets for the Fano estimate.
fano=0
H={5:7,6:13,7:21}
for k,gamma in [(5,F(3,4)),(6,F(3,4)),(7,F(1,2))]:
    for M in combinations(range(1,8),k):
        M=set(M)
        for n in range(k+1):
            for S in combinations(M,n):
                line=0;v=0
                for a,b,c in combinations(S,3):
                    if a^b^c==0:line+=1
                    else:v+=1-F(int(a^b^c in M),4)
                diff=int(n>0)*F((n-1)*(n-2),2)-line*(1-gamma*(n-3))-v
                assert diff>=0
                if n==k:assert v==H[k]
                fano+=1
e=F('.147');goal=F('.615');half=F(1,2);r=F(1,7)
def test(name,fun,lo,hi,wm=0,wn=0,n=1):
    p,q=F(lo),F(hi)
    for j in range(n):
        verify(name,fun,(p+(q-p)*j/n,p+(q-p)*(j+1)/n),(wm,wn))
def m(w,k):
    return {3:1-w+w*w,5:w+(1-w)**3,6:1-3*w*(1-w)**2,7:1-4*w+10*w*w-6*w**3}[k]
for j in range(2):
    def outside(t,w):
        s=1/(1+w)
        f=[4*t*(1-t),(w+2*t)**2][j]
        return (m(w,3)**2-(s*(1+(1-2*t)**4)/2+f*(1-s*(1-t)**2)))/s
    test("G",outside,'.08','.10',0,r)
test("floor",lambda t,w:m(w,7)-goal,0,0,0,r)
def central(B,x,R,L,H,f,j,option):
    C=x*x+(1-x)*R*L
    no=(1/B-x)**2+R*(1-x)
    cap=no if H else 2*x*R
    ec=B*C*C+no*(1-B)*C+(1-C)*cap
    loss=1-f*f
    if option is not None:
        v=option*x
        ell=2-1/B-4*(1-x)
        return j-ec+ell*ell*(1/B-v)-f*f*(1-v)
    return (j-f*f)*loss-ec+2*f*f*C-f**4/B
for L,H1 in product([0,1],repeat=2):
    for o in [0,1]:
        def val(t,w):
            return (1+w)*central(1/(1+w),1-t,t,L,H1,4*t*(1-t),m(w,7),o)
        test("central",val,'.08','.115',0,r,2)
    for lo,hi,high in [('.115','.147',False),('.147','.35',True)]:
        def val(t,w):
            return (1+w)*central(1/(1+w),1-t,e if high else t,L,H1,half if high else 4*t*(1-t),m(w,7),None)
        test("central",val,lo,hi,0,r,2)
    def extended(t,w):
        return central(F(7,8),(1+w)/2-t,(1-w)/2,L,H1,1-w*w,goal,None)
    test("extended",extended,0,'.14',F('.658'),F('.708'),4)
B=F(7,16)
for j in [0,1]:
    def small(t,w):
        C=(1-t)**2+j*t*e
        return goal-(B*(C*C+2*e*(1-t)*(1-C))+(1-B*C)/2)
    test("half",small,'.14','.5',n=3)
def group(t,k):return (1+(1-2*t)**k)/2
test("flip",lambda t,w:goal-B*group(t,4)-4*t*(1-t)*(1-B*(1-t)**2),0,'.14')
def phi(E,G,t,l):
    return goal-E+l*(2*((1-t)**2-G)-l*(1/B-G))
for c,lo,l in [('.605','0','.16'),('.630','.025','.10'),('.650','.040','.10'),('.658','.05','.10')]:
    c,l=F(c),F(l)
    def rough(t,w):
        rem=1-B*(1-t)**2
        return phi(B*group(t,4)+rem*c*c,B*group(t,3)+rem*c,t,l)
    test("rough",rough,lo,'.14',n=2)
for row in [('.605','.630','.546','.025'),('.630','.650','.535','.04'),('.65','.658','.527','.05')]:
    low,c,b,T=map(F,row)
    assert b>F(8,7)-low and b+2*T<low and 2*b*b>c*c and 2*c*c+b*b>1
    test("anti",lambda t,w:(b+2*t)**2+(low+t-F(3,7))**2-(t+F(4,7))**2,0,T)
    test("flip2",lambda t,w:(b+2*t)**2-4*t*(1-t),0,T)
    def sharp(t,w):
        h=b+2*t
        C=(1-t)**2+t*t
        E=B*(group(t,4)+2*c**4)+h*h*(1-B*((1-t)**2+2*c*c))
        G=h+B*(C*(1-h)+c*c*(c-h))
        return phi(E,G,t,F('.16'))
    test("sharp",sharp,0,T,n=2)
for k,j,l,h in [(3,3,0,'.283'),(5,5,0,'.283'),(6,6,0,'.283'),(7,7,0,'.224'),(6,7,'.223','.283')]:
    for i in range(3):
        def loc(a,w):
            z=(w+a*a)/(1+w)
            p=(1-k*z+comb(k,2)*z**2-H.get(k,0)*z**3)*(1+w)**(2 if k==3 else 3)
            A,B,C=[sum(v*a**index for index,v in enumerate(row)) for row in tables[k]]
            dx=m(w,j)-(p+A-1);dy=m(w,j)-C
            return (dx,dy,dx*dy-B*B)[i]/(1 if l or i==1 else a*a)
        test("local",loc,l,h,0,r,2)
# Verify the sorted counting recursion by bitwise counting, independently of the tensor estimates.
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
regression=[]
for d,values in [(8,(1,7,8)),(16,(1,2,14,16)),(32,(3,28,32)),(64,(1,7,56,64))]:
    n=0
    for row in product(values,repeat=8):
        assert formula(d,row)==direct(d,row),(d,row)
        n+=1
    regression.append([d,n]);direct.cache_clear()
boundary=[direct(8,(2,2,7,7,7,7,7,7)),direct(8,(2,2,7,8,7,8,7,8))]
assert boundary[0]<boundary[1]==172
assert len(checks)==108
print(json.dumps(dict(conditions=len(checks),coefficients=sum(t[1] for t in checks),
  least=str(min(F(t[2]) for t in checks)),fanoSubsets=fano,sortedTests=regression,boundary=boundary,raw=full,cuts=tables,examples=examples),indent=2))
