read_model -i "<WORKSPACE_ROOT>/results/m4/m4-release-check02/comparisons/nondeterministic_epistemic_progress.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
