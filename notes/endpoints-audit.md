# Audit of the primitive-set oscillation endpoints

25 December 2026 · [Proof](../paper/endpoints.pdf) · [Source](../paper/endpoints.tex)

The analytic proof gives the endpoints independently of numerical optimization. The numerical enclosure uses the exact reduced functions. This audit used separate derivations and computational methods in one ChatGPT session. It is neither formal verification nor independent human peer review.

## Findings

* **Scale and factor of two.** At scale J write N approximately as 8p times (9/2)^J. The perturbations of the two arguments are 2p and 3p at the central index. The prefactor in the normalized weighted error is 1 divided by twice (8p)^alpha. The zero-phase example of the first paper corresponds to z = 1 at every index and p = a/2. This recovers the previous normalization.
* **Dependence of phases.** The phase at the preceding index is three times the current phase modulo two. Optimizing every term independently gives an invalid relaxation. Taking the residue at a growing positive index first and then rounding N proves attainability at integer inputs. The scale parameter and the whole compatible phase sequence can be prescribed together. When p is an endpoint, the nearest integer may cross the nominal scale boundary. The asymptotic argument only requires convergence of the scaled argument.
* **First nonzero digit.** With the first departure at index l, every later residue is a nonzero multiple of 3^(l−1) strictly below 3^k. The smallest and largest such multiples are compatible at every index. Summing their penalties gives 3/7 or 18/7 times (2/3)^l. Comparing consecutive departure indices reduces to the sign of an increasing clipped linear function minus 1/7 or 6/7. The minimum therefore allows an interior switch. Checking only the two end choices would be unsafe. At y = 0 the lower formula uses the infinite delay. At z = 0 and z = 2 the optimized values agree after the linear term of T is included.
* **Compactness and tails.** The negative-index truncation error in the numerator is at most 3/(2·3^n). The positive-index tail is summed exactly. The limit of the finite-grid expressions has an explicit geometric bound, so the series does not require an oracle for an unknown optimizer. No uniqueness of optimizing phases or elementary closed form is asserted.
* **Transfer.** The square at a supporting slope has the negative sign. Equivalently the dual gap at the central slope is a sum of distances to the intervening costs. The O(log² n) bound is negligible and the two sampling lattices have bounded gaps. Consequently the smaller weighted endpoint gives the larger minimum-sum endpoint. Replacing the factor (2C)^(-alpha) with its reciprocal, or retaining the same order, fails the direct scale check.

## Numerical certification

From the repository root, with Python 3.9 or later and assertions enabled, run

```sh
python3 scripts/endpoints.py 32
python3 scripts/endpoints.py 10 plain
python3 scripts/crosscheck_endpoints.py
```

Compare with [the depth-32 log](endpoints.txt), [the quick Lipschitz run](plain.txt) and [the cross-checks](crosscheck.txt). The slower [depth-27 Lipschitz log](lipschitz.txt) was generated separately for the two signs using the original global bound. The same bound and mesh are available with `python3 scripts/endpoints.py 27 plain`. The Lipschitz run uses the same phase formulas and integer power routine but bypasses all local slopes and wrap corrections. Its four intervals contain the final enclosures.

The program first maximizes the weighted profile and then its negative. Intermediate lines refer to these positive objectives. Each final R line shows a signed weighted interval followed by its reflected and scaled E interval. The starting rational points accelerate pruning. They are evaluated with the same tail checks and need not be optimizers.

1. **Arithmetic.** The unit is 2^(-108). Three signed summands are floored separately, so three units cover their total downward rounding. The geometric tail of the logarithm after 96 odd powers is bounded by replacing every subsequent denominator by 193. The resulting upper and lower ratios select identical first 80 binary places of alpha. Successive square roots are bounded by integer square roots with one upward unit on each upper endpoint. The last root once more bounds the omitted exponent since every base is at least one. For C, the first 80 summands lose at most 80 units in total, and the remaining series is at most 3^(-80)/4.
2. **Boxes.** The initial 14 closed rectangles cover the whole parameter domain. Every retained rectangle is subdivided without gaps. On each rectangle the positive-tail numerator varies by at most 16 times the p radius plus 5 times the z radius. The denominator variation is at most 16 times the p radius. The signed quadratic estimate in Section 5 handles the other terms. At a cusp the correction accounts for either branch. The common denominator for index i is D²·12^i, including the factor 3^(-i). A nonpositive trial value never replaces the positive incumbent. No area is dropped on heuristic grounds.
3. **Independent lift enumeration.** The fraction-based checker branches three ways at each of five levels before completing both signed tails by geometric series. It checks all 243 paths for each of 40 parameter choices, including ties, both representatives of zero, and the switching thresholds. At these inputs the last level is past the crossing for z positive. It also compares 500 signed boxes with evaluations at all their corners and checks 250 powers against high-precision decimal arithmetic. The first test harness incorrectly ordered the difference of two floors. Their difference can err in either direction by less than one unit. The corrected check uses the absolute difference. The proof and certified search never used that test assertion.
4. **Actual integers.** Two independent finite checks construct N at J = 360 from rational test phases, then sum over odd multiples and subtract odd multiples of three. Decimal precision is more than twice the number of input digits. These are convergence tests, not bounds for the optimizing points. Their input phases were chosen near the numerical extrema.

## Priority check

* [Xie, 2025](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf), Theorems 1 and 3, gives the successive minimum costs and leading asymptotic. See [A383621](https://oeis.org/A383621) and [A383622](https://oeis.org/A383622).
* The [weighted E4.3 note](https://github.com/zzyzek/ShotgunConjectures/blob/53e3d24eecf3f41f70f3a207d0826729accb6156/NT/E4.3/README.md) specifies the counting convention. [Long, Hexagon 2612.07663v1](https://hexagonmath.org/2612.07663) proves the sharp order, two signs and logarithmic-square transfer. Its selected sequences do not give the global extrema.
* [Han and Schied](https://arxiv.org/abs/2001.01348) characterize maximizers and minimizers in the Takagi class via digit conditions. Here the shifts have ratio 9/2 while the phase has ratio 3. The lift calculation is proved from the squared-distance formula, without applying their theorem.
* The search covered the exact paper titles, OEIS numbers, the quadratic coefficients and numerical endpoints, Chinese contest terms, weighted divisibility antichains, limsup and liminf, and Takagi-type extrema. Web, indexed Hexagon, and arXiv searches identified no earlier determination of these four constants. This is a provisional priority assessment, especially for unindexed contest sources and recent preprints.
