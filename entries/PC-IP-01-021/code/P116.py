"""Exact certificate for the first possible imbalance in a nine-simplex.
Use Python 3.10 or later, with the standard library. No numerical solver is needed.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json

def check(b):
    if not b:
        raise ArithmeticError("certificate failed")

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def pos(A):
    # Fraction-free symmetric elimination. Pivots are leading principal minors.
    A=[row[:] for row in A]
    prev=1
    for i in range(len(A)):
        t=A[i][i]
        check(t>0)
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                y,r=divmod(t*A[j][k]-A[i][j]*A[i][k],prev)
                check(r==0)
                A[j][k]=y
        prev=t
    return prev

def tree_list():
    # A rooted tree is a multiset of smaller rooted trees.
    T=[[],["()"]]
    for n in range(2,11):
        choices=sum(T,[])
        words=[]
        def visit(left,start,prefix):
            if not left:
                words.append("("+prefix+")")
                return
            for j in range(start,len(choices)):
                c=choices[j]
                if len(c)>left:
                    break
                visit(left-len(c),j,prefix+c)
        visit(2*n-2,0,"")
        T.append(sorted(words))
    check([len(t) for t in T[1:]]==[1,1,2,4,9,20,48,115,286,719])
    check(len(set(T[10]))==719)
    for word in T[10]:
        stack=[]
        p=[]
        for c in word:
            if c=="(":
                p.append(stack[-1] if stack else -1)
                stack.append(len(p)-1)
            else:
                stack.pop()
        yield p

# The root is fixed at (1,0). Each of the two chains starts at the root.
P=[-1,0,1,2,3,0,5,6,7,8]
D=10**14
E=10**6
RUP=10481
BASE=10000
eps=F(1,10**10)
B=F(1,10**6)

def residual(z):
    m=[(1,0)]+[z[2*i:2*i+2] for i in range(9)]
    w=[0]+list(z[18:27])
    R,k=z[-2:]
    q=[1 if i<=0 else R for i in P]
    edge=[dot(m[i],m[i])-dot(m[i],m[P[i]]) for i in range(1,10)]
    bal=[sum(q[i]*m[i][b] for i in range(10)) for b in range(2)]
    grad=[w[i]*(2*m[i][b]-m[P[i]][b])
          -sum(w[j]*m[j][b] for j in range(1,10) if P[j]==i)
          +q[i]*[1,k][b] for i in range(1,10) for b in range(2)]
    return edge+bal+grad

def certify_zero(c):
    # Centered differences with unit increment are exact for these quadratics.
    n=len(c)
    I=[[int(i==j) for i in range(n)] for j in range(n)]
    add=lambda a,b:[x+y for x,y in zip(a,b)]
    sub=lambda a,b:[x-y for x,y in zip(a,b)]
    J=[sub(residual(add(c,v)),residual(sub(c,v))) for v in I]
    M=[[F(a,2) for a in col]+row for col,row in zip(zip(*J),I)]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[i],M[j]=M[j],M[i]
        pivot=M[i][i]
        M[i]=[F(x)/pivot for x in M[i]]
        for j in range(n):
            if j!=i:
                h=M[j][i]
                M[j]=[a-h*b for a,b in zip(M[j],M[i])]
    inv=[r[n:] for r in M]
    check(all(r[:n]==v for r,v in zip(M,I)))
    # Each row has quadratic coefficient mass at most 9. Thus 40 bounds
    # the infinity-norm Lipschitz constant for the Jacobian.
    f=residual(c)
    check(max(abs(dot(a,f)) for a in inv)<eps/4)
    check(40*eps*max(sum(map(abs,a)) for a in inv)<F(1,4))
    check(F(10480871674,10**10)<c[-2]-eps<c[-2]+eps<F(10480871678,10**10))
    x,y=c[:4:2],c[1:4:2]
    check(abs(x[0]*y[1]-x[1]*y[0])>F(1,100))
    check(all(abs(a)<1 for a in c[:18]))
    # The final two vectors must be independent for the 7 by 7 principal block.
    check(abs(c[14]*c[17]-c[15]*c[16])>F(1,1000))

def matrix(p,w,q,subtract=0):
    # root-edge multipliers are q[0] times w[i]. All other multipliers are w[i].
    a=[v if par==0 else 0 for v,par in zip(w,p)]
    return [[(2*w[i]*(q[0] if not p[i] else 1)-subtract if i==j else 0)
             -(w[i] if p[i]==j else 0)-(w[j] if p[j]==i else 0)
             +a[i]*q[j]+q[i]*a[j] for j in range(1,10)] for i in range(1,10)]

def exceptional(idx,p,record):
    v=record["seed"]
    c=[F(x,D) for x in v]
    if idx==83:
        check(p==P)
        certify_zero(c)
    else:
        check(idx==84 and p==P[:-1]+[7])
    R=c[-2] if idx==83 else F(RUP,BASE)
    W=[0]+c[18:27]
    C=[[0]+row for row in record["correction"]]
    check(len(C)==10 and all(len(row)==10 for row in C))
    check(all(abs(x)<5*E for r in C for x in r))
    check(all(not row[1] and not row[5] for row in C))
    check(all(1<x<10 for x in W[1:]))
    anchor=[1 if t<=0 else c[-2] for t in p]
    for bits in product([0,1],repeat=10):
        q=[R if bit else 1 for bit in bits]
        w=[W[i]+sum((q[j]-anchor[j])*C[j][i] for j in range(10))/E for i in range(10)]
        check(all(F(1,2)<a<15 for a in w[1:]))
        L=D*D*E
        M=matrix(p,w,q,B)
        A=[[int(x*L) for x in row] for row in M]
        check(all(x*L==a for r,s in zip(M,A) for x,a in zip(r,s)))
        critical=idx==83 and q==anchor
        if critical:
            A=[r[:7] for r in A[:7]]
        pos(A)

def ordinary(p,w):
    check(len(w)==10 and min(w[1:])>0)
    A=matrix(p,w,[1]*10)
    d=pos(A)
    # Fraction-free elimination of [A | I] gives the adjugate.
    n=9
    I=[[int(i==j) for j in range(n)] for i in range(n)]
    M=[a+b for a,b in zip(A,I)]
    prev=1
    for i in range(n):
        piv=M[i][i]
        for j in range(n):
            if j==i:
                continue
            row=[]
            for a,b in zip(M[j],M[i]):
                t,r=divmod(piv*a-M[j][i]*b,prev)
                check(r==0)
                row.append(t)
            M[j]=row
        prev=piv
    H=[r[n:] for r in M]
    check([[dot(a,b) for b in zip(*H)] for a in A]==[[x*d for x in row] for row in I])
    a=[w[i] if not p[i] else 0 for i in range(1,10)]
    ha=[dot(row,a) for row in H]
    aa=dot(ha,a)
    U=[0]*512
    V=[0]*512
    h=RUP-BASE
    for s in range(512):
        if s:
            t=s&(s-1)
            i=(s-t).bit_length()-1
            U[s]=U[t]+ha[i]
            V[s]=V[t]+H[i][i]+2*sum(b for j,b in enumerate(H[i]) if t>>j&1)
        lo=BASE*d+h*U[s]
        hi=RUP*d-h*U[s]
        check(min(lo,hi)>0 and min(lo,hi)**2>h*h*aa*V[s])

def density():
    lo=F(10480871674,10**10)
    hi=F(10480871678,10**10)
    r=7*hi/(3+7*hi)
    J=252*sum(c*((1-r**(k+2))/(k+2)-r*(1-r**(k+1))/(k+1)) for k,c in ((6,1),(7,-2),(8,1)))
    check(J>0 and 1+(r-F(7,10))/J<F(119189,100000))
    check(lo*lo>F(109848,100000))

    # At the limiting 3 + 7 center the minimum density ratio exceeds 1.19.
    t=7*lo/(3+7*lo)
    J0=252*sum(c*((1-t**(k+2))/(k+2)-t*(1-t**(k+1))/(k+1)) for k,c in ((6,1),(7,-2),(8,1)))
    check(0<J0 and 1+(t-F(7,10))/J0>F(119,100)>hi*hi)
    # Oblique cut. The derivative is 10 times E[X_i 1_{g.X>0}].
    g=[10000,1449,-1245,-2185,-2480,2248,-665,-1827,-2263,-2403]
    h=F(159606,10**6)
    d=[F(0)]*10
    check(len(set(g))==10 and 0 not in g)
    for k,y in enumerate(g):
        if y<0:
            continue
        term=F(y**10)
        for j,x in enumerate(g):
            if j!=k:
                term/=y-x
        d[k]+=10*term/y
        for j,x in enumerate(g):
            if j!=k:
                d[j]+=term/(y-x)
                d[k]-=term/(y-x)
    check(all(0<x<1 for x in d))
    q=[1+h*(1-x) for x in d]
    xy=[(184139421676,387597845777),(-93998604881,300632583510),
        (-199101297674,191168464681),(-236857481165,109494873650),
        (185412221542,-388631605295),(-96615724966,-296835516049),
        (-201027985701,-180636377310),(-235627582546,-92497828579),
        (-243735592011,-33491697672)]
    z=[None]+[[F(t,10**12) for t in row] for row in xy]
    z[0]=[-sum(q[i]*z[i][j] for i in range(1,10))/q[0] for j in range(2)]
    check(all(sum(q[i]*z[i][j] for i in range(10))==0 for j in range(2)))
    check(all(dot(z[i],z[i])-dot(z[i],z[P[i]]) < -F(5,10**9) for i in range(1,10)))

def main():
    density()
    table=json.loads(Path("mass-certificate.json").read_text(encoding="ascii"))
    seeds=table["weights"]
    check(len(seeds)==719)
    for idx,p in enumerate(tree_list()):
        if idx in (83,84):
            exceptional(idx,p,table[str(idx)])
        else:
            ordinary(p,[0]+seeds[idx])
    print("719 trees, 736256 vertices, one rank-seven boundary matrix")
    print("1.0480871674 < critical ratio < 1.0480871678")
    print("All exact checks passed.")

if __name__=="__main__":
    main()

