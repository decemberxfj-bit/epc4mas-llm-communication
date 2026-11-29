read_model -i "<WORKSPACE_ROOT>/models/m4/chain_l2_m1_b1.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
