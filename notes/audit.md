# Audit of the two primitive-set remainders

25 December 2026. This was a separate proof check and independent computational reconstruction within the same ChatGPT session. There was no external referee or formal proof assistant.

## Points checked

* The cost sequence is a multiset. Its first collision is 322 = 14 × 23 = 46 × 7. A larger coprime part divisible by a smaller one has ratio at least five. The largest consecutive ratio of diagonal costs is four. This strict gap makes the construction valid even when an optimizer stops inside a tie.
* Subtracting the odd multiples of three gives the factor 1/6. A direct check of the normalization uses the density 1/3 of the two allowed residues. At fixed x, the terminal correction tends to zero and the tails are absolutely summable. For x below both scales one must use the exact quadratic tail to obtain a bound uniform in j.
* The nearest multiple has relative error at most (2/3)^J times 3^floor(J/5)/(2a). Divisibility is needed separately for each fixed index offset. The summable majorant in the paper justifies exchanging limit and sum. The positive tail ratio is 4/27. The two central signs survive even the worst possible negative-index tail.
* Both cost counts include multiplicities. The contact identity subtracts the square. Independently, the transfer discrepancy F(y) + s(n) - ny at y = 2Mn is the sum of distances to y of the costs between the optimizing index and n. There are O(log n) such costs, all within O(log n) of y. This gives the same nonnegative logarithmic-square bound without differentiation.
* Counting a ≤ r shifts the argument to N+1. Using the original unshifted quadratic in that convention would introduce a linear term.

## Reproduction

Run python3 scripts/check_xie.py without optimization flags. See [the recorded run](results.txt).

1. Replace each label i below x by x-i incomparable copies. Copies of distinct labels are ordered by strict divisibility. A maximum antichain takes all copies of each chosen label. By [Dilworth, Annals of Mathematics 51 (1950), 161–166](https://doi.org/10.2307/1969503), its size equals the fewest chains. Joining adjacent elements in chains gives a bipartite matching, and every matching gives disjoint paths since strict divisibility is acyclic. Thus total weight minus maximum flow gives the optimum, with twin vertices compressed by integral capacities. This tests every integer from 1 to 512.
2. At x equal to the nth marginal cost, nx-F(x) is a lower bound for all n-element sums, including those using labels above x. Directly tested witnesses attain it through size 232.
3. A separate recursion on the smallest remaining integer takes or omits it, removing multiples in the first branch. It agrees with flow through 38.
4. Exact rational residue sums enclose both errors for the ten listed parameter pairs. The tail in C starting at K is at most 3^(-K)/4. The last two lines independently evaluate the limit series, using its exact positive tail and the geometric bound for indices below -40. Printed decimals are rounded.

## Priority and references

* [Yifan Xie, May 15, 2025](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf), Theorems 1 and 3, and [A383621](https://oeis.org/A383621) give the increments and the leading asymptotic. The weighted formula follows by maximization. The contest provenance is attributed to Xie. The linear term in the [contest transcription](https://pythagoras.eisatopon.gr/p/cnt/2022/) differs from Xie's acknowledgement, so no exact contest inequality is quoted.
* [Guy's third edition](https://doi.org/10.1007/978-0-387-26677-0) was verified bibliographically. The [dated E4.3 note](https://github.com/zzyzek/ShotgunConjectures/blob/53e3d24eecf3f41f70f3a207d0826729accb6156/NT/E4.3/README.md) documents the strict weighted formulation and the 13/64 lower bound. The manuscript attributes that reading to the note. The underlying correspondence and a separate D24 attribution were not independently verified.
* Searches covered both OEIS numbers, Xie's title, the two leading constants, the exponent, weighted divisibility antichains, primitive sets, the Guy labels, and the contest problem in English and Chinese. Web, arXiv and indexed Hexagon results did not reveal an earlier sharp bound or two-sided oscillation for either function. Unindexed material remains a limitation. The theorem makes no claim of absolute priority or of optimal limiting constants.
