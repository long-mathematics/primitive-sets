# Audit of the distribution laws

25 December 2026 · [Proof](../paper/primitive-laws.pdf) · [Source](../paper/primitive-laws.tex)

**Finding.** No blocking error found. Three exact variance certificates take different routes through the argument. All were developed in the same ChatGPT session. Neither external peer review nor formal verification has taken place.

## What could invalidate the conclusions?

1. **Dependence between phases.** All lower phases come from one uniform top phase in a finite window. Independent phases at every scale would lose the off-diagonal terms in the variance. The coupling samples one whole cycle of the top phase, then extends it by independent digits. Its second scale coordinate is independently uniform on the same period. The bounded-density estimate applies to this second, full random value.
2. **Digit weights.** The digit in position j persists in every subsequent residue with coefficient 3^(j−1). Summing over all those positions gives (3/7)(2/3)^j. Retaining the ratio 2/9 from the residue sum would give a different distribution. The first nonzero position has total weight 2·3^(−l), with equal conditional weights for digits 1 and 2. The all-zero path contributes no atom.
3. **Uniform smoothing.** Write U for a uniform variable on [0,3]. The mixtures of U plus a fair binary digit and (2/3)U plus a uniform ternary digit have the same density on each unit cell. The resulting fixed point gives the ternary tail as U plus a binary series. An independent check on the density bound uses the first m ternary digits. Their sums have lattice spacing at least 3^(1−m), because reducing the cleared numerator modulo three identifies the last digit and permits induction. Each prefix has mass 3^(−m). Conditioning on the independent remainder and letting m grow gives mass at most length/3 for any interval.
4. **Regularity and support.** The even binary digits have ratio 4/9, so their cylinders are separated. The resulting exponent is log(2)/(2 log(3/2)). The density seminorm after rescaling by a is multiplied by a^(−1−beta). Summability follows from 3·(2/3)^(1+beta) = sqrt(2). For each fixed central phase the two first-digit intervals overlap, as do intervals at successive delays even at either clipping threshold. Openness and continuity give positive mixing mass at every interior value. Full support on one scale cycle then gives the same closed support for every ordinary subsequential limit and the logarithmic limit.
5. **Power saving.** At depth floor(J/5) the largest variation from replacing p within one phase period is bounded by a constant times (2/3)^J (9/2)^floor(J/5). Relative to the target error (2/3)^floor(J/5), the geometric factor is at most (8/9)^floor(J/5). The terminal partial periods need only an absolute mass estimate. The bound holds on arbitrary subintervals before division by their length. Whole cycles sum geometrically for ordinary sampling. The logarithmic errors are summable before division by the harmonic number. The short-interval result uses fixed depth first, avoiding any need to divide a whole-cycle estimate by a vanishing length.
6. **Transfer and thresholds.** The fixed-size law shifts the cutoff by c = 1/(2C) before multiplication of values by −c^alpha. Decreasing maps exchange strict and inclusive thresholds. Passing to left limits is valid because the comparison CDF is continuous. The phase shift disappears under averaging over a complete logarithmic cycle.
7. **Variance test.** The comparison is between two fixed-scale laws. It does not compare two ordinary cutoff laws at those same parameters. Differentiating the integral of the continuous fixed-scale variance proves that the cutoff variance cannot be constant. All laws are centered, and continuity then gives a continuum of different ordinary limits. No injectivity in the phase parameter is assumed.

## Independent numerical routes

Run with Python 3.9 or later, with assertions enabled.

```sh
python3 scripts/check_laws.py
python3 scripts/check_variance.py
python3 scripts/check_projection.py
```

* [Covariance calculation](../scripts/check_laws.py) · [Output](laws.txt). The periodic covariance is integrated with the correct power of three from the preimage average. Short windows are cross-checked by exact integration in the last phase, independently of that kernel. The full certificate uses the 41 indices from −20 to 20. The omitted tails cost less than 0.0013 in norm. The checks also cover 100 exact lifts, including zero, two and clipping boundaries.
* [Conditional calculation](../scripts/check_variance.py) · [Output](variance.txt). This proof bypasses the covariance kernel. Given l, the bracket in equation (2) has mean A_l + (3/2)r^l and variance (3r^l/7)^2 times (1/4 + (2/3)r²/(1−r²)). We integrate its contribution and the square of the conditional mean against uniform z. Every affine piece is split at both quadratic cusps and lift breakpoints. The all-zero prefix of length 14 costs at most (11/2)^2 times 3^(−14) in second moment. The discarded negative tail costs at most 1/(2·3^6) in norm. Over 1,835 and 1,834 intervals, respectively, the calculation verifies the same strict comparison. Only the displayed diagnostics use floating point.
* **Finite-input check.** For each of two phases, the first script samples 6,000 integers at J = 36. It evaluates the weighted answer by summing residue classes. For the minimum sum it binary-searches for the last marginal cost and removes the excess tied terms. Integer arithmetic is used for cancellation before floating-point normalization. The experiment is a consistency check. Its sampling errors are large relative to the variance oscillation.
* **Illustration.** [Plot code](../scripts/plot_laws.py) uses NumPy and Matplotlib. The left panel averages the conditional uniform densities with a fixed pseudorandom seed. The right panel truncates the covariance sum and uses trapezoidal integration for the cutoff variance. Neither panel supplies a bound for a theorem.

## Third check by conditioning on a single phase

[Projection calculation](../scripts/check_projection.py) · [Output](projection.txt)

