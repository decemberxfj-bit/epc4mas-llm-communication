read_model -i "<WORKSPACE_ROOT>/models/m2/diagnostics/knowledge_informed_guarded.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_knowledge -t "Term" -p "h" -g t1
check_spec
quit
