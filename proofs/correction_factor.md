# Corrected Scaling Factor

## Definition

Let \( M, V \in \mathbb{R}^n \) be the first- and second-moment vectors for a single channel after any number of steps. Define the correction factor

\[
C(M, V) = \frac{\mathrm{mean}(V) \cdot \sum_i \frac{M_i^2}{V_i}}{\sum_i M_i^2}.
\]

When \( V \) is constant across coordinates, \( C = 1 \). When variance is heterogeneous, \( C \) can be arbitrarily large or small.

## Effect on the Surrogate Ratio

The channel-mean variance surrogate used in the APOLLO proof replaces the elementwise normalization \( M_i / \sqrt{V_i} \) with a single channel-mean scale. The true elementwise normalized magnitude and the surrogate differ by the factor \( \sqrt{C} \).

Thus the published scaling ratio must be multiplied by \( \sqrt{C^R / C} \), where \( C^R \) is the same quantity computed in the projected space. The original bound holds only when both \( C \) and \( C^R \) are close to 1 (i.e., when second-moment mass is nearly uniform across coordinates).

## Sufficient Condition

A valid bound of the form claimed in Theorem A.4 requires an additional assumption that the coordinate-wise second moments are sufficiently homogeneous:

\[
\max_i V_i / \min_i V_i \leq 1 + \delta
\]

for a small \( \delta \) that can be absorbed into the existing \( \epsilon \). Without this (or an equivalent restriction on the support of the momentum), the correction factor is unbounded and the published guarantee does not hold.
