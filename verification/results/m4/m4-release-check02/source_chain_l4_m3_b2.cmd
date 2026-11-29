read_model -i "<WORKSPACE_ROOT>/models/m4/chain_l4_m3_b2.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