This check uses the preimage identity for one squared distance. It bypasses both the covariance kernel and the first-nonzero-digit formula. Let r = 2/3. Discard indices below −5 at a cost at most 1/(2·3^5) in norm. Condition on z = Z₆. The terms with −5 ≤ i ≤ 6 are deterministic functions of z. For each j ≥ 1 the conditional mean at index 6+j equals

```math
3^{6-j}G(z,p B^{-6}r^j).
```

Keep the first three of these conditional means. The remaining conditional mean has absolute value at most
$2pr^6(r/3)^4/(1-r/3)$. The part orthogonal to functions of z has squared norm at most $(16/3)p^2r^{12}$. Indeed the uniform-circle root mean square of the derivative of g is $2/\sqrt{3}$. The triangle inequality applied to the integral of this derivative over each shift gives a norm at most $2pr^k/\sqrt{3}$ for the kth term. Sum over k ≥ 7 and use that subtracting conditional expectation is an orthogonal projection. Add the squared residual bound to the square of the conditional-mean bound before restoring the discarded negative indices.

The finite conditional mean is affine between cusps. The checker orders the cusps on a common integer grid, multiplies all weights by 3^5 and updates the slope at every crossing. It checks periodic closure and zero integral exactly. Integrating the square over 442,870 segments at p = 1 and 442,141 at p = 2/3 gives the bounds

```math
\|S(1)\|_2 < 1.238,\qquad \|S(2/3)\|_2 > 0.927.
```

These deliberately wider bounds suffice because $\alpha>18/25$ and $(1238/927)^{25}<(3/2)^{18}$. The first test run exposed a floating-point negative power of three in the new checker. Clearing the weights fixed it. Its first attempted lower threshold of 0.930 also exceeded the precision of this shorter truncation. The new check uses 0.927 and proves the needed comparison directly. Neither adjustment affects the two original certificates.

## Submission files

Hexagon received *Limiting laws for two primitive-set errors* by Christopher D. Long as [2612.07692v1](https://hexagonmath.org/2612.07692v1) on December 25, 2026 at 08:16 UTC. The six-page companion to [2612.07663](https://hexagonmath.org/2612.07663) was submitted separately under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hexagon confirmed successful PDF compilation. The receipt records submission, with publication subject to moderation.

| Deposit field | Value |
| --- | --- |
| Primary subject | math.NT — Number Theory |
| Cross-lists | math.CO — Combinatorics and math.PR — Probability |
| MSC2020 | 11K65 and 11B75 |
| Text origin | Primarily AI-generated |
| Human understanding | Some parts |
| [Repository snapshot](https://github.com/long-mathematics/primitive-sets/tree/60a8af7d4bdda99ef2d319d3b8b417c4e33eed19) | `60a8af7d4bdda99ef2d319d3b8b417c4e33eed19` |
| Hexagon source-package SHA-256 | `51bfa3839fcea5ad9121c0b2561394fffe60077e4103c66c0d46d3d7715fbc63` |

The source-package digest above comes from Hexagon's receipt. The table below identifies the individual files and the original ZIP. All four SHA-256 prefixes displayed by Hexagon matched the local checksums.

A clean extraction compiled twice under pdfLaTeX with no warnings and reproduced the six-page text. Both scripts run from the archive's `anc/` directory and reproduced the recorded logs. The projection check above is an additional repository test.

| File | SHA-256 |
| --- | --- |
| primitive-laws.tex | `b60a4adb3284b3cdc13f562490185a048a298a952833bb1c7fb4ed96478991d6` |
| anc/check_laws.py | `cbb1168284886c3b82793218d43c0ee8f9296e0f83c7f8fe042f0b9453330464` |
| anc/check_variance.py | `0adb638172691f0bfa62f44d3b820b629790e569c3e3a0908821a579dfbf12cd` |
| primitive-laws.zip | `ccdb8cad181cb2e78530832d82f72aad6c17351da6cba320752762826cca75db` |

## Priority and scope

The search covered both OEIS numbers, Xie's title, the two primitive-set problems, the Hexagon title and identifier, Guy E4, logarithmic and ordinary limiting laws, Takagi occupation measures, and rational self-similar digit distributions. Web and arXiv searches included indexed Hexagon material. OpenAlex returned a rate limit. No earlier external determination of these distributions was located. Recent and unindexed work remains a limitation.

* [Yifan Xie](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf), Theorem 1, gives the marginal costs. See [OEIS A383621](https://oeis.org/A383621). [Long's combined manuscript](https://github.com/long-mathematics/primitive-sets/blob/a31e2caef04ccac3d3d0af4ce5b9294328a90c06/paper/primitive-sets-v2.pdf) supplies the phase profile and its range. The new results concern frequencies, the variation among cutoffs and regularity of the laws.
* [Akbary, Ng and Shahabi](https://doi.org/10.1093/qmath/hat059) give general limiting-distribution results for classical number-theoretic errors. Our proof directly averages the compatible phase profile. It does not require a hypothesis of almost periodicity.
* [Cheng, Fang, Ma and Zhang](https://arxiv.org/abs/2612.33422) address absolute continuity of rational binary Bernoulli convolutions in a recent preprint. That claim was not used or independently audited here. The uniform convolution factor and elementary concentration estimate suffice. No priority claim is made for the digit identity in isolation.

The results concern the two marginal laws. They do not assert independence at a common integer, optimal smoothness, or a classification of intervals of length comparable to X^alpha.
