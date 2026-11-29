read_model -i "<WORKSPACE_ROOT>/results/m3/m3-release-check03/knowledge_informed_Monolithic.safe.smv.raw.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
check_trans
check_spec
quit
