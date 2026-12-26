# SPDX-License-Identifier: MIT
"""Exact dual certificates for the homogeneous-sign triple in dimension five.
The variable ordering within each coordinate is singleton, smaller neighbor,
larger neighbor, both neighbors. Only integer arithmetic is used.
"""
from itertools import permutations, product
from fractions import Fraction
from collections import Counter
P=list(permutations(range(4)))
def members(m):
    return [i for i in range(3)if (m>>i)&1]
def pos(m,i):
    return 4*i+(m&((1<<i)-1))+((m>>(i+1))<<i)
def systems():
    for A in range(8):
        T=A^7
        xs=[x for x in range(1,8)if x&T==x]
        for choice in product(*(members(x)for x in xs)):
            yield [pos(A,i)for i in members(A)],[[pos(A|x,i) for x,j in zip(xs,choice)if j==i]for i in members(T)]
conditions=list(systems())
assert len(conditions)==34

def representative(c):
    for p in permutations(range(3)):
        w=[]
        for i in p:
            x=P[c[i]]
            j,k=[l for l in p if i!=l]
            if j>k:x=tuple((0,2,1,3)[a]for a in x)
            w.append(P.index(x))
        if tuple(w)<c:return False
    return True

def rows(c,sign):
    R=[]
    def add(a,b,coef=0,constant=0):
        v=[0]*12+[coef,constant]
        for i in a:v[i]+=1
        for i in b:v[i]-=1
        if v not in R:R.append(v)
    rank=[0]*12
    for i,h in enumerate(c):
        w=[4*i+j for j in P[h]]
        for j,u in enumerate(w):rank[u]=j
        for a,b in zip(w,w[1:]):add([b],[a])
        if sign>0:add([4*i],[])
        else:add([],[4*i])
    for a,b in conditions:
        add(a,[min(q,key=rank.__getitem__)for q in b],-1)
    for i in range(12):
        add([i],[],0,1)
        add([],[i],0,1)
    return R

def dual(R):
    # Dictionary with a common positive denominator. The first twelve
    # unknowns are unrestricted. The thirteenth is the nonnegative z.
    t=[r.copy()for r in R]+[[0]*12+[1,0]]
    cols=list(range(13))
    basis=list(range(13,13+len(R)))
    d=1
    for _ in range(2000):
        obj=t[-1]
        j=min((i for i,x in enumerate(cols)if obj[i]>0 or (x<12 and obj[i]<0)),key=cols.__getitem__,default=None)
        if j is None:break
        direction=1 if obj[j]>0 else -1
        leave=-1
        for i,x in enumerate(basis):
            a=-direction*t[i][j]
            if x<12 or a<=0:continue
            if leave>=0:
                diff=t[i][-1]*den-t[leave][-1]*a
                if diff>0 or (diff==0 and x>basis[leave]):continue
            leave=i
            den=a
        assert leave>=0
        old=t[leave]
        v=old[j]
        q=[-x if v>0 else x for x in old]
        q[j]=d if v>0 else -d
        for i,u in enumerate(t):
            if i==leave:continue
            a=u[j]
            if a==0 and den==d:continue
            u[j]=0
            t[i]=[(den*x+a*y)//d for x,y in zip(u,q)]
        t[leave]=q
        basis[leave],cols[j]=cols[j],basis[leave]
        d=den
    else:raise ArithmeticError("Pivot cap exceeded")
    # Check the dual directly against the original inequalities. This
    # identity alone certifies the bound, independently of pivot selection.
    weights=[(-t[-1][j],R[x-13])for j,x in enumerate(cols)if x>=13 and t[-1][j]]
    assert all(a>0 for a,_ in weights)
    v=[sum(a*w[j] for a,w in weights)for j in range(14)]
    assert v[:12]==[0]*12 and v[12]<0 and 0<=10*v[13]<=-v[12]
    return Fraction(v[13],-v[12])

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    codes=[c for c in product(range(24),repeat=3)if representative(c)]
    assert len(codes)==2312
    for sign in (1,-1):
        counts=Counter(dual(rows(c,sign))for c in codes)
        print("Sign",sign,"orders",len(codes),"zero upper bound",counts[0],"maximum",max(counts),flush=True)
    for den,vec in [(20,[7,-9,-9,19,7,-9,7,3,0,14,14,-20]),
                    (30,[0,-26,-16,30,-3,13,13,-11,0,8,20,-16])]:
        assert max(map(abs,vec))<=den
        assert all(x>=0 for x in vec[::4])or all(x<=0 for x in vec[::4])
        for a,b in conditions:
            assert 10*(sum(vec[i]for i in a)-sum(min(vec[i]for i in s)for s in b))>=den
    print("Both one-triple examples verified")
if __name__=='__main__':main()
