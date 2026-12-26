"""Second calculation of the interval certificates. Python 3.9+, standard library."""
from fractions import Fraction as Q
from math import comb
import json
if not __debug__:raise RuntimeError("enable assertions")
half=Q(1,2)
quarter=Q(1,4)
def bound(L,b):
    N=L-b*(2-b)
    return b*b/N,2*b/N,L/N-1,L/N

def power_sum(x,y,m):
    return (x**m-y**m)/(x-y) if x!=y else m*x**(m-1)

def lower(r,d):
    assert d>0,(r,d)
    score[r]=min(score.get(r,10**9),int(d*10**6))

def split(left,right,probe):
    global depth,boxes
    todo=[(left,right,0)]
    while todo:
        l,r,k=todo.pop()
        gap=probe(l,r)
        if gap>0:
            lower("box",gap)
            depth=max(depth,k)
            boxes+=1
        else:
            assert k<12
            mid=(l+r)/2
            todo.extend([(l,mid,k+1),(mid,r,k+1)])

def dynamic(m,*rates):
    # Forward probabilities instead of backward values.
    p=[Q(1)]+[Q(0)]*len(rates)
    for _ in range(m):
        for i in range(len(rates)-1,-1,-1):
            moved=p[i]*rates[i]
            p[i]-=moved
            p[i+1]+=moved
    assert min(p)>=0 and sum(p)==1
    return sum(u*2**(len(rates)-i) for i,u in enumerate(p))/8

def check(L,m,i,pieces,d,regime,e=0):
    f=Q(1,L)
    bl,v,w,_=bound(L,Q(i,pieces))
    br,V,W,N=bound(L,Q(i+1,pieces))
    C=f+(1-f)*((1-br)**m+w**m+(L//2-1)*v**m)
    h=half**(m//2-1)
    D=Q(d,1000)
    R=Q(13,10) if regime=="four" else Q(63,50) if L==4 else Q(6,5)
    T=(1-f)*br+D
    if d:
        a=D*R
        lower("trace",R*R*(1-T)-N)
        lower("rank",1-T-N/2)
        assert T<half and 1-br>a
        lower("compression",(1-br-a)**(m-1)-R*((m-1)*a/2+2*(2*T-D)*(V+a)**(m-3)+2*(4*a)**(m//2-1)/m))
    if regime=="small":
        lower("smallGroup",C-h-(1-h)*(f+(quarter-f)*(1-bl)**m))
        c1,c2=Q(1,5),Q(81,250)
        lower("diffuse",C-max([h+(1-h)*c for c in (c2/2,c1)]+[x*x+(1-x)*(h+c1) for x in (c1,c2)]))
        for g in (half,Q(1)):
            a=f/g
            D0=D if g==1 else 0
            def probe(i,j):
                x=1-i
                u=1-j
                r=min(Q(147,1000),j-(1-2*a)*bl)
                if g==1 and u>N/2:
                    amp=(N-u)**2*(N+u)/(N*N+6*N*u+u*u)
                    r=min(r,max(amp,(j-(1-f)*bl)/2))
                A=r*(1+x-r)
                c0,c1=u*u,min(Q(1),x*x+j*r)
                if c0<A:return -1
                assert 0<=r<=u and 0<=c0<=c1<=1
                p=min(half,1-(u-r)**2)**(m//2-1)
                U=a+(1-a)*(1-bl)**m-max(D0,i-(1-a)*br)*power_sum(1-br,1-2*j,m)
                def endpoint(c,kind):
                    z=c-A
                    # Closed form for the iterates of the convolution estimate.
                    q=A*power_sum(1,z,m//2-1)+z**(m//2-1)*c if kind else U
                    return g*q+h*(1-g)*c+p*(1-c)
                return C-min(max(endpoint(c,k) for c in (c0,c1)) for k in (False,True))
            split((1-a)*bl+D0,half,probe)
        return
    E=Q(e,1000)
    lower("bell",bl-2*E)
    def chord(x,c):
        # Use the binomial polynomial with only even noise powers.
        return sum(comb(m,j)*E**j*(x+c*E)**(m-j) for j in range(0,m+1,2))-x**m
    extra=sum(chord(x,1)+2*chord(x,0) for x in (1-bl,V))+3*chord(W,1)+6*E**m
    extra+=4*(2*E-E*E)*min(half,4*E*(1-E))**(m//2-1)
    lower("plane",(1-(1-2*E)**m)/2-extra)
    a,b,c=min(half,2*((1-f)*bl+D)),min(half,max(2*E,bl)),2*E
    if m==8:
        upper=max(dynamic(m,c),dynamic(m,b,c),dynamic(m,half,half,c))
        def probe(i,j):
            return C-dynamic(m,2*i,max(b,2*i-Q(147,500)),c)-h*(2*j-j*j)
        split((1-f)*bl+D,half,probe)
    else:upper=dynamic(m,a,b,c)
    lower("dynamic",C-h-(1-h)*upper)

out={"small":[],"four":[]}
for L,lo,hi,ds in [(8,340,[500]*5,[42,30,16,10,8]),(4,230,[350,390,335,335,335],[27,22,16,10,8])]:
    for m,right,d in zip(range(4,13,2),hi,ds):
        depth=boxes=0
        score={}
        for i in range(lo,right):check(L,m,i,500,d,"small")
        out['small'].append(dict(L=L,m=m,startB=lo,endB=right,d=d,segments=right-lo,boxes=boxes,depth=depth,margins=score))
for m,breaks,ds,es in [
    (8,[200,222,234,249,261,300],[22,17,13,6,0],[48,60,67,73,77]),
    (10,[200,216,228,246,300],[17,14,9,0],[50,60,70,75])
]+[(m,[200,300],[0],[40]) for m in range(12,23,2)]:
    for lo,hi,d,e in zip(breaks,breaks[1:],ds,es):
        depth=boxes=0
        score={}
        for i in range(2*lo,2*hi):check(4,m,i,600,d,"four",e)
        out['four'].append(dict(m=m,left=lo,right=hi,d=d,e=e,segments=2*(hi-lo),boxes=boxes,depth=depth,margins=score))
for k in ('segments','boxes'):
    out[k]=sum(r[k] for r in out['small']+out['four'])
print(json.dumps(out))
