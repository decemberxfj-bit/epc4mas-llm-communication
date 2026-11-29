read_model -i "<WORKSPACE_ROOT>/models/m1/branch_cases.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
compute_comm_pre -v last_action -a a -t "Term" -p "q = good"
reset
read_model -i "<WORKSPACE_ROOT>/models/m1/exhaustive.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
compute_comm_pre -v last_action -a a -t "Term" -p "TRUE"
reset
read_model -i "<WORKSPACE_ROOT>/models/m1/branch_cases.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
compute_comm_pre -v last_action -a b -t "Term" -p "TRUE"
quit
