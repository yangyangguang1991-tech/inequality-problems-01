"""Optional numerical diagnostics for the large-integer optimizer. Python 3.10+."""
# SPDX-License-Identifier: MIT
# Copyright (c) Yang-Guang Yang
from decimal import Decimal as D, getcontext
from math import factorial

getcontext().prec = 68
pi = D("3.1415926535897932384626433832795028841971693993751058209749445923078")


def bisect(f, lo, hi):
    left, right = D(lo), D(hi)
    assert f(left) > 0 > f(right)
    for _ in range(122):
        mid = (left + right) / 2
        if f(mid) > 0:
            left = mid
        else:
            right = mid
    return (left + right) / 2


def bessel(x):
    term, total, derivative = D(1), D(1), D(0)
    for j in range(1, 48):
        term *= (x / (2 * j))**2
        total += term
        derivative += 2 * j * term / x
    return total, derivative


def leading(x):
    f, df = bessel(x)
    return (1 - 2 * x) * f + 2 * x * df


def finite(n, c):
    # Sum over the number of failures equalling the number of Poisson arrivals.
    m = D(n)
    v = 2 * c - c * c / m
    term = (-c).exp() * (1 - c / m)**n
    total, derivative = D(0), D(0)
    for j in range(min(n + 1, 64)):
        total += term
        derivative += term * (-1 + 2 * j / c - (m-j)/(m-c))
        term *= (m-j) * c * c / ((j+1)**2 * (m-c))
    return v, total, derivative + (1-c/m)*total/v


def main():
    z = bisect(leading, "0.6", "0.95")
    K = (2*pi*z).sqrt() * (-z).exp() * bessel(z)[0]
    shift = -z*(2*z+1)/4
    second = (25-12*z)/1152
    print("Approximate diagnostic only. The proof is analytic.")
    print("Variance maximizing the leading term", format(z, ".16f"))
    print("Sharp constant", format(K, ".16f"))
    print("Predicted limits", format(shift, ".12f"), format(second, ".12f"))
    print("Order    m(v-z)            m^2(Q/K-1+1/(24m))")
    for n in [32, 128, 512, 2048, 8192]:
        m = D(n)
        c = bisect(lambda x: finite(n, x)[2], "0.32", "0.49")
        v, prob, _ = finite(n, c)
        mass = (-m).exp() * (m**n) / D(factorial(n))
        q = (v/m).sqrt() * prob / mass
        first = m * (v-z)
        correction = m*m*(q/K-1+1/(24*m))
        print(f"{n:5}    {first:.12f}    {correction:.12f}")
        if abs(first-shift) > 1/m or abs(correction-second) > 1/m:
            raise ArithmeticError("Unexpected asymptotic deviation")


if __name__ == "__main__":
    main()
