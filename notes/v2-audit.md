# Final audit of the combined second version

25 December 2026 · [Manuscript](../paper/primitive-sets-v2.pdf) · [LaTeX](../paper/primitive-sets-v2.tex) · [Hexagon record](https://hexagonmath.org/2612.07663)

Hexagon received the revision on 25 December 2026 at 07:49 UTC. The archive contains the main TeX file and both scripts below in the `anc/` directory. All three are covered by CC BY 4.0 in the deposit.

| File | SHA-256 |
| --- | --- |
| primitive-sets-v2.tex | `85af51f4c4b6a2f005035bb2563952a69b68cec4424b60f7140dd8172995e17b` |
| endpoints.py | `769e197d29870c5e02d824a0a0413ed187615414eb4a31c374607fa27aa0ef7f` |
| corner_audit.py | `ae484587c91866e971fe4929ec94e8c365d47e450939ee09e67dbd043efa6afb` |
| primitive-sets-v2.zip | `e8f5981e189dadd873af28c7d4d1c3b24d047ceff6c6109a1743a395b146cfeb` |

**Outcome.** No blocking error found. The interval theorem, including the exact series, uses no numerical search. The numerical table uses the integer proof in Section 8. Section 9 provides a second check at 13 places. The rederivations and implementations were made within one ChatGPT session. They share the mathematical reduction. There has been no external referee report or formal verification.

## Proof checks

1. **Ties and conventions.** Multiplicity is essential. Even at a cutoff tie the ratio of distinct comparable parts coprime to six is at least five, strictly larger than the maximum increment ratio four. The supported cardinalities at a tie run from the strict to the inclusive cost count. Using the inclusive counting function in the weighted question moves the argument by one and requires shifting the main term as well. See the [first audit](audit.md).
2. **Normalization and attainability.** At index J+k, subtract the reciprocal of the common scale before passing to the limit. This gives shifts 2p and 3p times the same power of 2/9, in the order dictated by the negative sign in H. The prefactor is 1 divided by twice (8p) to the power alpha. The phase one level back is three times the current phase modulo two. Prescribing a lift at floor(J/5) and rounding the input realizes every fixed window in the limit. Crossing a scale boundary after rounding does not affect that proof. Both tails have summable majorants.
3. **Compatible lifts.** Choosing the best residue separately at every level would enlarge the admissible set. After the first nonzero ternary digit at position l, all later residues are nonzero multiples of 3^(l−1). The smallest permissible residues form a compatible sequence, as do the largest. The case of no departure is essential. Comparing successive delays gives a switch at 1/7 for the minimum, with adjacent ties allowed. The upper extremum compares the two ends. The lower extremum can also be recovered by comparing the powers of 2/3 adjacent to y/3. At y = 0 take the infinite delay. At z = 0 and z = 2 the change in the linear term of T cancels the change in each optimized lift contribution.
4. **Exact endpoints and the interval.** The grid includes all four boundaries. Multiplying the stated grid and tail errors by 3^n gives a bound of 10/2^n + (2n+23)/3^n + 3/4, below 32 for all n ≥ 1. This also bounds the successive differences by a summable geometric sequence up to a constant. Consecutive normalized values differ by a quantity tending to zero, so crossings give the entire interval. The minimum-sum transformation reverses the endpoints and multiplies their magnitudes by (2C)^(-alpha). Bounded changes of argument have vanishing normalized effect. No uniqueness of maximizing phases is assumed.

## Numerical checks

Run from the repository root with Python 3.9 or later, with assertions enabled.

```sh
python3 scripts/check_xie.py
python3 scripts/crosscheck_endpoints.py
python3 scripts/endpoints.py 32
python3 scripts/corner_audit.py
```

* The [finite tests](results.txt), [lift and box checks](crosscheck.txt) and [depth-32 bounds](endpoints.txt) reproduced the previous logs exactly, in positive then negative sign order. The lift tests enumerate 243 continuations at each of 40 inputs. The remaining checks include 500 signed rectangles, 250 powers and two evaluations at scale J = 360 using the original integer sums.
* **Integer proof.** The negative square is the only term needing an upward correction upon wrapping. Swapping the maximizing sign swaps this square. The radius assertion restricts each unwrapped residue to absolute value at most three, including ties. Three units cover all signed floors at a center. All trial lower bounds come from feasible points with the omitted tail subtracted. The two starting points are evaluated afresh. Both objectives have positive maxima, so dropping nonpositive upper estimates is safe. The [original audit](endpoints-audit.md) details the directed power bounds and the separate global Lipschitz run.
* **Corner check.** The [second program](../scripts/corner_audit.py) imports no original search code and starts without either trial point. It uses a different mesh and proves that no rectangle can exceed each specified upper threshold. For a lower witness it tests actual centers. The unwrapped positive square majorizes the nearest square, while the negative one remains exact. After adding the curvature correction for the reversed sign, each pair of branches is separately convex. Taking maxima and positive weighted sums preserves this property. Two successive linear interpolations reduce the bound to the four corners even when several cusps are crossed. The denominator is bounded at the left edge by monotonicity.
* **Rounding in the second program.** Corner numerators use exact integers with denominator M² times 12^(n−1). Five fixed-point units cover two floors in the lift, two in its variation and one in the finite sum. The omitted tail is rounded up separately. For normalization, 65-digit Decimal arithmetic uses correctly rounded logarithms and exponentials. The bases lie between 1 and 8. Individual roundoff is below 10^(-62) on these bounded intermediate values, and the log, quotient and exponential operations propagate less than 10^(-58) absolute error. Two units at scale 10^36 cover this and final truncation. For the reflection, the omitted C tail is at most 3^(-120)/4 and 120 decimal additions introduce less than 10^(-60) total error. Padding by 10^(-35) covers both after scaling.
* **Result.** The [second run](corners.txt) exhausted the upper search at depth 32 and the reversed lower search at depth 31. Its weighted intervals for U and −L are (0.46839890808958, 0.46839890808960) and (0.48155486245238, 0.48155486245241). The reflected intervals agree on all 13 displayed decimals. Use the narrower integer enclosures for the paper's table.

## Scope and priority

[Xie's paper](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf), Theorems 1 and 3, establishes the increments and quadratic asymptotic. The weighted maximum follows by optimizing the cardinality. [A383621](https://oeis.org/A383621) and [A383622](https://oeis.org/A383622) provide sequence context. The [pinned E4.3 note](https://github.com/zzyzek/ShotgunConjectures/blob/53e3d24eecf3f41f70f3a207d0826729accb6156/NT/E4.3/README.md) already disproves the proposed coefficient under its strict convention. That interpretation is attributed to the note. No separate claim for D24 is made.

[Version 1](https://hexagonmath.org/2612.07663v1) gives the sharp exponent, both signs and the transfer. The [earlier companion](../paper/endpoints.pdf) contains the endpoint reduction and the first certification. Version 2 combines these results and adds the corner check. [Han and Schied](https://arxiv.org/abs/2001.01348) study digit conditions for Takagi extrema. Here the phase and shift dilations differ and the calculation is given directly.

The search covered the paper titles, OEIS identifiers, weighted primitive antichains, Guy E4, Xie's problem, numerical constants, oscillation and related digit optimization in web, arXiv and indexed Hexagon results. No earlier external determination of the sharp oscillations or all four endpoints was located. Priority remains provisional, particularly for recent preprints and unindexed contest literature.
