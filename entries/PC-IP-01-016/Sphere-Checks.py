"""Rational bounds in the three-direction theorem. Python standard library."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

def upper(t, n=20):
    return sum(t**j/j for j in range(1,n+1)) + t**(n+1)/((n+1)*(1-t))

def lower(t, n=20):
    return sum(t**j/j for j in range(1,n+1))

q = F(1,7)
L = q/(1-q)-lower(q)
assert 2*L/q**2 < F("1.227")
g = 8*L/7
assert g < F(".0144") and F("1.227")/(1-g) < F("1.25")
assert 1-F("3.45")*g/(1-g) > F(".93")
for n in range(2,5):
    assert F("1.227")*n*n/7 < n-1
for n,high,low in [(5,".465",".47"),(6,".410",".46"),(7,".402",".45")]:
    t = F(2,n)
    x = 1-F(1,n)
    den = x*(1+t/3)*t-F("1.227")/7
    assert den > 0
    assert F("1.227")*(upper(t)-t-t/(2*n))/den < F(high)
    assert x/(1+upper(1-F(1,n-1),60)/2) > F(low)
print("Bounds at orders two through seven: OK")

table = [(".20",".02315",".28"),(".29",".05250",".37"),
         (".30",".05668",".38"),(".35",".08079",".46")]
Q = {}
for line in table:
    t, R, z = map(F,line)
    assert upper(t)-t < R and 8*z*(F(7,8)-t)**2 >= 1
    assert t/2 > z/4 and R-t/16 > 0
    Q[t] = R,z

def A(t,h):
    R,z = Q[t]
    return R-t*(1-h)/2+z*(1-h)**2

def error(k,q,D,l,h):
    def W(t):
        return (D+A(F(t),h)/q)/(1+2*(1-h)/3)
    U = W(".29")/F(".29")
    C = W(".30")+F(".618")*D/(F(".30")*l)-1
    B = W(".35")+D/(F(".35")*l)-1
    K = (1+C*(U-1),1+B*(U-1)/2,2+(B-1)*(U-2))[k]
    return q/l*(F("1.25")*U-F(".93")*(U-K))-D

rows = [
(875,895,460,530,-8,-32,-6), (895,915,460,540,-8,-32,-10),
(915,935,450,540,-8,-32,-9), (935,955,440,560,-7,-26,-8),
(955,970,430,560,-8,-27,-8), (970,980,425,560,-9,-28,-9),
(980,990,420,570,-5,-23,-7), (990,1000,410,580,-3,-18,-3)]
last = F(7,8)
for row in rows:
    l,h,v,H,*caps = (F(x,1000) for x in row)
    assert last == l < h and F(".32") < v < H <= F(".58")
    last = h
    den = F(".29")*l*(1+2*(1-h)/3)-F("1.227")/7
    assert den>0 and F("1.227")*A(F(".29"),h)/den < H
    largest = []
    for k,cap in enumerate(caps):
        Dset = [F(".32"),v] if k==0 else [v,H]
        maximum = max(error(k,p,D,l,h) for p,D in product([F(1,8),q],Dset))
        assert maximum < cap < 0
        largest.append(maximum)
    print(l,h,*largest)
assert last == 1
print("Eight caps and 96 rational endpoint tests: OK")
