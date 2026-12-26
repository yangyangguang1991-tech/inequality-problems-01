# Reproduction

PC-IP-01-014 · A cubic remainder for finite free convolution

## File check

From this folder run **python -B verify.py** with Python 3.11 or later. The default check is offline. It verifies file digests and the declared connections between scripts and their inputs. No installed Python packages are required.

## Analytic verification

This entry has no required computational test. Check the hypotheses, normalization, equality cases and limiting arguments in the [proof](proof.md). The [source list](references.md) identifies the inputs from prior work.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Verify the convolution deficit by direct subtraction. Test the equality direction of the sharp quadratic remainder separately.

Run **python -B verify.py --run E014** in this directory. Read the [source](code/E014.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.
