# Reproduction

PC-IP-01-037 · Threefold quantum convolution and mixed moments

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Additional programs in this directory

Use Python 3.11 or later with assertions enabled. The following command runs every additional program listed here and compares its standard output with the local text file after line-ending normalization.

~~~sh
python -B verify.py --supplementary all
~~~

To run just one, replace **all** with its name without the suffix. The [program list](supplementary.json) is local to this study. A sample calculation checks the specified cases. A finite certificate proves only the inequalities justified by its reduction.

| Program | Expected output |
| --- | --- |
| [Active-Intervals.py](Active-Intervals.py) | [Active-Intervals.txt](Active-Intervals.txt) |
| [Alternating-Flags.py](Alternating-Flags.py) | [Alternating-Flags.txt](Alternating-Flags.txt) |
| [Block-Checks.py](Block-Checks.py) | [Block-Checks.txt](Block-Checks.txt) |
| [Block-Labels.py](Block-Labels.py) | [Block-Labels.txt](Block-Labels.txt) |
| [Drop-Constants.py](Drop-Constants.py) | [Drop-Constants.txt](Drop-Constants.txt) |
| [Endpoint-Checks.py](Endpoint-Checks.py) | [Endpoint-Checks.txt](Endpoint-Checks.txt) |
| [Exterior-Checks.py](Exterior-Checks.py) | [Exterior-Checks.txt](Exterior-Checks.txt) |
| [Flag-Checks.py](Flag-Checks.py) | [Flag-Checks.txt](Flag-Checks.txt) |
| [Flag-Inclusions.py](Flag-Inclusions.py) | [Flag-Inclusions.txt](Flag-Inclusions.txt) |
| [Flags-Checks.py](Flags-Checks.py) | [Flags-Checks.txt](Flags-Checks.txt) |
| [Incidence-Checks.py](Incidence-Checks.py) | [Incidence-Checks.txt](Incidence-Checks.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Parity-Checks.py](Parity-Checks.py) | [Parity-Checks.txt](Parity-Checks.txt) |
| [Pure-Lines.py](Pure-Lines.py) | [Pure-Lines.txt](Pure-Lines.txt) |
| [Rotation-Blocks.py](Rotation-Blocks.py) | [Rotation-Blocks.txt](Rotation-Blocks.txt) |
| [Rotation-Distance.py](Rotation-Distance.py) | [Rotation-Distance.txt](Rotation-Distance.txt) |
| [Sharpness-Checks.py](Sharpness-Checks.py) | [Sharpness-Checks.txt](Sharpness-Checks.txt) |
| [Spectrum-Checks.py](Spectrum-Checks.py) | [Spectrum-Checks.txt](Spectrum-Checks.txt) |
| [Support-Checks.py](Support-Checks.py) | [Support-Checks.txt](Support-Checks.txt) |
| [Ties-Checks.py](Ties-Checks.py) | [Ties-Checks.txt](Ties-Checks.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P048** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| Q | [P048](code/P048.js) | Rational checks and marginal obstructions at rank seven |
| R | [P050](code/P050.js) | Exterior powers and complement signs |
| R | [P051](code/P051.js) | Spectral regions and remainders |
| R | [P052](code/P052.js) | Exceptional monomials and projections |
| R | [P053](code/P053.js) | Gaussian integer frames and complete Pauli sums |
| S | [P054](code/P054.js) | Fifteen rank regimes across scales |
| S | [P055](code/P055.js) | Pairings and planes on a single scale |
| S | [P056](code/P056.js) | An alternative ordering of bits and planes |
| T | [P057](code/P057.js) | Two amplitudes at rank eight |
| T | [P058](code/P058.js) | Three exceptional amplitudes at rank eight |
| T | [P059](code/P059.js) | Three copies and critical dimension examples |
| T | [P060](code/P060.js) | Self-dual code comparisons |
| U | [P061](code/P061.js) | Rank-four compressions and partial sums |
| U | [P062](code/P062.js) | Two-level spectra and computational-basis equality |
| U | [P063](code/P063.js) | Mixed rank-eight certificates |
| V | [P064](code/P064.js) | Quartic polynomials and Walsh coefficients |
| V | [P065](code/P065.js) | Five-column Gram matrices and equality |
| V | [P066](code/P066.js) | Two duals for two high and one low amplitude |
| W | [P067](code/P067.js) | Five-dimensional contraction identities |
| W | [P068](code/P068.js) | An eighth-degree polynomial for sharpness |
| W | [P069](code/P069.js) | The global dual for two high and one low amplitude |
| X | [P070](code/P070.js) | Plane counts, affine orders and supports |
| X | [P071](code/P071.js) | Integer certificates and relaxation witnesses |
| Y | [P072](code/P072.js) | Character sampling and subset moments |
| Y | [P073](code/P073.js) | Fourfold values in two parameter regions |
| Y | [P074](code/P074.js) | Mixed minors and eleven-point witnesses |
| Z | [P075](code/P075.js) | Off-diagonal terms on sixteen points |
| Z | [P076](code/P076.js) | Complex unitaries and interference |
| Z | [P077](code/P077.js) | Marginals on nine-point sets |
| Z | [P078](code/P078.js) | Three points outside an eight-point core |
| Z | [P079](code/P079.js) | An integer fourth-moment witness |
| AA | [P080](code/P080.js) | Antisymmetric Pauli and plane terms |
| AA | [P081](code/P081.js) | Product comparisons and endpoints |
| AA | [P082](code/P082.js) | Seven allocations of labels |
| AB | [P083](code/P083.js) | Binary self-dual codes and mixed counts |
| AB | [P084](code/P084.js) | The full signed deficit polynomial |
| AB | [P085](code/P085.js) | Small sumsets and prefix rectangles |
| AC | [P086](code/P086.js) | Affine spans and moments |
| AC | [P087](code/P087.js) | Rational coefficients and slack |
| AC | [P088](code/P088.js) | Affine and quadratic phase extensions |
| AD | [P089](code/P089.js) | Interval certificates |
| AD | [P090](code/P090.js) | Large expectations and centralizers |
| AD | [P091](code/P091.js) | Four-label prefix sums |
| AE | [P092](code/P092.py) | Compression polynomials and breakpoints |
| AE | [P093](code/P093.js) | Probability intervals across group sizes |
| AF | [P094](code/P094.py) | Positivity of rational polynomials |
| AF | [P095](code/P095.js) | Rearrangement bounds and cube counts |
| AG | [P096](code/P096.py) | A rational single-point bound |
| AG | [P097](code/P097.js) | Hitting sets and ancilla labels |
| AH | [P098](code/P098.py) | Convolution, plane labels and four blocks |
| AI | [P099](code/P099.py) | Partitions and rational coefficients |
| AI | [P100](code/P100.py) | Grouping and discriminants |
| AJ | [P101](code/P101.py) | All thresholds up to four times the block size |
| AJ | [P102](code/P102.py) | Grouped terms up to eight times the block size |
| AJ | [P103](code/P103.py) | Rational failure of a termwise comparison |
| AJ | [P104](code/P104.py) | Ancillary-register estimates |
| AK | [P105](code/P105.py) | Diagonal Walsh sums and rational constants |
| AL | [P106](code/P106.py) | Three sets of rational intervals |
| AL | [P107](code/P107.py) | Diagonal equality tests in dimension eight |
| AL | [P108](code/P108.py) | Prefix counts for a fixed spectrum |
| AM | [P109](code/P109.py) | Rational convolution deficits |
| Additional | [verify-mixed](code/verify-mixed.py) | Verify Mixed |
| Additional | [verify-triple](code/verify-triple.py) | Verify Triple |
| Additional | [verify-quartic](code/verify-quartic.py) | Verify Quartic |
| Additional | [verify-paired](code/verify-paired.py) | Verify Paired |
| Additional | [verify-fourfold](code/verify-fourfold.py) | Verify Fourfold |
| Additional | [check-occupation](code/check-occupation.py) | Check Occupation |
| Additional | [check-symmetry](code/check-symmetry.py) | Check Symmetry |
| Additional | [check-dyadic](code/check-dyadic.py) | Check Dyadic |
| Additional | [check-affine](code/check-affine.py) | Check Affine |
| Additional | [check-cosets](code/check-cosets.py) | Check Cosets |
| Additional | [check-subgroups](code/check-subgroups.py) | Check Subgroups |
| Additional | [check-prefixes](code/check-prefixes.py) | Check Prefixes |
| Additional | [check-multiple](code/check-multiple.py) | Check Multiple |
| Additional | [check-convolution](code/check-convolution.py) | Check Convolution |
| Additional | [check-grouping](code/check-grouping.py) | Check Grouping |
| Additional | [check-finite-blocks](code/check-finite-blocks.py) | Check Finite Blocks |
| Additional | [check-mixed-moment](code/check-mixed-moment.py) | Check Mixed Moment |
| Additional | [check-leading-sums](code/check-leading-sums.py) | Check Leading Sums |
| Additional | [pauli-sum](code/pauli-sum.py) | Pauli Sum |

## Input files

- [duals-mixed.json](code/duals-mixed.json)
- [duals-triple.json](code/duals-triple.json)
- [duals-quartic.json](code/duals-quartic.json)
- [duals-paired.json](code/duals-paired.json)
- [duals-fourfold.json](code/duals-fourfold.json)
- [minor-witnesses.json](code/minor-witnesses.json)

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check sharpness for matching trace pairs. Use diagonal contractions with rational traces and compute the four-linear XOR sum without a Pauli transform. Check unequal half-integral traces against the sufficient dyadic packing condition.

Run **python -B verify.py --run E037** in this directory. Read the [source](code/E037.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Supplementary test outside the program catalog

[Focused paper](Pauli-Support-037.pdf) · [Markdown](Pauli-Support-037.md) · [TeX](Pauli-Support-037.tex) · [Supplementary test](Support-Checks.py) · [Output](Support-Checks.txt)

Compile the focused paper with **pdflatex -no-shell-escape -halt-on-error Pauli-Support-037.tex**. Run **python -I -B Support-Checks.py** using Python 3.11 and compare with the reference output. No third-party package is needed. The script enumerates all pairs of binary sets through group size eight, checks the block and reflection inequalities through size thirty-two, then checks coordinate examples and deterministic integer-vector samples by exact elimination. It does not exhaust complex subspaces. The mathematical proof is independent of this test.

## Additional independent test

[Paper](Pauli-Support-037.pdf) · [Test program](Exterior-Checks.py) · [Expected output](Exterior-Checks.txt)

Run **python -I -B Exterior-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Gaussian-integer determinants test the exterior-power estimate on 21 pairs. The script checks 9,572 discrete partial sums and the case split on all sorted integer rank tuples through dimension eight. These tests do not enumerate complex subspaces. It is outside the catalog of 181 programs.

## Supplementary algebraic check

[Paper](Pauli-Support-037.pdf) · [Test program](Spectrum-Checks.py) · [Expected output](Spectrum-Checks.txt)

Run **python -I -B Spectrum-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The script enumerates affine permutations through dimension eight, tests 14,400 rational instances of the diagonal loss and checks the quantitative bound for 256 complex eigenbasis choices. It samples the stability estimate. The proof covers arbitrary eigenbases. It is outside the catalog of 181 programs.

## Further exact calculations

[Paper](Pauli-Support-037.pdf) · [Test program](Ties-Checks.py) · [Expected output](Ties-Checks.txt)

Run **python -I -B Ties-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The program checks 256 mixed-basis examples with two unrelated residual patterns and 1,640 perturbations with a repeated lower eigenvalue. These finite examples test the estimates, with the universal argument in the paper. It is outside the catalog of 181 programs.

## Two spectra with lower ties

[Paper](Pauli-Support-037.pdf) · [Test program](Flags-Checks.py) · [Expected output](Flags-Checks.txt)

Run **python -I -B Flags-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The script checks six pairs of cut sets against all 5,040 permutations fixing zero and tests the mixed-norm estimate on 256 choices of bases. The finite examples illustrate the general inequalities in the proof. It is outside the catalog of 181 programs.

## Arbitrary lower multiplicities and joint drops

[Paper](Pauli-Support-037.pdf) · [Test program](Block-Checks.py) · [Expected output](Block-Checks.txt)

Run **python -I -B Block-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The examples compare all 331,776 pairs of placement and cut configurations with fixed leading labels in dimension four. They also test 256 choices of bases for the joint drop bound. The classification and norm estimates have analytic proofs. It is outside the catalog of 181 programs.

## Intermediate certificate

[Paper](Pauli-Support-037.pdf) · [Test program](Sharpness-Checks.py) · [Expected output](Sharpness-Checks.txt)

Run **python -I -B Sharpness-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Sharpness-Checks.py counts all 80 combinations of prefixes and moves in the four- and eight-dimensional examples. The distance from every maximizing quadruple is bounded below in the proof. It is outside the catalog of 181 programs.

## Checking the comparison in the paper

[Paper](Pauli-Support-037.pdf) · [Test program](Incidence-Checks.py) · [Expected output](Incidence-Checks.txt)

Run **python -I -B Incidence-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Incidence-Checks.py verifies the rank cases for all 2,483 ordered nontrivial tuples across dimensions two, four and eight, as well as selected larger families and the dimension-eight move obstruction. The subspace and distance arguments are analytic. It is outside the catalog of 181 programs.

## Verifying the final comparison

[Paper](Pauli-Support-037.pdf) · [Test program](Flag-Checks.py) · [Expected output](Flag-Checks.txt)

Run **python -I -B Flag-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Flag-Checks.py checks the parity reduction, traces and counts for binary block splits. The simultaneous rotation and Taylor arguments are analytic. It is outside the catalog of 181 programs.

## Parity Checks

Run **python -I -B Parity-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Parity-Checks.py) · [Expected output](Parity-Checks.txt)

The program checks ordered prefix coefficients and the two-step parity path on small binary spaces. The proof of simultaneous rounding is analytic.

## Flag Inclusions

Run **python -I -B Flag-Inclusions.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Flag-Inclusions.py) · [Expected output](Flag-Inclusions.txt)

