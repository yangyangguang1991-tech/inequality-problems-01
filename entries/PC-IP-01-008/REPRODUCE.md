# Reproduction

PC-IP-01-008 · Signed covers of simplices and truncations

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
| [Boundary-Flux.py](Boundary-Flux.py) | [Boundary-Flux.txt](Boundary-Flux.txt) |
| [Boundary-Tests.py](Boundary-Tests.py) | [Boundary-Tests.txt](Boundary-Tests.txt) |
| [Endpoint-Checks.py](Endpoint-Checks.py) | [Endpoint-Checks.txt](Endpoint-Checks.txt) |
| [Face-Laws.py](Face-Laws.py) | [Face-Laws.txt](Face-Laws.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Moment-Correction.py](Moment-Correction.py) | [Moment-Correction.txt](Moment-Correction.txt) |
| [Moving-Caps.py](Moving-Caps.py) | [Moving-Caps.txt](Moving-Caps.txt) |
| [Phase-Counts.py](Phase-Counts.py) | [Phase-Counts.txt](Phase-Counts.txt) |
| [Taper-Checks.py](Taper-Checks.py) | [Taper-Checks.txt](Taper-Checks.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P023** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| I | [P023](code/P023.js) | Edge graphs, covers and distance forms |
| J | [P024](code/P024.js) | Semicircles, oblique cuts and permanents |
| K | [P025](code/P025.js) | Matrices, probability ratios and quadrilaterals |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Enumerate negative caps on a rational barycentric grid. A second check verifies the finite positive approximation to the uniform cap measure. Also verify the inner-simplex correction for clipped caps and the three-dimensional gap.

Run **python -B verify.py --run E008** in this directory. Read the [source](code/E008.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Phase Counts

Run **python -I -B Phase-Counts.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Phase-Counts.py) · [Expected output](Phase-Counts.txt)

Exact integer comparisons at the value and the right limit of each phase, through 2048 sample sizes. The direct residue proof covers every positive sample size.

## Face Laws

Run **python -I -B Face-Laws.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Face-Laws.py) · [Expected output](Face-Laws.txt)

Exact inclusion-exclusion for 84 rational clipping configurations and the binomial weights on faces. The probability limit and the uniform estimate for thin slices are analytic.

## Moving Caps

Run **python -I -B Moving-Caps.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Moving-Caps.py) · [Expected output](Moving-Caps.txt)

Rational probability, cost normalization and rounded net counts. The exponential concentration proof is analytic.

## Taper Checks

Run **python -I -B Taper-Checks.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Taper-Checks.py) · [Expected output](Taper-Checks.txt)

Checks of the binomial reweighting, sizes of jumps and the linear weight using exact fractions. The integration by parts and the uniform limit are analytic.

## Boundary Flux

Run **python -I -B Boundary-Flux.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Boundary-Flux.py) · [Expected output](Boundary-Flux.txt)

Finite beta integrals, the algebraic cancellation of the two leading terms and rational inequalities for the reciprocal product. These checks do not replace the change of variables or the uniform concentration argument.

## Moment Correction

Run **python -I -B Moment-Correction.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Moment-Correction.py) · [Expected output](Moment-Correction.txt)

Exact beta integral factors and the central polynomial corrections. The bounds on the exceptional sets, conditional laws and uniform remainder require the argument in the article.
