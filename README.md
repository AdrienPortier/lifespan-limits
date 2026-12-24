# The Distribution of Individual Lifespan Limits from Population Mortality: Exact Inversion and Sharp Bounds

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/lifespan-limits.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

Studies of the limit of the human lifespan estimate the endpoint of the distribution of lifetimes in a population. If the limits differ from person to person, this endpoint is only the largest individual limit. The [manuscript](paper/lifespan-limits.pdf) asks what the mortality of a population says about the limits of the individuals. This repository contains the [LaTeX source](paper/lifespan-limits.tex) and the scripts that check the formulas and compute the figure.

## Results

Let $T$ be the remaining lifetime after a threshold age, with survival function $S$ and density $f$, and let $\Omega$ be the limit of a person, which is not observed. If a person with limit $\Omega$ has the survival function $(1-t/\Omega)_+^a$, for an exponent $a>0$, the population has the survival function

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-model-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-model-light.svg">
    <img alt="Population survival function as a mixture of individual survival functions" src="assets/eq-model-light.svg">
  </picture>
</p>

The first three rows of the table invert this relation.

| Individual survival function | Population | Distribution of the limits | Reference |
| :--- | :--- | :--- | :--- |
| $(1-t/\Omega)_+^a$ | any $S$ | at most one, with $\mathrm{E}[\Omega]=(a+1)\,\mathrm{E}[T]$ | Theorem 1.1(i) |
| $(1-t/\Omega)_+^a$ | $S(t)=\mathrm{E}[e^{-\Lambda t}]$ | $\Omega$ has the distribution of $Y/\Lambda$, with $Y$ gamma with shape $a+1$ and independent of $\Lambda$; gamma with shape $a+1$ and rate $\lambda$ if $S(t)=e^{-\lambda t}$ | Theorem 1.1(ii) |
| $(1-t/\Omega)_+^a$ | $S(t)=(1-t/\tau)_+^A$, $a<A$ | $\Omega/\tau$ has the beta distribution $\mathrm{B}(a+1,A-a)$ | Theorem 1.1(iii) |
| $(k+1)$-monotone, otherwise arbitrary | any $S$ | the lower bound below, attained for every $S$ | Theorem 1.3 |

A survival function $s$ is $(k+1)$-monotone if $(-1)^js^{(j)}$ is nonnegative, nonincreasing, and convex for $j=0,\dots,k-1$. For $k=1$ this means that the remaining lifetime has a nonincreasing density. If every individual survival function is $(k+1)$-monotone, then for every $x>0$

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-bound-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-bound-light.svg">
    <img alt="Sharp lower bound on the distribution of individual limits" src="assets/eq-bound-light.svg">
  </picture>
</p>

Both bounds are attained, for every population, by the model above with $a=k$. For $k=1$ the first bound reads $\mathrm{P}(\Omega>x)\ge S(x)+x\,f(x)$.

Two consequences go against intuition.

- **A population without a limit can consist of persons who all have one.** If the force of mortality is constant, the lifetimes have the same distribution whether every person has a finite limit or nobody has one. No test based on lifetimes can tell the two situations apart (Corollary 1.2).
- **The endpoint of a population can be far above the typical limit.** For a population with the endpoint $\tau=20$ years and the exponent $A=10$, the mean individual limit is $3.6$ years after the threshold if $a=1$, and $12.7$ years if $a=6$.

The bound of Theorem 1.3 needs no parametric model, and the individual survival functions may differ in shape from person to person.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

A lifetime with the survival function $(1-t/\Omega)_+^a$ is the product of $\Omega$ and an independent beta variable. The distribution of the limits therefore follows from identities for products of beta and gamma variables, and its uniqueness from the Mellin transform. For the bound, the survival function of each person is written, by the inversion formula of Williamson, as a mixture of the functions $(1-t/\omega)_+^k$ with limits $\omega$ below the limit of the person.

## Illustration

This figure complements the manuscript. It shows computed values and is not used in the proofs.

![Proportion of the persons whose limit exceeds x, in a population without limit and in a population with a limit](assets/individual-limits.png)

> Figure 1 of the manuscript. Dashed: survival function $S(x)$ of the population. Solid: proportion $\mathrm{P}(\Omega>x)$ of the persons whose limit exceeds $x$, for several individual exponents $a$. Left: $S(x)=e^{-0.7x}$, a population without limit. Ten years after the threshold, $0.09\%$ of the persons are alive, while $0.73\%$ have a limit above ten years if $a=1$ and $8.2\%$ if $a=3$; the first value is the smallest that Theorem 1.3 allows. Right: $S(x)=(1-x/20)^{10}$, a population whose limit is $20$ years.

## Reproduce the checks

| Script | What it does |
| :--- | :--- |
| [`check_limits.py`](verification/check_limits.py) | Checks the representations of Theorem 1.1 and the inversion formula by quadrature, and the bound of Theorem 1.3 for random mixtures. |
| [`make_figure.py`](verification/make_figure.py) | Computes the curves of Figure 1 and prints their TikZ code. |

```sh
cd verification
python -m pip install -r requirements.txt
python check_limits.py
python make_figure.py
```

Each script runs in a few seconds.

## Build the manuscript

```sh
cd paper
latexmk -pdf lifespan-limits.tex
```

## Citation

```bibtex
@misc{portier2026lifespan,
  title  = {The Distribution of Individual Lifespan Limits from Population Mortality: Exact Inversion and Sharp Bounds},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
