# Reproduction

PC-IP-01-024 · Minimal conflict graphs for a qutrit advantage

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P040** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| P | [P040](code/P040.js) | Enumeration and coloring of graphs without four-cycles |
| P | [P043](code/P043.js) | Decoding, classical scores and obstruction embeddings |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Build the full 24-edge orthogonality graph, then delete an edge and test the 23-edge witness. Eight star centers give 31 promises. This checks a witness and leaves global minimality to the classification.

Run **python -B verify.py --run E024** in this directory. Read the [source](code/E024.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.
