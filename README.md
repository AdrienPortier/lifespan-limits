# The Distribution of Individual Lifespan Limits from Population Mortality: Exact Inversion and Sharp Bounds

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/lifespan-limits.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2701.00749v1-0d7a72.svg)](https://hexagonmath.org/2701.00749v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25870538.svg)](https://doi.org/10.5281/zenodo.25870538)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Studies of the limit of the human lifespan estimate the endpoint of the distribution of lifetimes in a population. If the limits differ from person to person, this endpoint is only the largest individual limit. The [manuscript](paper/lifespan-limits.pdf) asks what the mortality of a population says about the limits of the individuals. This repository contains the [LaTeX source](paper/lifespan-limits.tex) and the scripts that check the formulas and compute the figure.

## Results

Let $T$ be the remaining lifetime after a threshold age, with survival function $S$ and density $f$, and let $\Omega$ be the limit of a person, which is not observed. If a person with limit $\Omega$ has the survival function $`(1-t/\Omega)_+^a`$, for an exponent $a\gt 0$, the population has the survival function

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-model-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-model-light.svg">
    <img alt="Population survival function as a mixture of individual survival functions" src="assets/eq-model-light.svg">
  </picture>
</p>

Only the lifetimes $T$ are observed. The question is what they say about the limits $\Omega$, which nobody observes.

![Every person has a finite limit, and the population has none](assets/lifespan-model.png)

> Made for this page. A population after a threshold age with a constant force of mortality of $0.7$ per year, $S(t)=e^{-0.7t}$, and individual survival functions $(1-t/\Omega)_+$ (exponent $a=1$). By Theorem 2.1(ii), the limits then have the gamma distribution with shape $2$ and rate $0.7$, and a lifetime is the limit times an independent uniform variable. (a) 25 simulated persons, sorted by limit: each dies (dot) before reaching the limit (tick), and the limit is never observed. (b) The survival function of a person is a straight line that reaches $0$ at the limit. Averaged over the gamma distribution of the limits, these lines give the population curve $e^{-0.7t}$, which never reaches $0$.

The first three rows of the table invert the relation between $S$ and the distribution of $\Omega$.

| Individual survival function | Population | Distribution of the limits | Reference |
| :--- | :--- | :--- | :--- |
| (1 − <i>t</i>/<i>Ω</i>)<sub>+</sub><sup><i>a</i></sup> | any <i>S</i> | at most one, with E[<i>Ω</i>] = (<i>a</i> + 1) E[<i>T</i>] | Theorem&nbsp;2.1(i) |
| (1 − <i>t</i>/<i>Ω</i>)<sub>+</sub><sup><i>a</i></sup> | <i>S</i>(<i>t</i>) = E[e<sup>−<i>Λ</i><i>t</i></sup>] | <i>Ω</i> has the distribution of <i>Y</i>/<i>Λ</i>, with <i>Y</i> gamma with shape <i>a</i> + 1 and independent of <i>Λ</i>; gamma with shape <i>a</i> + 1 and rate <i>λ</i> if <i>S</i>(<i>t</i>) = e<sup>−<i>λ</i><i>t</i></sup> | Theorem&nbsp;2.1(ii) |
| (1 − <i>t</i>/<i>Ω</i>)<sub>+</sub><sup><i>a</i></sup> | <i>S</i>(<i>t</i>) = (1 − <i>t</i>/<i>τ</i>)<sub>+</sub><sup><i>A</i></sup>, <i>a</i> < <i>A</i> | <i>Ω</i>/<i>τ</i> has the beta distribution B(<i>a</i> + 1, <i>A</i> − <i>a</i>) | Theorem&nbsp;2.1(iii) |
| (<i>k</i> + 1)-monotone, otherwise arbitrary | any <i>S</i> | the lower bound below, attained for every <i>S</i> | Theorem&nbsp;3.1 |
| force of mortality <i>m</i> with <i>m</i>′ ≤ <i>m</i><sup>2</sup>/<i>a</i>, otherwise arbitrary | any <i>S</i> | a lower bound for every real <i>a</i> > 0, attained for all <i>x</i> at once if <i>a</i> ≤ 1; for <i>a</i> > 1 it is the best bound at a fixed <i>x</i> in terms of <i>S</i>(<i>x</i>) and <i>f</i>(<i>x</i>) | Theorem&nbsp;4.1 |

A survival function $s$ is $(k+1)$-monotone if $(-1)^js^{(j)}$ is nonnegative, nonincreasing, and convex for $j=0,\dots,k-1$. For $k=1$ this means that the remaining lifetime has a nonincreasing density. If every individual survival function is $(k+1)$-monotone, then for every $x\gt 0$

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-bound-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-bound-light.svg">
    <img alt="Sharp lower bound on the distribution of individual limits" src="assets/eq-bound-light.svg">
  </picture>
</p>

Both bounds are attained, for every population, by the model above with $a=k$. For $k=1$ the first bound reads $\mathrm{P}(\Omega\gt x)\ge S(x)+x\\,f(x)$.

![Idea of the lower bound for one individual](assets/bound-idea.png)

> Figure 1 of the manuscript. The idea for $k=1$. If the density of a lifetime is nonincreasing and the limit exceeds $x$, the rectangle of width $x$ and height $`f_{\mathrm{ind}}(x)`$ lies below the density $`f_{\mathrm{ind}}`$ of this person to the left of $x$, and the area to the right of $x$ is the survival probability $s(x)$. The two areas do not overlap, so their sum is at most $1$. The average over the individuals gives the bound.

**Individuals whose mortality increases rapidly (Theorem 4.1).** The bound above with $k=1$ requires a nonincreasing density of the individual lifetimes, that is, a force of mortality $m$ with $`m'\le m^2`$. This excludes persons whose mortality is still low and increases quickly. Theorem 4.1 replaces the condition by $`m'\le m^2/a`$, for any exponent $a\gt 0$, and more generally by the convexity of $`s^{1/a}`$, where $s$ is the individual survival function. Then $`\mathrm{E}[\Omega]\ge(a+1)\,\mathrm{E}[T]`$. For $a\le1$, the distribution of the limits obtained by inverting $S$ with the exponent $a$ is a lower bound, and it is attained for all $x$ simultaneously. Small values of $a$ allow a rapid increase, and the condition covers the Gompertz model beyond an age that is higher for larger $a$.

![Smallest possible proportion of persons whose limit exceeds x, in a Gompertz population](assets/gompertz-limits.png)

> Figure 2 of the manuscript. A Gompertz population with the force of mortality $`0.06\,e^{0.1t}`$ at $t$ years after the threshold. Dashed: survival function of the population. Solid: smallest possible proportion of the persons whose limit exceeds $x$, when every individual force of mortality satisfies $`m'\le m^2/a`$ with $a=1/4$ or $a=1/2$.

Two consequences go against intuition.

- **A population without a limit can consist of persons who all have one.** If the force of mortality is constant, the lifetimes have the same distribution whether every person has a finite limit or nobody has one. No test based on lifetimes can tell the two situations apart (Corollary 2.2). The same holds for some populations whose mortality increases, such as a Gompertz population (Corollary 4.2).
- **The endpoint of a population can be far above the typical limit.** For a population with the endpoint $\tau=20$ years and the exponent $A=10$, the mean individual limit is $3.6$ years after the threshold if $a=1$, and $12.7$ years if $a=6$.

The bound of Theorem 3.1 needs no parametric model, and the individual survival functions may differ in shape from person to person.

![Structure of the proofs (Figure 4 of the manuscript)](assets/proof-structure.png)

A lifetime with the survival function $`(1-t/\Omega)_+^a`$ is the product of $\Omega$ and an independent beta variable. The distribution of the limits therefore follows from identities for products of beta and gamma variables, and its uniqueness from the Mellin transform. For the bound, the survival function of each person is written, by the inversion formula of Williamson, as a mixture of the functions $`(1-t/\omega)_+^k`$ with limits $\omega$ below the limit of the person.

## Illustration

This figure complements the manuscript. It shows computed values and is not used in the proofs.

![Proportion of the persons whose limit exceeds x, in a population without limit and in a population with a limit](assets/individual-limits.png)

> Figure 3 of the manuscript. Dashed: survival function $S(x)$ of the population. Solid: proportion $\mathrm{P}(\Omega\gt x)$ of the persons whose limit exceeds $x$, for several individual exponents $a$. Left: $S(x)=e^{-0.7x}$, a population without limit. Ten years after the threshold, $0.09\\%$ of the persons are alive, while $0.73\\%$ have a limit above ten years if $a=1$ and $8.2\\%$ if $a=3$; the first value is the smallest that Theorem 3.1 allows. Right: $S(x)=(1-x/20)^{10}$, a population whose limit is $20$ years.

## Reproduce the results

| Script | What it does |
| :--- | :--- |
| [`check_limits.py`](verification/check_limits.py) | Checks the representations of Theorem&nbsp;2.1 and the inversion formula by quadrature, and the bound of Theorem&nbsp;3.1 for random mixtures. |
| [`gompertz.py`](verification/gompertz.py) | Checks the formula of Theorem&nbsp;4.1 for a Gompertz population: total mass, mean, and reconstruction of the population. |
| [`make_figure_gompertz.py`](verification/make_figure_gompertz.py) | Computes the curves of Figure 2. |
| [`make_figure.py`](verification/make_figure.py) | Computes the curves of Figure 3 and prints their TikZ code. |
| [`concept_figure.py`](verification/concept_figure.py) | Draws the figure of the model on this page. |

```sh
cd verification
python -m pip install -r requirements.txt
python check_limits.py
python gompertz.py
python make_figure_gompertz.py
python make_figure.py
python concept_figure.py
```

Each script runs in a few seconds.

## Build the paper

```sh
cd paper
latexmk -pdf lifespan-limits.tex
```

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood all parts of the paper. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2027lifespan,
  title  = {The Distribution of Individual Lifespan Limits from Population Mortality: Exact Inversion and Sharp Bounds},
  author = {Portier, Adrien},
  year   = {2027},
  note   = {Preprint, Hexagon 2701.00749v1},
  doi    = {10.5281/zenodo.25870538},
  url    = {https://hexagonmath.org/2701.00749v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
