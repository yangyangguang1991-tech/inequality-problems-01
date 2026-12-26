"""AM3. Compute the sorted value by directly listing affine maps."""
from itertools import product
from fractions import Fraction
import json
if not __debug__:raise RuntimeError("Enable assertions")
def example(z):
    d=1
    while d<len(z):d*=2
    u=z+[0]*(d-len(z))
    v=sum(u[a]*u[b]*u[c]*u[a^b^c]*u[e]*u[a^b^e]*u[a^c^e]*u[b^c^e]
          for a,b,c,e in product(range(d),repeat=4))
    return [v,str(Fraction(v,sum(x*x for x in u)**4))]
rows=[[9,6,3,1],[29,19,10],[34,21,17,9],[15,15,12,5],[14,12,9,9,6,6,3,3],[7,6,5,4]+[3]*4+[2]*4+[1]*4]
print(json.dumps([example(z) for z in rows]))
