# References and prior work

The task is support simulation on promised inputs. The theorem permits classical randomization and postprocessing of projective measurements on the original space.

The reference numbers identify the sources linked in this article. The list includes background and contextual comparisons. Web project pages document reported claims or tasks. The mathematical arguments cite their underlying results separately.

<a name="r57"></a>

**R57**  [lefttosolve.com · lefttosolve.com/physics](https://lefttosolve.com/physics)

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

<a name="r183"></a>

**R183**  [www.cs.ox.ac.uk · www.cs.ox.ac.uk / arends09.pdf#page=58](https://www.cs.ox.ac.uk/people/joel.ouaknine/download/arends09.pdf#page=58)

<a name="r184"></a>

**R184**  [Adan Cabello, Matthias Kleinmann, Costantino Budroni. Necessary and sufficient condition for quantum state-independent contextuality. arXiv 1501.03432#page=4](https://arxiv.org/pdf/1501.03432#page=4)

<a name="r188"></a>

**R188**  [Emmanuel Zambrini Cruzeiro. Perfect Games in Dimension-Bounded Communication. arXiv 2608.05092v2#S10](https://arxiv.org/html/2608.05092v2#S10)

<a name="r193"></a>

**R193**  [ijcai.org · ijcai.org/proceedings/2024/0210.pdf](https://ijcai.org/proceedings/2024/0210.pdf)

<a name="r194"></a>

**R194**  [research-information.bris.ac.uk · research-information.bris.ac.uk / ](https://research-information.bris.ac.uk/en/publications/oddities-of-quantum-colorings/)

<a name="r195"></a>

**R195**  [Adel Javanmard, Vahab Mirrokni, David P. Woodruff. A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on from 1/2 to 9. arXiv 2612.11578v1](https://arxiv.org/html/2612.11578v1)

<a name="r196"></a>

**R196**  [Symmetric noise stability, Lean development · github.com/google-research/symmetric-q-stability-lean](https://github.com/google-research/symmetric-q-stability-lean)

<a name="r197"></a>

**R197**  [Zijie Chen, Amin Gohari, Adel Javanmard, Honghao Lin, Vahab Mirrokni, Chandra Nair, David P. Woodruff. A Proof of the Most Informative Boolean Function Conjecture. arXiv 2609.24931](https://arxiv.org/abs/2609.24931)

<a name="r198"></a>

**R198**  [Adel Javanmard, David P. Woodruff. Progress on the Courtade-Kumar Conjecture: Optimal High-Noise Entropy Bounds and Generalized Coordinate-wise Mutual Information. arXiv 2601.09679](https://arxiv.org/abs/2601.09679)

<a name="r199"></a>

**R199**  [hexagonmath.org · hexagonmath.org/2612.00992v1](https://hexagonmath.org/2612.00992v1)

<a name="r200"></a>

**R200**  [hexagonmath.org · hexagonmath.org/2612.01009v1](https://hexagonmath.org/2612.01009v1)

<a name="r201"></a>

**R201**  [github.com · github.com/google-deepmind/formal-conjectures/pull/7999](https://github.com/google-deepmind/formal-conjectures/pull/7999)

<a name="r202"></a>

**R202**  [github.com · github.com/vltanh/lean4-smoothed-octagon](https://github.com/vltanh/lean4-smoothed-octagon)

<a name="r204"></a>

**R204**  [airr.science · airr.science/papers/ARR-2026-5B9HFZVHVM8NDS5N/versions/v1/](https://airr.science/papers/ARR-2026-5B9HFZVHVM8NDS5N/versions/v1/)

<a name="r273"></a>

**R273**  [Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five · DOI 10.5281/zenodo.25110949](https://doi.org/10.5281/zenodo.25110949)

<a name="r274"></a>

**R274**  [Liuning Peng, Lean 4 formalization report, aiXiv 2612.04335 · aixiv.online/abs/2612.04335](https://aixiv.online/abs/2612.04335)

## The order-five matrix result

[Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five](https://doi.org/10.5281/zenodo.25110949), Theorem 1 and reference 4. Yu lists an earlier unpublished note on permuting the rows of a unitary of order five so that every principal minor is nonzero. This is precisely the pairing assertion in Section 123, since permuting the rows or using the inverse matching on columns changes only the indexing and determinant signs. We credit that assertion to Yu. The proof included here can be checked from the necessary minor conditions and [P045.js](code/P045.js). The general four-dimensional negative result in Theorem 1 allows nonprojective measurements. The six-dimensional construction with two projective bases and the proof of its exact message cost are separate arguments.
