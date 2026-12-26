# SPDX-License-Identifier: MIT
"""Integer Pauli character identity including a deterministic extra qubit."""
from itertools import product
def dot(a,b):return (a&b).bit_count()%2

def check(d):
    # A positive semidefinite rank-nine matrix supported on the first nine labels.
    c = [[((i+2 if i==j else 0)+((i%3)-1)*((j%3)-1))
          if max(i,j)<9 else 0 for j in range(d)] for i in range(d)]
    n = sum(c[i][i] for i in range(d))
    labels = list(product(range(d),repeat=2))
    data=[]
    for x,z in labels:
        # Suppress the common phase on W since only absolute squares occur.
        t = sum((-1)**dot(z,i)*c[i][i^x] for i in range(d))
        e = sum(((-1)**dot(z,i^x)*c[i^x][j]-(-1)**dot(z,j)*c[i][j^x])**2
                for i in range(d) for j in range(d))
        data.append((t*t,e))
    splits = 0
    for (x,z),(t,e) in zip(labels[1:],data[1:]):
        tr = -sum((-1)**(dot(x,b)+dot(a,z))*q
                  for (a,b),(_,q) in zip(labels,data))
        assert tr==2*d*t and t<=n*n
        splits += int(e==0 and t<n*n)
    assert data[labels.index((0,16))]==(n*n,0) if d==32 else max(t for t,e in data[1:])<n*n
    print('Dimension',d,'nonidentity labels',d*d-1,'commuting splits',splits)
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required.')
    for d in (16,32):
        check(d)
