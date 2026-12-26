# SPDX-License-Identifier: MIT
"""Enumerate reduced choices on ordered triples and verify every LP exclusion."""
from itertools import combinations,product
from functools import lru_cache
from fractions import Fraction
from collections import Counter
def members(m):
    return [i for i in range(3)if (m>>i)&1]
def pos(m,i):
    return 4*i+(m&((1<<i)-1))+((m>>(i+1))<<i)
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

        trace.clear()
        v=[0]*(D+2)
        for j,x in enumerate(cols):
            a=-t[-1][j]
            if a==0:continue
            assert a>0 and x>=D
            if x==D:v[D]+=a
            else:
                trace.append((x-(D+1),a,R[x-(D+1)]))
                v=[c+a*b for c,b in zip(v,R[x-(D+1)])]
        assert d>0 and v==[-d*w for w in target]+[t[-1][-1]]
        yield Fraction(v[-1],d)

import json
from pathlib import Path
certificates={'rejected':{},'fields':{},'incompatible':[]}
trace=[]
def name_of(labels,i):
    return 5*sum(1<<b for b in labels)+i+1
def local_ids():
    v=[None]*12
    for mask in range(1,8):
        for i in members(mask):v[pos(mask,i)]=name_of(members(mask),i)
    return v
def sparse(ids,data,sign=False):
    result=[]
    for ix,a,row in data:
        if sign and row[-1]:
            assert row[-2]==-1 and not any(row[:-2])
            continue
        assert not row[-1] and a>0
        terms=[]
        for code,w in zip(ids+[1000],row[:-1]):
            if sign and code==1000:continue
            terms += [code if w>0 else -code]*abs(w)
        if terms:result.append([a]+sorted(terms))
    return result
V=(0,1,2)
edges=list(combinations(V,2))
def p(i,j):return pos((1<<i)|(1<<j),i)
def codes():
    for letter in product(range(3),repeat=3):
        costly=[e for e,x in zip(edges,letter)if x==2]
        doubles=[i for i in V if sum(i in e for e in costly)==2]
        for priorities in product(range(2),repeat=len(doubles)):
            for branches in product(range(2),repeat=3):
                yield letter,priorities,branches

@lru_cache(None)
def cached(code):
    letter,priorities,branches=code
    s=[4*i for i in V]
    t=[4*i+3 for i in V]
    R=[]
    def add(left,right,z=0,b=0):
        a=[0]*12+[z,b]
        for i in left:a[i]+=1
        for i in right:a[i]-=1
        if a not in R:R.append(a)
    for i in range(12):
        add([i],[],0,1)
        add([],[i],0,1)
    add([4],[0]);add([8],[4])
    costly=[]
    for (i,j),label in zip(edges,letter):
        if label!=2:
            a,b=(i,j) if label==0 else (j,i)
            add([p(a,b)],[s[a]])
            if label==1:add([s[i]],[p(i,j)])
        else:
            costly.append((i,j))
            add([s[i]],[p(i,j)]);add([s[j]],[p(j,i)])
    low={}
    priority=iter(priorities)
    for i in V:
        j,k=[h for h in V if h!=i]
        if sum(i in e for e in costly)==2:
            if next(priority):j,k=k,j
            add([p(i,k)],[p(i,j)])
            low[i]=p(i,j)
    for choice in product(*costly):
        m=s.copy()
        for (i,j),h in zip(costly,choice):
            m[h]=p(h,i+j-h) if m[h]==s[h] else low[h]
        add([],m,-1)
    add(t,[],-1)
    for i in V:
        j,k=[h for h in V if h!=i]
        add([p(j,k),p(k,j)],[t[i]],-1)
        if branches[i]:
            add([p(j,i),p(k,i)],[s[i]],1)
            add([s[i]],[t[j],p(k,i)],-1)
            add([s[i]],[t[k],p(j,i)],-1)
        else:add([s[i]],[p(j,i),p(k,i)],-1)
    return R
def order(code):return [r.copy()for r in cached(code)]
def bounds():
    ret=[]
    for c in codes():
        z=next(global_bound(order(c),[[0]*12+[1]],12))
        if z>0:ret.append((c,z))
        else:
            assert z==0
            certificates['rejected'][orderid[c]]=sparse(local_ids(),trace)
    return ret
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
        elif row[-2]:row[-2]=0
    v.append([0]*12+[-1,1])
    for key,q in fields():
        for s in (-1,1):
            tests.append([s*(int(k in q)-int(k>0 and -k in q)) for k in range(12)]+[3])
    y=[]
    ff=[]
    for i,b in enumerate(global_bound(v,tests,12)):
        y.append(b)
        if b==3:
            fid=[q if val>0 else -q for q,val in zip(local_ids(),tests[i]) if val]
            ff.append([sorted(fid),sparse(local_ids(),trace,True)])
    certificates['fields'][orderid[c]]=ff
    assert min(y)>=1 and max(y)<=5
    return [(3-a,b-3)for a,b in zip(y[::2],y[1::2])]
def run(M,allcodes):
    records=[]
    for c,z in allcodes:
        if Fraction(z)<=0:continue
        p=project(c,M)
        if not all(l<h for l,h in p):continue
        records.append((c,[(str(l),str(h))for l,h in p]))
    print(M,'projected',len(records),flush=True)
    return records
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
    val=next(global_bound(R,[[0]*D+[1]],D))
    if val<=0:
        assert val==0
        names=[0]*D
        for (a,b),i in keys.items():names[i]=name_of(a,b)
        certificates['incompatible'].append([sorted([i,orderid[db[v][0]]]for i,v in sel.items()),sparse(names,trace)])
    return val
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
    @lru_cache(None)
    def compatibles(i,j,b):
        row=db[b][0][0]
        left={tuple(triples[i][s]for s in e):x for e,x in zip(edges,row)}
        shared=[(ix,left[t]) for ix,t in enumerate(combinations(triples[j],2))if t in left]
        return sum(1<<k for k in range(N)if all(db[k][0][0][ix]==x for ix,x in shared))
    depth=Counter()
    states=[(1<<N)-1]*10
    @lru_cache(None)
    def pair(i,j,b):
        return mask(i,j,b)&compatibles(i,j,b)
    def closure(sel,cur):
        pending=[i for i in range(10)if i not in sel]
        while True:
            changed=False
            for i in pending:
                u=cur[i]
                while u:
                    b=(u&-u).bit_length()-1
                    u&=u-1
                    if any(not (pair(i,j,b)&cur[j]) for j in pending if i!=j):
                        cur[i]^=1<<b
                        if not cur[i]:return False
                        changed=True
            if not changed:return True
    def branch(sel,cur):
        depth[len(sel)]+=1

        if not closure(sel,cur):return None
        if len(sel)>=3 and joint(sel,db,triples)<=0:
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
                new[j]&=mask(i,j,t)&compatibles(i,j,t)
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
    import sys
    if not __debug__:raise RuntimeError('Assertions required.')
    print('Local systems',len(list(codes())),flush=True)
    orderid={c:i for i,c in enumerate(codes())}
    opts=bounds()
    print('Positive',len(opts),'options',flush=True)
    for a in [0]:
        M=int(a)
        sol=clique(M,run(M,opts))
        if sol:raise ArithmeticError('Search did not close')
    print('Dual certificates',len(certificates['rejected']),sum(map(len,certificates['fields'].values())),len(certificates['incompatible']),flush=True)
    if '--export' in sys.argv:
        Path('Triple-Dual.json').write_text(json.dumps(certificates,separators=(',',':'))+'\n','ascii',newline='\n')
