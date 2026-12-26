# Reproduction

PC-IP-01-004 · Sign changes in the alternative Birman weight

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P002** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| S12 | [P002](code/P002.js) | Rational comparison of the two weights |
| A | [P003](code/P003.js) | Interval bounds in order two |
| B | [P004](code/P004.js) | Bernstein coefficients in order six |
| C | [P005](code/P005.js) | Isolating negative roots |
| C | [P006](code/P006.js) | Interval bounds for an integral density |
| C | [P007](code/P007.js) | The left tail in order seven |
| C | [P008](code/P008.js) | Cumulants in order seven |
| E | [P013](code/P013.js) | A strict comparison for a negative weight |
| E | [P014](code/P014.js) | Positive polynomials and low-order examples |
| G | [P018](code/P018.js) | Negative weight at order 359 |
| G | [P019](code/P019.js) | Scanning for the first negative site |
| H | [P021](code/P021.js) | Coefficients of derivative polynomials |
| Additional | [birman-order2-certificate](code/birman-order2-certificate.js) | Birman Order2 Certificate |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check the count at and to both sides of every integer transition. Strict negativity excludes the zero itself.

Run **python -B verify.py --run E004** in this directory. Read the [source](code/E004.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.
