# Primitive sets

A primitive set consists of positive integers with no divisibility between distinct members. This repository studies extremal sums and counting functions on these sets.

## Sharp oscillations in two extremal problems for primitive sets

Christopher D. Long · [Paper](paper/primitive-sets.pdf) · [LaTeX](paper/primitive-sets.tex) · [Audit and priority notes](notes/audit.md)

How small can the sum of an n-element primitive set be? How large can the sum of its counting function be up to N? Both answers have a quadratic main term. The error reaches order $x^{\log 3/\log(9/2)}$ in both directions in each problem. After a linear change of scale, adding the two errors leaves only $O(\log^2 x)$.

The argument starts from [Yifan Xie's exact successive costs](https://plouffe.fr/OEIS/OEISpdf/a383621_1.pdf). It uses the [strict counting convention](https://github.com/zzyzek/ShotgunConjectures/blob/53e3d24eecf3f41f70f3a207d0826729accb6156/NT/E4.3/README.md) for the weighted problem.

## Reproduce the checks

Run `python3 scripts/check_xie.py` with Python 3.8 or later and assertions enabled. No packages are required. Compare with [the recorded output](notes/results.txt). To build the paper, run `pdflatex primitive-sets.tex` twice in the paper directory.

The paper is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). ChatGPT assisted with the proofs, checks and writing.
