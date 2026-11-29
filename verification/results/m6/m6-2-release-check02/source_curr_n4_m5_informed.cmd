read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n4_m5_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
