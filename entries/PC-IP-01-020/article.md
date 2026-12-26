# Stable facets of a homogeneous simplex

Yang-Guang Yang

## Question

Can a homogeneous nine-dimensional simplex have exactly one stable facet?

## Result and approach

Translate the centroid to zero and scale each outward normal $u_i$ so its supporting equation is $u_i\cdot x=1$. The normals sum to zero. Failure of relative-interior contact for facet $i$ is equivalent to $u_i\cdot u_j\ge\|u_i\|^2$ for some $j\ne i$.
An arrow to such a witness strictly increases norm. If just one facet is stable these arrows give a rooted tree on the ten polar vertices. The equal-mass obstruction excludes all such trees. The local integer calculation enumerates 719 isomorphism classes and checks positive definiteness. The conclusion for the homogeneous simplex uses only the equal-mass theorem and polarity.

## Scope and attribution

The lower bound and tree method are due to Papp, Regős, Domokos and Bozóki. Dawson gave the ten-dimensional construction. The public formalization task has its own criteria.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
