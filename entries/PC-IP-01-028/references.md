# References and prior work

A bound on the possible gap leaves exact minimization open wherever the bound is positive. A counterexample to the relaxation does not give a quantum counterexample.

The reference numbers identify the sources linked in this article. The list includes background and contextual comparisons. Web project pages document reported claims or tasks. The mathematical arguments cite their underlying results separately.

<a name="r195"></a>

**R195**  [Adel Javanmard, Vahab Mirrokni, David P. Woodruff. A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on from 1/2 to 9. arXiv 2612.11578v1](https://arxiv.org/html/2612.11578v1)

<a name="r196"></a>

**R196**  [Symmetric noise stability, Lean development · github.com/google-research/symmetric-q-stability-lean](https://github.com/google-research/symmetric-q-stability-lean)

<a name="r205"></a>

**R205**  [Left to Solve, stabilizer entropy · lefttosolve.com / stabilizer-renyi-entropy-schmidt-rank-seven](https://lefttosolve.com/physics/p/stabilizer-renyi-entropy-schmidt-rank-seven)

<a name="r209"></a>

**R209**  [Sierant, nonlocal stabilizer entropy · arXiv 2609.13106v2](https://arxiv.org/html/2609.13106v2)

<a name="r224"></a>

**R224**  [Heming Xiao, rank seven · github.com/heming-xiao/rank-seven-stabilizer-entropy](https://github.com/heming-xiao/rank-seven-stabilizer-entropy)

<a name="r226"></a>

**R226**  [github.com · github.com/slitsey/catalan-irrationality-measure](https://github.com/slitsey/catalan-irrationality-measure)

<a name="r230"></a>

**R230**  [Open Quantum Problems · E27](https://openquantumproblems.com/p/E27)

<a name="r231"></a>

**R231**  [Sophie Huczynska, Firdavs Rakhmonov, Chi Hoi Yip. Majorization and additive tuples in Z2^n. arXiv 2609.07855v1#S4.SS4](https://arxiv.org/html/2609.07855v1#S4.SS4)

<a name="r232"></a>

**R232**  [github.com · github.com / main.tex](https://github.com/0thernes/nonlocal-magic-spectral-frontier/blob/90941a104870f470fd8c8d850681605548191cd4/paper/main.tex)

<a name="r233"></a>

**R233**  [github.com · github.com / ERRATA.md](https://github.com/0thernes/nonlocal-magic-spectral-frontier/blob/90941a104870f470fd8c8d850681605548191cd4/ERRATA.md)

<a name="r234"></a>

**R234**  [github.com · github.com / 90941a104870f470fd8c8d850681605548191cd4](https://github.com/0thernes/nonlocal-magic-spectral-frontier/tree/90941a104870f470fd8c8d850681605548191cd4)

<a name="r235"></a>

**R235**  [github.com · github.com / AI.md](https://github.com/0thernes/nonlocal-magic-spectral-frontier/blob/90941a104870f470fd8c8d850681605548191cd4/docs/AI.md)

<a name="r236"></a>

**R236**  [github.com · github.com/jpbruneton/open_quantum_problems/issues/83](https://github.com/jpbruneton/open_quantum_problems/issues/83)

<a name="r237"></a>

**R237**  [Daegeon Kang, three qubits per party · github.com/d3741141-arch/e27-stabilizer-entropy](https://github.com/d3741141-arch/e27-stabilizer-entropy)

## Quantum convolution

Kaifeng Bu, Weichen Gu and Arthur Jaffe, [Stabilizer Testing and Magic Entropy](https://arxiv.org/abs/2306.09292). This is background on quantum convolution. The paper here verifies its Hermitian Pauli normalization directly.

## Rank-eight value comparison and attribution

Saturnboots, [Computational-basis optimality of nonlocal stabilizer entropy at Schmidt rank at most eight](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf), research preprint at revision c604ee7. Its determinant estimate is Lemma 1, and its signed plane comparison is equation (8). These use the [sector and occupation identities of Sierant](https://arxiv.org/html/2609.13106v2). The [E27 record](https://openquantumproblems.com/p/E27) describes the origin and limitations of the checks on the manuscript. It also identifies the contributions of Xiao, Kang, Nistal and Wang. No independent certification of the entire external theorem is claimed.

## Theorem and equality orbit

The order-two value through rank eight is credited to [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). Sections 1 through 10 verify the argument and retain a positive defect. Sections 11 through 45 address equality, the original neighborhood and the stronger relative-gap and support tests at rank nine. In particular the ninth squared amplitude can be up to 1907/3342 times the eighth squared amplitude in arbitrary registers. Section 27 gives a leakage test. Sections 28 and 29 remove the support restriction on the total and vertex bounds and cover every flat nine-column spectrum.

[Full proof](Rank-Eight-Proof.md) · [PDF](Rank-Eight-Proof.pdf) · [TeX](Rank-Eight-Proof.tex) · [Exact checks](Rank-Eight-Checks.py) · [Output](Rank-Eight-Checks.txt)
