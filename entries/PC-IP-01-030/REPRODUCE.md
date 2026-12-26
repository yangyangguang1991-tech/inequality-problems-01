# Reproduction

PC-IP-01-030 · Small ranks at integral and real orders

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
| [Boundary-Tests.py](Boundary-Tests.py) | [Boundary-Tests.txt](Boundary-Tests.txt) |
| [Cut-Checks.py](Cut-Checks.py) | [Cut-Checks.txt](Cut-Checks.txt) |
| [Exchange-Sign.py](Exchange-Sign.py) | [Exchange-Sign.txt](Exchange-Sign.txt) |
| [Gap-Estimates.py](Gap-Estimates.py) | [Gap-Estimates.txt](Gap-Estimates.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Integer-Cutoffs.py](Integer-Cutoffs.py) | [Integer-Cutoffs.txt](Integer-Cutoffs.txt) |
| [Kernel-Checks.py](Kernel-Checks.py) | [Kernel-Checks.txt](Kernel-Checks.txt) |
| [Kernel-Moment.py](Kernel-Moment.py) | [Kernel-Moment.txt](Kernel-Moment.txt) |
| [Long-Translations.py](Long-Translations.py) | [Long-Translations.txt](Long-Translations.txt) |
| [Marked-Column.py](Marked-Column.py) | [Marked-Column.txt](Marked-Column.txt) |
| [Marked-Cut.py](Marked-Cut.py) | [Marked-Cut.txt](Marked-Cut.txt) |
| [Ninth-Checks.py](Ninth-Checks.py) | [Ninth-Checks.txt](Ninth-Checks.txt) |
| [Odd-Compression.py](Odd-Compression.py) | [Odd-Compression.txt](Odd-Compression.txt) |
| [Opposite-Cuts.py](Opposite-Cuts.py) | [Opposite-Cuts.txt](Opposite-Cuts.txt) |
| [Rank-Eight-Checks.py](Rank-Eight-Checks.py) | [Rank-Eight-Checks.txt](Rank-Eight-Checks.txt) |
| [Short-Translations.py](Short-Translations.py) | [Short-Translations.txt](Short-Translations.txt) |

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
| W | [P067](code/P067.js) | Five-dimensional contraction identities |
| W | [P068](code/P068.js) | An eighth-degree polynomial for sharpness |
| Additional | [verify-mixed](code/verify-mixed.py) | Verify Mixed |

## Input files

- [duals-mixed.json](code/duals-mixed.json)

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Test the code leakage bound at orders two through five. The projection removes a full syndrome and the zero-leakage case is included. Enumerate the three-bit syndrome cubes and test the sharp order-two estimate, including equality and the compression margin. Check leakage with complex amplitudes and both odd and even powers of absolute Pauli expectations.

Run **python -B verify.py --run E030** in this directory. Read the [source](code/E030.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Additional exact examples

[Full proof](Rank-Eight-Proof.md) · [PDF](Rank-Eight-Proof.pdf) · [TeX](Rank-Eight-Proof.tex) · [Exact checks](Rank-Eight-Checks.py) · [Output](Rank-Eight-Checks.txt)

Run **python -I -B Rank-Eight-Checks.py** and compare with the supplied output after normalizing line endings. The finite examples supplement the analytic arguments.

## Ninth Checks

Run **python -I -B Ninth-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Ninth-Checks.py) · [Expected output](Ninth-Checks.txt)

The program checks the four-block inequality on a rational grid, enumerates all 11,440 coordinate nine-sets on four qubits and tests the signed coefficient expansion. These are examples. Sections 15 to 45 of the companion give the analytic argument.

## Pauli cut calculation

Run **python -I -B Cut-Checks.py** in this directory with Python 3.11 or later. Compare the [source](Cut-Checks.py) and [expected output](Cut-Checks.txt). Compares the two-sector cut identity with direct affine-plane sums for all 126 four-sets of each of two complex arrays. Tests the fourth-moment thresholds and the charges in Sections 28 and 29, as well as the threshold split and finite configurations from Section 30. The induction and orbit classification are analytic.

