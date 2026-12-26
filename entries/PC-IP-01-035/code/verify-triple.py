"""Run with Python 3.8+ from any directory. Keep duals-triple.json beside this file."""
from collections import defaultdict
from itertools import combinations_with_replacement as combos
from math import comb
from pathlib import Path
import json
if not __debug__:raise RuntimeError("Enable Python assertions.")
data=json.loads(Path(__file__).with_name("duals-triple.json").read_bytes())
# Rebuild the inequalities in the exact order of the article, using sets.
U=frozenset('abc')
X=[frozenset(s) for s in ('','a','b','ab','c','ac','bc','abc')]
units=[X[1],X[2],X[4]]
pairs=list(combos(X,2))
def w(i):return X.index(i)
def d(i,j):return 8+pairs.index(tuple(sorted([i,j],key=w)))
rows=[]
def append(terms,rhs=0):
    coef=[0]*44
    for j,v in terms:
        coef[j]+=v
    rows.append((coef,rhs))
for I in X:
    for bit in units:
        for keep in (False,True):
            append([(d(I,J),1) for J in X if (bit<=J)==keep]+[(w(I),-1)])
    a=len(I)
    append([(w(I),4-a)]+[(w(I|b),1) for b in units if not b<=I],comb(5,3-a))
    append([(w(I),1+a)]+[(w(I-b),1) for b in units if b<=I],comb(5,5-a))
for I in X:
    for V in (X[0],U):
        append([(d(I,J),1) for J in X if len(V^J)==1]+[(w(I),-1),(d(V,V),4)],4)
for b in units:
    append([(w(b),1)],2)
for b in units:
    for c in units:
        if b!=c:append([(w(b),1),(w(b|c),1)],4)
for b in [X[3],X[5],X[6]]:
    append([(w(b),3),(d(b,b),2)],10)
for b in units:
    for c in units:
        if b!=c:append([(w(b),2),(w(b|c),3)],10)
V=X[3]
N=[J for J in X if len(V^J)==1]
common=rows.copy()
def constraints(small):
    rows[:]=common
    if not small:append([(w(V),1)],2)
    def extra(mult):
        return ([(w(V),32*mult),(d(V,V),32*mult)],128*mult) if small else ([(d(V,V),15*mult)],30*mult)
    for I in X:
        a,b=extra(1)
        append([(d(I,J),1) for J in N]+[(w(I),-1)]+a,b)
    a,b=extra(2)
    append([(w(I),-1) for I in N]+[(d(I,J),1) for I in N for J in N]+a,b)
    assert len(rows)==(107 if small else 108)
def audit_duals(data):
    checked=set()
    for c,t,y,den in data:
        assert all(type(u)==int for u in c+[t]+y+[den])
        assert len(y)==len(rows) and min(y)>=0 and den>0 and len(c)==44
        lhs=[0]*44
        rhs=0
        for (row,h),n in zip(rows,y):
            if n:
                rhs+=n*h
                for j,x in enumerate(row):
                    lhs[j]+=n*x
        assert rhs==den*t and all(a>=den*b for a,b in zip(lhs,c))
        checked.add(tuple(c+[t]))
    return checked
def polys(vertices):
    # Multiply the two cubics in exponent-vector form.
    zero=(0,0,0,0)
    def prod(a,b):
        r=defaultdict(int)
        for i,s in a.items():
            for j,t in b.items():
                r[tuple(u+v for u,v in zip(i,j))]+=s*t
        return r
    coords=[{tuple(int(i==j) for i in range(4)):x for j,x in enumerate(col) if x} for col in zip(*vertices)]
    Z={}
    for I in X:
        poly={zero:1}
        for j,bit in enumerate(units):
            poly=prod(poly,coords[j if bit<=I^V else 3])
        Z[I]=poly
    obj=defaultdict(lambda:[0]*45)
    for I,J in pairs:
        for exp,h in prod(Z[I],Z[J]).items():
            a=obj[exp]
            if I==J:
                a[w(I)]+=3*h
                a[-1]+=7*(2 if 0<len(I)<3 else 1)*h
            if not I and J==U:a[-1]+=56*h
            a[d(I,J)]+=(4 if I==J else 8)*h
    assert len(obj)==84 and all(sum(e)==6 for e in obj)
    return [tuple(a) for a in obj.values()]
def all_targets(small):
    all_coefficients=[]
    for order in ('abc','acb','cab'):
        def ray(j,h):
            return tuple(int(letter in order[3-j:]) for letter in 'abc')+(h,)
        all_coefficients+=polys([ray(0,1)]+[ray(j,12 if small else 8) for j in (1,2,3)])
        if small:continue
        for l,r in zip([8,5,4,3,2],[5,4,3,2,1]):
            for cut in (1,2,3):
                all_coefficients+=polys([ray(i,l) for i in range(1,cut+1)]+[ray(i,r) for i in range(cut,4)])
    assert len(all_coefficients)==(252 if small else 4032)
    return set(all_coefficients)
out=[]
assert len(data)==2
for small,certs in zip([True,False],data):
    constraints(small)
    obj=all_targets(small)
    assert obj==audit_duals(certs)
    assert len(certs)==len(obj)==(196 if small else 2296)
    out.append(dict(small=small,positions=252 if small else 4032,rows=len(rows),
                    certificates=len(certs),checks=len(certs)*45,maxDen=max(a[-1] for a in certs)))
print(json.dumps(out))
