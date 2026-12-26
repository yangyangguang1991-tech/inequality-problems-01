# SPDX-License-Identifier: MIT
"""Test all ten triples on five labels, sharing singleton and pair data.
For every bound verify the linear combination of original integer rows.
No optimization library, input data, file writes or numerical tolerances.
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
        elif sign<0:add([],[4*i])
    for a,b in conditions:
        add(a,[min(q,key=rank.__getitem__)for q in b],-1)
    for i in range(12):
        add([i],[],0,1)
        add([],[i],0,1)
    return R

from itertools import combinations

def supports(R,tests):
    t=[r.copy() for r in R]+[None]
    cols=list(range(13))
    basis=list(range(13,13+len(R)))
    d=1
    for target in tests:
        f=[0]*14
        for x,w in enumerate(target):
            if not w:continue
            if x in cols:f[cols.index(x)]+=w*d
            else:f=[a+w*b for a,b in zip(f,t[basis.index(x)])]
        t[-1]=f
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

        v=[0]*14
        for j,x in enumerate(cols):
            a=-t[-1][j]
            if a==0:continue
            assert a>0 and x>=12
            if x==12:v[12]+=a
            else:v=[c+a*b for c,b in zip(v,R[x-13])]
        assert d>0 and v==[-d*w for w in target]+[t[-1][-1]]
        yield Fraction(v[-1],d)
def unit(i):
    return [int(i==j)for j in range(13)]
def order(c):
    return rows(c,0)+[[-1,0,0,0,1]+[0]*9,[0]*4+[-1,0,0,0,1]+[0]*5]
def cap(c):
    return next(supports(order(c),[unit(12)]))
def codes():
    # The singleton values are ordered. Retain every labelling.
    base=set()
    seen=set()
    for c in product(range(24),repeat=3):
        if not representative(c):continue
        permitted=next(supports(rows(c,0),[unit(12)]))>Fraction(1,18)
        for p in permutations(range(3)):
            q=[]
            for i in p:
                h=P[c[i]]
                j,k=[l for l in p if i!=l]
                if j>k:h=tuple((0,2,1,3)[a]for a in h)
                q.append(P.index(h))
            seen.add(tuple(q))
            if permitted:base.add(tuple(q))
    assert len(seen)==24**3
    ans=[]
    for c in sorted(base):
        z=cap(c)
        if z>Fraction(1,18):ans.append((c,str(z)))
    print('Sorted codes',len(ans),flush=True)
    return ans
def fields():
    for i in range(3):
        yield (i,i),[4*i]
    for i,j in combinations(range(3),2):
        a,b=[pos((1<<i)+(1<<j),k)for k in [i,j]]
        yield (i,j),[a]
        yield (j,i),[b]
        yield (i,j,i),[a,b]
        for k in (i,j):
            for h in (a,b):
                yield (i,j,k,i if h==a else j),[4*k,-h]
                yield (j,i,k,i if h==a else j),[4*k,h]
        yield (i,j,j),[4*i,-4*j]
        yield (j,i,j),[4*i,4*j]
        yield (j,i,i),[a,-b]
def project(c,M):
    v=order(c)
    tests=[]
    for row in v:
        if row[-1]:row[-2]=1;row[-1]=0
        elif row[-2]:row[:12]=[M*b for b in row[:12]]
    v.append([0]*12+[-1,1])
    for key,q in fields():
        for s in (-1,1):
            tests.append([s*(int(k in q)-int(k>0 and -k in q)) for k in range(12)]+[3])
    y=list(supports(v,tests))
    assert min(y)>=1 and max(y)<=5
    return [(3-a,b-3)for a,b in zip(y[::2],y[1::2])]
def run(M,allcodes):
    records=[]
    for c,z in allcodes:
        if Fraction(z)<=Fraction(1,M):continue
        p=project(c,M)
        if not all(l<h for l,h in p):continue
        records.append((c,[(str(l),str(h))for l,h in p]))
    print(M,'projected',len(records),flush=True)
    return records
from functools import lru_cache
def global_bound(R,tests,D):
    t=[r.copy() for r in R]+[None]
    cols=list(range((D+1)))
    basis=list(range((D+1),(D+1)+len(R)))
    d=1
    for target in tests:
        f=[0]*(D+2)
        for x,w in enumerate(target):
            if not w:continue
            if x in cols:f[cols.index(x)]+=w*d
            else:f=[a+w*b for a,b in zip(f,t[basis.index(x)])]
        t[-1]=f
        for _ in range(2000):
            obj=t[-1]
            j=min((i for i,x in enumerate(cols)if obj[i]>0 or (x<D and obj[i]<0)),key=cols.__getitem__,default=None)
            if j is None:break
            direction=1 if obj[j]>0 else -1
            leave=-1
            for i,x in enumerate(basis):
                a=-direction*t[i][j]
                if x<D or a<=0:continue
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

        v=[0]*(D+2)
        for j,x in enumerate(cols):
            a=-t[-1][j]
            if a==0:continue
            assert a>0 and x>=D
            if x==D:v[D]+=a
            else:v=[c+a*b for c,b in zip(v,R[x-(D+1)])]
        assert d>0 and v==[-d*w for w in target]+[t[-1][-1]]
        yield Fraction(v[-1],d)
def joint(sel,db,triples):
    # Identify every shared slot by its actual nonempty subset and distinguished member.
    keys={}
    systems=[]
    for u,o in sel.items():
        h=triples[u]
        v=[0]*12
        for b in range(1,8):
            labels=tuple(h[i]for i in members(b))
            for i in members(b):
                v[pos(b,i)]=keys.setdefault((labels,h[i]),len(keys))
        systems.append((v,order(db[o][0])))
    D=len(keys)
    R=[]
    seen=set()
    for v,rows1 in systems:
        for row in rows1:
            y=[0]*D+row[12:]
            for i,k in enumerate(v):y[k]=row[i]
            if tuple(y)not in seen:
                seen.add(tuple(y))
                R.append(y)
    return next(global_bound(R,[[0]*D+[1]],D))
def clique(M,db):
    triples=list(combinations(range(5),3))
    axes=[{tuple(q[i]for i in k):j for j,(k,_)in enumerate(fields())} for q in triples]
    N=len(db)
    boxes=[[(Fraction(x),Fraction(y))for x,y in p] for c,p in db]
    @lru_cache(None)
    def interval(i,endpoint,low):
        if low:return sum(1<<j for j,b in enumerate(boxes)if b[i][1]>endpoint)
        return sum(1<<j for j,b in enumerate(boxes)if b[i][0]<endpoint)
    @lru_cache(None)
    def common(i,j):
        return [(a,axes[j][k])for k,a in axes[i].items() if k in axes[j]]
    @lru_cache(None)
    def mask(i,j,b):
        v=(1<<N)-1
        for a,d in common(i,j):
            lo,hi=boxes[b][a]
            v&=interval(d,lo,True)&interval(d,hi,False)
            if not v:break
        return v
    depth=Counter()
    states=[(1<<N)-1]*10
    def branch(sel,cur):
        depth[len(sel)]+=1

        if len(sel)>=3 and joint(sel,db,triples)<=Fraction(1,M):
            return None
        if len(sel)==10:return sel
        i=min((j for j in range(10)if j not in sel),key=lambda j:cur[j].bit_count())
        v=cur[i]
        while v:
            t=(v&-v).bit_length()-1
            v&=v-1
            new=cur.copy()
            for j in range(10):
                if j==i or j in sel:continue
                new[j]&=mask(i,j,t)
                if not new[j]:break
            else:
                ans=branch({**sel,i:t},new)
                if ans:return ans
        return None
    sol=branch({},states)
    print('limit',M,'boxes',N,'search',sorted(depth.items()),'witness',sol,flush=True)
    if sol:print([db[sol[i]][0] for i in range(10)],flush=True)
    return sol

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    assert len(set(k for k,v in fields()))==45
    records=run(18,codes())
    assert len(records)==648
    assert clique(18,records) is None
    assert Fraction(1,2)+Fraction(1,2)/(6+Fraction(1,18))==Fraction(127,218)
    assert Fraction(7,12)-Fraction(127,218)==Fraction(1,1308)
    print('Simultaneous orders exclude z > 1/18. Scale at least 127/218.')
