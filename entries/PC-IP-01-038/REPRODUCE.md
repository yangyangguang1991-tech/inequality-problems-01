# Reproduction

PC-IP-01-038 · Four blocks and adjacent spectral drops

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
| [Cut-Checks.py](Cut-Checks.py) | [Cut-Checks.txt](Cut-Checks.txt) |
| [Exchange-Sign.py](Exchange-Sign.py) | [Exchange-Sign.txt](Exchange-Sign.txt) |
| [Gap-Estimates.py](Gap-Estimates.py) | [Gap-Estimates.txt](Gap-Estimates.txt) |
| [Independent-Examples.py](Independent-Examples.py) | [Independent-Examples.txt](Independent-Examples.txt) |
| [Kernel-Checks.py](Kernel-Checks.py) | [Kernel-Checks.txt](Kernel-Checks.txt) |
| [Kernel-Moment.py](Kernel-Moment.py) | [Kernel-Moment.txt](Kernel-Moment.txt) |
| [Marked-Column.py](Marked-Column.py) | [Marked-Column.txt](Marked-Column.txt) |
| [Marked-Cut.py](Marked-Cut.py) | [Marked-Cut.txt](Marked-Cut.txt) |
| [Ninth-Checks.py](Ninth-Checks.py) | [Ninth-Checks.txt](Ninth-Checks.txt) |
| [Odd-Compression.py](Odd-Compression.py) | [Odd-Compression.txt](Odd-Compression.txt) |
| [Opposite-Cuts.py](Opposite-Cuts.py) | [Opposite-Cuts.txt](Opposite-Cuts.txt) |
| [Rank-Eight-Checks.py](Rank-Eight-Checks.py) | [Rank-Eight-Checks.txt](Rank-Eight-Checks.txt) |

## Computations

Use **python -B verify.py --list** to list checks and **python -B verify.py --run P048** for one check. Run **python -B verify.py --run all** for every check in this folder.

JavaScript checks require Node.js with BigInt support and the built-in node modules. Use Node.js 22 or later.

The runner uses the code folder as its working directory. Keep assertions enabled. Some exhaustive searches take substantial time. Each run must exit successfully and reproduce the SHA-256 digest of its standard output after CRLF is changed to LF. The [run catalog](evidence.json) states the invocation mode and input hashes. A match reproduces a computation. It leaves the analytic reductions and the optimality argument to the article.

