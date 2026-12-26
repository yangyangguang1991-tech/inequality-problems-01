# SPDX-License-Identifier: MIT
"""Direct finite-sum check of the displacement of the adjacent-score crossing."""
from decimal import Decimal as D, getcontext
from math import factorial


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
        for _ in range(74):
            l = (2*lo+hi)/3
            r = (lo+2*hi)/3
            if value(l) > value(r):
                hi = r
            else:
                lo = l
        d = (lo+hi)/2
        return value(d),d
    sigma = (z-1)*(120*z**3-176*z*z+59*z-5)/(288*z*(2*z-1)**2)
    print('Predicted displacement coefficient', format(sigma, '.12f'))
    print('n, observed leading coefficient, discrepancy')
    for n in (32,128,512,2048):
        mid = n+D('0.5')
        def diff(x):
            e = z/(x-r0)
            return optimum(n+1,e)[0]-optimum(n,e)[0]
        # These finite sums use only binomial and Poisson probabilities.
        left,right = mid-D('0.08'),mid+D('0.08')
        assert diff(left) < 0 < diff(right)
        for _ in range(42):
            x = (left+right)/2
            if diff(x) <= 0:
                left = x
            else:
                right = x
        x = (left+right)/2
        estimate = (x-mid)*(x-r0)/z
        print(n,format(estimate,'.9f'),format(estimate-sigma,'.9f'))
        assert abs(estimate-sigma) < 10/D(n)
        if n >= 512:
            assert estimate > 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    experiment()
