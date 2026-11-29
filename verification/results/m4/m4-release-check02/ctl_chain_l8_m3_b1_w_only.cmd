read_model -i "<WORKSPACE_ROOT>/results/m4/m4-release-check02/comparisons/chain_l8_m3_b1_w_only.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
