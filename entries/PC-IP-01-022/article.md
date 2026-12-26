# Two projective measurements and perfect messages

Yang-Guang Yang

## Question

In which dimension can two projective measurement settings first require more classical messages than the dimension?

## Result and approach

Refining two projective measurements gives two orthonormal bases. Let $U$ be their change-of-basis matrix. A sufficient universal assignment of $d$ messages is a permutation $\pi$ for which
$$
 \det U_{I,\pi(I)}\ne0\qquad\text{for every }I\subseteq\{1,\ldots,d\}.
$$
The determinant is the condition that every transversal of the paired bases spans the space. The five-dimensional classification is the final lower-dimensional step. A construction in dimension six has 35 preparations and requires eight classical messages. The extension to higher dimensions uses explicit constructions.

## Scope and attribution

The task is support simulation on promised inputs. The theorem permits classical randomization and postprocessing of projective measurements on the original space.

[Yi Yu, The minimum dimension of a perfect prepare-and-measure separation with two receiver inputs is five](https://doi.org/10.5281/zenodo.25110949), Theorem 1 and reference 4. Yu lists an earlier unpublished note on permuting the rows of a unitary of order five so that every principal minor is nonzero. This is precisely the pairing assertion in Section 123, since permuting the rows or using the inverse matching on columns changes only the indexing and determinant signs. We credit that assertion to Yu. The proof included here can be checked from the necessary minor conditions and [P045.js](code/P045.js). The general four-dimensional negative result in Theorem 1 allows nonprojective measurements. The six-dimensional construction with two projective bases and the proof of its exact message cost are separate arguments.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
