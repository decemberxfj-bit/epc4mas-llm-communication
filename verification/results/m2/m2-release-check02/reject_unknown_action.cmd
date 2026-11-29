read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_hidden.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_ksafe -t "Term" -p "TRUE" -g t1 -v last_action -a "ghost"
quit
