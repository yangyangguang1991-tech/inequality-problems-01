"""Integer coefficient checks for the Charlier bounds. No dependencies."""
from math import comb
from fractions import Fraction as F
from collections import defaultdict

class Poly(dict):
    def __add__(self, b):
        if type(b) is int:
            b = Poly({(0, 0): b})
        z = defaultdict(int, self)
        for k, v in b.items():
            z[k] += v
        return Poly({k: v for k, v in z.items() if v})
    __radd__ = __add__
    def __mul__(self, b):
        if type(b) is int:
            b = Poly({(0, 0): b})
        z = defaultdict(int)
        for (i, j), a in self.items():
            for (p, q), c in b.items():
                z[i+p,j+q] += a*c
        return Poly({k: v for k, v in z.items() if v})
    __rmul__ = __mul__
    def __sub__(self,b):
        return self + (-1)*b
    def __pow__(self,n):
        if n == 0:
            return Poly({(0,0):1})
        return self * self**(n-1)

Y = Poly({(0,1):1})
J = Poly({(1,0):1})
L = J-Y
N = [Y**0,Y]
for k in range(1,10):
    N.append((Y-k)*N[-1]-k*L*N[-2])

def chart(poly, start, left, right, n, point=False):
    # j = start+x or just start, y=(left+right*t)/(4+4*t).
    p = defaultdict(int)
    for (a,b), val in poly.items():
        assert b <= n
        for s in range(1 if point else a+1):
            v = val*start**(a-s)*comb(a,s)*4**(n-b)
            for c in range(b+1):
                w = v*comb(b,c)*left**(b-c)*right**c
                for g in range(n-b+1):
                    p[s,c+g] += w*comb(n-b,g)
    return list(p.values())

def test(cuts):
    for sign in (-1,1):
        v = 128*L**2+80*N[2]*L+5*sign*N[4]
        p = 36*v**2-160**2*L*N[3]**2
        parts = [chart(p,2,l,r,8) for l,r in zip(cuts,cuts[1:])]
        print("Joint bound", sign, [min(b) for b in parts])
        assert min(map(min,parts)) >= 0
    for k,bound in enumerate((11,22,60,176,578,2171),5):
        poly = bound**2*L**k-N[k]**2
        hist = []
        for s,pts in ((2,True),(3,False)):
            limits = [-4,-2,0,2,4] if pts else [-4,0,4]
            vals = [q for l,r in zip(limits,limits[1:])
                    for q in chart(poly,s,l,r,2*k,pts)]
            assert min(vals) >= 0, (k,min(vals))
            hist.append((len(vals), sum(x>0 for x in vals)))
        print("Charlier", k, bound, hist)
    # The constants bounding each contribution after division by Delta
    # are expressed in thousandths.
    costs = [82,40,70,37,21,13]
    for k,bound in enumerate((11,22,60,176,578,2171),5):
        square = F(59,1000)**2 if k==5 else F(29,1000)**2 if k==6 else (F(2719,1000)/k)**k
        assert bound**2*square/4**(k-2) < F(costs[k-5],1000)**2
    assert F(12,11) < F(1045,1000)**2
    assert 11*F(33,10)**2/4**9/(1-F(1045,2000))**2 < F(45,1000)**2
    print("Total high-degree allowance", sum(costs)+45, "per thousand")
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    test([-4,-2,0,1,2,3])
