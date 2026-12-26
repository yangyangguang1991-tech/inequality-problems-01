# SPDX-License-Identifier: MIT
"""Second signed-kernel moment for the exchange example, by integer arithmetic."""
from math import lcm
from runpy import run_path
from pathlib import Path
ref = run_path(str(Path(__file__).with_name("Exchange-Sign.py")))
Z,a,b,combination,dot,product,parity,act,kernel,F = (
    ref[k] for k in ("Z","a","b","combination","dot","product","parity","act","kernel","F")
)

def main():
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    X=[[int(i==j)for i in range(7)]+list(col) for j,col in enumerate(zip(*Z))]
    Y=[[-z for z in row]+[int(i==j)for i in range(9)]for j,row in enumerate(Z)]
    x=combination(a,Y)
    y=combination(b,Y)
    N=dot(x,x)*dot(y,y)-dot(x,y)**2
    assert N>0 and all(dot(v,w)==0 for v in X for w in (x,y))
    labels=[s for s in product(range(16),repeat=2) if parity(*s)<0]
    m=8
    coeff={s:dot(x,act(s,y))for s in labels}
    assert sum(t*t for t in coeff.values())==m*N
    z={s:kernel(X,s)for s in labels}
    u={s:act(s,z[s])for s in labels}
    scale=10**12
    high=low=0
    for s,t in product(labels,repeat=2):
        chi=parity(s[0],t[1])*parity(s[1],t[0])
        num=chi*coeff[s]*coeff[t]*dot(u[s],u[t])*dot(z[s],z[t])
        den=m*m*N*dot(z[s],z[s])*dot(z[t],z[t])
        low+=scale*num//den
        high-=(-scale*num)//den
    assert F(-49,10000)<F(low,scale)<=F(high,scale)<F(-48,10000)
    print("Skew labels with nullity one:",len(z))
    print("Squared area:",N)
    print("Exchange interval in units of 1/10^12:",low,high)
    r={s:dot(z[s],z[s]) for s in labels}
    common=lcm(*r.values())
    m1=m2=0
    for s in labels:
        row=[0]*16
        for t in labels:
            chi=parity(s[0],t[1])*parity(s[1],t[0])
            c=chi*coeff[t]*dot(u[s],u[t])*(common//r[t])
            for j,w in enumerate(z[t]):
                row[j]+=c*w
        m1+=(common//r[s])*coeff[s]*dot(row,z[s])
        m2+=(common//r[s])*dot(row,row)
    h1=F(m1,m*m*N*common**2)
    h2=F(m2,m**3*N*common**3)
    assert F(low,scale)<=h1<=F(high,scale)
    assert h1<0<h1+h2/3
    print("First moment, second moment and the correction")
    for v in (h1,h2,h1+h2/3):
        print("Lower endpoint in units of 1/10^12:",v*scale//1)
if __name__=="__main__":
    main()
