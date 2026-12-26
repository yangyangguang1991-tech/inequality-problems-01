"""AL3. Initial-segment counts and three spectra. No nonstandard libraries."""
import json
from itertools import product
from collections import Counter
from fractions import Fraction
if not __debug__:raise RuntimeError("Enable assertions")
def value(steps):
    n=max(steps)
    h=1
    while h<n:h*=2
    mu=[sum(int(x<j) for j in steps) for x in range(h)]
    raw=sum(mu[x]*mu[y]*mu[z]*mu[x^y^z] for x,y,z in product(range(h),repeat=3))
    return dict(steps=steps,raw=raw,trace=sum(mu),normalized=str(Fraction(raw,sum(mu)**4)))
def expansion(q):
    out=Counter()
    for L in product((1,2,3),repeat=4):
        a,b,c,d=[j*q for j in L]
        v=sum((x^y^z)<d for x,y,z in product(range(a),range(b),range(c)))
        assert v%q**3==0
        out[L.count(1),L.count(2)]+=v//q**3
    return [out[j,k-j] for k in range(5) for j in range(k,-1,-1)]
poly=[21,28,56,18,60,60,4,24,48,32,1,4,12,16,8]
for q in (1,2,4,8):assert expansion(q)==poly
examples=[value(t) for t in [[1,2,3,4],[1,2,4,7,8],[1,2,3,4,8,12,16]]]
print(json.dumps(dict(coefficients=poly,examples=examples)))
