read_model -i "<WORKSPACE_ROOT>/models/m1/branch_cases.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
compute_comm_pre -v last_action -a unknown_action_value -t "Term" -p "TRUE"
quit
