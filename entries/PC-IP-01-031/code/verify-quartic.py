"""Run with Python 3.8+ from any directory. Keep duals-quartic.json beside this file."""
from collections import defaultdict
from itertools import combinations_with_replacement as combos
from math import comb
from pathlib import Path
import json
if not __debug__:raise RuntimeError("Enable Python assertions.")
data=json.loads(Path(__file__).with_name("duals-quartic.json").read_bytes())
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
# Independent check of the old 107-row obstruction, scaled by four.
assert len(rows)==98
base=rows.copy()
for I in X:
    append([(d(I,J),1) for J in N]+[(w(I),-1),(w(V),32),(d(V,V),32)],128)
append([(w(I),-1) for I in N]+[(d(I,J),1) for I in N for J in N]+[(w(V),64),(d(V,V),64)],256)
z=[0]*44
z[w(X[1])],z[w(V)],z[d(V,V)],z[d(V,X[1])]=5,10,5,5
assert len(rows)==107
assert all(sum(x*y for x,y in zip(a,z))<=4*b for a,b in rows)
assert z[w(V)]+z[d(V,V)]+z[d(V,X[1])]==20
a=[0,1,0,2,0,0,0,0]
left=sum(4*a[i]*a[j]*z[d(I,J)] for i,I in enumerate(X) for j,J in enumerate(X))
left+=sum(3*a[i]**2*z[w(I)] for i,I in enumerate(X))
right=4*(7*sum(v*v*n for v,n in zip(a,[1,2,2,2,2,2,2,1]))+56*a[0]*a[7])
assert left-right==15
rows[:]=base
for I in X:
    append([(d(I,J),1) for J in N]+[(w(I),-1),(w(V),4),(d(V,V),4)],16)
append([(w(I),-1) for I in N]+[(d(I,J),1) for I in N for J in N]+[(w(V),8),(d(V,V),8)],32)
for I in units[:2]:
    append([(d(V,I),1),(w(V),1),(d(V,V),1)],4)
assert len(rows)==109
common=rows.copy()
def constraints(m,n):
    # Derive the last rows by linear interpolation in t=w_V-2.
    from fractions import Fraction as Q
    rows[:]=common
    a,b=Q(m,8),Q(n,8)
    def interp(f,terms):
        slope=(f(b)-f(a))/(b-a)
        intercept=f(a)-slope*(a+2)
        assert (64*slope).denominator==(64*intercept).denominator==1
        append([(j,64*s) for j,s in terms]+[(w(V),int(-64*slope))],int(64*intercept))
    interp(lambda t:2-3*t+3*t*t,[(d(V,V),1)])
    append([(d(V,U),8),(w(U),m-8)])
    interp(lambda t:2+(1-t)**2,[(d(I,J),1) for I in (V,U) for J in (V,U)])
    assert len(rows)==112
def audit_duals(data):
    checked=set()
    strictly_below=0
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
        assert rhs<=den*t and all(a>=den*b for a,b in zip(lhs,c))
        strictly_below+=int(rhs<den*t)
        checked.add(tuple(c+[t]))
    return checked,strictly_below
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
def all_targets():
    all_coefficients=[]
    for order in ('abc','acb','cab'):
        def ray(j,h):
            return tuple(int(letter in order[3-j:]) for letter in 'abc')+(h,)
        all_coefficients+=polys([ray(0,1)]+[ray(j,8) for j in (1,2,3)])

        for l,r in zip([8,5,4,3,2],[5,4,3,2,1]):
            for cut in (1,2,3):
                all_coefficients+=polys([ray(i,l) for i in range(1,cut+1)]+[ray(i,r) for i in range(cut,4)])
    assert len(all_coefficients)==4032
    return set(all_coefficients)
out=[]
assert len(data)==6888
obj=all_targets()
assert len(obj)==2296
for m,n in [(0,1),(1,2),(2,4)]:
    certs=[q[1:] for q in data if q[0]==[m,n]]
    constraints(m,n)
    found,strict=audit_duals(certs)
    assert len(certs)==2296 and obj==found
    out.append(dict(range=[m,n],positions=4032,rows=len(rows),certificates=len(certs),
                    checks=len(certs)*45,maxDen=max(v[-1] for v in certs),strict=strict))
print(json.dumps(out))
