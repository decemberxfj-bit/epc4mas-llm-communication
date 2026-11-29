read_model -i "<WORKSPACE_ROOT>/models/m3/nondeterministic.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
export_comm_safe -v last_action -a "go,finish,stop" -b "t1:!Term" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m3/m3-release-check03/incomplete.smv"
quit
