# Reproduction

PC-IP-01-018 · Support budgets and jumps for independent sums

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P031** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| N | [P031](code/P031.js) | Poset reductions and weighted examples |
| N | [P032](code/P032.js) | Interlacing of algebraic roots |
| N | [P033](code/P033.js) | Steps and loss polynomials |
| N | [P034](code/P034.js) | Normalized jumps near the golden ratio |
| O | [P039](code/P039.js) | Support at the golden ratio |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check a matrix whose smaller eigenvalue has a larger algebraic conjugate. A separate polynomial in the resultant calculation must be the minimal polynomial of the candidate radius. Construct a row-bounded lift for a matrix with an oversized row and check the aggregate map.

Run **python -B verify.py --run E018** in this directory. Read the [source](code/E018.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.
