# Permanent comparisons and their dependencies

The parent problem is [Gyires's question on Minc's list](https://yair-lavi.com/mincs-list/conjecture-20/index.html). Dev D. Goyal established earlier rank-two cases. [Cinna Davis's project](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/) gives an all-order squared-ratio result and credits OpenAI Codex. The direct one-sided inequality has a different right-hand side. Squaring the normalized permanent on the right makes a strict difference away from the uniform matrix.

## Which comparisons are established here

| Hypotheses | Method and scope |
| --- | --- |
| Two row or two column types | All orders by the structural argument in the full paper. |
| Rank at most two through order twenty | The reduction and finite certificates in the complete entry. Interpolation requires the degree bound. Earlier cases through order fifteen are credited to Goyal. |
| Squared second singular value at most 5309/25600 | Strict comparison off the uniform matrix for every order and arbitrary rank. |
| Rank two, order at least 21 and squared second singular value at most 7/20, or order at least 200 and squared second singular value at most 3/8 | The cut estimate is integrated over the decreasing rearrangement of one singular vector. No restriction on the number of row or column types is imposed. |
| Bounded centered trace norm and a fixed gap | The direct proof uses small entries or a small centered Frobenius norm. |
| Logarithmic entry bound at a fixed gap | The growing-mass proof uses the expansion of [Brice Pouly](https://hexagonmath.org/pdf/2612.02156v1#page=18). |


## Analytic inputs

The [centered comparisons by Cinna Davis](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/centered/) give the multicolumn and cut estimates used here. The [positive semidefinite trace estimate](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/centered/trace/) applies to the larger Gram permanent. The [spectral proof](Spectral-Proof-016.md) gives the hypotheses for each step. The rational calculations implement these bounds.

[The Nguyen's random-order entropy estimates](https://arxiv.org/abs/2612.40351) compare permanent upper bounds with explicit row factors. To deduce the comparison in this entry from those inequalities alone would require an additional lower comparison for the original factor. No such implication is assumed here.

[Article](article.md) · [Reproduction](REPRODUCE.md) · [Sources](references.md)