Checks the two-sided containments for coordinate flags when two middle targets differ. The general subspace argument uses polar factors and finite descent.

## Block Labels

Run **python -I -B Block-Labels.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Block-Labels.py) · [Expected output](Block-Labels.txt)

Enumerates balanced sign functions without translation periods on up to eight labels. It tests the translation identity and the active defects in the one-list example. The proof for arbitrary complex flags is analytic.

## Pure Lines

Run **python -I -B Pure-Lines.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Pure-Lines.py) · [Expected output](Pure-Lines.txt)

Checks the prefix counts for the two sharpness families up to dimension 128 and product probabilities at selected rational thresholds. The stability argument uses alignment and block rounding.

## Active Intervals

Run **python -I -B Active-Intervals.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Active-Intervals.py) · [Expected output](Active-Intervals.txt)

Enumerates all pairs of active rank sets with simple tops in dimensions two, four and eight. Checks the common-rank separation criterion and every affected pair in a fourth-order example. The theorem concerns all qubit dimensions.

## Drop Constants

Run **python -I -B Drop-Constants.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Drop-Constants.py) · [Expected output](Drop-Constants.txt)

Rational rotations of pairs of eigenspaces test the projection estimate at every positive drop on a finite grid. The comparison with all exact maximizers uses the leading stabilizer lines.

## Rotation Distance

Run **python -I -B Rotation-Distance.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Rotation-Distance.py) · [Expected output](Rotation-Distance.txt)

Exact checks of plane rotations and the comparison for small perturbations. The proof of distance to the full equality set uses the structure of all maximizing flags.

## Rotation Blocks

Run **python -I -B Rotation-Blocks.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Rotation-Blocks.py) · [Expected output](Rotation-Blocks.txt)

Diagonal overlap and discrete assignment calculations for three disjoint rotations. These check the finite example. The lower bound against every isospectral equality tuple is analytic.

## Alternating Flags

Run **python -I -B Alternating-Flags.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Alternating-Flags.py) · [Expected output](Alternating-Flags.txt)

Exact checks of adjacent overlaps and the combinatorial minimum for short paths. The comparison with every tuple in the equality set uses the flag argument in the text.
