# SPDX-License-Identifier: MIT
"""Check the first two scaled coefficients by enumerating all edge subsets."""
from itertools import combinations

def require(b):
    if not b:
        raise ArithmeticError("coefficient mismatch")

def test(n,edges,x):
    # Formal, normalized local coefficients. Single insertions are imaginary.
    # An even number of odd-degree sheets gives a real product.
    def m(u):return u+2
    def derivative(u):return u+3
    def f(u,v):return 0 if u==v else (u+1)*(v+1)
    def val(S):
        deg=[[] for _ in range(n)]
        scale=1
        for i,j,u,v,w in S:
            deg[i].append(u)
            deg[j].append(v)
            scale*=w
        excess=sum(max(len(a)-1,0) for a in deg)
        if excess>1:
            return 0,0
        scale*=(-1)**(sum(len(a)%2 for a in deg)//2)
        c,d=scale,0
        for a in deg:
            if not a:
                t,s=x,3*x*x
            elif len(a)==1:
                t,s=m(a[0]),-x*derivative(a[0])
            else:
                t,s=f(*a),0
            c,d=c*t,d*t+c*s
        return (0,c) if excess else (c,d)
    raw=[0,0]
    for k in range(len(edges)+1):
        for a in combinations(edges,k):
            t,s=val(a)
            raw[0]+=t
            raw[1]+=s
    graph=[e for e in edges if e[0]!=e[1]]
    def matching(vertices):
        if not vertices:
            return 1,0
        i=min(vertices)
        a,b=matching(vertices-{i})
        main,change=x*a,x*b+3*x*x*a
        for j,k,u,v,w in graph:
            if i not in (j,k) or not {j,k}<=vertices:
                continue
            c,d=matching(vertices-{j,k})
            main-=w*m(u)*m(v)*c
            change+=w*x*(derivative(u)*m(v)+derivative(v)*m(u))*c-w*m(u)*m(v)*d
        return main,change
    allv=set(range(n))
    p,q=matching(allv)
    for i,j,u,v,w in edges:
        if i==j:
            q+=w*f(u,v)*matching(allv-{i})[0]
    for (a,b,u,v,w),(c,d,r,s,h) in combinations(graph,2):
        used={a,b,c,d}
        if len(used)!=3:
            continue
        t=next(iter({a,b}&{c,d}))
        y,z=(u,v) if t==a else (v,u)
        i,j=(r,s) if t==c else (s,r)
        q-=w*h*f(y,i)*m(z)*m(j)*matching(allv-used)[0]
    require([p,q]==raw)

def main():
    for n in (2,3,4,5):
        edges=[(i,(i+1)%n,1,2,3) for i in range(n)]
        edges.extend((i,n-1-i,3,2,5) for i in range(n))
        edges.append((0,0,2,3,7))
        for x in range(-4,5):
            test(n,edges,x)
    print("Formal coefficient comparisons",36)
    print("Loops, parallel edges and two-edge paths included")
if __name__=="__main__":
    main()
