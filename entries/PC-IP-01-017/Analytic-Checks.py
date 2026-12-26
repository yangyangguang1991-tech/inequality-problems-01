# SPDX-License-Identifier: MIT
"""Rational arithmetic and a separate finite-sum experiment for study 017."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from math import factorial


def identities():
    # Check the two small binomial polynomials after the indicated substitution.
    # These exact evaluations are diagnostics. The coefficient formulas and the
    # differential argument in the paper stand on their own.
    for i in range(1,15):
        for k in range(1,13):
            p, v = F(i,15), F(k,4)
            q, C = 1-p, 1+2*p-4*p**2
            for m in (1,2):
                a = v-m*p*q
                j = a+m*p+F(1,2)-a*p/v
                t = q*a+p*j
                B = [1,t,t*t-p*p*j]
                L = 2*v*(B[m]-a*B[m-1])-p*B[m]
                if m == 1:
                    assert 2*v*L/p**2 == C*v-2*p*p*q
                else:
                    assert 4*v*v*L/p**2 == (
                        (2*C*v-p*(64*p**3-84*p**2+16*p+7))*v*v
                        +16*p**3*q*((2-p-2*p**2)*v-p*p*q))
            u,r = v,p
            s = 1+u
            im = 2*r*(2*s-1)/(s*u*(1-r*r))
            rp = r*(1-r*r)/(1+r*r)*(1/s+1/u-2/(2*s-1))
            z = s*s*(1-r*r)/4
            zp = s*(1-r*r)/2-s*s*r*rp/2
            M = (s-F(1,2))*(1-r)/2
            Mp = (1-r-(s-F(1,2))*rp)/2
            gap = Mp-zp/z*(z*(1-M*im)-M*M)
            assert 8*s*(1+r*r)*u*u*(2*u+1)*gap/(1-r) == (
                u*u*(2*u+1)*(1+r)+r*r*u*(4*u*u+3*u+1)
                -r**3*(u+1)*(4*u*u+5*u+2))
    print("Deletion and differential identities: 168 rational pairs OK")

    for i in range(1,25):
        z = F(i,9)
        H = [F(1),-1/(2*z)]
        for k in range(3):
            H.append(-((2*z+k+1)*H[k+1]+(2*k+1)*H[k])/z)
        _,h1,h2,h3,h4 = H
        f = F(1,12)-z**2*h2/4
        fp = -(2*z*h2+z**2*(h3-h1*h2))/4
        g = (F(1,288)-z*z*h2/48+z**3*(h2+4*h3/3)/8+z**4*(h4+h3)/16)
        jp = (h1+h2)/z-(1+h1)/z**2
        assert f == F(-1,24) and fp == -(2*z+1)/(16*z)
        assert g+2*z*z*fp**2 == (25-12*z)/1152
        assert z*h2/2-z*z*jp/4-F(1,2) == F(-1,8)
        r0 = 4*(F(1,24)+z*fp)
        assert r0 == -(6*z+1)/12 and g+r0*r0/8 == (17-36*z)/1152
    print("Differentiated Bessel equation and completed squares: 24 rational inputs OK")

    for t in (F(4,5),F(3,2),F(153,100)):
        I = sum((t/2)**(2*i)/factorial(i)**2 for i in range(5))
        E = sum(t**i/factorial(i) for i in range(10))
        lo = I/(E+2*t**10/factorial(10))
        hi = (I+2*(t/2)**10/factorial(5)**2)/E
        if t < 1:
            assert t*lo**2 > F(15,32)**2
        else:
            assert t*hi**2 < (F(451,1000) if t == F(3,2) else F(4492,10000))**2
    print("Three Bessel enclosures OK")


def experiment():
    getcontext().prec = 62
    one = D(1)
    def H(t):
        a = one
        s = a
        sp = D(0)
        for i in range(1,42):
            a *= (t/(2*i))**2
            s += a
            sp += 2*i*a/t
        return s*(-t).exp(),sp/s-1+1/(2*t)
    lo,hi = D('0.7'),D('0.9')
    for _ in range(175):
        z = (lo+hi)/2
        if H(z)[1] > 0:
            lo = z
        else:
            hi = z
    pi = D('3.14159265358979323846264338327950288419716939937510582097494459')
    K = (2*pi*z).sqrt()*H(z)[0]
    r0 = -(6*z+1)/12
    B = (17-36*z)/1152+z*z/(64*(2*z-1))
    target = -z/(4*(2*z-1))
    def optimum(m,e):
        fact = D(factorial(m))
        def value(d):
            lam = m+d
            v = e*lam
            c = (v-d)/(1+(1-(v-d)/m).sqrt())
            a = c+d
            # Condition on the number of failed trials, then sum Poisson masses.
            term = (1-c/m)**m*(-a).exp()
            mass = term
            for j in range(1,m+1):
                term *= (m+1-j)*c*a/((m-c)*j*j)
                mass += term
                if term < D('1e-60'):
                    break
            return e.sqrt()*mass/(K*((-lam).exp()*lam**m/fact))
        lo,hi = D('-0.05'),D('0.05')
        for _ in range(102):
            l = (2*lo+hi)/3
            r = (lo+2*hi)/3
            if value(l) > value(r):
                hi = r
            else:
                lo = l
        d = (lo+hi)/2
        return value(d),d
    print("Finite-sum diagnostic, rounded. Columns: n, offset, winning index,")
    print("shift/e minus predicted limit, scaled second coefficient minus prediction")
    for n in (32,128,512,2048):
        for frac in (D('0.25'),D('0.75')):
            x = n+frac
            e = z/(x-r0)
            y,d,m = max((*optimum(j,e),j) for j in (n,n+1))
            err = (y-1+e/(24*z))*(z/e)**2-(B-(x-m)**2/8)
            print(n,frac,m,format(d/e-target,'.9f'),format(err,'.9f'))
            assert m == n+int(frac > D('0.5')) and abs(err) < D('0.04')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    identities()
    experiment()
