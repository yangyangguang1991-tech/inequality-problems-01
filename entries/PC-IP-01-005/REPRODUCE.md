# Reproduction

PC-IP-01-005 · Truncated boxes and illumination in three dimensions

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
| [Boundary-Tests.py](Boundary-Tests.py) | [Boundary-Tests.txt](Boundary-Tests.txt) |
| [Compatibility-Checks.py](Compatibility-Checks.py) | [Compatibility-Checks.txt](Compatibility-Checks.txt) |
| [Corner-Budget.py](Corner-Budget.py) | [Corner-Budget.txt](Corner-Budget.txt) |
| [Cross-checks.py](Cross-checks.py) | [Cross-checks.txt](Cross-checks.txt) |
| [Dual-Checks.py](Dual-Checks.py) | [Dual-Checks.txt](Dual-Checks.txt) |
| [Elimination-Checks.py](Elimination-Checks.py) | [Elimination-Checks.txt](Elimination-Checks.txt) |
| [Endpoint-Checks.py](Endpoint-Checks.py) | [Endpoint-Checks.txt](Endpoint-Checks.txt) |
| [Face-Order.py](Face-Order.py) | [Face-Order.txt](Face-Order.txt) |
| [Hull-Checks.py](Hull-Checks.py) | [Hull-Checks.txt](Hull-Checks.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Joint-Checks.py](Joint-Checks.py) | [Joint-Checks.txt](Joint-Checks.txt) |
| [Minimum-Excess.py](Minimum-Excess.py) | [Minimum-Excess.txt](Minimum-Excess.txt) |
| [Overlap-Checks.py](Overlap-Checks.py) | [Overlap-Checks.txt](Overlap-Checks.txt) |
| [Pair-Assignments.py](Pair-Assignments.py) | [Pair-Assignments.txt](Pair-Assignments.txt) |
| [Reduced-Checks.py](Reduced-Checks.py) | [Reduced-Checks.txt](Reduced-Checks.txt) |
| [Strict-Orders.py](Strict-Orders.py) | [Strict-Orders.txt](Strict-Orders.txt) |
| [Triple-Checks.py](Triple-Checks.py) | [Triple-Checks.txt](Triple-Checks.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P016** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| F | [P016](code/P016.js) | Supports on ten vertices |
| F | [P017](code/P017.js) | Colorings of cross-polytopes |

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Test the product lifting step for the retained hull in three cut coordinates and one free coordinate. Each sampled point must lie in one translated inner hull.

Run **python -B verify.py --run E005** in this directory. Read the [source](code/E005.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Additional exact check

[Program](Hull-Checks.py) · [Expected output](Hull-Checks.txt)

Run **python -I -B Hull-Checks.py** from the entry folder using Python 3.11 or later. Compare the output after line-ending normalization. The program covers every closed box cut out by the translate boundaries up to permutation in dimensions three through six. It tests the upper constructions. The obstruction to smaller scales is proved separately. This supplementary check is outside the 181-program catalog.

## Intermediate certificate

[Paper](article.pdf) · [Test program](Triple-Checks.py) · [Expected output](Triple-Checks.txt)

Run **python -I -B Triple-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. For a fixed triple the checker constructs 4,624 dual identities in integers, verifies both weak signs and tests the two attaining arrays. The five-label problem still imposes compatibility across triples. It is outside the catalog of 181 programs.

## Checking the comparison in the paper

[Paper](article.pdf) · [Test program](Compatibility-Checks.py) · [Expected output](Compatibility-Checks.txt)

Run **python -I -B Compatibility-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Compatibility-Checks.py verifies dual row identities for a common threshold of 1/16, projects 554 ordered regions and checks all ten triples. It excludes any scale below 113/194. The upper bound 7/12 comes from a construction. It is outside the catalog of 181 programs.

## Eliminating the last layer

Run **python -I -B Elimination-Checks.py** on Python 3.11 or later. Compare the [program](Elimination-Checks.py) with its [output](Elimination-Checks.txt). For every nine-tuple of singleton and pair entries on the ternary grid the program enumerates the 27 terminal vectors and uses the original 34 inequalities, then checks the projected caps at thresholds zero and one. It also checks the two rational witnesses at one tenth. These local tests illustrate the general proof. They do not decide simultaneous feasibility on all ten triples.

## Pairwise interval check at one seventeenth

Run **python -I -B Overlap-Checks.py** for the intermediate bound. Compare [the exact program](Overlap-Checks.py) with [the output](Overlap-Checks.txt) using LF line endings.

## Verifying the final comparison

[Paper](article.pdf) · [Test program](Joint-Checks.py) · [Expected output](Joint-Checks.txt)

Run **python -I -B Joint-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Joint-Checks.py uses exact dual identities after identifying every shared subset and member. The search excludes strict feasibility at 1/18. Elimination-Checks.py compares the projected constraints with the original 34 tests on a ternary grid and at two rational witnesses. It is outside the catalog of 181 programs.

## Reduced Checks

Run **python -I -B Reduced-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Reduced-Checks.py) · [Expected output](Reduced-Checks.txt)

The final computation for dimension five excludes a strictly positive common threshold and gives the exact scale 7/12. Run Reduced-Checks.py to regenerate the search. The optional argument --export writes Triple-Dual.json in the current directory. Use a separate working directory for regeneration.

## Dual Checks

Run **python -I -B Dual-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Dual-Checks.py) · [Expected output](Dual-Checks.txt)

This separate checker reads Triple-Dual.json beside it. It checks each integer combination, derives field incompatibilities without projections, and excludes every complete assignment without running a linear optimizer.

## Thirty-two translates in dimension five

[Self-contained proof of the exact factor](Covering-Proof-005.pdf) · [Text](Covering-Proof-005.md) · [TeX](Covering-Proof-005.tex) · [Integer verification](Dual-Checks.py) · [Certificate](Triple-Dual.json)

## Five-dimensional certificate data

The validator checks 261 local rejections, 1556 signs and 2174 joint rejections.

[Integer certificate](Triple-Dual.json) · [Optimizer-free checker](Dual-Checks.py) · [Generation program](Reduced-Checks.py)

The integer checker requires only the supplied JSON file and the Python standard library. Its purpose is to verify the final zero-threshold argument independently of the optimization implementation. The 127/218 test remains a separate lower-bound certificate.

## Strict Orders

Run **python -I -B Strict-Orders.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Strict-Orders.py) · [Expected output](Strict-Orders.txt)

Enumerates all 1728 fine orders, intersects rows within each coarse branch and checks 371174 search nodes. Keep Triple-Dual.json beside the script. The geometric implication is justified in the paper.

## Corner Budget

Run **python -I -B Corner-Budget.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Corner-Budget.py) · [Expected output](Corner-Budget.txt)

Exact recurrence, the six-dimensional lower bound, elementary symmetric means on small grids and two integer examples for random marking. The asymptotic estimate is analytic.

## Minimum Excess

Run **python -I -B Minimum-Excess.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Minimum-Excess.py) · [Expected output](Minimum-Excess.txt)

Exact rational checks for the four-label obstruction in dimension six and local branches on a small grid. Exact integrals for the conditional minimum of uniforms and three binomial comparisons. The universal pair inequalities and the asymptotic estimate are analytic.

## Face Order

Run **python -I -B Face-Order.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Face-Order.py) · [Expected output](Face-Order.txt)

Rational tests for ordered face entries, both incidence patterns of the two complementary edges, and the numerical comparisons in the six-dimensional argument. The reduction to at most one exceptional triple is analytic.
