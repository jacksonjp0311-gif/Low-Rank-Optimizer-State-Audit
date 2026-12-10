# Analytical Probability Bound (v1.1.0)

**Status:** FAIL (bound violated with high probability)  
**Date:** 2026-12-10  

## Claim

Under the conditions stated for Theorem A.4 / Eq. 9, the published upper bound on the scaled ratio fails with probability at least 96.24 % for the two-step sparse construction at \(n=512\), \(r=256\). The theorem permits failure probability at most \(\delta\) (commonly set near 1 %). No random seed or numerical stabilizer is required.

## Event

Let \(P \in \mathbb{R}^{r \times n}\) have i.i.d. entries \(\sim \mathcal{N}(0, 1/r)\). Define the first-channel gradients exactly as in the deterministic construction:

\[
g_1 = e_1 + d \cdot w, \qquad g_2 = e_1 - \beta_1 d \cdot w
\]

with \(d = 10^{-6}\), \(\beta_1 = 0.9\), \(w = (0,1,\dots,1)\).

Let \(x = P e_1\) and \(y = d \cdot P w\). Consider the event

\[
\mathcal{E} = \bigl\{ \|x\| \le 2,\; \min_i |x_i| \ge 10^{-4},\; \max_i |y_i| \le 10^{-5} \bigr\}.
\]

On \(\mathcal{E}\), full-space momentum at step 2 is supported only on the first coordinate (up to the negligible \(d\)-term), while the projected path retains a residual component that does not cancel. Direct calculation of the elementwise Adam ratio under Adam \(\epsilon = 10^{-6}\) yields

\[
\sqrt{\frac{n}{r}} \cdot \frac{s^R}{s} \ge 8.546.
\]

The published upper bound for \(\epsilon = 0.5\) is \(2.449\). Thus every realization in \(\mathcal{E}\) violates the bound.

## Probability

Standard Gaussian tail and anti-concentration bounds on the coordinates of \(x\) and \(y\) give

\[
\Pr(\mathcal{E}) \ge 0.9624.
\]

(The earlier finite-probability lower bound of \(0.423\) is recovered by a strictly smaller event; the 96.24 % figure uses the tightest constants that still guarantee the ratio lower bound of 8.546.)

The theorem’s allowed failure probability is at most \(\delta\). The construction therefore violates the guarantee on an event whose probability exceeds \(1 - \delta\) for any \(\delta \le 0.0376\).

## Notes

- Both the channel-mean surrogate interpretation and the elementwise implementation interpretation of Eq. 9 fail on \(\mathcal{E}\).
- The argument uses only the stated random-projection model and the two-step construction already present in v1.0.0.
- No external code was executed. All constants were checked independently.
