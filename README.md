# Directional conductance bias of the local cubic law in fixed-gap rectangular nanoimprint grooves

Public pre-submission data snapshot · 18 December 2026

## Start here

- [Supplementary Data S1](Supplementary_Data_S1.zip) is the unchanged manuscript attachment. It contains 26 CSV files and [the original data notes](README.txt).
- [Supplementary Methods](Supplementary_Methods.pdf) gives the equations, units, definitions, grid checks and limitations.
- [CSV inventory](inventory.csv) gives record counts and provenance for the 26 original files and five additional tables. Use the [tables directory](tables/) to inspect individual records.
- [Figures](Figures/) contains the submitted-format TIFFs for Figures 1–7 and S1–S4. Figure 1 is a schematic. Figure 3 shows rendered velocity slices.

## Finding the evidence

| Question | Files in tables/ |
|---|---|
| Which runs and checks were retained? | S1–S8, openlb_reproducibility_52, recomputed_outlet9 |
| What supports the grid comparisons and Figure 2? | S2, S4–S5, S20–S21 |
| What supports Figures 4–6? | S22 for the 18 geometries and 36 directions at 5 nm, S6 for the added gap, S15 for 19 FEM pairs |
| Where are the coefficients and validation results? | archived_model_coefficients, cv_predictions_and_fits, v1_v2_c4_metrics |
| Where are the gradient diagnostics in Figure 7? | S9–S13 |
| Which FEM comparisons and sensitivity checks were used? | S14–S19, fem_three_grid_index |

## Five additional CSVs outside the original ZIP

- S20 and S21 reproduce the displayed values in the supplementary PDF. The final across-groove row of S21 at (75,100) nm retains the historical 1.25 nm mass-check failure and is diagnostic only.
- FEM_38_directions lists along (P) and across (T) results. FEM_4_point_audit details the four additional candidate comparisons. The three-grid subset contains 16 directions. Candidate status remains unchanged.
- bound_check_46_points covers 36 main records, eight refinements and two added-gap records. Run `python3 tables/build_bound_check_46.py` from the repository root to regenerate this file from S1 and S6.

## Verification and scope

Run `sha256sum -c SHA256SUMS` from the repository root. The associated manuscript PDF has SHA-256 `3c37d03285a0cced27ba7f568c776886021fd909cf3183c0ab9677b578fc171c`.

The corresponding authors handle reasonable requests for simulation source code, solver setups and raw velocity fields. Historical OpenLB manifests lack some build metadata. This snapshot supports checks on saved values. Anonymous download and file checksums were verified on 18 December 2026. Full solver reproduction remains unverified.
