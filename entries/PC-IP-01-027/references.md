# References and prior work

The unrestricted value is credited to Saturnboots. The support estimates and classification of the equality orbit are separate conclusions.

The reference numbers identify the sources linked in this article. The list includes background and contextual comparisons. Web project pages document reported claims or tasks. The mathematical arguments cite their underlying results separately.

<a name="r196"></a>

**R196**  [Symmetric noise stability, Lean development · github.com/google-research/symmetric-q-stability-lean](https://github.com/google-research/symmetric-q-stability-lean)

<a name="r205"></a>

**R205**  [Left to Solve, stabilizer entropy · lefttosolve.com / stabilizer-renyi-entropy-schmidt-rank-seven](https://lefttosolve.com/physics/p/stabilizer-renyi-entropy-schmidt-rank-seven)

<a name="r206"></a>

**R206**  [Heming Xiao, rank-seven argument · github.com / 04896eee2c449fdaa7e0fa98652afdd1f47dfd18](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/tree/04896eee2c449fdaa7e0fa98652afdd1f47dfd18)

<a name="r207"></a>

**R207**  [research.shunyaekam.com · research.shunyaekam.com/papers/schmidt-rank-seven/](https://research.shunyaekam.com/papers/schmidt-rank-seven/)

<a name="r208"></a>

**R208**  [openquantumproblems.com · openquantumproblems.com/contributors](https://openquantumproblems.com/contributors)

<a name="r209"></a>

**R209**  [Sierant, nonlocal stabilizer entropy · arXiv 2609.13106v2](https://arxiv.org/html/2609.13106v2)

<a name="r210"></a>

**R210**  [github.com · github.com / ff624a7b6064d9c28dafb3b33159e1b925f694f1](https://github.com/d3741141-arch/e27-stabilizer-entropy/tree/ff624a7b6064d9c28dafb3b33159e1b925f694f1)

<a name="r214"></a>

**R214**  [Ben Green, Sarah Peluse. A polynomial inverse theorem for the U^4(F_p^n)-norm. arXiv 2612.13906v1](https://arxiv.org/html/2612.13906v1)

<a name="r215"></a>

**R215**  [Federico Scavia, Yuri Tschinkel, Zhijia Zhang. Noether's problem for alternating groups. arXiv 2612.15264v1](https://arxiv.org/html/2612.15264v1)

<a name="r219"></a>

**R219**  [open-quantum-problems.vercel.app · open-quantum-problems.vercel.app/p/E27](https://open-quantum-problems.vercel.app/p/E27)

<a name="r220"></a>

**R220**  [raw.githubusercontent.com · raw.githubusercontent.com / manuscript.tex](https://raw.githubusercontent.com/d3741141-arch/e27-stabilizer-entropy/ff624a7b6064d9c28dafb3b33159e1b925f694f1/paper/manuscript.tex)

<a name="r221"></a>

**R221**  [Sierant, Section 3 · arXiv 2609.13106v2#S3](https://arxiv.org/html/2609.13106v2#S3)

<a name="r222"></a>

**R222**  [Sierant, Section 5 · arXiv 2609.13106v2#S5](https://arxiv.org/html/2609.13106v2#S5)

<a name="r223"></a>

**R223**  [Sierant, Appendix C · arXiv 2609.13106v2#A3](https://arxiv.org/html/2609.13106v2#A3)

<a name="r224"></a>

**R224**  [Heming Xiao, rank seven · github.com/heming-xiao/rank-seven-stabilizer-entropy](https://github.com/heming-xiao/rank-seven-stabilizer-entropy)

<a name="r225"></a>

**R225**  [hexagonmath.org · hexagonmath.org/2612.01200v1](https://hexagonmath.org/2612.01200v1)

<a name="r226"></a>

**R226**  [github.com · github.com/slitsey/catalan-irrationality-measure](https://github.com/slitsey/catalan-irrationality-measure)

<a name="r227"></a>

**R227**  [hexagonmath.org · hexagonmath.org/2612.01196v1](https://hexagonmath.org/2612.01196v1)

<a name="r228"></a>

**R228**  [hexagonmath.org · hexagonmath.org/pdf/2612.00805v1](https://hexagonmath.org/pdf/2612.00805v1)

<a name="r230"></a>

**R230**  [Open Quantum Problems · E27](https://openquantumproblems.com/p/E27)

<a name="r237"></a>

**R237**  [Daegeon Kang, three qubits per party · github.com/d3741141-arch/e27-stabilizer-entropy](https://github.com/d3741141-arch/e27-stabilizer-entropy)

## Rank-eight value comparison and attribution

Saturnboots, [Computational-basis optimality of nonlocal stabilizer entropy at Schmidt rank at most eight](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf), research preprint at revision c604ee7. Its determinant estimate is Lemma 1, and its signed plane comparison is equation (8). These use the [sector and occupation identities of Sierant](https://arxiv.org/html/2609.13106v2). The [E27 record](https://openquantumproblems.com/p/E27) describes the origin and limitations of the checks on the manuscript. It also identifies the contributions of Xiao, Kang, Nistal and Wang. No independent certification of the entire external theorem is claimed. The bound in terms of the skew overlap deficit uses the opposite-edge argument of Section 3 of that manuscript, with the squared overlap retained. The stabilizer-code distance estimate and the conditional implication for maximizing supports are given in the present article.

## Theorem and equality orbit

The order-two value through rank eight is credited to [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). Sections 1 through 10 verify the argument and retain a positive defect. Sections 11 through 45 address equality, the original neighborhood and the stronger relative-gap and support tests at rank nine. In particular the ninth squared amplitude can be up to 1907/3342 times the eighth squared amplitude in arbitrary registers. Section 27 gives a leakage test. Sections 28 and 29 remove the support restriction on the total and vertex bounds and cover every flat nine-column spectrum.

[Full proof](Rank-Eight-Proof.md) · [PDF](Rank-Eight-Proof.pdf) · [TeX](Rank-Eight-Proof.tex) · [Exact checks](Rank-Eight-Checks.py) · [Output](Rank-Eight-Checks.txt)
