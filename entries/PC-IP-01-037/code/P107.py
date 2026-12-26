"""AL2. Every diagonal binary pair in dimension eight and all quarter steps."""
from itertools import combinations
from collections import Counter
import json
if not __debug__:raise RuntimeError("Enable assertions")
n=8
def eigen(b):
    return [sum(b[i]*b[i^h] for i in range(n)) for h in range(n)]
def parts(A):
    G={0}
    for h in A:G|={i^h for i in G}
    return sorted({tuple(sorted(i^h for h in G)) for i in range(n)})
def sharp(b,blocks,A,p):
    active=[L for L in blocks if not (all(b[x]==0 for x in L) or all(b[x]==4 for x in L))]
    if not active:return True
    if len(active)>1:return False
    L=active[0]
    for fixed in (0,4):
        R=[i for i in L if b[i]!=fixed]
        if sum(abs(b[i]-fixed) for i in R)<4*p and all(i^j in A for i in R for j in R):
            return True
    return False
def allb():
    for z in range(n+1):
        for E in combinations(range(n),z):
            b=[4*int(i in E) for i in range(n)]
            yield b
            for i in range(n):
                if i in E:continue
                for j in (1,2,3):
                    c=b.copy();c[i]=j;yield c
cases=[]
for p in (1,2,4,8):
    choices=[(set(A),parts(A)) for A in combinations(range(n),p)]
    counts=Counter()
    for b in allb():
        c=eigen(b)
        s,r=divmod(sum(b),4*p)
        target=s*(4*p)**2+r*r
        assert sum(sorted(c,reverse=True)[:p])<=target
        if b==sorted(b,reverse=True):assert sum(c[:p])==target
        for A,blocks in choices:
            v=sum(c[x] for x in A)
            assert v<=target and (v==target)==sharp(b,blocks,A,p)
            counts['pairs']+=1
            counts['sharp']+=int(v==target)
            counts['nonintegral']+=int(sum(b)%4!=0)
    cases.append([p,counts['pairs'],counts['sharp'],counts['nonintegral']])
print(json.dumps(cases))
