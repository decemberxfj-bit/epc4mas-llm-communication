read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_hidden.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_knowledge -g t1 -t Term -p "next(h)"
quit
