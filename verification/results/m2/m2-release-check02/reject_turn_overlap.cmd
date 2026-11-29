read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_hidden.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_winning -t "Term" -p "Term & Goal" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:turn = t1_turn"
quit
