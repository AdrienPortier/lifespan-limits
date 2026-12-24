# The Distribution of Individual Lifespan Limits from Population Mortality: Exact Inversion and Sharp Bounds

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/lifespan-limits.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

Studies of the limit of the human lifespan estimate the endpoint of the distribution of lifetimes in a population. If the limits differ from person to person, this endpoint is only the largest individual limit. The [manuscript](paper/lifespan-limits.pdf) asks what the mortality of a population says about the limits of the individuals. This repository contains the [LaTeX source](paper/lifespan-limits.tex) and the scripts that check the formulas and compute the figure.

## Results

Let $T$ be the remaining lifetime after a threshold age, with survival function $S$ and density $f$, and let $\Omega$ be the limit of a person, which is not observed.

| Individual survival function | Population | Distribution of the limits | Reference |
| :--- | :--- | :--- | :--- |
| $(1-t/\Omega)_+^a$ | any $S$ | at most one, with $\mathrm{E}[\Omega]=(a+1)\,\mathrm{E}[T]$ | Theorem 1.1(i) |
| $(1-t/\Omega)_+^a$ | $S(t)=e^{-\lambda t}$ | gamma, with shape $a+1$ and rate $\lambda$ | Theorem 1.1(ii) |
| $(1-t/\Omega)_+^a$ | $S(t)=(1-t/\tau)_+^A$, $a<A$ | $\Omega/\tau$ has the beta distribution $\mathrm{B}(a+1,A-a)$ | Theorem 1.1(iii) |
| nonincreasing density | any $S$ | $\mathrm{P}(\Omega>x)\ge S(x)+x\,f(x)$, attained for every $S$ | Theorem 1.3 |

Two consequences go against intuition.

- **A population without a limit can consist of persons who all have one.** If the force of mortality is constant, the lifetimes have the same distribution whether every person has a finite limit or nobody has one. No test based on lifetimes can tell the two situations apart (Corollary 1.2).
- **The endpoint of a population can be far above the typical limit.** For a population with the endpoint $\tau=20$ years and the exponent $A=10$, the mean individual limit is $3.6$ years after the threshold if $a=1$, and $12.7$ years if $a=6$.

The bound of Theorem 1.3 needs no parametric model. It only asks that each person's remaining lifetime has a nonincreasing density, and it is attained for every population.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

A lifetime with the survival function $(1-t/\Omega)^a$ is the product of $\Omega$ and an independent beta variable. The distribution of the limits therefore follows from identities for products of beta and gamma variables, and its uniqueness from the Mellin transform. For the bound, the lifetime of each person is written as a mixture of such lifetimes with smaller limits.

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
