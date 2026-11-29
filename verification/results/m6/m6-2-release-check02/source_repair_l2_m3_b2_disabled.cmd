read_model -i "<WORKSPACE_ROOT>/models/m6_2/repair_l2_m3_b2_disabled.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
