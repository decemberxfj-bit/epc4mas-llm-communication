read_model -i "<WORKSPACE_ROOT>/models/m1/branch_cases.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
compute_comm_pre -v last_action -a a -t "Term" -p "FALSE"
compute_comm_pre -v last_action -a a -t "Term" -p "TRUE"
compute_comm_pre -v last_action -a a -t "Term" -p "q = good"
compute_comm_pre -v last_action -a a -t "Term" -p "q = good | q = good_only"
compute_comm_pre -v last_action -a b -t "Term" -p "FALSE"
compute_comm_pre -v last_action -a b -t "Term" -p "TRUE"
compute_comm_pre -v last_action -a b -t "Term" -p "q = good"
compute_comm_pre -v last_action -a b -t "Term" -p "q = good | q = good_only"
compute_comm_pre -v last_action -a no_message -t "Term" -p "TRUE"
check_spec
compute_comm_pre -v last_action -a a -t "Term" -p "FALSE"
quit
