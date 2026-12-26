"""AL1. Exact interval proof of the three scalar estimates, with no optimizer."""
import json
from fractions import Fraction as F
from collections import Counter
if not __debug__:raise RuntimeError("Enable assertions")
def prove(i):
    table=Counter()
    deepest=0
    def check(a,b,l,h,level):
        nonlocal deepest
        deepest=max(deepest,level)
        if l>b:table['empty']+=1;return
        y=min(h,max(l,F(1,2)))
        f=y*(1-y)
        J=(b*b+h*h)/2
        D=(2-b)**2/2
        S=a-(a*a+h*h)/4
        A=2*f+[F(7,2),3,F(7,4)][i]*f*f-S
        if A<0:table['negative']+=1;return
        Q=D-[0,3*f*f,J][i]
        P=b-D+2*(b-l)
        if b+h<2 and Q>0:
            if P<0:table['slope']+=1;return
            if Q*(a-h)*(2-b-h)>A*P:table['strict']+=1;return
        assert level<40
        if b-a>=h-l:
            m=(a+b)/2
            check(a,m,l,h,level+1);check(m,b,l,h,level+1)
        else:
            m=(l+h)/2
            check(a,b,l,m,level+1);check(a,b,m,h,level+1)
    check(F(7,10),F(5,4),F(0),F(19,25),0)
    return dict(case=i+1,leaves=sum(table.values()),depth=deepest,counts=dict(sorted(table.items())))
print(json.dumps([prove(i) for i in range(3)]))
