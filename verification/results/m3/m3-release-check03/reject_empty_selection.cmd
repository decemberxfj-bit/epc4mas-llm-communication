read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_comm_action -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal -c a -s "FALSE"
quit
