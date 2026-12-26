# Reproduction

PC-IP-01-006 · Cross-polytopes with a few extra copies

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
| [Cross-checks.py](Cross-checks.py) | [Cross-checks.txt](Cross-checks.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P001** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| intro | [P001](code/P001.js) | Positivity, integrality and parity |
| S12 | [P002](code/P002.js) | Rational comparison of the two weights |
| A | [P003](code/P003.js) | Interval bounds in order two |
| B | [P004](code/P004.js) | Bernstein coefficients in order six |
| C | [P005](code/P005.js) | Isolating negative roots |
| C | [P006](code/P006.js) | Interval bounds for an integral density |
| C | [P007](code/P007.js) | The left tail in order seven |
| C | [P008](code/P008.js) | Cumulants in order seven |
| D | [P009](code/P009.js) | The central cell in dimension five |
| D | [P010](code/P010.js) | Finite search for covers |
| D | [P011](code/P011.js) | Low-dimensional covering tests |
| D | [P012](code/P012.js) | Local topology and the boundary |
| E | [P013](code/P013.js) | A strict comparison for a negative weight |
| E | [P014](code/P014.js) | Positive polynomials and low-order examples |
| F | [P017](code/P017.js) | Colorings of cross-polytopes |
| G | [P018](code/P018.js) | Negative weight at order 359 |
| G | [P019](code/P019.js) | Scanning for the first negative site |
| G | [P020](code/P020.js) | Section homology and a rank increment |
| H | [P021](code/P021.js) | Coefficients of derivative polynomials |
| Additional | [verify-hardy](code/verify-hardy.js) | Verify Hardy |
| Additional | [birman-order2-certificate](code/birman-order2-certificate.js) | Birman Order2 Certificate |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Recompute the off-center obstruction using every sign and every marked coordinate. The strict margin concerns the local test only. Check the unshifted opposite offset and every free mark at the perturbed optimum.

Run **python -B verify.py --run E006** in this directory. Read the [source](code/E006.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.
