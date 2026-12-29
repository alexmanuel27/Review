# paper-critique — MonoSpectro V1 (working notes)

Given: full LaTeX source (EN, ES), bib, figures, compiled PDF. Not given: raw spectra, analysis scripts (reanalysis_clean.py), Hg calibration data — so no figure can be recomputed beyond internal arithmetic.

## 1. How it reads
A €166 camera spectrophotometer reproduces band positions/shapes of a lab instrument but compresses absorbance; a 3-coefficient, physically motivated correction fitted on 9 food colourings brings it onto the reference scale on 3 unseen dyes (RMSE 0.32→0.07, R² 0.17→0.96), and beats both simpler and much richer corrections. The memorable, under-sold finding is the last one: more coefficients transfer worse (722-coefficient per-wavelength fit is worst). Title ("Portable Spectrophotometry Using a Monochrome Camera") promises an instrument paper, not this result.

## 2. Claims against evidence
| Claim | Where | Evidence | Verdict | Fix |
|---|---|---|---|---|
| Uncorrected readings reproduce band positions and shapes | Abstract; V; Concl. | Fig. 4; shifts −6/−2/−13 nm | partly | CR −13 nm ≈ one FWHM; no wavelength accuracy in Table I although Hg test done. Say "positions within 2–13 nm"; report Hg residuals |
| 3 coefficients: RMSE 0.32→0.07, R² 0.17→0.96 | Abstract; V; Concl. | Table II, Fig. 4 | partly (n = 3 dyes, no spread) | Say "three dyes" (already) and give per-dye range 0.05–0.11 |
| Eq. 2 lowest error; every richer correction worse | V | Table II | overstated | Linear-only 0.081 and linear gain+offset 0.082 vs 0.072 on 3 dyes; CR better without A² (0.096 vs 0.108); A² added after scoring. Weaker: "corrections with 1–4 coefficients reach 0.07–0.10; those with 6 or more do worse, and the per-wavelength fit worst" |
| Compression due to tone curve + stray light/bandwidth/dark | III; V | refs, Fig. 3b | partly (not tested) | "consistent with"; raw-output reading is the direct test |
| Drift ≤ 0.007 in 30 min; RSD 0.4–0.7 % | II, Table I | text | partly | 5-min warm-up < 10-min drift period: say blank re-measured before each sample limits it |
| "promising basis for field measurements" | Abstract; Concl. | none | unsupported as result | keep as outlook; state lab-only |
| "Many validations fit and evaluate on the same solutions" | I | [3],[5] | to verify (citation-check) | — |

## 3. Major issues (ranked)
1. **Self-inflicted compression (Sec. III, V last ¶).** The letter attributes the low-absorbance compression to the tone curve of the processed 8-bit output and lists "read the raw 10-bit output with dark subtraction" as the most direct improvement. A referee will ask why the correction is needed at all. Fix: frame the contribution for the many camera instruments that only expose processed output (webcams, most smartphone apps), and say what raw reading changes; or add the raw result (author data).
2. **Model ranking on three dyes (Table II, V ¶2).** Differences 0.072 / 0.081 / 0.082 are smaller than dye-to-dye spread (0.046–0.108); A² chosen after validation (declared). Fix: claim the robust result (few > many) and present Eq. 2 as the best of the low-dimensional family; optionally leave-one-dye-out spread.
3. **Wavelength axis not quantified (Sec. II, Table I).** Hg test announced "for the wavelength axis" but no accuracy reported; CR maximum −13/−9 nm. Fix: add "Wavelength accuracy" row (author data).
4. **Section order.** Correction (III) uses the calibration samples and validation dyes before IV describes them. Fix: Instrument → Samples and measurements → Correction → Results.
5. **Format.** References fill ~0.6 column (journal: ≥ one column); IEEEtran stand-in, not IEEE_lsens; no AI disclosure (IEEE requires in Acknowledgments).

## 4. Minor
- Statistic for "2.1 times … 4.9 times" (III) not named; V uses "median".
- Table I "Repeatability" is with cuvette reinsertion: label it.
- Funding line ungrammatical ("within In situ monitoring…"); stray space in e-mail.
- Clipping negatives to zero: effect on RMSE not given.
- First intro sentence cites an oil-spill fluorometer paper for a claim about lab spectrophotometers.

## 5. Reviewer questions
1. Why not read the raw sensor output? How much of the correction remains then?
2. Are the differences between Eq. 2 and the 2–4-coefficient models meaningful with three dyes?
3. What is the wavelength accuracy?
4. How stable are g0, g1, h across days, lamps, units?
5. Will you share the spectra?

## 6. What is strong
Held-out chemistry (food colourings → three synthetic dyes); a transparent comparison ladder from 0 to 722 coefficients in which the physically motivated 3-coefficient model wins and the richest loses; honest declaration that A² was added after validation; cheap, reproducible hardware.

## 7. Three changes
1. Retitle/reframe around "few physically motivated coefficients transfer; many do not" (and processed-output cameras).
2. Rebalance the ranking claim to what three dyes support.
3. Fix order and format (≥ 1 column of refs, IEEE_lsens, AI disclosure).
