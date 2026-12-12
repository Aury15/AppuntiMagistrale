---
title: "From Linear Classifiers to Learned Representations"
subtitle: "Machine Learning — Homework Report"
institution: "Sapienza University of Rome"
department: "Department of Computer, Control, and Management Engineering (DIAG)"
course: "Machine Learning"
instructor: "Dr. Federico Fusco"
author: "[Your Name]"
date: "December 2026"
template: "Sapienza Report (Overleaf: https://www.overleaf.com/latex/templates/sapienza-report/vhrykwbrfgcq)"
lang: en
---

<div align="center">

<!-- Sapienza Report Template Header (Overleaf: vhrykwbrfgcq) -->
<!-- Replace the path below with your local Sapienza logo image if desired -->
<!-- <img src="images/sapienza-logo.png" alt="Sapienza University of Rome" width="220"/> -->

### SAPIENZA UNIVERSITY OF ROME
*Faculty of Information Engineering, Informatics, and Statistics*

---

# From Linear Classifiers to Learned Representations

### Machine Learning — Homework Report

**Author:** `[Your Name]`  
**Instructor:** Dr. Federico Fusco  
**Date:** December 2026

---

</div>

## Table of Contents

1. [Introduction and Pre-Training Hypotheses](#1-introduction-and-pre-training-hypotheses)
2. [Preprocessing, Numerical Stability, and Verification](#2-preprocessing-numerical-stability-and-verification)
3. [Experiments, Decision Boundaries, and Training Curves](#3-experiments-decision-boundaries-and-training-curves)
4. [Discussion of Core Questions](#4-discussion-of-core-questions)
   - [4.1 Affine Limitations vs. Optimization, Regularization, and Data](#41-affine-limitations-vs-optimization-regularization-and-data)
   - [4.2 Hidden Units ($h = 2$ vs. $h = 16$) and Cross-Seed Variability](#42-hidden-units-h--2-vs-h--16-and-cross-seed-variability)
   - [4.3 Feature Lifting ($\mathbb{R}^2 \to \mathbb{R}^3$) vs. Learned Representations](#43-feature-lifting-mathbbr2-to-mathbbr3-vs-learned-representations)
   - [4.4 Label Noise, Finite Samples, and Zero Training Error](#44-label-noise-finite-samples-and-zero-training-error)
   - [4.5 Convex Optimization vs. Network Non-Convexity](#45-convex-optimization-vs-network-non-convexity)

---

## 1. Introduction and Pre-Training Hypotheses

A central question in supervised learning is distinguishing an **optimization failure** (a model poorly trained due to step size, initialization, or budget) from an **approximation failure** (a model class incapable of expressing an adequate decision boundary). We investigate this question on three binary datasets in $\mathbb{R}^2$—`linear`, `xor`, and `circles` (each with 6,000 training, 2,000 validation, and 1,000 test examples)—comparing hand-written NumPy implementations of $L_2$-regularized Logistic Regression and a single-hidden-layer ReLU Neural Network against a Linear SVM (`sklearn.svm.SVC(kernel="linear")`) and explicit non-linear feature maps.

**My pre-training prediction (Section 5.1).** Before training any model, I separate expectations regarding the model class from those regarding the optimizer:

- **Model class:** An affine rule $w^\top x + b = 0$ partitions $\mathbb{R}^2$ with a single straight line. Affine classifiers can cleanly separate `linear`, but cannot separate opposite quadrants in `xor` or concentric rings in `circles`, where the error will remain close to chance ($\approx 0.50$). A ReLU network with sufficient hidden width $h$ builds piecewise-linear boundaries and should capture both non-linear geometries down to the irreducible label noise.
- **Optimizer:** Because the regularized logistic objective is smooth and convex, 1,000 steps of full-batch GD ($\alpha = 0.1$) will reliably reach the global optimum of the affine class; any failures on `xor` or `circles` will therefore reflect approximation limits. Conversely, the ReLU network objective is non-convex and non-smooth, so narrow networks ($h = 2$) can be highly sensitive to initial seeds even when a low-error solution exists.

---

## 2. Preprocessing, Numerical Stability, and Verification

**Why training-only preprocessing:** Before training, we standardize each coordinate via $u_j = (x_j - \mu_j) / s_j$ (with $s_j$ computed using `ddof=0`, and set to $1$ if zero). This brings all coordinates—especially the third non-linear feature $x_1^2 + x_2^2$ in Experiment B, which has a different scale from $x_1, x_2$—to zero mean and unit variance, making gradient descent well-conditioned with fixed step sizes ($\alpha = 0.1, 0.05$). Mean and standard deviation are estimated exclusively on the training set to prevent data leakage from validation and test; biases remain separate, unregularized parameters so they are not zeroed out by standardization.

**Why $\frac{1}{2}(1 + \tanh(z/2))$ instead of the direct sigmoid formula:** Rather than directly evaluating $1 / (1 + e^{-z})$, we compute probabilities via the exact algebraic identity

$$\sigma(z) = \frac{1}{2}\left(1 + \tanh\!\left(\frac{z}{2}\right)\right).$$

The two expressions are mathematically identical, but for very negative $z$ ($z < -709$) the direct formula overflows $e^{-z}$ in `float64`, producing warnings and potential `NaN`s, whereas `np.tanh` saturates cleanly between $-1$ and $+1$ without ever overflowing.

**Why preliminary checks (Section 4):** Before interpreting any results, we run `checks.py` to guarantee the absence of corrupted/`NaN` values, label errors, split leakage, or backpropagation shape bugs:

1. **Data integrity and standardization:** The archives matched shapes `(6000, 2)`, `(2000, 2)`, `(1000, 2)` (`float64`) and `(6000,)`, `(2000,)`, `(1000,)` (`int64`), with finite values and labels in $\{0, 1\}$. After standardization, the training features achieved $\max_j |\bar{u}_j| \le 1.29 \times 10^{-16}$ and $\max_j |\mathrm{std}(u_j) - 1| \le 1.89 \times 10^{-15}$ on the raw data (and $\le 1.48 \times 10^{-16}$ / $\le 1.55 \times 10^{-15}$ on the mapped 3D splits).
2. **Vectorized evaluation and gradient shapes:** Comparing vectorized predictions against a per-example loop on 5 points yielded a maximum difference of $5.55 \times 10^{-17}$ (Logistic) and $0.00$ (ReLU Network). Gradient shapes matched all parameters (`dw`: `(2,)`/`(3,)`, `db` scalar; `dW1`: `(h, 2)`, `db1`: `(h,)`, `dW2`: `(1, h)`, `db2`: `(1,)` with $\mathrm{ReLU}'(0) = 0$). All runs completed 1,000 steps with finite values.

---

## 3. Experiments, Decision Boundaries, and Training Curves

All hand-written models ran for exactly 1,000 full-gradient updates ($\alpha = 0.1$ from zero for Logistic; $\alpha = 0.05$ for the ReLU Network with seeds 0, 1, 2 from $W^{(1)}_{ij} \sim \mathcal{N}(0, 2/d)$, $W^{(2)}_{1j} \sim \mathcal{N}(0, 1/h)$, zero biases) without early stopping[^1]. Hyperparameters were selected based on final validation error using the prescribed tie-breaking criteria and evaluated once on the test set without retraining on validation (Table 1, Figure 1).

**Computational cost:** Both models perform 1,000 passes over 6,000 examples, but Logistic updates 3–4 parameters ($\approx 0.84\text{–}1.31\text{ s}$ including diagnostics every 10 steps), whereas the ReLU Network with $h = 16$ updates 65 parameters with intermediate activations of shape `(6000, 16)` ($\approx 2.42\text{–}2.56\text{ s}$).

**Does decreasing the optimized objective necessarily reduce classification error at every step?** Figure 2 shows that it does not. For seed 1 (orange) on `circles`, between updates 20 and 30 the regularized training objective decreases smoothly from $0.6625$ to $0.6421$, yet the training classification error rises from $0.4378$ to $0.4598$ and the validation error rises from $0.4265$ to $0.4680$ (similarly, seed 2 rises on train from $0.3477$ to $0.3548$). Gradient descent minimizes the continuous cross-entropy surrogate rather than the discrete 0–1 loss: calibrating probabilities away from $0.5$ lowers the log-loss even when points near the threshold temporarily cross $0.5$ in the opposite direction.

### Table 1: Model Performance Across Splits

> **Table 1:** Selected hyperparameters, classification errors across splits ($E_S = \frac{1}{m}\sum \mathbf{1}\{\hat{y}_i \neq y_i\}$, not accuracies), mean unregularized binary cross-entropy (BCE) on the test set, and wall-clock training times. For the ReLU Neural Network, mean $\pm$ sample standard deviation (`ddof=1`) across fixed seeds $\{0, 1, 2\}$ is reported. Gradient descent timings include diagnostic evaluations every 10 steps; SVM timings reflect the compiled `libsvm` solver and are not directly comparable to Python loops.

| Dataset | Model | Chosen Hyperparameters | Train Error | Val Error | Test Error | Test BCE | Time (s) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `linear` | Logistic Regression | $\lambda = 10^{-2}$ | 0.0000 | 0.0000 | 0.0000 | 0.1030 | 1.128 |
| `linear` | Linear SVM | $C = 0.1$ | 0.0000 | 0.0000 | 0.0000 | — | 0.201 |
| `linear` | ReLU Network | $h = 2, \lambda = 10^{-3}$ | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0219 ± 0.0083 | 1.078 ± 0.030 |
| `xor` | Logistic Regression | $\lambda = 10^{-2}$ | 0.4830 | 0.4770 | 0.4810 | 0.6929 | 0.932 |
| `xor` | Linear SVM | $C = 0.1$ | 0.4855 | 0.4815 | 0.4810 | — | 1.155 |
| `xor` | ReLU Network | $h = 16, \lambda = 10^{-3}$ | 0.1088 ± 0.0002 | 0.1077 ± 0.0008 | 0.1083 ± 0.0006 | 0.3574 ± 0.0024 | 2.422 ± 0.167 |
| `xor` | Logistic ($\phi_{\text{xor}}$) | $\lambda = 10^{-2}$ | 0.1088 | 0.1065 | 0.1090 | 0.3804 | 0.865 |
| `circles` | Logistic Regression | $\lambda = 10^{-2}$ | 0.4913 | 0.4960 | 0.4990 | 0.6931 | 1.314 |
| `circles` | Linear SVM | $C = 0.1$ | 0.4913 | 0.4960 | 0.4990 | — | 0.965 |
| `circles` | ReLU Network | $h = 16, \lambda = 10^{-3}$ | 0.0513 ± 0.0001 | 0.0505 ± 0.0000 | 0.0450 ± 0.0000 | 0.2433 ± 0.0006 | 2.558 ± 0.315 |
| `circles` | Logistic ($\phi_{\text{circles}}$) | $\lambda = 10^{-3}$ | 0.0518 | 0.0510 | 0.0450 | 0.2353 | 0.844 |

### Figure 1: Decision Regions and Boundaries

![Figure 1: Decision regions and boundaries](images/figure_1.png)

> **Figure 1:** Decision regions and boundaries on the three datasets for all selected models. Each panel shows the original 2D plane with training points (blue: class 0, red: class 1), shared axis limits per dataset, and the boundary curve $\hat{p} = 0.5$ (or score 0 for SVM). Top to bottom: `linear`, `xor`, `circles`. For the neural network, seed 0 of the selected configuration is shown. On `circles`, Logistic Regression and Linear SVM collapse to a constant class-1 classifier and exhibit no visible boundary curve.

### Figure 2: Training and Validation Curves on `circles`

![Figure 2: Training and validation curves on circles](images/figure_2.png)

> **Figure 2:** Training and validation curves over 1,000 full-gradient updates on `circles`. Chosen before observing the test set, the plot compares the selected Logistic Regression ($\lambda = 10^{-2}$, black) against all three seeds of the selected ReLU Neural Network ($h = 16, \lambda = 10^{-3}$), distinguishing the regularized training objective (top left) from the unregularized validation cross-entropy (top right) and the discrete classification error (bottom row).

---

## 4. Discussion of Core Questions

### 4.1 Affine Limitations vs. Optimization, Regularization, and Data

Table 1, Figure 1, and the validation logs cleanly separate the causes of error:

- **Limitations of affine boundaries:** On `xor` and `circles`, Logistic Regression achieves test errors of $0.4810$ and $0.4990$ ($\text{BCE} \approx \ln 2 = 0.693$). Linear SVM—solved by a convex solver over $C \in \{0.1, 1, 10\}$—achieves the exact same test errors ($0.4810$ and $0.4990$), and Figure 2 shows the logistic loss remaining flat from the very start. The radial symmetry of `circles` causes linear models to degenerate into a constant classifier (Figure 1, bottom left). Analogously, the ReLU network with $h = 2$ fails on `circles` across all seeds (val error $0.2417 \pm 0.0064$) due to a model-class limitation: two ReLU folds cannot enclose a bounded disk in $\mathbb{R}^2$ (at least three half-spaces are required).
- **Optimization and regularization:** On `xor` with $h = 2$ ($\lambda = 0$), the three seeds achieve val errors $\{0.3095, 0.1175, 0.3070\}$ (mean $0.2447 \pm 0.1101$). Because seed 1 reaches $0.1175$, the $h = 2$ class can nearly express XOR; the $\approx 0.31$ error of seeds 0 and 2 is therefore a non-convex optimization failure (suboptimal local basins). Across our grid, $\lambda \in \{0, 10^{-3}, 10^{-2}\}$ left the 0–1 error unchanged while slightly increasing BCE on `linear` (val BCE $0.0357 \to 0.1029$) due to weight-norm shrinkage.

### 4.2 Hidden Units ($h = 2$ vs. $h = 16$) and Cross-Seed Variability

Increasing the hidden width from $h = 2$ to $h = 16$ improves both training and test error on the non-linear problems: on `xor`, training error drops $0.2443 \to 0.1088$ and val/test error drops $0.2447 \to 0.1077 / 0.1083$; on `circles`, training error drops $0.2353 \to 0.0513$ and val/test error drops $0.2417 \to 0.0505 / 0.0450$. More units provide polygonal flexibility (Figure 1, row 3, col 3) and eliminate poor local minima. On `linear`, $h = 2$ already achieves $0.0000$.

**What cross-seed variability indicates (and what it does not establish):** The sample standard deviation (`ddof=1`) across seeds $\{0, 1, 2\}$ measures the algorithm's sensitivity to random initialization on a fixed dataset. The sharp drop on `xor` from $0.1101$ ($h = 2$) to $0.0008$ ($h = 16$) demonstrates robust convergence at greater width, but it does not provide confidence intervals on generalization with respect to newly sampled datasets from the population, nor does it prove global optimality.

### 4.3 Feature Lifting ($\mathbb{R}^2 \to \mathbb{R}^3$) vs. Learned Representations

In Experiment B, we increase the feature-space dimensionality from 2 to 3 variables by adding a third non-linear coordinate computed from the raw coordinates, and then re-standardizing on the training split. Although Logistic Regression remains a linear model in $\phi(x) \in \mathbb{R}^3$ whose boundary is a 3D hyperplane $w_1 \phi_1 + w_2 \phi_2 + w_3 \phi_3 + b = 0$, "lifting" points into an extra dimension allows a plane to slice apart classes that were intertwined in 2D; projecting that plane back into $\mathbb{R}^2$, the intersection becomes a non-linear curve:

- $\phi_{\text{xor}}(x) = (x_1, x_2, x_1 x_2)^\top$ adds the product variable $x_1 x_2$, which encodes the quadrant sign interaction ($x_1 x_2 < 0$ for class-1 quadrants and $> 0$ for class-0 quadrants). In 3D the two classes separate along the vertical axis; in 2D the plane produces smooth hyperbolic branches (Figure 1, row 2, col 4) and a test error of $0.1090$, matching the $h = 16$ network ($0.1083$).
- $\phi_{\text{circles}}(x) = (x_1, x_2, x_1^2 + x_2^2)^\top$ adds the squared radial distance $r^2$ from the origin, lifting the outer ring above the inner disk onto a 3D paraboloid. A horizontal plane in 3D cuts the paraboloid to yield an exact circle in 2D (Figure 1, row 3, col 4), achieving a test error of $0.0450$ and lower test BCE ($0.2353$ vs. $0.2433$) in one-third of the time ($0.844\text{ s}$ vs. $2.558\text{ s}$).

When geometric priors are known, manually lifting features turns the problem into fast convex optimization; when priors are absent, the ReLU network automatically learns an equally accurate representation from the original 2 coordinates alone.

### 4.4 Label Noise, Finite Samples, and Zero Training Error

The data generators introduce deliberate random label flips ($10\%$ in `xor`, $5\%$ in `circles`), setting irreducible Bayes error floors around $0.10$ and $0.05$, where both the $h = 16$ network and the feature-mapped Logistic model settle without overfitting. Finite validation ($m = 2{,}000$) and test ($m = 1{,}000$) splits introduce a binomial sampling standard deviation $\sqrt{E(1 - E)/m} \approx 0.0069$ at $E = 0.05$, explaining why the test error on `circles` ($0.0450$) dips slightly below $0.0500$ ($< 0.8\text{ std}$) and why tiny validation differences ($\le 0.001$) are statistical fluctuations.

**Would zero training error suffice to prefer a model?** No: on noisy data, achieving $0.0000$ training error would mean memorizing flipped labels with irregular decision islands, worsening test error and BCE. Zero training error is desirable only on noiseless, separable data such as `linear`.

### 4.5 Convex Optimization vs. Network Non-Convexity

For Logistic Regression on the standardized matrix $U \in \mathbb{R}^{n \times d}$, the unregularized mean cross-entropy is convex and $L$-smooth:

$$\nabla^2 L(w) = \frac{1}{n} U^\top \operatorname{diag}\!\big(\hat{p}(1 - \hat{p})\big) U \preceq \frac{1}{4n} U^\top U.$$

- **Regularized ($\lambda > 0$):** Adding $\lambda \|w\|_2^2$ makes the objective strongly convex in $w$ (with modulus $2\lambda$) and $(L + 2\lambda)$-smooth, guaranteeing a unique finite global minimum and linear convergence for $\alpha < 2 / (L + 2\lambda)$.
- **Unregularized ($\lambda = 0$) on separable data (`linear`):** Gradient descent ($\alpha < 2 / L$) drives the loss toward $\inf L = 0$ at rate $\mathcal{O}(1/k)$, but no finite minimum exists: rescaling any separating direction $c(w, b)$ as $c \to +\infty$ strictly decreases BCE toward $0$ without ever reaching it, so $\|w_k\|_2 \to \infty$.

**Why these conclusions do not transfer to the ReLU network:** Composing two affine layers with ReLU ($W_2 \max(0, W_1 x + b_1) + b_2$) destroys convexity and global $L$-smoothness. Bilinear products between weights, neuron permutation symmetries, inactive ReLU units, and kinks at $Z^{(1)}_{ij} = 0$ create saddle points and suboptimal local minima even when $\lambda > 0$, explaining the spread $\{0.3105, 0.1175, 0.3075\}$ across seeds for $h = 2$ on `xor`.

> **Summary (Core Question):** Classifiers fail due to **model-class limitations** when affine rules face non-linear geometries (`xor`, `circles`) or when an $h = 2$ ReLU network must enclose a disk; they fail due to **optimization** when non-convex, narrow networks ($h = 2$ on `xor`) become trapped in unfavorable initializations.

---

[^1]: **Early stopping:** a technique that halts training (or restores an earlier checkpoint) when validation loss stops improving; it is disabled here to compare models under an equal fixed budget (1,000 steps).