## Opposite Cuts

Run **python -I -B Opposite-Cuts.py** in this directory with Python 3.11 or later. Compare the [source](Opposite-Cuts.py) and [expected output](Opposite-Cuts.txt). Seven rational gap comparisons, all fixed-point-free permutations and sign assignments in the odd dimensions through seven, and finite complex wedge identities. The general determinant estimate and equality argument are analytic. In dimension sixteen, direct sums of four-row determinants on parallel planes check both transition sectors and the Pauli trace formulas. One coordinate frame and five complex frames with dyadic entries are used.

## Short Translations

Run **python -I -B Short-Translations.py** in this directory with Python 3.11 or later. Compare the [source](Short-Translations.py) and [expected output](Short-Translations.txt). Checks the selection counts and the leading-bit condition at bounded dimensions, with an independent XOR count at four pairs. The proof covers unbounded integral orders.

## Kernel Checks

Run **python -I -B Kernel-Checks.py** in this directory with Python 3.11 or later. Compare the [source](Kernel-Checks.py) and [expected output](Kernel-Checks.txt). Twelve exact rational comparisons for the uniform rank-nine interval. Ten floating-point tests compare determinants on parallel planes with the kernel and tensor identities. The latter tests use tolerance 1e-7 and check examples only. The bound on all odd sizes is analytic.

## Long Translations

Run **python -I -B Long-Translations.py** in this directory with Python 3.11 or later. Compare the [source](Long-Translations.py) and [expected output](Long-Translations.txt). Counts of dyadic XOR events and the full translation sums for bounded parameters. The general comparison is analytic.

## Marked Column

Run **python -I -B Marked-Column.py** in this directory with Python 3.11 or later. Compare the [source](Marked-Column.py) and [expected output](Marked-Column.txt). The endpoint and allocation comparisons use rational arithmetic. Determinants on binary planes and kernel projections give independent numerical checks of the column identities at odd sizes three, five and seven. The numerical tests use tolerance 1e-7. They do not establish the inequalities for arbitrary frames.

## Exchange Sign

Run **python -I -B Exchange-Sign.py** in this directory with Python 3.11 or later. Compare the [source](Exchange-Sign.py) and [expected output](Exchange-Sign.txt). The 120 nonzero Pfaffian vectors and 14400 directed integer bounds certify a negative exchange form on a real seven-space. A separate sum of squared plane determinants gives the actual pair mass. This is a counterexample to an automatic sign condition only.

## Integer Cutoffs

Run **python -I -B Integer-Cutoffs.py** in this directory with Python 3.11 or later. Compare the [source](Integer-Cutoffs.py) and [expected output](Integer-Cutoffs.txt). Exact counts for every cutoff on three independent intervals of lengths up to sixteen, and exact left sums. The general bound uses induction.

## Kernel Moment

Run **python -I -B Kernel-Moment.py** in this directory with Python 3.11 or later. Compare the [source](Kernel-Moment.py) and [expected output](Kernel-Moment.txt). The integer calculation uses the example data and Pfaffian routine in Exchange-Sign.py in this directory. It compares the signed first moment with the quadratic correction. Its conclusion applies to the specified example.

## Gap Estimates

Run **python -I -B Gap-Estimates.py** in this directory with Python 3.11 or later. Compare the [source](Gap-Estimates.py) and [expected output](Gap-Estimates.txt). Exact checks of the odd-rank and rank-two alignment costs, triple allocation constants and endpoints of the monotone or convex comparisons in Section 39. The reduction and equality argument are analytic.

## Odd Compression

Run **python -I -B Odd-Compression.py** in this directory with Python 3.11 or later. Compare the [source](Odd-Compression.py) and [expected output](Odd-Compression.txt). Rational checks for the cubic, sample compressions and the endpoint comparisons in Sections 41 and 42. The finite samples do not prove the skew compression theorem, the reductions in the spectral argument or the equality classification.
