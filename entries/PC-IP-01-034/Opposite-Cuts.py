# SPDX-License-Identifier: MIT
"""Exact scalar payment tests and finite checks of the odd-dimensional argument."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

def charges():
    a = F(4,27*46**2)
    b = F(256,3125*46**4)
    assert F(7,4)*16*1200/200 == 168
    assert F(7,4)*56/200 < 1-F(101,200)
    assert 10*F(1,200) <= F(1,20)
    assert 4*6 < 5**2  # (sqrt(6)+1)^2 < 12
    assert F(5,4)*12 == 15
    assert F(56,3)**2*2 > 26**2 and F(56,3)**2/2 > 13**2
    r=F(99,70)
    assert r*r>2 and F(99,140)**2>F(1,2)
    assert F(99,140)+F(1,5)+F(1,26)<1
    assert (1-2*r/3)*56 > r+1
    assert (2*r+1)**2 < 13*F(9,4)
    assert (2*r+1+r/2)**2<21 and (F(11,2)*10)**2 < 56**2
    margins=[
        1-168*60*a,
        1-168*90*F(2,3)**4*a,
        128**2-168*45,
        64**2-168*240*F(32,63)**4,
        F(4,9)-168*135*F(2,3)**4*a,
        1-168*135*21**2*b,
        1-168*960*F(50,99)**4*F(11,2)**4*b,
    ]
    assert min(margins)>0
    print("Seven gap comparisons:", " ".join(map(str,margins)))

def cycles(n):
    # Affinity in each sign mean reduces a fixed-point-free permutation to vertices.
    signs=list(product((-1,1),repeat=n))
    count=0
    for p in permutations(range(n)):
        if any(i==j for i,j in enumerate(p)):
            continue
        count+=1
        assert min(n+sum(x[i]*x[j] for i,j in enumerate(p)) for x in signs)>=2
    assert count==sum((-1)**i*(factorial(n)//factorial(i)) for i in range(n+1))
    print("Dimension",n,"derangements",count,"sign tests",len(signs)*count)

def incomplete(n):
    # Integer real and imaginary components with common denominator five.
    # Both wedge formulas are compared before completing either marginal.
    for seed in range(21):
        P=[(3,4),(4,3),(0,5),(5,0)]
        l=[P[(i+seed)%4] for i in range(n)]
        mass=0
        rows=[0]*n
        cols=[0]*n
        for j in range(n):
            x=[0j]*n
            y=[0j]*n
            x[j]=3j
            y[(j+seed)%n]=4
            if n>1:
                x[(j+1)%n]=4
                y[(j+seed+1)%n]=3j if seed%2==0 else -3j
            for i in range(n):
                rows[i]+=int((x[i]*x[i].conjugate()).real)
                cols[i]+=int((y[i]*y[i].conjugate()).real)
            u=[p*z for (p,q),z in zip(l,x)]
            v=[q*z for (p,q),z in zip(l,y)]
            square=lambda z:int((z*z.conjugate()).real)
            f=sum(square(u[i]*v[k]-u[k]*v[i]) for i in range(n) for k in range(i))
            assert f==sum(map(square,u))*sum(map(square,v))-square(sum(z.conjugate()*w for z,w in zip(u,v)))
            mass+=f
        assert max(rows+cols)<=25 and mass<=25**4*(n//2)
    print("Complex wedge checks",n,21)


def transitions():
    # Entries are Gaussian integers; each frame vector has norm four.
    # Every complex sum and product below has integral real and imaginary
    # parts less than 2**40 in magnitude before exact conversion to int.
    from itertools import combinations
    from random import Random
    rng = Random(502)
    D=16
    M=16
    sg=lambda a,b: (-1)**((a&b).bit_count())
    sq=lambda x: int(x.real)**2+int(x.imag)**2
    pairs=list(combinations(range(2,9),2))
    planes={}
    for a,b,c,d in combinations(range(D),4):
        if a^b^c^d==0:
            planes.setdefault(tuple(sorted([a^b,a^c,a^d])),[]).append((a,b,c,d))
    assert len(planes)==35
    perms=[]
    for pi in permutations(range(4)):
        eps=(-1)**sum(pi[i]>pi[j] for i,j in combinations(range(4),2))
        perms.append((*pi,eps))
    def direct(u):
        tot=0
        for i,j in pairs:
            for group in planes.values():
                val=0
                for t in group:
                    val+=sum(e*u[0][t[a]]*u[1][t[b]]*u[i][t[c]]*u[j][t[d]]
                             for a,b,c,d,e in perms)
                tot+=sq(val)
        return tot
    def mix(u):
        idx=list(range(D))
        rng.shuffle(idx)
        phases=[rng.choice([1,-1,1j,-1j]) for j in idx]
        return [[sum(sg(i%4,j)*phases[i//4*4+j]*v[idx[i//4*4+j]]
                     for j in range(4)) for i in range(D)] for v in u]
    for case in range(6):
        u=[[int(i==j) for i in range(D)] for j in range(9)]
        if case:
            u=mix(mix(u))
        else:
            u=[[4*x for x in v]for v in u]
        assert all(sum(u[i][a]*u[j][a].conjugate() for a in range(D))==M*int(i==j)
                   for i in range(9) for j in range(9))
        V=D*direct(u)
        B=C=C2=L=R=T=Um=Up=H=0
        for a,b in product(range(D),repeat=2):
            skew=sg(a,b)<0
            phase=1j if skew else 1
            w=[[phase*sg(b,t)*v[t] for t in range(D)] for v in u]
            mat=[[sum(ui[t^a].conjugate()*v[t] for t in range(D)) for v in w] for ui in u]
            f=int((mat[0][0]+mat[1][1]).real)
            g=int(sum(mat[i][i] for i in range(2,9)).real)
            v=sum(sq(mat[i][j]) for i in range(2) for j in range(2,9))
            p=sum(sq(mat[i][j]) for i,j in product(range(2),repeat=2))
            q=sum(sq(mat[i][j]) for i,j in product(range(2,9),repeat=2))
            B+=f*f*g*g
            C+=g*g*p
            C2+=f*f*q
            L+=f*g*v
            H+=g*g*(2*M*M-p-v)+f*f*(7*M*M-q-v)+(f+g)**2*v
            z=[[sum(ui[t^a]*v[t] for t in range(D)) for v in w] for ui in u]
            U=sum(sq(z[0][i]*z[1][j]-z[0][j]*z[1][i]) for i,j in pairs)
            if skew:
                Um+=2*U
                T+=2*sq(z[0][1])*sum(sq(z[i][j]) for i,j in pairs)
                R+=2*(sum(sq(z[0][i])-sq(z[1][i]) for i in range(2,9))**2+
                      4*sq(sum(z[0][i]*z[1][i].conjugate() for i in range(2,9))))
            else:
                Up+=2*U
        assert C==C2 and 4*T==B-C
        assert Up==3*T-V and Um==T+V
        assert H==2*(14*D*M**4-C+L) and H>=0
        assert 4*V==C-L-R and 8*V<=3*B
        assert 0<=V<=3*D*M**4
        if case==0:assert V==3*D*M**4
        print("Pair mass",case,F(V,D*M**4),"two deficits",F(H,2*D*M**4),F(R,D*M**4))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    charges()
    for k in (1,3,5,7):
        cycles(k)
        incomplete(k)
    transitions()
