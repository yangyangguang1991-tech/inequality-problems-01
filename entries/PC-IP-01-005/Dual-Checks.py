# SPDX-License-Identifier: MIT
"""Independent integer proof checker for the five-dimensional zero threshold.

Run with standard Python, assertions on, and Triple-Dual.json beside this file.
No optimizer, tableau, interval projections or external packages are used.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json

Z = 1000
triples = list(combinations(range(5), 3))
pairs = [(0,1),(0,2),(1,2)]


def slot(i, *others):
    return 5 * sum(2**a for a in (i,) + others) + (i + 1)


def systems():
    # Three labels on each edge, orientations at doubly charged vertices,
    # and a choice of sign on each singleton inequality.
    for ix in range(27):
        labels = (ix//9, (ix//3)%3, ix%3)
        paid = {e for e,q in zip(pairs,labels) if q == 2}
        double = [i for i in range(3) if all(tuple(sorted((i,j))) in paid
                                               for j in range(3) if i != j)]
        for direction in product([False,True],repeat=len(double)):
            for signs in range(8):
                yield labels,dict(zip(double,direction)),signs


def constraints(model, tri):
    labels, reverse, bits = model
    s = [slot(i) for i in tri]
    p = {(i,j):slot(tri[i],tri[j]) for i in range(3) for j in range(3) if i != j}
    t = [slot(x,*(y for y in tri if x != y)) for x in tri]
    rows = set()
    def add(*terms):
        rows.add(tuple(sorted(terms)))

    add(s[1],-s[0])
    add(s[2],-s[1])
    add(*t,-Z)
    for (i,j),q in zip(pairs,labels):
        if q == 0:
            add(p[i,j],-s[i])
        else:
            add(s[i],-p[i,j])
            if q == 1:
                add(p[j,i],-s[j])
            else:
                add(s[j],-p[j,i])
    lower = {}
    for i in range(3):
        j,k = [x for x in range(3) if x != i]
        if i in reverse:
            lo,hi = (k,j) if reverse[i] else (j,k)
            add(p[i,hi],-p[i,lo])
            lower[i] = lo
        add(p[j,k],p[k,j],-t[i],-Z)
        if bits & (4 >> i):
            add(p[j,i],p[k,i],Z,-s[i])
            add(s[i],-p[k,i],-t[j],-Z)
            add(s[i],-p[j,i],-t[k],-Z)
        else:
            add(s[i],-p[j,i],-p[k,i],-Z)

    # Use all eight orientations, skipping those that charge a free edge.
    for marks in product(*pairs):
        if any(q != 2 and marks[n] != pairs[n][q] for n,q in enumerate(labels)):
            continue
        terms = [-Z]
        for i in range(3):
            partners = [next(x for x in e if x != i)
                        for e,q,h in zip(pairs,labels,marks) if h == i and q == 2]
            if not partners:
                terms.append(-s[i])
            elif len(partners) == 1:
                terms.append(-p[i,partners[0]])
            else:
                terms.append(-p[i,lower[i]])
        add(*terms)
    return rows


def verify_sum(terms, eligible, target):
    acc = Counter()
    for row in terms:
        scale = row[0]
        assert type(scale) is int and scale > 0
        assert all(type(j) is int and j != 0 for j in row[1:])
        assert tuple(row[1:]) in eligible
        for j in row[1:]:
            acc[abs(j)] += scale if j > 0 else -scale
    assert target and len(set(map(abs,target))) == len(target)
    assert all(type(j) is int and j != 0 for j in target)
    d = abs(acc[abs(target[0])])
    assert d > 0
    for j in target:
        acc[abs(j)] += d if j > 0 else -d
    assert not any(acc.values())


def opposite(form):
    return tuple(sorted(-v for v in form))


def main():
    if not __debug__:
        raise RuntimeError("Assertions required.")
    cert = json.loads(Path(__file__).with_name('Triple-Dual.json').read_text('ascii'))
    models = list(systems())
    assert len(models) == 320
    constraints_by_id = [constraints(model,triples[0]) for model in models]
    feasible = set(map(int,cert['fields']))
    rejected = set(map(int,cert['rejected']))
    assert feasible.isdisjoint(rejected)
    assert feasible | rejected == set(range(320))
    for i in rejected:
        verify_sum(cert['rejected'][str(i)],constraints_by_id[i],[Z])

    # At z = 0 each certified nonzero form is nonpositive. It is strictly
    # negative at a generic interior point. Record the form on actual slots.
    counts = 0
    forms = {}
    edge = {}
    for n,U in enumerate(triples):
        change = {slot(i):slot(U[i]) for i in range(3)}
        for i,j in pairs:
            change[slot(i,j)] = slot(U[i],U[j])
            change[slot(j,i)] = slot(U[j],U[i])
        for a in feasible:
            forms[n,a] = set()
            edge[n,a] = dict(zip(combinations(U,2),models[a][0]))
            homogeneous = {tuple(t for t in row if abs(t) != Z)
                           for row in constraints_by_id[a]}
            for f,terms in cert['fields'][str(a)]:
                if n == 0:
                    verify_sum(terms,homogeneous,f)
                    counts += 1
                forms[n,a].add(tuple(sorted(change[t] if t>0 else -change[-t] for t in f)))

    # Validate every discarded partial assignment, even unused records.
    denied = set()
    lifted = {(i,a):constraints(models[a],tri)
              for i,tri in enumerate(triples) for a in feasible}
    for selection,proof in cert['incompatible']:
        key = frozenset(tuple(b) for b in selection)
        assert len(key) == len(selection) == len(dict(selection))
        eligible = set().union(*(lifted[pair] for pair in key))
        verify_sum(proof,eligible,[Z])
        denied.add(key)
    print("Local exclusions",len(rejected),"sign inequalities",counts,
          "joint exclusions",len(denied),flush=True)

    # Build an independent compatibility graph. Each node records a choice
    # for an actual triple. No interval or pivot data are read.
    N = list(range(len(triples)))
    compat = {}
    for i,j in combinations(N,2):
        common = set(combinations(triples[i],2)) & set(combinations(triples[j],2))
        for a in feasible:
            compat[i,j,a] = set()
            compat[j,i,a] = set()
        for a in feasible:
            exclude = set(map(opposite,forms[i,a]))
            for b in feasible:
                if any(edge[i,a][e] != edge[j,b][e] for e in common):
                    continue
                if exclude.isdisjoint(forms[j,b]):
                    compat[i,j,a].add(b)
                    compat[j,i,b].add(a)

    nodes = Counter()
    def visit(fixed,choices):
        nodes[len(fixed)] += 1
        if fixed in denied:
            return
        assert choices, "An assignment has survived"
        while True:
            filtered = {i:{a for a in choices[i] if all(
                        not compat[i,j,a].isdisjoint(choices[j]) for j in choices if i != j)}
                        for i in choices}
            if not all(filtered.values()):
                return
            if filtered == choices:
                break
            choices = filtered
        i = min(choices,key=lambda j:(len(choices[j]),j))
        for a in sorted(choices[i]):
            remain = {j:choices[j] & compat[i,j,a] for j in choices if j != i}
            visit(fixed | {(i,a)},remain)
    visit(frozenset(),{i:feasible for i in N})
    print("Nodes by depth",sorted(nodes.items()))
    print("No strictly positive common threshold. The scale is 7/12.")


if __name__ == '__main__':
    main()
