# scientific-critical-thinking — MonoSpectro V1

**Design.** Method-comparison study: one device vs one reference instrument; training set 9 food colourings (unknown identity), test set 3 synthetic dyes (MB, RhB, CR), one preparation each, mean of 10 readings. Unit of inference for the transfer claim = dye (n = 3), not wavelength (361 points per dye are strongly autocorrelated; pooled R² over ~1083 points overstates effective n).

**Strengths.** Chemically distinct hold-out set (no data leakage between colourings and synthetic dyes). Preprocessing choices (range, SG window, clipping) selected by LOO-CV inside the calibration set — correct separation. A model ladder 0→722 coefficients exposes overfitting directly (Pitfall 18): richer models lose on unseen chemistry. HARKing risk is declared (A² added after validation scoring) and A² is independently motivated by Fig. 3b (calibration data).

**Critical (threatens a stated conclusion).**
- "Eq. 2 gives the lowest error of all corrections" — small-sample fallacy (Pitfall 11): margin 0.009–0.010 RMSE over the 2- and 4-coefficient linear models, smaller than the between-dye range; CR goes the other way. Researcher degrees of freedom: model form chosen after seeing test results. Supported conclusion: low-dimensional corrections (1–4 coefficients) transfer; ≥ 6 coefficients overfit. Eq. 2 is the best of the low-dimensional family on these three dyes.

**Important.**
- Causal attribution of the compression (tone curve, stray light, bandwidth, dark signal) is mechanistic reasoning without a discriminating test; phrase as "consistent with". The discriminating test (raw vs processed output, same samples) exists in the authors' later work but is not in the letter.
- Pooled R² rises mostly because the absorbance scale is rescaled; with n = 3 dyes give per-dye RMSE (already in Table II) as the primary metric.
- Clipping negatives to zero is a post-processing step that can only reduce RMSE where readings go negative; its effect is not reported.

**Minor.** Warm-up (5 min) shorter than drift period (10 min) — mitigated by blank re-measurement; concentrations of validation dyes withheld (comparison is device vs reference on the same solution, so valid, but limits reuse).

**Overall.** Evidence supports: band positions within ~2–13 nm; absorbance compression that grows with A; a 3-coefficient correction reducing RMSE ~4× on three unseen dyes; flexible corrections overfitting. Evidence does not support: a firm ranking among 2–4-coefficient models; field readiness; generality beyond this unit, lamp and processed pipeline.
