# Primitive sets

A set of positive integers is **primitive** if no two distinct members divide one another. We study two questions about finite primitive sets. How small can the sum of a set of fixed size be? How large can the sum of its counting function be?

**Sharp oscillations in two extremal problems for primitive sets**  
Christopher D. Long · Published on [Hexagon, 2612.07663v1](https://hexagonmath.org/2612.07663) · [PDF](https://hexagonmath.org/pdf/2612.07663v1) · [LaTeX](paper/primitive-sets.tex) · [Audit and priority notes](notes/audit.md)

## The weighted question in Guy E4

For a positive integer $N$, count the members of a primitive set $A$ strictly below each integer from $1$ through $N$, then add the counts. Each member $a$ contributes $N-a$.

```math
F(N)=\max_{A}\sum_{r=1}^{N}\#\{a\in A:a \lt r\}
    =\max_{A}\sum_{a\in A}(N-a).
```

Both maxima run over primitive subsets of the integers from $1$ to $N$. We follow the [documented reading of Guy E4](https://github.com/zzyzek/ShotgunConjectures/blob/53e3d24eecf3f41f70f3a207d0826729accb6156/NT/E4.3/README.md). That note already ruled out the proposed coefficient $1/6$ with a lower bound of $13/64$. The exact coefficient is

```math
C=\frac{1}{6}\sum_{j=0}^{\infty}\frac{1}{2\cdot 3^j-2^j}
  =0.225548132345804457\ldots
```

The strict inequality matters. Counting $a\le r$ gives $F(N+1)$, which shifts the quadratic main term by more than the error.

## Two sharp error bounds

Let $s(n)$ be the least sum of an $n$-element primitive set. [Yifan Xie](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf) determined its successive differences and leading asymptotic. Maximizing $nx-s(n)$ over nonnegative integers $n$ gives the weighted maximum $F(x)$ for real $x\ge 0$.

Both problems have the same optimal error exponent.

```math
\alpha=\frac{\log 3}{\log(9/2)}=0.7304227103\ldots
```

```math
F(x)=Cx^2+O(x^\alpha),\qquad s(n)=\frac{n^2}{4C}+O(n^\alpha).
```

**Both errors attain this order with both signs.** For each problem, the normalized error has a positive limit along one explicit integer sequence and a negative limit along another.

The errors also nearly cancel. Write $R(x)=F(x)-Cx^2$ and $E(n)=s(n)-n^2/(4C)$. Then

```math
0\le E(n)+R\left(\frac{n}{2C}\right)\ll\log^2(2+n).
```

## Exact liminf and limsup

The [companion note](paper/endpoints.pdf) determines **every subsequential limit** of the two normalized errors. Each set of limits is the entire closed interval between the endpoints below. Values are rounded to 13 decimal places.

| Normalized error | Liminf | Limsup |
| --- | ---: | ---: |
| $R(N)/N^\alpha$ | −0.4815548624524 | 0.4683989080896 |
| $E(n)/n^\alpha$ | −0.8378098835402 | 0.8613415109676 |

At each successive scale the phase has three possible continuations. Once the first nonzero ternary digit is fixed, the best and worst continuations can be chosen explicitly. This reduces both endpoint calculations to two real variables. Section 4 gives exact, absolutely convergent series with effective error bounds. The minimum-sum interval is obtained by reflecting the weighted interval and multiplying by $(2C)^{-\alpha}$.

[Companion LaTeX](paper/endpoints.tex) · [Endpoint audit and instructions](notes/endpoints-audit.md) · [Certified intervals](notes/endpoints.txt) · [Integer checker](scripts/endpoints.py)

## Reproduce the checks

Run `python3 scripts/check_xie.py` with Python 3.8 or later and assertions enabled. The [checker](scripts/check_xie.py) uses only the standard library. It verifies the weighted maximum by exhaustive search through 38 and by maximum flow through 512, and certifies the first 232 minimum sums. Compare with the [recorded output](notes/results.txt).

To build the [local PDF](paper/primitive-sets.pdf), run `pdflatex primitive-sets.tex` twice in the `paper` directory. The [submitted source](paper/primitive-sets.tex) has SHA-256 `3e978d4b2c24168bda196579445542c5127ef008f952652e1a24b22e3b012bac`.

The paper is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). ChatGPT assisted with the proofs, checks and writing.
