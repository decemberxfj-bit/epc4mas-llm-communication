read_model -i "<WORKSPACE_ROOT>/models/m1/unsupported_ivar.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_knowledge -g t1 -t Term -p TRUE
quit
