read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n2_m3_aliased.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_pre -v last_action -a stop -t Term -p "Term & Goal"
quit
