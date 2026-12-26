"""AN1. Directed integer bounds on t and the sum of squares of the tail."""
from math import isqrt
import json
if not __debug__:raise RuntimeError("Enable assertions")
M=10**10
L=602*M//1000
H=14645*M//100000
T=2104*M//100
A=1602*M//100
B=1804*M//100
def up(a,b):return -(-a//b)
def sqrtup(u):return isqrt(max(u,0)-1)+1 if u>0 else 0
def ceil2(u):return up(u*u,M)
def upper(kind,l,h,s,S):
    # l <= t <= h, s <= sum p_i^2 <= S. All endpoints scaled by M.
    x=M-l
    r=min(h,H)
    g=2 if kind in (0,1,2) else 1
    if kind in (1,2):
        a=isqrt(310*M*(M-h))
        r=min(r,up((T-a)**2,310*M))
    if kind==4:
        u=(T+isqrt(620*M*(M-h)-T*T))//2
        v=T-u
        r=min(r,max(up(h,2),up(v*v,310*M),up(2*(A-u)*A,310*M),
               70711*M//100000+up(v*v-u*u+2*(B-u)**2,310*M)))
    m=h//r
    S=min(S,up(m*r*r+(h-m*r)**2,M))
    if S<s:return 0
    C=ceil2(x)+S
    third=h**3-3*l*s*M+2*r*S*M
    fourth=h**4-6*l*l*s*M+3*S*S*M*M
    k=min(3*r,2*h)
    fourth+=up((8*3*h*k-6*k*k)*S*M,9)
    R=min(h*S*M-s*s*M*M//h,2*r*(H*h-s*M),third)
    if min(third,fourth,R)<0:return 0
    mixed=sqrtup(x*third*fourth)
    val=g*x**4+(16+6*g)*x*x*S*M+2*h**4+(48+4*g)*x*R+(2-g)*C*M**3//2+8*mixed
    if g==1:
        k=max(0,isqrt(max(0,(M-h)**2-M*M//2))-h)
        val-=k*k*(M-C)*M
    return up(val,2*M**3)
def verify(kind,left,right,limit):
    stack=[(left*M//1000,right*M//1000,0,limit*M//10000,0)]
    best=depth=count=0
    while stack:
        l,h,s,S,d=stack.pop()
        v=upper(kind,l,h,s,S)
        if v<L:
            best=max(v,best);depth=max(depth,d);count+=1
            continue
        assert d<60,(kind,l,h,s,S,d,v)
        if h-l>6*(S-s):
            m=(h+l)//2
            stack.extend([(l,m,s,S,d+1),(m,h,s,S,d+1)])
        else:
            m=(S+s)//2
            stack.extend([(l,h,s,m,d+1),(l,h,m,S,d+1)])
    return [kind,count,depth,L-best]
cases=[(0,250,500,733),(1,180,250,367),(2,172,180,106),(3,153,500,733),(4,90,153,225)]
print(json.dumps([verify(*row) for row in cases]))
