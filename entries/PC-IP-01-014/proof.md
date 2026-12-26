# Supporting arguments

PC-IP-01-014 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s007"></a>

## 7. A cubic remainder for finite free convolution

<a name="s007-03"></a>

### First Proof problem 4 and cubic stability

The problem and the authors' solution are available in [R16](references.md#r16). For the centered cubic $x^3-3a_ix-2b_i$ with simple real roots we have $a_i>0,b_i^2<a_i^3$. Finite free additive convolution adds the two pairs of parameters. Put $\Phi=\sum_i(\sum_{j\ne i}1/(\lambda_i-\lambda_j))^2$. Partial fractions cancel the three cross terms, leaving twice the sum of the reciprocal squared differences. The sum of pairwise products of the three squared root differences is $81a^2$. Their product is the discriminant $108(a^3-b^2)$. This gives $\Phi^{-1}=\frac23(a-b^2/a^2)$.

Let $\theta=a_1/(a_1+a_2),u=b_1/a_1,v=b_2/a_2$. From this equation, the $\Phi^{-1}$ after convolution minus the sum of the two original values equals $\frac23\{2\theta(1-\theta)(u^2+v^2)+[(1-\theta)u-\theta v]^2\}$. Therefore, the constant $4/3$ is optimal. Take $(u,v)=t(\theta,1-\theta)$ and $|t|$ small enough so that the square term becomes zero. The original inequality is an equality when $b_1=b_2=0$. This is a special case of the solved problem. See also the accompanying First Proof material in [R17](references.md#r17).

For centered cubics the deficit is a sum of two squares with a sharp coefficient in the chosen normalization.