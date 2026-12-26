# Reproduction

PC-IP-01-003 · Moments of a first-order power weight

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Analytic verification

This entry has no required computational test. Check the hypotheses, normalization, equality cases and limiting arguments in the [proof](proof.md). The [source list](references.md) identifies the inputs from prior work.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

At the moment threshold use the square-root generator and test all forward differences up to order twelve with the alternating sign convention.

Run **python -B verify.py --run E003** in this directory. Read the [source](code/E003.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.