| Appendix | Check | Computation |
| --- | --- | --- |
| Q | [P048](code/P048.js) | Rational checks and marginal obstructions at rank seven |
| R | [P050](code/P050.js) | Exterior powers and complement signs |
| R | [P051](code/P051.js) | Spectral regions and remainders |
| R | [P052](code/P052.js) | Exceptional monomials and projections |
| R | [P053](code/P053.js) | Gaussian integer frames and complete Pauli sums |
| S | [P054](code/P054.js) | Fifteen rank regimes across scales |
| S | [P055](code/P055.js) | Pairings and planes on a single scale |
| S | [P056](code/P056.js) | An alternative ordering of bits and planes |
| T | [P057](code/P057.js) | Two amplitudes at rank eight |
| T | [P058](code/P058.js) | Three exceptional amplitudes at rank eight |
| T | [P059](code/P059.js) | Three copies and critical dimension examples |
| T | [P060](code/P060.js) | Self-dual code comparisons |
| U | [P061](code/P061.js) | Rank-four compressions and partial sums |
| U | [P062](code/P062.js) | Two-level spectra and computational-basis equality |
| U | [P063](code/P063.js) | Mixed rank-eight certificates |
| V | [P064](code/P064.js) | Quartic polynomials and Walsh coefficients |
| V | [P065](code/P065.js) | Five-column Gram matrices and equality |
| V | [P066](code/P066.js) | Two duals for two high and one low amplitude |
| W | [P067](code/P067.js) | Five-dimensional contraction identities |
| W | [P068](code/P068.js) | An eighth-degree polynomial for sharpness |
| W | [P069](code/P069.js) | The global dual for two high and one low amplitude |
| X | [P070](code/P070.js) | Plane counts, affine orders and supports |
| X | [P071](code/P071.js) | Integer certificates and relaxation witnesses |
| Y | [P072](code/P072.js) | Character sampling and subset moments |
| Y | [P073](code/P073.js) | Fourfold values in two parameter regions |
| Y | [P074](code/P074.js) | Mixed minors and eleven-point witnesses |
| Z | [P075](code/P075.js) | Off-diagonal terms on sixteen points |
| Z | [P076](code/P076.js) | Complex unitaries and interference |
| Z | [P077](code/P077.js) | Marginals on nine-point sets |
| Z | [P078](code/P078.js) | Three points outside an eight-point core |
| Z | [P079](code/P079.js) | An integer fourth-moment witness |
| AA | [P080](code/P080.js) | Antisymmetric Pauli and plane terms |
| AA | [P081](code/P081.js) | Product comparisons and endpoints |
| AA | [P082](code/P082.js) | Seven allocations of labels |
| AB | [P083](code/P083.js) | Binary self-dual codes and mixed counts |
| AB | [P084](code/P084.js) | The full signed deficit polynomial |
| AB | [P085](code/P085.js) | Small sumsets and prefix rectangles |
| AC | [P086](code/P086.js) | Affine spans and moments |
| AC | [P087](code/P087.js) | Rational coefficients and slack |
| AC | [P088](code/P088.js) | Affine and quadratic phase extensions |
| AD | [P089](code/P089.js) | Interval certificates |
| AD | [P090](code/P090.js) | Large expectations and centralizers |
| AD | [P091](code/P091.js) | Four-label prefix sums |
| AE | [P092](code/P092.py) | Compression polynomials and breakpoints |
| AE | [P093](code/P093.js) | Probability intervals across group sizes |
| AF | [P094](code/P094.py) | Positivity of rational polynomials |
| AF | [P095](code/P095.js) | Rearrangement bounds and cube counts |
| AG | [P096](code/P096.py) | A rational single-point bound |
| AG | [P097](code/P097.js) | Hitting sets and ancilla labels |
| AH | [P098](code/P098.py) | Convolution, plane labels and four blocks |
| AI | [P099](code/P099.py) | Partitions and rational coefficients |
| AI | [P100](code/P100.py) | Grouping and discriminants |
| AJ | [P101](code/P101.py) | All thresholds up to four times the block size |
| AJ | [P102](code/P102.py) | Grouped terms up to eight times the block size |
| AJ | [P103](code/P103.py) | Rational failure of a termwise comparison |
| AJ | [P104](code/P104.py) | Ancillary-register estimates |
| AK | [P105](code/P105.py) | Diagonal Walsh sums and rational constants |
| AL | [P106](code/P106.py) | Three sets of rational intervals |
| AL | [P107](code/P107.py) | Diagonal equality tests in dimension eight |
| AL | [P108](code/P108.py) | Prefix counts for a fixed spectrum |
| AM | [P109](code/P109.py) | Rational convolution deficits |
| AM | [P110](code/P110.py) | Integer certificates for adjacent drops |
| AM | [P111](code/P111.py) | Six direct prefix counts |
| AN | [P112](code/P112.py) | Five intervals for measurement tails |
| AN | [P113](code/P113.py) | Logical systems and four-point Bernstein coefficients |
| AN | [P114](code/P114.py) | Affine maps and four-block counts |
| AN | [P115](code/P115.py) | A parameter box for eight distinct amplitudes |
| Additional | [verify-mixed](code/verify-mixed.py) | Verify Mixed |
| Additional | [verify-triple](code/verify-triple.py) | Verify Triple |
| Additional | [verify-quartic](code/verify-quartic.py) | Verify Quartic |
| Additional | [verify-paired](code/verify-paired.py) | Verify Paired |
| Additional | [verify-fourfold](code/verify-fourfold.py) | Verify Fourfold |
| Additional | [check-occupation](code/check-occupation.py) | Check Occupation |
| Additional | [check-symmetry](code/check-symmetry.py) | Check Symmetry |
| Additional | [check-dyadic](code/check-dyadic.py) | Check Dyadic |
| Additional | [check-affine](code/check-affine.py) | Check Affine |
| Additional | [check-cosets](code/check-cosets.py) | Check Cosets |
| Additional | [check-subgroups](code/check-subgroups.py) | Check Subgroups |
| Additional | [check-prefixes](code/check-prefixes.py) | Check Prefixes |
| Additional | [check-multiple](code/check-multiple.py) | Check Multiple |
| Additional | [check-convolution](code/check-convolution.py) | Check Convolution |
| Additional | [check-grouping](code/check-grouping.py) | Check Grouping |
| Additional | [check-finite-blocks](code/check-finite-blocks.py) | Check Finite Blocks |
| Additional | [check-mixed-moment](code/check-mixed-moment.py) | Check Mixed Moment |
| Additional | [check-leading-sums](code/check-leading-sums.py) | Check Leading Sums |
| Additional | [check-adjacent](code/check-adjacent.py) | Check Adjacent |
| Additional | [check-concentration](code/check-concentration.py) | Check Concentration |
| Additional | [pauli-sum](code/pauli-sum.py) | Pauli Sum |

## Input files

- [duals-mixed.json](code/duals-mixed.json)
- [duals-triple.json](code/duals-triple.json)
- [duals-quartic.json](code/duals-quartic.json)
- [duals-paired.json](code/duals-paired.json)
- [duals-fourfold.json](code/duals-fourfold.json)
- [minor-witnesses.json](code/minor-witnesses.json)

The appendix column identifies the relevant code blocks when the proof refers to a lettered appendix. Within each letter the programs follow the order of their numbered suffixes. Each file is a complete program. A shared program may test more than one identity.

## Typesetting

