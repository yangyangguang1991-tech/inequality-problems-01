# SPDX-License-Identifier: MIT
"""A strict order check for 005. Requires Python 3.11+, no external packages."""
import itertools as it
import json
from collections import Counter
from pathlib import Path

def require(b):
    if not b:
        raise ValueError("certificate or covering argument failed")

def code(i, *others):
    return 1+i+5*sum(1<<j for j in (i,)+others)

Z = 1000
nodes = Counter()
T = list(it.combinations(range(5),3))
I = range(3)
E = list(it.combinations(I,2))
S = [code(i) for i in I]
A = [code(i,*(j for j in I if i != j)) for i in I]
P = [[code(i,j) if j != i else S[i] for j in I] for i in I]

# An identifier names a coarse branch. No inequalities are read from the
# enumeration used by the certificate generator.
def index():
    for lab in it.product(range(3),repeat=3):
        double = [i for i in I if sum(i in e and x == 2 for e,x in zip(E,lab)) == 2]
        for order in it.product(range(2),repeat=len(double)):
            for signs in it.product(range(2),repeat=3):
                yield lab,order,signs

def ordered_cases():
    # Each row is a linear form that must be strictly positive at zero.
    for perm in it.product(*[list(it.permutations(p)) for p in P]):
        rank = {x:j for row in perm for j,x in enumerate(row)}
        labels = tuple(0 if rank[P[i][j]]>rank[S[i]] else
                       1 if rank[P[j][i]]>rank[S[j]] else 2 for i,j in E)
        order = []
        for i in I:
            if sum(q==2 and i in e for e,q in zip(E,labels))==2:
                j,k = (v for v in I if v!=i)
                order.append(int(rank[P[i][j]]>rank[P[i][k]]))
        rows = set()
        def add(*row):
            rows.add(tuple(sorted(row)))
        add(*A)
        for line in perm+(S,):
            for x,y in it.combinations(line,2):
                add(y,-x)
        for i in I:
            j,k = [v for v in I if i!=v]
            add(P[j][k],P[k][j],-A[i])
        # All orientations, including every possible mark on a free pair.
        for assignment in it.product(*E):
            terms = [[S[i]] for i in I]
            for e,q in zip(E,assignment):
                terms[q].append(P[q][sum(e)-q])
            add(*(-min(r,key=rank.__getitem__) for r in terms))
        common = rows.copy()
        for signs in it.product(range(2),repeat=3):
            rows = common.copy()
            for i in I:
                j,k = [v for v in I if i!=v]
                a,b = P[j][i],P[k][i]
                if signs[i]:
                    add(a,b,-S[i])
                    add(S[i],-a,-A[k])
                    add(S[i],-b,-A[j])
                else:
                    add(S[i],-a,-b)
            yield (labels,tuple(order),signs),rows

def lift(u,tri):
    if u<0:
        return -lift(-u,tri)
    bits,i = divmod(u-1,5)
    require(0<=i<3 and 0<bits<8 and bits>>i&1)
    return 1+tri[i]+5*sum(1<<tri[j] for j in I if bits>>j&1)

def dot(rows,proof,field=()):
    # Forget the threshold entirely. At a generic strict solution even the
    # ordering comparisons are strict. Any positive combination remains strict.
    require(len(proof)>0)
    c = Counter()
    for weight,*raw in proof:
        require(type(weight) is int and weight>0 and all(type(x) is int and x for x in raw))
        r = tuple(sorted(x for x in raw if abs(x)!=Z))
        require(r in rows and r)
        for x in r:
            c[abs(x)] += weight if x>0 else -weight
    if field:
        require(len(set(map(abs,field)))==len(field))
        v = max(map(abs,c.values()))
        require(v>0)
        for x in field:
            require(type(x) is int and x)
            c[abs(x)] += v if x>0 else -v
    require(all(t==0 for t in c.values()))

