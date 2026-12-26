# Perfect ququart communication and a small-error threshold

Yang-Guang Yang

## Question

Can two arbitrary measurements on a ququart beat four classical messages in a perfect communication game?

## Result and approach

In a prepare-and-measure game with two receiver settings, a four-dimensional message, general finite POVMs and no shared entanglement, perfection means avoiding every forbidden output for every promised input. The decoder assigns two outputs to each message. Mixed preparations are allowed. The negative answer is credited below. The conditional extension concerns imperfect strategies.

## Scope and attribution

The perfect simulation theorem is an external input. The local argument gives a consequence for worst-case errors with optimal order in the alphabet size. No simulation of the full distributions or independent replay of the external Lean proof is claimed.

## The finite answer and its source

**External input.** [Yi Yu](https://doi.org/10.5281/zenodo.25110949) is credited with the negative answer. [Liuning Peng](https://aixiv.online/abs/2612.04335) reports a Lean 4 formalization and the following frame theorem. For two Parseval frames in complex dimension four one can select four pairs of vectors, one endpoint from each frame, so that each of the sixteen choices of one endpoint per pair gives a basis. We take this theorem as an external input. The local programs check narrower arguments and do not rerun the formalization.

Split each measurement effect into at most four rank-one terms by spectral decomposition. If every pair had a zero-probability endpoint for a given state, the kernel of its density matrix would contain a basis. This contradicts trace one. Hence some pair has both probabilities positive. Alice sends its index and Bob returns the corresponding original label. The same four pairs work for any family of preparations. On unpromised settings declare all labels legal. Only outcome support is simulated.

## A quantitative consequence for small errors

**Proposition.** Assuming the frame theorem, there is an absolute $c>0$ with the following property. Each measurement has at most $m$ outcomes. If for each preparation and promised setting the probability of a forbidden outcome is less than $c/m$, four deterministic classical messages suffice for perfect success. The order $1/m$ is necessary in general.

**Proof.** First consider Parseval frames of length sixteen, padding with zeros. Score a selection of four pairs by the minimum over transversals of the least eigenvalue of the sum of the four selected rank-one operators. The maximum score over finitely many selections is continuous and positive everywhere by the frame theorem. The space of frame pairs is compact, being closed and bounded. Its minimum score $\delta$ is positive. This defines a constant without evaluating it numerically.

Write either original refinement as $w_i u_i u_i^*$ with unit vectors $u_i$ and $w_i>0$. It has at most $4m$ terms. Consider the polytope

$$
\left\{z\ge0:\sum_i z_i u_i u_i^*=I_4\right\}.
$$

It is bounded since the coordinates sum to four. At a vertex at most sixteen coordinates are positive, by real linear dependence in the space of Hermitian matrices and perturbation in both directions. Express $w$ as a convex combination of vertices and sample a vertex $Z$ with those weights. Since $\mathbb E Z_i=w_i$, Markov's inequality and the union bound give

$$
\Pr\{\text{some }Z_i>8m w_i\}\le4m/(8m)=1/2.
$$

Choose a vertex obeying all bounds for each measurement. The resulting small frames have four pairs of score at least $\delta$. Returning to the corresponding original rank-one terms divides the score by at most $8m$ by positive semidefinite order. If no pair were legal, select one forbidden endpoint per pair. Their total probability is at least $\delta/(8m)$ by the trace inequality. Each probability is at most the total forbidden probability for its setting. This contradicts the hypothesis with $c=\delta/32$. Repeated labels cause no difficulty in the four-term estimate.

For sharpness in order let $m>4$ and take an input for each four-element subset of the first alphabet. Forbid exactly that subset at the first setting and allow everything at the second. The uniform measurement with effects $I_4/m$ has worst error $4/m$. Any deterministic decoder uses at most four first outputs, and some input forbids every one. Thus no such decoder is perfect. The optimal constant is undetermined.

[Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five](https://doi.org/10.5281/zenodo.25110949), Theorem 1 and reference 4. Yu lists an earlier unpublished note on permuting the rows of a unitary of order five so that every principal minor is nonzero. This is precisely the pairing assertion in Section 123, since permuting the rows or using the inverse matching on columns changes only the indexing and determinant signs. We credit that assertion to Yu. The proof included here can be checked from the necessary minor conditions and [P045.js](code/P045.js). The general four-dimensional negative result in Theorem 1 allows nonprojective measurements.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
