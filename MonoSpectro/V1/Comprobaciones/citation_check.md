# citation-check + citation-management — MonoSpectro V1

Route: reference-lookup tools (`verify_bibtex`, OpenAlex/arXiv) for existence; web search/page fetch for content. ACS pages (Grasse, Koohkan) and IEEE Xplore (Nandeshwar) blocked → content checked from abstracts/repository records only.

Orphans: none (14 keys cited, all in .bib). The .bib holds 46 entries, 32 never cited (fine for BibTeX; not shipped in the reference list).

| Key | Where used | Real | Supported | Note / fix |
|---|---|---|---|---|
| part_oil_2021 | I ¶1 | verified (doi) | **partial** | Paper deploys fluorometric oil sensors on a FerryBox and a moored buoy; it does not say lab instruments are ruled out. Re-attach to "unattended platforms such as FerryBoxes and moored buoys rely on dedicated in situ sensors" |
| pereira_lowcost_2019 | I ¶1 | verified | partial | It is an LED + smartphone ambient-light-sensor photometer, not a grating spectrophotometer. Describe it as such |
| grasse_teaching_2016 | I ¶1, ¶2 | verified (online 2015, issue 2016; keep 2016) | supported (abstract-only: Beer–Lambert teaching with dyes) | — |
| nandeshwar_portable_2023 | I ¶1 | verified | partial (abstract-only) | Title supports "urea in milk"; "spiked food samples" unverified → say "urea in milk" |
| koohkan_fabrication_2020 | I ¶2; IV | verified | partial (abstract-only) | Calibrates and measures the same dyes (MB, MG, RhB) and checks against a bench-top spectrophotometer → "the same dyes", not "the same solutions". Note: two of its dyes are our validation dyes |
| downs_perspectives_2021 | I ¶2 | verified | supported (data-quality/comparability theme; abstract-only) | — |
| workman_review_2018 | I ¶2–3; III; Table II | verified (online 2017, issue 2018; keep 2018) | unverified (paywalled) | Standard review of transfer incl. slope/bias; "tens of transfer standards" also add Feudale 2002 / Fearn 2001 (reviews, verified) |
| wang_multivariate_1991 | I ¶2; III | verified | supported (DS/PDS introduced there; title + known content: recognised, abstract-only) | — |
| riverarivera_lowcost_nodate | I ¶3; III | verified (arXiv 2610.09180, 2026-10-06) | **unverified** | Abstract does not mention multi-coefficient expansions; author (Alex) to confirm the section that shows them. Added arXiv DOI |
| gaigalas_procedures_2009 | II | verified | supported (emission-line wavelength calibration) | — |
| burggraaff_standardized_2019 | III | verified | supported (JPEG tone curve vs RAW linearity) | — |
| zong_simple_2006 | III; V | verified | supported for stray light; partial for "baffles/order-sorting filter" | Add Zonios 2010 (compact CCD spectrophotometer stray light) |
| galli_modeling_2001 | III | verified | supported (polychromatic Beer–Lambert deviations) | — |
| savitzky_smoothing_1964 | III | verified | supported | — |

Additions (all verified by DOI in this session): feng_opensource_2021, laganovska_portable_2020, chng_building_2021, wilkes_lowcost_2017, fearn_standardisation_2001, feudale_transfer_2002, bouveresse_improvement_1996, zonios_noise_2010, mcgonigle_smartphone_2018 (Sensors 18(1):223), kovarik_review_2020 (J. Chem. Educ. 97(8):2185–2195). Reason: IEEE Sensors Letters asks for at least one column of references (current list fills ~0.6 column), and the state of the art lacked camera/Raspberry Pi spectrophotometers and transfer reviews.
