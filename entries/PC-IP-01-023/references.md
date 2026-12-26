# References and prior work

The perfect simulation theorem is an external input. The local argument gives a consequence for worst-case errors with optimal order in the alphabet size. No simulation of the full distributions or independent replay of the external Lean proof is claimed.

The reference numbers identify the sources linked in this article. The list includes background and contextual comparisons. Web project pages document reported claims or tasks. The mathematical arguments cite their underlying results separately.

<a name="r168"></a>

**R168**  [Cruzeiro, two measurement settings · arXiv 2608.05092v2#S4.SS3](https://arxiv.org/html/2608.05092v2#S4.SS3)

<a name="r169"></a>

**R169**  [Left to Solve, two-input ququart advantage · lefttosolve.com/physics/p/two-input-perfect-ququart-advantage](https://lefttosolve.com/physics/p/two-input-perfect-ququart-advantage)

<a name="r172"></a>

**R172**  [Cruzeiro, finite communication games · arXiv 2608.05092](https://arxiv.org/abs/2608.05092)

<a name="r180"></a>

**R180**  [Emmanuel Zambrini Cruzeiro. Perfect Games in Dimension-Bounded Communication. arXiv 2608.05092v2#S4.SS1](https://arxiv.org/html/2608.05092v2#S4.SS1)

<a name="r181"></a>

**R181**  [Emmanuel Zambrini Cruzeiro. Perfect Games in Dimension-Bounded Communication. arXiv 2608.05092v2#S3](https://arxiv.org/html/2608.05092v2#S3)

<a name="r273"></a>

**R273**  [Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five · DOI 10.5281/zenodo.25110949](https://doi.org/10.5281/zenodo.25110949)

<a name="r274"></a>

**R274**  [Liuning Peng, Lean 4 formalization report, aiXiv 2612.04335 · aixiv.online/abs/2612.04335](https://aixiv.online/abs/2612.04335)

<a name="r275"></a>

**R275**  [Liuning Peng, ququart formalization preprint · DOI 10.5281/zenodo.25140599](https://doi.org/10.5281/zenodo.25140599)

## External proof and verification record

[Yi Yu, archived proof](https://doi.org/10.5281/zenodo.25110949) is the source for the external resolution. [Liuning Peng, formalization report](https://aixiv.online/abs/2612.04335) describes a separate verification effort. This release does not certify that formal development.

## The order-five matrix result

[Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five](https://doi.org/10.5281/zenodo.25110949), Theorem 1 and reference 4. Yu lists an earlier unpublished note on permuting the rows of a unitary of order five so that every principal minor is nonzero. This is precisely the pairing assertion in Section 123, since permuting the rows or using the inverse matching on columns changes only the indexing and determinant signs. We credit that assertion to Yu. The proof included here can be checked from the necessary minor conditions and [P045.js](code/P045.js). The general four-dimensional negative result in Theorem 1 allows nonprojective measurements.
