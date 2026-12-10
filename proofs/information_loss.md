# Information-Loss Argument (Fixed Projection)

## Claim

For any fixed rank-deficient projection \( P \), there exist gradient histories that are indistinguishable in the projected space but produce arbitrarily different full Adam update magnitudes.

## Construction

Let \( z \in \ker(P) \), \( z \neq 0 \). Fix any current full gradient \( g_2 \) and any projected history. Define two histories that share the same projected gradients and the same current full gradient:

\[
g_1^A = -\frac{1}{\beta_1} g_2 + \tau g_2, \qquad
g_1^B = g_1^A + z.
\]

Both produce identical projected sequences \( P g_1^A = P g_1^B \) and the same \( g_2 \). Therefore they produce identical projected Adam states.

In the full space, the second-moment contribution of the kernel component \( z \) can be made to dominate or vanish depending on \( \tau \). As \( \tau \to 0 \), the full-space normalized update magnitude under history A and history B can differ by an arbitrary factor, because the momentum residual that cancels in the projected space does not cancel in the full space.

## Distinction

This is a worst-case result for a *fixed* projection. It does not contradict probabilistic guarantees that hold when the gradient history is independent of \( P \) and concentration applies. It shows that the low-rank auxiliary state is not information-theoretically sufficient to recover the full Adam update magnitude for every possible history.
