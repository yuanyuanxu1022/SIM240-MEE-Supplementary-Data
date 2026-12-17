Supplementary Data S1 — full-precision CSV tables

Companion to:
Supplementary materials, "Directional conductance bias of the local cubic law in fixed-gap rectangular nanoimprint grooves"
Microelectronic Engineering manuscript revision.

This archive contains the CSV files referenced in the Supplementary Materials under tables/.
The files retain source precision and run identities; values rounded for display are marked
by their column headings and notes in the Supplementary PDF.

File list:
- Table_S1_run_inventory.csv
- Table_S2_refinement.csv
- Table_S3_periodic_checks.csv
- Table_S4_grid_archive.csv
- Table_S5_conditional_gci.csv
- Table_S6_added_gap_build_comparison.csv
- Table_S7_thin_gap_correction.csv
- Table_S8_control_evidence.csv
- Table_S9_mechanism_diagnostic.csv
- Table_S10_paired_width_conductance.csv
- Table_S11_common_multiplier.csv
- Table_S12_gradient_excess.csv
- Table_S13_gradient_residuals.csv
- Table_S14_fem_transverse_summary.csv
- Table_S15_fem_paired_metrics.csv
- Table_S16_fem_depth_sensitivity.csv
- Table_S17_doe_shares.csv
- Table_S18_doe_marginals.csv
- Table_S19_doe_grid.csv
- Table_S22_v2_main36_pointwise.csv
- cv_predictions_and_fits.csv
- openlb_reproducibility_52.csv
- recomputed_outlet9.csv
- v1_v2_c4_metrics.csv
- tables/archived_model_coefficients.csv: Archived fixed coefficients for V1 and V2 (Eq. 6, plus alternative objectives) and whole-map / leave-one-group-out fold coefficients for C4.
- tables/fem_three_grid_index.csv: Grid-level index of the 16 three-grid 2D FEM cases (14 across-groove, 2 along-groove across 16 distinct geometries, 0 bidirectional overlap; 4 newly added cases retain candidate-benchmark status pending formal reference qualification).

Field notes:
- In tables/archived_model_coefficients.csv, (model, scheme, fold, direction) uniquely identifies every archived parameter set; for C4 leave-one-gap-out (leave_h) and leave-one-depth-out (leave_d), fold equals the held-out level in nm (25, 50, 75, 100, 120, or 125), matching cv_predictions_and_fits.csv.
- In tables/Table_S15_fem_paired_metrics.csv, the generic percentage columns (openlb_vs_ref_percent, lc_vs_ref_percent, v2_vs_ref_percent) refer to across-groove conductances; along-groove conductances and provenance are stored in K_parallel_* columns.
