# References and prior work

A bound on the number of coordinates in a stabilizer basis is stronger than a rank bound. The signed dual witnesses only address the systems specified in the proofs.

The reference numbers identify the sources linked in this article. The list includes background and contextual comparisons. Web project pages document reported claims or tasks. The mathematical arguments cite their underlying results separately.

<a name="r196"></a>

**R196**  [Symmetric noise stability, Lean development · github.com/google-research/symmetric-q-stability-lean](https://github.com/google-research/symmetric-q-stability-lean)

<a name="r203"></a>

**R203**  [Javanmard, Mirrokni and Woodruff, symmetric q-stability on the interval from 1/2 to 9 · arXiv 2612.11578](https://arxiv.org/abs/2612.11578)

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

<a name="r230"></a>

**R230**  [Open Quantum Problems · E27](https://openquantumproblems.com/p/E27)

<a name="r237"></a>

**R237**  [Daegeon Kang, three qubits per party · github.com/d3741141-arch/e27-stabilizer-entropy](https://github.com/d3741141-arch/e27-stabilizer-entropy)

<a name="r245"></a>

**R245**  [github.com · github.com/openai/math/blob/main/history.md#december-12-2026](https://github.com/openai/math/blob/main/history.md#december-12-2026)

<a name="r252"></a>

**R252**  [www.math.uwaterloo.ca · www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)

<a name="r253"></a>

**R253**  [Adel Javanmard, Vahab Mirrokni, David P. Woodruff. A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on from 1/2 to 9. arXiv 2612.11578#page=41](https://arxiv.org/pdf/2612.11578#page=41)

<a name="r254"></a>

**R254**  [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy. arXiv 2609.13106v2#A2](https://arxiv.org/html/2609.13106v2#A2)

<a name="r255"></a>

**R255**  [Russell Lyons. Determinantal probability measures. arXiv math/0204325](https://arxiv.org/abs/math/0204325)

<a name="r256"></a>

**R256**  [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy. arXiv 2609.13106v2](https://arxiv.org/abs/2609.13106v2)

## Rank-eight value comparison and attribution

Saturnboots, [Computational-basis optimality of nonlocal stabilizer entropy at Schmidt rank at most eight](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf), research preprint at revision c604ee7. Its determinant estimate is Lemma 1, and its signed plane comparison is equation (8). These use the [sector and occupation identities of Sierant](https://arxiv.org/html/2609.13106v2). The [E27 record](https://openquantumproblems.com/p/E27) describes the origin and limitations of the checks on the manuscript. It also identifies the contributions of Xiao, Kang, Nistal and Wang. No independent certification of the entire external theorem is claimed. The bound in terms of the skew overlap deficit uses the opposite-edge argument of Section 3 of that manuscript, with the squared overlap retained. The stabilizer-code distance estimate and the conditional implication for maximizing supports are given in the present article.

## Theorem and equality orbit

The order-two value through rank eight is credited to [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). Sections 1 through 10 verify the argument and retain a positive defect. Sections 11 through 45 address equality, the original neighborhood and the stronger relative-gap and support tests at rank nine. In particular the ninth squared amplitude can be up to 1907/3342 times the eighth squared amplitude in arbitrary registers. Section 27 gives a leakage test. Sections 28 and 29 remove the support restriction on the total and vertex bounds and cover every flat nine-column spectrum.

[Full proof](Rank-Eight-Proof.md) · [PDF](Rank-Eight-Proof.pdf) · [TeX](Rank-Eight-Proof.tex) · [Exact checks](Rank-Eight-Checks.py) · [Output](Rank-Eight-Checks.txt)
