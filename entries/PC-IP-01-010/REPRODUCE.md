# Reproduction

PC-IP-01-010 · Planar and product bounds for signed coverings

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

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

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Enumerate six semicircle centers on an eight-point cyclic grid, allowing repetitions. Constant triple multiplicity on open cells forces antipodal matching.

Run **python -B verify.py --run E010** in this directory. Read the [source](code/E010.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.
