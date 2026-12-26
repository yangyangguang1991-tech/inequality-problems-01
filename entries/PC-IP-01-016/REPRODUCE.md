# Reproduction

PC-IP-01-016 · Permanent bounds beyond the Gyires ratio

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
| [Column-Checks.py](Column-Checks.py) | [Column-Checks.txt](Column-Checks.txt) |
| [Cross-checks.py](Cross-checks.py) | [Cross-checks.txt](Cross-checks.txt) |
| [Cubic-Checks.py](Cubic-Checks.py) | [Cubic-Checks.txt](Cubic-Checks.txt) |
| [Diagonal-Cap.py](Diagonal-Cap.py) | [Diagonal-Cap.txt](Diagonal-Cap.txt) |
| [Diagonal-Mass.py](Diagonal-Mass.py) | [Diagonal-Mass.txt](Diagonal-Mass.txt) |
| [Energy-Interval.py](Energy-Interval.py) | [Energy-Interval.txt](Energy-Interval.txt) |
| [Fifth-Checks.py](Fifth-Checks.py) | [Fifth-Checks.txt](Fifth-Checks.txt) |
| [Joint-Energy.py](Joint-Energy.py) | [Joint-Energy.txt](Joint-Energy.txt) |
| [Moment-Checks.py](Moment-Checks.py) | [Moment-Checks.txt](Moment-Checks.txt) |
| [Plane-Checks.py](Plane-Checks.py) | [Plane-Checks.txt](Plane-Checks.txt) |
| [Quartic-Checks.py](Quartic-Checks.py) | [Quartic-Checks.txt](Quartic-Checks.txt) |
| [Quartic-Strict.py](Quartic-Strict.py) | [Quartic-Strict.txt](Quartic-Strict.txt) |
| [Rounding-Checks.py](Rounding-Checks.py) | [Rounding-Checks.txt](Rounding-Checks.txt) |
| [Row-Energy.py](Row-Energy.py) | [Row-Energy.txt](Row-Energy.txt) |
| [Sampling-Checks.py](Sampling-Checks.py) | [Sampling-Checks.txt](Sampling-Checks.txt) |
| [Selected-Columns.py](Selected-Columns.py) | [Selected-Columns.txt](Selected-Columns.txt) |
| [Spectral-Checks.py](Spectral-Checks.py) | [Spectral-Checks.txt](Spectral-Checks.txt) |
| [Sphere-Checks.py](Sphere-Checks.py) | [Sphere-Checks.txt](Sphere-Checks.txt) |
| [Tangent-Checks.py](Tangent-Checks.py) | [Tangent-Checks.txt](Tangent-Checks.txt) |
| [Variance-Prefix.py](Variance-Prefix.py) | [Variance-Prefix.txt](Variance-Prefix.txt) |
| [Wick-Checks.py](Wick-Checks.py) | [Wick-Checks.txt](Wick-Checks.txt) |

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

## Independent finite example

Independently compute permanents for three column classes at orders three and six by summing over permutations. These examples test both Gram orientations. They do not supply an asymptotic threshold. Verify the quadratic permanent coefficient directly for centered rank-two and higher-rank perturbations.

