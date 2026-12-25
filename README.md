# Coordinate-Wise Medians in Fixed Dimension

**Exact Guarantees with and without Predictions**

[Read the paper (PDF)](main.pdf) · [LaTeX source](main.tex) · [Reproduction script](checks.py) · [中文简介](#中文简介)

**Status: research draft v1 · not peer-reviewed · feedback welcome.**

How much total distance can a community lose by choosing a median on each coordinate rather than an optimal facility? How does the answer change if a predicted optimum is given extra weight? This draft studies both questions at a **fixed dimension**, taking the worst case over all finite populations.

## What the draft proposes

- **Ordinary median and robustness (§3).** A finite characterization using binary matrix game values and a planar baseline. In Euclidean space the proposed three-dimensional ratio is $\sqrt{(5+\sqrt{3})/3}\approx 1.498004$.
- **Correct predictions (§§4–5).** A variational characterization, a closed form at high confidence, and a one-variable solution in three dimensions. General consistency still involves continuous optimization.
- **Maximum norm (§6).** Piecewise formulas for both consistency and robustness. Without predictions the ratio simplifies to $3-2/d$.

The mechanism adds weight $cn$ at the prediction, without rounding, and uses the lower weighted median. Only real agents contribute to total distance. The draft does not claim optimality across all strategyproof mechanisms or give the ratio for every fixed population size.

## Reproduce the examples

Run with Python 3.9 or later. No third-party dependencies are needed.

```sh
python3 checks.py
```

The script enumerates small matrix spectra, reproduces Table 1, checks the four-agent example in dimension three and compares 891 maximum-norm layer problems using rational arithmetic. These checks do not prove the general theorems.

To build the PDF, compile `main.tex` with **XeLaTeX** in Overleaf, or run the following in a local TeX Live installation. All sections and references are included in one source file.

```sh
xelatex -halt-on-error main.tex
xelatex -halt-on-error main.tex
xelatex -halt-on-error main.tex
```

## Questions for reviewers

Please open a GitHub issue with the relevant theorem, equation or page. In particular:

1. Does the perturbation in §3 exclude every possible second row weight?
2. Does the construction in §4 preserve a genuinely optimal prediction after rational approximation?
3. Is a similar finite-dimensional reduction already known under different terminology?

For a counterexample, please provide the dimension, norm, confidence, reports, prediction and tie rule.

## Related work

- Gravin and Jia, [Approximation Guarantees of Median Mechanism in ℝᵈ](https://doi.org/10.1145/3717823.3718156), STOC 2025.
- Agrawal et al., [Learning-Augmented Mechanism Design: Leveraging Predictions for Facility Location](https://doi.org/10.1145/3490486.3538306), EC 2022.
- Chan, Lin and Wang, [Learning-Augmented Strategyproof Facility Location in ℝᵈ with ℓₚ Distances](https://arxiv.org/abs/2609.12829).

## AI involvement

Generative AI agents contributed substantially to problem selection, literature searches, proof development, preliminary checking, code generation and writing. This was not limited to language editing. Independent human verification and priority are not claimed.

## 中文简介

这是一份公开征求审阅的英文研究草稿，研究固定维数下坐标中位数选址的最坏总成本，以及加入预测后，正确预测和任意预测分别能提供什么保证。

[阅读论文](main.pdf) · [查看单文件源码](main.tex) · [运行复算程序](checks.py)

建议先读第 1 节的主要结论和第 11 页的四人算例，再检查第 3 节的矩阵化证明和第 4 节的最优预测构造。一般情形下的一致性是变分刻画，并非所有参数都有闭式。AI 实质参与了选题、推导、写作和初步复核。稿件未经同行评审，不主张首创。欢迎通过 Issues 提交反例、勘误或更早的相关文献。
