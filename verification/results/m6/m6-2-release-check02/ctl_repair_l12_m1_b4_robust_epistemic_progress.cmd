read_model -i "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/comparisons/repair_l12_m1_b4_robust_epistemic_progress.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
