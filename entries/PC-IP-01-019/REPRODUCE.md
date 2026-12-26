# Reproduction

PC-IP-01-019 · Lee–Yang zeros along cyclic graph covers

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
| [Additional-Checks.py](Additional-Checks.py) | [Additional-Checks.txt](Additional-Checks.txt) |
| [Band-Ties.py](Band-Ties.py) | [Band-Ties.txt](Band-Ties.txt) |
| [Boundary-Tests.py](Boundary-Tests.py) | [Boundary-Tests.txt](Boundary-Tests.txt) |
| [Cycle-Extrema.py](Cycle-Extrema.py) | [Cycle-Extrema.txt](Cycle-Extrema.txt) |
| [Endpoint-Checks.py](Endpoint-Checks.py) | [Endpoint-Checks.txt](Endpoint-Checks.txt) |
| [Finite-Covers.py](Finite-Covers.py) | [Finite-Covers.txt](Finite-Covers.txt) |
| [First-Contact.py](First-Contact.py) | [First-Contact.txt](First-Contact.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Path-Support.py](Path-Support.py) | [Path-Support.txt](Path-Support.txt) |
| [Separation-Checks.py](Separation-Checks.py) | [Separation-Checks.txt](Separation-Checks.txt) |
| [Sheet-Checks.py](Sheet-Checks.py) | [Sheet-Checks.txt](Sheet-Checks.txt) |
| [Terminal-Spins.py](Terminal-Spins.py) | [Terminal-Spins.txt](Terminal-Spins.txt) |
| [Type-Identity.py](Type-Identity.py) | [Type-Identity.txt](Type-Identity.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P028** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| M | [P028](code/P028.js) | Gaussian integers for graph covers |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Generate band angles for every integer partition of up to twelve sheets and recover all multiplicities by odd-divisor inversion. No trigonometric rounding is used.

Run **python -B verify.py --run E019** in this directory. Read the [source](code/E019.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Additional exact check

[Program](Separation-Checks.py) · [Expected output](Separation-Checks.txt)

Run **python -I -B Separation-Checks.py** from the entry folder using Python 3.11 or later. Compare the output after line-ending normalization. The program enumerates every disconnected cycle type on two to 32 sheets. It tests the sharp angular separation, the largest component and the entire list of minimizing types. The argument for arbitrary size is in the article. This supplementary check is outside the 181-program catalog.

## Sheet Checks

Run **python -I -B Sheet-Checks.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Sheet-Checks.py) · [Expected output](Sheet-Checks.txt)

Enumerates every edge subset of small multigraphs and compares the two leading coefficients with the matching recursion. The inserted weights in these checks are formal.

## Cycle Extrema

Run **python -I -B Cycle-Extrema.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Cycle-Extrema.py) · [Expected output](Cycle-Extrema.txt)

Compares spin sums with a two-dimensional transfer recurrence, enumerates connected pairs of permutations up to five sheets and checks the matching signs of the five-edge selections. The uniform limiting argument is analytic.

## Finite Covers

Run **python -I -B Finite-Covers.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Finite-Covers.py) · [Expected output](Finite-Covers.txt)

Enumerates two moving types through five sheets and checks the determinant identity on Gaussian integers. The general comparison still needs edge monotonicity and the transfer argument.

## First Contact

Run **python -I -B First-Contact.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](First-Contact.py) · [Expected output](First-Contact.txt)

Rational transfers with one nonzero field direction test the Chebyshev identity and the derivative at the first band edge. General transversality follows from the Lee-Yang theorem.

## Band Ties

Run **python -I -B Band-Ties.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Band-Ties.py) · [Expected output](Band-Ties.txt)

Exact Laurent coefficients in small triangles, the common trace and the finite derivative criterion. This computation uses the high-temperature normalization. The general first-contact proof uses the Lee-Yang theorem.

## Terminal Spins

Run **python -I -B Terminal-Spins.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Terminal-Spins.py) · [Expected output](Terminal-Spins.txt)

The determinant frequency restriction and equality of moment lists on Ising triangles, in the high-temperature normalization. The transfer and Lee-Yang arguments for general graphs are analytic.

## Path Support

Run **python -I -B Path-Support.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Path-Support.py) · [Expected output](Path-Support.txt)

On all simple graphs on four vertices with a terminal path, enumerate the two pinned spin configurations at rational positive edge parameters. Compare each coefficient sign to connectivity and test polynomial degrees for three choices of field weights.

## Type Identity

Run **python -I -B Type-Identity.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Type-Identity.py) · [Expected output](Type-Identity.txt)

Enumeration of small simple graphs and exact checks on the parallel-edge factor. The unrestricted graph statement requires separation of the fields and the connectivity hypothesis in the proof.
