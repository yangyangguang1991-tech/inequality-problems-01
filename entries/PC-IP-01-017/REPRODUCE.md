# Reproduction

PC-IP-01-017 · The sharp square-root constant for Poisson-binomial density ratios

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
| [Analytic-Checks.py](Analytic-Checks.py) | [Analytic-Checks.txt](Analytic-Checks.txt) |
| [Central-Checks.py](Central-Checks.py) | [Central-Checks.txt](Central-Checks.txt) |
| [Charlier-Checks.py](Charlier-Checks.py) | [Charlier-Checks.txt](Charlier-Checks.txt) |
| [Circle-Checks.py](Circle-Checks.py) | [Circle-Checks.txt](Circle-Checks.txt) |
| [Cross-checks.py](Cross-checks.py) | [Cross-checks.txt](Cross-checks.txt) |
| [Endpoint-Checks.py](Endpoint-Checks.py) | [Endpoint-Checks.txt](Endpoint-Checks.txt) |
| [Energy-Checks.py](Energy-Checks.py) | [Energy-Checks.txt](Energy-Checks.txt) |
| [Extension-Checks.py](Extension-Checks.py) | [Extension-Checks.txt](Extension-Checks.txt) |
| [Fourier-Checks.py](Fourier-Checks.py) | [Fourier-Checks.txt](Fourier-Checks.txt) |
| [Half-Checks.py](Half-Checks.py) | [Half-Checks.txt](Half-Checks.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Optimizer-Check.py](Optimizer-Check.py) | [Optimizer-Check.txt](Optimizer-Check.txt) |
| [Profile-Checks.py](Profile-Checks.py) | [Profile-Checks.txt](Profile-Checks.txt) |
| [Switch-Checks.py](Switch-Checks.py) | [Switch-Checks.txt](Switch-Checks.txt) |
| [Two-Trial-Checks.py](Two-Trial-Checks.py) | [Two-Trial-Checks.txt](Two-Trial-Checks.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P022** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| H | [P022](code/P022.js) | Lattice tests for hypersimplices |
| I | [P023](code/P023.js) | Edge graphs, covers and distance forms |
| J | [P024](code/P024.js) | Semicircles, oblique cuts and permanents |
| K | [P025](code/P025.js) | Matrices, probability ratios and quadrilaterals |
| L | [P026](code/P026.js) | Permanents with two types |
| L | [P027](code/P027.js) | Finite checks for Poisson ratios |
| M | [P029](code/P029.js) | Rank-two polynomial certificates |
| M | [P030](code/P030.js) | Endpoint slopes and lattice corrections |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Standalone analytic proof

Read [the compact paper](Analytic-Proof-017.md) or its [PDF](Analytic-Proof-017.pdf). To rebuild it, run **pdflatex -no-shell-escape -halt-on-error Analytic-Proof-017.tex**. No finite search is used. All three programs below serve only as checks of the alternative appendix.

## Interpolation cross-check

Run **python -B verify.py --run P118** for an independent implementation of the small-index exclusion. See its [source](code/P118.py) and [expected output](code/P118.expected.txt). The two programs use different subdivisions and report different counts.

## Optional certificate for the alternative proof

Run **python -B verify.py --run P117**. Compare the [program](code/P117.py) and [expected output](code/P117.expected.txt) with the finite exclusion in [the computational appendix](article.md). The counts are cumulative. Every rectangle must be discarded by a necessary condition or a strict rational upper bound. The program raises an exception if a box reaches the grid limit without a decision. The stationarity reduction and the argument for all indices from fifty onward are analytic.

## Independent finite example

Enumerate small rational Bernoulli laws and compare central maximization using the exact ratio with its common exponential removed. Test the derivative signs through deletion identities and all rational bounds in the analytic tail.

Run **python -B verify.py --run E017** in this directory. Read the [source](code/E017.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Full-strip calculation

Run **python -B verify.py --run P119**. The [program](code/P119.py) uses the entire strip of width two with no stationarity test. The [expected output](code/P119.expected.txt) ends with 696 pairs, 511,912 rectangles and 337,665 corner evaluations. P117 verifies the scalar tests used by the analytic tail. P118 and P119 give separate checks of the finite exclusion. An exception, an incomplete run or a digest mismatch is a failed verification.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Optional diagnostic for the optimizer

Run **python -I -B Optimizer-Check.py** with Python 3.11. The [script](Optimizer-Check.py) uses only the standard library. It evaluates the finite probability by a direct sum and locates a stationary point by bisection. Compare the printed digits with [the reference output](Optimizer-Check.txt). This is an approximate diagnostic outside the 181-program catalog. The analytic proof is independent of its output.

## Supplementary test outside the program catalog

[Focused paper](Analytic-Proof-017.pdf) · [Markdown](Analytic-Proof-017.md) · [TeX](Analytic-Proof-017.tex) · [Supplementary test](Analytic-Checks.py) · [Output](Analytic-Checks.txt)

Compile the focused paper with **pdflatex -no-shell-escape -halt-on-error Analytic-Proof-017.tex**. Run **python -I -B Analytic-Checks.py** using Python 3.11 and compare with the reference output. No third-party package is needed. The rational checks substitute test points in the deletion, first-contact and Bessel derivative identities. The decimal experiment maximizes the finite-sum score in a small displacement interval for each of two adjacent indices. It compares both the selected index and the scaled corrections with the asymptotic formula. These tests are not interval certificates. The mathematical proof is independent of this test.

## Additional independent test

[Paper](Analytic-Proof-017.pdf) · [Test program](Switch-Checks.py) · [Expected output](Switch-Checks.txt)

Run **python -I -B Switch-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. A direct binomial and Poisson sum tests the switch displacement at four orders using decimal arithmetic. The optimizer and the crossing are located numerically. This is a diagnostic, without interval certification. It is outside the catalog of 181 programs.

## Supplementary algebraic check

[Paper](Analytic-Proof-017.pdf) · [Test program](Fourier-Checks.py) · [Expected output](Fourier-Checks.txt)

Run **python -I -B Fourier-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The script uses a Fourier coefficient calculation at twenty rational formal inputs and sixty offsets to check the cubic displacement. It also checks the central Charlier identities on 1,620 inputs. The continuous bounds are proved in the paper. It is outside the catalog of 181 programs.

## Further exact calculations

[Paper](Analytic-Proof-017.pdf) · [Test program](Charlier-Checks.py) · [Expected output](Charlier-Checks.txt)

Run **python -I -B Charlier-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Integer polynomial substitutions verify the joint low-degree bound and the six middle-degree estimates. These checks concern the extension to one quarter. The global square-root argument is analytic. It is outside the catalog of 181 programs.

## Deficits through one half

[Paper](Analytic-Proof-017.pdf) · [Test program](Half-Checks.py) · [Expected output](Half-Checks.txt)

Run **python -I -B Half-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The integer verifier checks the mean-square bound and 71,680 Bernstein coefficients. A second calculation using falling factorials reconstructs 5,632 interval enclosures without the Charlier recurrence. It concerns the extension to deficit 1/2. It is outside the catalog of 181 programs.

## Deficits through three fifths

[Paper](Analytic-Proof-017.pdf) · [Test program](Extension-Checks.py) · [Expected output](Extension-Checks.txt)

Run **python -I -B Extension-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The certificate through 3/5 checks 29 polynomial boxes at index two and 106,960 Bernstein coefficients above it. Two further certificates verify the two-trial optimization and exclude central indices from three onward through 31/50. The sharp global constant has an analytic proof. It is outside the catalog of 181 programs.

## Exact two-trial transition

[Rational certificate](Two-Trial-Checks.py) and [reference output](Two-Trial-Checks.txt) for all four tensor tests and the transition bracket. Run **python -I -B Two-Trial-Checks.py** in this folder with Python 3.11 or later. The calculation is outside the catalog of 181 programs. The result allows at most two trials in addition to the independent Poisson term.

## First transition for the full class

[Central-index verification](Central-Checks.py) and [expected output](Central-Checks.txt). Run **python -I -B Central-Checks.py** with Python 3.11 or later. This separate calculation excludes indices three and higher from deficit 3/5 through 31/50. The article proves the transfer at index two analytically. The complete comparison requires the two-trial calculation above. It covers arbitrary summable probabilities and a possible independent Poisson component.

## Intermediate certificate

[Paper](Analytic-Proof-017.pdf) · [Test program](Energy-Checks.py) · [Expected output](Energy-Checks.txt)

Run **python -I -B Energy-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Energy-Checks.py covers 31/50 through 2/3 using 723 parameter boxes. Falling factorials independently reproduce 33,981 coefficient intervals. The preceding certificates remain necessary for smaller deficits and the exact crossing. It is outside the catalog of 181 programs.

## Checking the comparison in the paper

[Paper](Analytic-Proof-017.pdf) · [Test program](Profile-Checks.py) · [Expected output](Profile-Checks.txt)

Run **python -I -B Profile-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Profile-Checks.py covers deficits from 2/3 to 7/10. It verifies 804 parameter boxes and independently reconstructs 47,436 coefficient intervals. The tests for the lower intervals and first tie are still needed. The separate analytic proof of the global constant needs no run. It is outside the catalog of 181 programs.

## Verifying the final comparison

[Paper](Analytic-Proof-017.pdf) · [Test program](Circle-Checks.py) · [Expected output](Circle-Checks.txt)

Run **python -I -B Circle-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Circle-Checks.py checks the central charts through 71/100. It performs a second calculation from falling factorials. This exhaustive arithmetic can take substantial time. It is outside the catalog of 181 programs.