def search(groups,forbidden):
    # An exact cover by choices from ten groups. Each choice has a set of
    # required negative fields. Also enforce the forbidden partial selections.
    edges = {}
    full = (1<<len(groups[0]))-1
    for i,u in enumerate(groups):
        for n,(e,f) in enumerate(u):
            for j,v in enumerate(groups):
                if i==j:
                    continue
                neg = {tuple(sorted(-x for x in a)) for a in f}
                edges[i,n,j] = sum(1<<m for m,(h,r) in enumerate(v)
                                     if not neg.intersection(r) and all(h.get(a,b)==b for a,b in e.items()))
    def branch(dom,clauses):
        nodes[10-len(dom)]+=1
        if not dom:
            raise ArithmeticError("a full selection survived")
        while True:
            old=dom.copy()
            keep=[]
            for clause in clauses:
                if any(not (dom[i]>>j&1) for i,j in clause):
                    continue
                if len(clause)==1:
                    i,j=clause[0]
                    dom[i]&=~(1<<j)
                else:
                    keep.append(clause)
            clauses=keep
            for i in sorted(dom,reverse=True):
                for n in indices(dom[i]):
                    if any(not (dom[j]&edges[i,n,j]) for j in dom if j!=i):
                        dom[i]&=~(1<<n)
                if not dom[i]:
                    return
            if old==dom:
                break
        # Reverse the usual tie order. Project the stored exclusions as
        # decisions are made, so singleton clauses need no further branching.
        i=min(dom,key=lambda a:(dom[a].bit_count(),-a))
        for n in indices(dom[i]):
            new={j:g&edges[i,n,j] for j,g in dom.items() if i!=j}
            cs=[[(a,b) for a,b in clause if a!=i] for clause in clauses
                if all(a!=i or b==n for a,b in clause)]
            require(all(cs))
            branch(new,cs)
    def indices(x):
        while x:
            yield x.bit_length()-1
            x ^= 1<<(x.bit_length()-1)
    branch(dict.fromkeys(range(10),full),forbidden)

def main():
    cert=json.loads(Path(__file__).with_name("Triple-Dual.json").read_text("ascii"))
    cases=list(index())
    require(len(cases)==len(set(cases))==320)
    good=sorted(map(int,cert["fields"]))
    bad=sorted(map(int,cert["rejected"]))
    require(sorted(good+bad)==list(range(len(cases))))
    common={}
    count=0
    for typ,rows in ordered_cases():
        count+=1
        common[typ]=common.get(typ,rows)&rows
    require(count==1728 and set(common)==set(cases))
    print("Fine orders",count,"coarse branches",len(common))
    for j in bad:
        dot(common[cases[j]],cert["rejected"][str(j)])
    fields={}
    for j in good:
        data=cert["fields"][str(j)]
        for f,p in data:
            require(bool(f))
            dot(common[cases[j]],p,f)
        fields[j]=[f for f,p in data]
    groups=[[] for tri in T]
    lifted={}
    for i,tri in enumerate(T):
        for j in good:
            lifted[i,j]={tuple(sorted(lift(v,tri) for v in r)) for r in common[cases[j]]}
            groups[i].append((dict(zip(it.combinations(tri,2),cases[j][0])),
                              {tuple(sorted(lift(x,tri) for x in f)) for f in fields[j]}))
    forbidden=[]
    for selected,proof in cert["incompatible"]:
        require(len(dict(selected))==len(selected))
        dot(set.union(*(lifted[i,j] for i,j in selected)),proof)
        forbidden.append([(i,good.index(j)) for i,j in selected])
    print("Local contradictions",len(bad),"strict signs",sum(map(len,fields.values())),
          "joint contradictions",len(forbidden),flush=True)
    search(groups,forbidden)
    print("Reverse search",sorted(nodes.items()))
    print("No complete selection. No strict improvement over 7/12.")

if __name__=="__main__":
    main()
