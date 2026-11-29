read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_fair.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
export_comm_safe -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m3/m3-release-check03/knowledge_fair.rejected.smv"
quit
