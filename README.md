# The Limits of Low-Rank Optimizer State

**APOLLO Scaling, Information Loss, and Sampled-Moment Estimation**  
Version 1.1.0 · James Paul Jackson

[![Status](https://img.shields.io/badge/status-audit%20complete-orange)](https://github.com/jacksonjp0311-gif/Low-Rank-Optimizer-State-Audit)
[![License](https://img.shields.io/badge/license-MIT-black)](LICENSE)

An independent audit of the scaling guarantee claimed for the APOLLO optimizer (MLSys 2025).

---

## Verdict

The published scaling bound (Theorem A.4 / Eq. 9) does not hold under the conditions stated in the paper.

| Claim | Verdict | Evidence |
|-------|---------|----------|
| Published scaling bound holds under stated conditions | **FAIL** | Explicit counterexample (ratio ≈ 22.73) and analytical probability bound (≥ 96.24 % failure) |
| Channel-mean variance surrogate matches elementwise Adam | **FAIL** | Correction factor \(C(M,V)\) unbounded under heterogeneity |
| Fixed-rank projection preserves full Adam update magnitude | **FAIL** | Kernel construction; indistinguishable projected histories, arbitrary full-space divergence |
| Sampled-moment estimator unbiased for fixed independent histories | **HOLD** | Derived; not stress-tested under adaptive training |
| End-to-end superiority of any alternative | **OPEN** | No training runs performed |

The mathematical claim about the scaling bound is separate from APOLLO’s empirical training results. Those results are not addressed by this audit.

## Reproduction

```bash
python scripts/phase1_counterexample.py
```

Expected final lines:

```
Ratio √(n/r) * s^R / s = 22.72580
Violates upper bound 2.44949? True
```

The script is deterministic (seed 42). No external code is executed.

## Contents

- `scripts/phase1_counterexample.py` — deterministic verification
- `results/phase1_counterexample_receipt.md` — measured values
- `proofs/probability_bound.md` — analytical failure probability ≥ 96.24 % (no seed required)
- `proofs/correction_factor.md` — exact correction \(C(M,V)\) and the missing homogeneity condition
- `proofs/information_loss.md` — fixed-projection information-loss argument
- `MANIFEST.sha256` — file hashes

## What was checked

- Distinction between elementwise Adam normalization (implementation) and channel-mean variance surrogate (proof).
- Explicit two-step sparse gradient construction at \(n=512\), \(r=256\).
- Fixed Gaussian projection with entries \(\sim\mathcal{N}(0,1/r)\).
- Zero initial optimizer state.
- Numerical values including Adam \(\epsilon=10^{-6}\).

## What was not checked

- Whether APOLLO’s published training runs achieve the reported perplexity.
- Whether a sampled-moment estimator improves end-to-end training.
- Behavior under continuous projection refresh with independent gradient histories.

## License

MIT. See [LICENSE](LICENSE).

## Citation

If you use this audit, cite both the original APOLLO paper and this repository.
