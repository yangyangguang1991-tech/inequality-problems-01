# SPDX-License-Identifier: MIT
"""Check the adjacent-index correction without differentiating H."""
from fractions import Fraction as Q
from math import factorial

# Series keys are (degree in e, signed Laurent frequency).
class Series(dict):
    def __init__(self, value):
        super().__init__(value if isinstance(value, dict) else {(0,0): Q(value)})
    def __add__(self,y):
        result = Series(self)
        for k,v in Series(y).items():
            result[k] = result.get(k,0)+v
        return result
    __radd__ = __add__
    def __neg__(self):
        return self*(-1)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return (-self)+y
    def __mul__(self,y):
        result = Series({})
        for (i,k),x in self.items():
            if not x: continue
            for (j,l),v in Series(y).items():
                if v and i+j<=3:
                    key = i+j,k+l
                    result[key] = result.get(key,0)+x*v
        return result
    __rmul__ = __mul__
    def __truediv__(self,y):
        return self*(Q(1)/y)
    def __pow__(self,n):
        result = Series(1)
        for _ in range(n):
            result = result*self
        return result
    def log(self):
        assert self.get((0,0))==1
        w = self-1
        return w-w**2/2+w**3/3

def direct(z,r,y):
    e=Series({(1,0):Q(1)})
    plus=Series({(0,1):Q(1)})-1
    minus=Series({(0,-1):Q(1)})-1
    d=e*y
    v=z+e*r+d*e
    h=e/z*(1-e*r/z+(e*r/z)**2)
    c=(v-d)/2
    for _ in range(3):
        c=(v-d+h*c*c)/2
    # Factor out exp(z(cos(t)-1)) in the exact centered mass.
    a=c*minus
    f=(c+d)*plus+a-h*a**2/2+h**2*a**3/3-h**3*a**4/4-z*(plus+minus)/2
    assert not any(x and i==0 for (i,k),x in f.items())
    exponential=1+f+f**2/2+f**3/6
    # Bessel recurrence evaluated subject only to leading stationarity.
    b=[1,1-1/(2*z)]
    for k in range(1,9):
        b.append(b[-2]-2*k*b[-1]/z)
    mu=Series(0)
    for (i,k),x in exponential.items():
        if x: mu=mu+Series({(i,0):x*b[abs(k)]})
    assert mu[0,0]==1
    # Use the exact factorial quotient separately, without Stirling.
    ans=(v/z).log()/2 + mu.log() - h*d/2 + h*d*d/2
    return ans,h

def switch(z):
    r0=-(6*z+1)/12
    y0=-z/(4*(2*z-1))
    for offset in [Q(0),Q(1,2),Q(1)]:
        r=r0-offset
        value,h=direct(z,r,y0)
        hi=direct(z,r,y0+1)[0]
        lo=direct(z,r,y0-1)[0]
        assert hi[2,0]==lo[2,0]
        assert value[2,0]-hi[2,0]==(2*z-1)/(4*z*z)
        diff=direct(z,r+1,y0)[0]-value-h**2/12+h**3/12
        assert diff.get((1,0),0)==0
        assert diff.get((2,0),0)==(offset-Q(1,2))/(4*z*z)
        if offset==Q(1,2):
            coeff=-4*z*z*diff[3,0]
            assert coeff==(z-1)*(120*z**3-176*z**2+59*z-5)/(288*z*(2*z-1)**2)

def central():
    count=0
    for n in range(1,41):
        for i in range(-20,21):
            y=Q(i,20)
            z=n-y
            if z<1: continue
            # Coefficients of (1+w)^n exp(-z w).
            c=[1,y]
            for k in range(1,4): c.append((y-k)*c[k]-z*k*c[k-1])
            assert c[2]==y*y-n and -5*c[2]<=6*z
            assert c[3]==2*n-3*n*y+y**3
            assert c[3]<=0 or c[3]**2<=4*z**3
            assert c[4]==3*n*n+n*(-6+8*y-6*y*y)+y**4
            assert abs(c[4])<=5*z*z
            count+=1
    assert Q(3,5)+Q(1,6)+Q(5,128)+Q(16,100)<1
    # sqrt(5)<2.237, sqrt(6/5)<1.096
    assert 2237**2>5000000 and 1096**2>1200000
    assert Q(33,10)*Q(2237,1000)/64/(1-Q(1096,4000))<Q(16,100)
    return count

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    for i in range(69,89):
        switch(Q(i,100))
    print('Fourier calculation of the stationary slope and cubic displacement: 20 formal inputs, 60 offsets OK')
    print('Central coefficient identities and bounds:',central())
    print('These rational checks sample the algebra. The continuous statements use the proof.')
