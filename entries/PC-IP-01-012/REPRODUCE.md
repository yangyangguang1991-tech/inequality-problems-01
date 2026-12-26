# Reproduction

PC-IP-01-012 · Power-mean ratios with prescribed weights

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Analytic verification

This entry has no required computational test. Check the hypotheses, normalization, equality cases and limiting arguments in the [proof](proof.md). The [source list](references.md) identifies the inputs from prior work.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check the stationary-point identity for the arithmetic to harmonic ratio, then compare the maximum on a rational grid with the endpoint maximum.

Run **python -B verify.py --run E012** in this directory. Read the [source](code/E012.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.
