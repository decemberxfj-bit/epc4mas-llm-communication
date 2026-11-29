read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_disabled.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal
check_comm_action -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal -c a
check_comm_action -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal -c b
quit