To rebuild the PDF, use a recent TeX Live distribution and run **pdflatex -no-shell-escape -halt-on-error article.tex** from this folder. PDF metadata, font subsets and object order can vary with the toolchain. Compare mathematical content independently of the file digest after a rebuild.

## Independent finite example

Check the chord inequality on four equal-sized blocks at two flat dyadic endpoints. Both endpoint eighth-root norms are rational for the chosen vectors.

Run **python -B verify.py --run E038** in this directory. Read the [source](code/E038.py). A successful run checks only this finite example. The analytic argument and its cited inputs specify the scope of the example.

## Analytic argument

Read the additional argument in [the article](article.md) together with its named inputs. It is an analytic derivation. The program list covers only the specified computational subclaims.

## Additional exact examples

[Full proof](Rank-Eight-Proof.md) · [PDF](Rank-Eight-Proof.pdf) · [TeX](Rank-Eight-Proof.tex) · [Exact checks](Rank-Eight-Checks.py) · [Output](Rank-Eight-Checks.txt)

Run **python -I -B Rank-Eight-Checks.py** and compare with the supplied output after normalizing line endings. The finite examples supplement the analytic arguments.

## Ninth Checks

Run **python -I -B Ninth-Checks.py** with Python 3.11 or later and assertions enabled. Compare standard output after normalizing line endings.

[Program](Ninth-Checks.py) · [Expected output](Ninth-Checks.txt)

The program checks the four-block inequality on a rational grid, enumerates all 11,440 coordinate nine-sets on four qubits and tests the signed coefficient expansion. These are examples. Sections 15 to 45 of the companion give the analytic argument.

## Pauli cut calculation

Run **python -I -B Cut-Checks.py** in this directory with Python 3.11 or later. Compare the [source](Cut-Checks.py) and [expected output](Cut-Checks.txt). Compares the two-sector cut identity with direct affine-plane sums for all 126 four-sets of each of two complex arrays. Tests the fourth-moment thresholds and the charges in Sections 28 and 29, as well as the threshold split and finite configurations from Section 30. The induction and orbit classification are analytic.

## Opposite Cuts

Run **python -I -B Opposite-Cuts.py** in this directory with Python 3.11 or later. Compare the [source](Opposite-Cuts.py) and [expected output](Opposite-Cuts.txt). Seven rational gap comparisons, all fixed-point-free permutations and sign assignments in the odd dimensions through seven, and finite complex wedge identities. The general determinant estimate and equality argument are analytic. In dimension sixteen, direct sums of four-row determinants on parallel planes check both transition sectors and the Pauli trace formulas. One coordinate frame and five complex frames with dyadic entries are used.

## Kernel Checks

Run **python -I -B Kernel-Checks.py** in this directory with Python 3.11 or later. Compare the [source](Kernel-Checks.py) and [expected output](Kernel-Checks.txt). Twelve exact rational comparisons for the uniform rank-nine interval. Ten floating-point tests compare determinants on parallel planes with the kernel and tensor identities. The latter tests use tolerance 1e-7 and check examples only. The bound on all odd sizes is analytic.

## Marked Column

Run **python -I -B Marked-Column.py** in this directory with Python 3.11 or later. Compare the [source](Marked-Column.py) and [expected output](Marked-Column.txt). The endpoint and allocation comparisons use rational arithmetic. Determinants on binary planes and kernel projections give independent numerical checks of the column identities at odd sizes three, five and seven. The numerical tests use tolerance 1e-7. They do not establish the inequalities for arbitrary frames.

## Exchange Sign

Run **python -I -B Exchange-Sign.py** in this directory with Python 3.11 or later. Compare the [source](Exchange-Sign.py) and [expected output](Exchange-Sign.txt). The 120 nonzero Pfaffian vectors and 14400 directed integer bounds certify a negative exchange form on a real seven-space. A separate sum of squared plane determinants gives the actual pair mass. This is a counterexample to an automatic sign condition only.

## Kernel Moment

Run **python -I -B Kernel-Moment.py** in this directory with Python 3.11 or later. Compare the [source](Kernel-Moment.py) and [expected output](Kernel-Moment.txt). The integer calculation uses the example data and Pfaffian routine in Exchange-Sign.py in this directory. It compares the signed first moment with the quadratic correction. Its conclusion applies to the specified example.

## Gap Estimates

Run **python -I -B Gap-Estimates.py** in this directory with Python 3.11 or later. Compare the [source](Gap-Estimates.py) and [expected output](Gap-Estimates.txt). Exact checks of the odd-rank and rank-two alignment costs, triple allocation constants and endpoints of the monotone or convex comparisons in Section 39. The reduction and equality argument are analytic.

## Odd Compression

Run **python -I -B Odd-Compression.py** in this directory with Python 3.11 or later. Compare the [source](Odd-Compression.py) and [expected output](Odd-Compression.txt). Rational checks for the cubic, sample compressions and the endpoint comparisons in Sections 41 and 42. The finite samples do not prove the skew compression theorem, the reductions in the spectral argument or the equality classification.