Run **python -B verify.py --run E016** in this directory. Read the [source](code/E016.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Short paper

[Spectral proof](Spectral-Proof-016.pdf) · [Markdown](Spectral-Proof-016.md) · [TeX](Spectral-Proof-016.tex) · [Dependencies](Permanent-Comparisons.md)

Compile with **pdflatex -no-shell-escape -halt-on-error Spectral-Proof-016.tex**. No program in the catalog is used to prove the spectral bounds.

## Supplementary test outside the program catalog

[Focused paper](Spectral-Proof-016.pdf) · [Markdown](Spectral-Proof-016.md) · [TeX](Spectral-Proof-016.tex) · [Supplementary test](Spectral-Checks.py) · [Output](Spectral-Checks.txt)

Compile the focused paper with **pdflatex -no-shell-escape -halt-on-error Spectral-Proof-016.tex**. Run **python -I -B Spectral-Checks.py** using Python 3.11 and compare with the reference output. No third-party package is needed. These rational comparisons cover the scalar cutoffs in both spectral ranges. They do not test the external inequalities. The mathematical proof is independent of this test.

## Additional independent test

[Paper](Spectral-Proof-016.pdf) · [Test program](Sampling-Checks.py) · [Expected output](Sampling-Checks.txt)

Run **python -I -B Sampling-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Rational bounds test the padded sampling cutoff, the small orders and the order-200 endpoint at 3/8. The program does not verify the external permanent inequalities. It is outside the catalog of 181 programs.

## Supplementary algebraic check

[Paper](Spectral-Proof-016.pdf) · [Test program](Plane-Checks.py) · [Expected output](Plane-Checks.txt)

Run **python -I -B Plane-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The script evaluates all twenty rational corner expressions, then compares exact Gram permanents and their independently rounded averages on 81 examples. The proof of monotonicity is algebraic. It is outside the catalog of 181 programs.

## Further exact calculations

[Paper](Spectral-Proof-016.pdf) · [Test program](Sphere-Checks.py) · [Expected output](Sphere-Checks.txt)

Run **python -I -B Sphere-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Eight strips of the order parameter give 96 exact endpoint evaluations. The check also covers the series remainders and the finite orders. It is outside the catalog of 181 programs.

## The four-twenty-fifths certificate

[Paper](Spectral-Proof-016.pdf) · [Test program](Moment-Checks.py) · [Expected output](Moment-Checks.txt)

Run **python -I -B Moment-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The exact rational verifier checks the five-direction bound through 4/25, including the small orders, the interpolation errors, the scaled prefix bounds and all 1,579 terminal rectangles. It is outside the catalog of 181 programs.

## The one-sixth certificate

[Paper](Spectral-Proof-016.pdf) · [Test program](Rounding-Checks.py) · [Expected output](Rounding-Checks.txt)

Run **python -I -B Rounding-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. The rational verifier proves the arithmetic exclusions from 4/25 through 1/6. It checks orders two through six, 188 preliminary exclusions and 3,226 further terminal rectangles. The preceding range uses the earlier certificates. It is outside the catalog of 181 programs.

## Intermediate certificate

[Paper](Spectral-Proof-016.pdf) · [Test program](Cubic-Checks.py) · [Expected output](Cubic-Checks.txt)

Run **python -I -B Cubic-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Cubic-Checks.py covers 1/6 through 7/40. The two parameter intervals use 3,986 terminal regions, of which 297 are preliminary exclusions. The program verifies bounds after the analytic reduction. It is outside the catalog of 181 programs.

## Checking the comparison in the paper

[Paper](Spectral-Proof-016.pdf) · [Test program](Quartic-Checks.py) · [Expected output](Quartic-Checks.txt)

Run **python -I -B Quartic-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Quartic-Checks.py covers squared second singular values from 7/40 to 3/16. It treats order four in 241 regions. At higher orders 267 preliminary exclusions and 1,925 final comparisons suffice. The proof and the script both use the comparison radius 3/8 and multiplier 329/250. It is outside the catalog of 181 programs.

## Verifying the final comparison

[Paper](Spectral-Proof-016.pdf) · [Test program](Column-Checks.py) · [Expected output](Column-Checks.txt)

Run **python -I -B Column-Checks.py** in the study directory with Python 3.11 or later. The program uses the standard library. Compare standard output with the text file after normalizing line endings. Column-Checks.py verifies the averaged order-four lower estimate and the higher-order rational grid through 19/100. It is outside the catalog of 181 programs.

## Tangent Checks

Run **python -I -B Tangent-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Tangent-Checks.py) · [Expected output](Tangent-Checks.txt)

This is the finite rational certificate for the interval from 19/100 to 77/400. Run the preceding column and quartic certificates for the lower intervals.

## Fifth Checks

Run **python -I -B Fifth-Checks.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Fifth-Checks.py) · [Expected output](Fifth-Checks.txt)

Rational interval certificate on the closed interval from 77/400 to 1/5. The argument below 77/400 uses the other spectral certificates. This is the numerical part of the endpoint proof.

## Wick Checks

Run **python -I -B Wick-Checks.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Wick-Checks.py) · [Expected output](Wick-Checks.txt)

Independent enumeration of the 120 contractions and integer examples of the centered Newton identity. The proof includes the general moment expansion.

## Quartic Strict

Run **python -I -B Quartic-Strict.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Quartic-Strict.py) · [Expected output](Quartic-Strict.txt)

Exact rational subdivision for the interval from 1/5 to 161/800. The result on the adjoining interval uses Fifth-Checks.py. Both require the analytic inequalities in the paper.

## Diagonal Cap

Run **python -I -B Diagonal-Cap.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Diagonal-Cap.py) · [Expected output](Diagonal-Cap.txt)

Rational interval check above 161/800 through 163/800. Use Quartic-Strict.py and the preceding certificates for earlier ranges. The diagonal cap and selected-column estimates are justified in the paper.

## Selected Columns

Run **python -I -B Selected-Columns.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Selected-Columns.py) · [Expected output](Selected-Columns.txt)

Exact interval check above 163/800 through 41/200. Use Diagonal-Cap.py and the earlier scripts for the preceding intervals. The column bounds and tensor estimate are proved in the article.

## Diagonal Mass

Run **python -I -B Diagonal-Mass.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Diagonal-Mass.py) · [Expected output](Diagonal-Mass.txt)

Exact interval certificate from 41/200 through 659/3200. Use Selected-Columns.py and the preceding certificates below this interval. The estimates of the diagonal prefix and quartic term are analytic inputs.

## Variance Prefix

Run **python -I -B Variance-Prefix.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Variance-Prefix.py) · [Expected output](Variance-Prefix.txt)

A rational interval certificate for 659/3200 through 331/1600. For smaller squared singular values see Diagonal-Mass.py and its predecessors. The variance and coefficient estimates are analytic prerequisites.

## Row Energy

Run **python -I -B Row-Energy.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Row-Energy.py) · [Expected output](Row-Energy.txt)

An exact certificate for the interval from 331/1600 through 663/3200. The input bounds and the convex row estimate are derived in the spectral proof. Earlier intervals use the preceding certificates.

## Joint Energy

Run **python -I -B Joint-Energy.py** in this directory with Python 3.11 or later and assertions enabled. Compare standard output after line-ending normalization.

[Source](Joint-Energy.py) · [Expected output](Joint-Energy.txt)

An exact rational certificate on the interval from 663/3200 through 1327/6400, using the joint lower support derived in the spectral proof. The preceding certificates cover smaller values.
