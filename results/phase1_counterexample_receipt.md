# Phase 1 Counterexample Receipt

**Status:** FAIL (bound violated)  
**Date:** 2026-12-10  
**Script:** `scripts/phase1_counterexample.py`  
**Seed:** 42  

## Construction
- Dimension \( n = 512 \), projection rank \( r = 256 \)
- \( d = 10^{-6} \), \( \beta_1 = 0.9 \), \( \beta_2 = 0.999 \), Adam \( \epsilon = 10^{-6} \)
- \( w = (0, 1, \dots, 1) \)
- \( g_1 = e_1 + d \cdot w \)
- \( g_2 = e_1 - \beta_1 d \cdot w \)
- Fixed Gaussian projection \( P \in \mathbb{R}^{r \times n} \) with entries \( \sim \mathcal{N}(0, 1/r) \)
- Optimizer states start at zero

## Result
- Full-space channel scale \( s = 4.249497 \)
- Projected scale \( s^R = 68.287586 \)
- Factor \( \sqrt{n/r} = 1.4142 \)
- **Ratio** \( \sqrt{n/r} \cdot s^R / s = 22.72580 \)
- Claimed upper bound for \( \epsilon = 0.5 \): \( \sqrt{(1+0.5)/(1-0.5)} = 2.44949 \)

**Verdict:** The published bound in Theorem A.4 / Eq. 9 is violated by nearly an order of magnitude under this finite, explicit construction. The violation is deterministic for this seed and projection.

## Notes
- Full-space momentum at step 2 is supported only on the first coordinate.
- The projected path sees a non-negligible residual component from the \( d \cdot w \) term after projection.
- This distinguishes the elementwise Adam normalization used in practice from the channel-mean variance surrogate assumed in the proof.
