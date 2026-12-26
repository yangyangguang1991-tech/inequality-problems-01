# SPDX-License-Identifier: MIT
"""Optimal two-trial comparison in the presence of a Poisson component."""
from math import comb, factorial as fac
from fractions import Fraction as F

from itertools import product
def inverse(n):
    # Inverse of the matrix of Bernstein basis values on the uniform grid.
    a=[]
    for i in range(n+1):
        x=F(i,n)
        a.append([comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)]
                 +[F(i==k) for k in range(n+1)])
    for i in range(n+1):
        u=a[i][i]
        assert u
        a[i]=[v/u for v in a[i]]
        for j in range(n+1):
            if i!=j:
                a[j]=[v-a[j][i]*w for v,w in zip(a[j],a[i])]
    return [row[n+1:] for row in a]
deg=(15,3,3)
def indices(fix=-1):
    return product(*(range(n+1) if j!=fix else [0] for j,n in enumerate(deg)))
def lines(a,h,op):
    out=[]
    for I in indices(h):
        keys=[I[:h]+(i,)+I[h+1:] for i in range(deg[h]+1)]
        vals=op([a[k] for k in keys])
        if not out:out=[{} for _ in vals]
        for r,v in zip(out,vals):r.update(zip(keys,v))
    return out
def halve(x):
    left,right=[],[]
    while x:
        left.append(x[0])
        right.append(x[-1])
        x=[(v+w)/2 for v,w in zip(x,x[1:])]
    return left,right[::-1]

def polynomial(label,u,v,t):
    d=F(3,5)
    if label==1:
        x=F(3,10)+u/5
        d+=(2*x-d)*v
        Z=x*d+(2*x*x-x*d)*t
    elif label==2:
        x=(1+u)/2
        d+=2*v/5
        Z=x*x+(1-x)**2*t
        return 2*x*x*Z**2-(8*d*x**3+d*d*(1-2*x*x))*Z+4*d*d*x**3*(1+x)
    else:
        x=F(3,5)+2*u/5
        d+=(x-d)*v
        Z=x*x+(1-x)**2*t
    w=Z-x*x
    a=x*x-w
    b=x-x*x+w
    c=(1-x)**2-w
    y=Z-x*d
    j=max(label,2)
    J=c*y**j+j*b*d*y**(j-1)+F(j*(j-1),4)*a*d*d*y**(j-2)
    if label==1:return F(2,3)*Z**2-J
    return (1+2*(1-x)+2*(1-x)**2)*Z**j-F(507,125)*J
def verify(label):
    global deg
    deg=[None,(6,3,3),(6,2,2),(8,3,4),(10,4,5)][label]
    table={i:polynomial(label,*(F(k,n) for k,n in zip(i,deg))) for i in indices()}
    for h in range(3):
        mat=inverse(deg[h])
        table,=lines(table,h,lambda x:[[sum(a*b for a,b in zip(row,x)) for row in mat]])
    result=[]
    def certify(a,k):
        m=min(a.values())
        if m>0:
            result.append((k,m))
            return
        assert k<6,(k,m)
        family=[a]
        for h in range(3):
            family=[y for x in family for y in lines(x,h,halve)]
        for child in family:certify(child,k+1)
    certify(table,0)
    print('Test, degrees, terminal boxes, depth, minimum:',label,deg,len(result),max(k for k,m in result),min(m for k,m in result),flush=True)
def exponential(v):
    assert 0<v<=F(7,5)
    lo=sum(v**k/fac(k)for k in range(20))
    return lo,lo+2*v**20/fac(20)
def crossing():
    assert exponential(F(2,5))[1]<F(3,2)
    assert exponential(F(7,5))[1]<F(507,125)
    def G(x,d):return 2*(x*(1+d-x))**2-d*d
    def slope(x,d):
        return 2-2/x+4*x*(1+d-x)*(1+d-2*x)/G(x,d)
    assert F(4,5)*F(7,10)*F(3,5)>F(3,5)*(2*F(677,1000)**2-F(3,5)**2)
    assert 2*F(7,10)**2*F(99,100)>F(8,9)
    d=F(61807655884,10**11)
    e=d+F(1,10**11)
    x=F(749192105,10**9)
    assert slope(F(749192,10**6),d)>0>slope(F(749193,10**6),d)
    assert abs(slope(x,d))<F(1,10**7)
    assert exponential(2*x-d+F(1,10**13))[1]*G(x,d)<2*x*x
    assert exponential(2*x-e)[0]*G(x,e)>2*x*x
    print("Strict transition bracket: 0.61807655884 0.61807655885")

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Assertions must be enabled.")
    crossing()
    for label in range(1,5):verify(label)
