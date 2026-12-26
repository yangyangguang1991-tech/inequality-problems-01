"""AN2. Exact rational checks of the small logical register and the final plane."""
from fractions import Fraction as F
from math import comb
import json
if not __debug__:raise RuntimeError('Enable assertions')
def test(fn,a,b,n):
    # convert forward differences on i/n into ordinary, then Bernstein, coefficients
    d=[fn(a+(b-a)*i/n) for i in range(n+1)]
    p=[F(0)]*(n+1)
    u=[F(1)]
    for j in range(n+1):
        for i,x in enumerate(u):p[i]+=d[0]*x
        d=[v-w for w,v in zip(d,d[1:])]
        u=[(x*n-y*j)/(j+1) for x,y in zip([F(0)]+u,u+[F(0)])]
    c=[sum(p[i]*comb(k,i)/comb(n,i) for i in range(k+1)) for k in range(n+1)]
    assert min(c)>0
    return (len(c),str(min(c)))
o=F(1)
eps=F('.602')
rows=[]
# 4t(1-t)=1/2 between .1464 and .14645. Use the larger bound 4t(1-t) through .14645.
for i,j in [(6,16),(16,'146.45'),('146.45',500)]:
    a=F(str(i))/1000;b=F(str(j))/1000
    for tip in range(2):
        def gap(t):
            x=1-t;r=t if b<o/2 else F('.14645');c=x*x+tip*r*t
            v=(c*c+2*r*x*(1-c))/4+3*c/8+(o/2 if b==o/2 else 4*t*x)*(1-c)
            return eps+(F('.01375') if i==6 else 0)-v
        rows.append(test(gap,a,b,4))
# lower bound for z as a function of y, with positive denominator cleared
for typ in range(3):
    def gap(y):
        n=F('.0106')-y*y;d=F('.18')-y
        return [n-F('.036')*d,n+(y-F('.117'))*d,y*n-F('.003')*d][typ]
    rows.append(test(gap,F('.058'),F('.084'),3))
print(json.dumps(rows))
