# Reproduction

PC-IP-01-023 · Perfect ququart communication and a small-error threshold

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P037** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| O | [P037](code/P037.js) | Two measurements in dimension four |
| O | [P038](code/P038.js) | A dimension-six game |
| P | [P041](code/P041.js) | Elimination for complex hyperplanes |
| P | [P042](code/P042.js) | Alternating forms over two prime fields |
| Q | [P045](code/P045.js) | Supports of order-five unitaries |
| Q | [P046](code/P046.js) | Reflection games and a dimension-six cover |
| Q | [P049](code/P049.js) | Messages and hyperplanes for the Tao matrix |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check the sharpness construction by enumerating all possible deterministic response tuples for up to nine first-setting outcomes. This is independent of the cited frame theorem.

Run **python -B verify.py --run E023** in this directory. Read the [source](code/E023.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## External input

The local checks do not run the Lean development in [the report](https://aixiv.online/abs/2612.04335). The small-error bound assumes its frame theorem. Consult the [linked project snapshot](https://github.com/Magicalliuning/open-math-agents/tree/3c653ad92dd6d38ddbfae212f1d6a1a423e86d35/research/two-input-perfect-ququart-advantage).

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.
