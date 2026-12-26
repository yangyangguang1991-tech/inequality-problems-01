"""Independent checks of the leading sums. Uses exact Bernstein coefficients, characters and Gaussian integers."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
import json
if not __debug__:raise RuntimeError("Enable assertions")
# Convert samples of degree n in equally spaced nodes to a Bernstein vector by Gaussian elimination.
def inverse(n):
    A=[[F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)]+[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        v=A[i][i]
        A[i]=[x/v for x in A[i]]
        for j in range(n+1):
            if j!=i:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [a[n+1:] for a in A]
def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return list(zip(*A))
def to_bern(fn):
    return matmul(matmul(inverse(4),[[fn(F(7,10)+F(11*i,80),F(19*j,150)) for j in range(7)] for i in range(5)]),tr(inverse(6)))
def halves(a):
    lo=[];hi=[]
    while len(a):
        lo.append(a[0]);hi.append(a[-1])
        a=[(x+y)/2 for x,y in zip(a,a[1:])]
    return lo,hi[::-1]
def split(A):
    pair=[halves(c) for c in tr(A)]
    return [tr([p[j] for p in pair]) for j in range(2)]
def limits(t,y,k):
    F0=y-y*y
    den=(2-t)**2-[0,6*F0**2,t*t+y*y][k]
    num=2*F0+[F(7,2),3,F(7,4)][k]*F0**2-t+(t*t+y*y)/4
    P=3*t-2*y-(2-t)**2/2
    test=(t-y)*(2-t-y)*den-2*num*P
    return [t-y,num,den,2-t-y,-P,test]
def check(k):
    leaves=peak=0
    def rec(M,d):
        nonlocal leaves,peak
        ab=[(min(map(min,R)),max(map(max,R))) for R in M]
        if min(ab[0][1],ab[1][1])<0 or (min(ab[2][0],ab[3][0])>0 and max(ab[4][0],ab[5][0])>0):
            leaves+=1;peak=max(peak,d)
            return
        assert d<36
        for parts in zip(*(split(R) for R in M)):
            rec([tr(R) for R in parts],d+1)
    rec([to_bern(lambda x,y:limits(x,y,k)[j]) for j in range(6)],0)
    return [leaves,peak]
proof=[check(k) for k in range(3)]
V=range(8)
sign=[[(-1)**bin(x&i).count('1') for i in V] for x in V]
def walsh(b):
    return [sum(x*y for x,y in zip(row,b)) for row in sign]
def diagonal():
    choices={p:[walsh([int(i in A) for i in V]) for A in combinations(V,p)] for p in (1,2,4,8)}
    vals={p:[p,0,0,0] for p in choices}
    for mask in range(256):
        for at in [None]+[i for i in V if not mask>>i&1]:
            for t in ([0] if at==None else [1,2,3]):
                b=[4*(mask>>i&1)+t*(i==at) for i in V]
                y2=[v*v for v in walsh(b)]
                for p in choices:
                    n,u=divmod(sum(b),4*p)
                    target=8*((4*p)**2*n+u*u)
                    for a in choices[p]:
                        val=sum(x*y for x,y in zip(a,y2))
                        assert val<=target
                        vals[p][1]+=1;vals[p][2]+=val==target;vals[p][3]+=t>0
    return list(vals.values())
def reflection(v,seed):
    # Columns of an exact complex Householder unitary scaled by eight.
    z=[(1j)**((i*i+seed*i+seed//3+i//(seed+1))%4) for i in V]
    R=[[8*int(i==j)-2*z[i]*z[j].conjugate() for j in V] for i in V]
    return [[sum(R[i][l]*v[l]*R[j][l].conjugate() for l in V) for j in V] for i in V]
def coefs(A):
    res=[]
    for x,y in product(V,repeat=2):
        z=(1j)**bin(x&y).count('1')*sum(A[i][x^i]*sign[i][y] for i in V)
        assert z.imag==0 and z.real==int(z.real) and abs(z)<2**20
        res.append(int(z.real))
    return res
def rank(t):
    return [min(4,max(0,t-i*4)) for i in V]
def matrices():
    count=eq=noncomm=0
    for p,j in product([1,2,4,8],range(5)):
        A=reflection(rank(4*p),j)
        C=coefs(A);X=coefs(reflection(rank(4),j+1))
        assert C[0]==p*256 and X[0]==256
        for t in range(1,33):
            B=reflection(rank(t),j+2)
            Y=coefs(B)
            assert Y[0]==64*t
            noncomm+=any(sum(A[i][l]*B[l][k]-B[i][l]*A[l][k] for l in V) for i,k in product(V,repeat=2))
            v=F(sum(a*b*c**2 for a,b,c in zip(C,X,Y)),8*256**4)
            n,r=divmod(t,p*4)
            bound=p*p*n+F(r,4)**2
            assert 0<=v<=bound
            count+=1;eq+=v==bound
    return dict(checked=count,equal=eq,noncommuting=noncomm)
def cases():
    out=[]
    for t in [[1,2,3,4],[1,2,4,7,8],[1,2,3,4,8,12,16]]:
        n=t[-1]
        mu=[sum(i<j for j in t) for i in range(n)]
        raw=sum(sum(mu[j]*mu[j^h] for j in range(n))**2 for h in range(n))
        out.append([raw,sum(mu),str(F(raw,sum(mu)**4))])
    return out
print(json.dumps(dict(bernstein=proof,walsh=diagonal(),complex=matrices(),examples=cases())))
