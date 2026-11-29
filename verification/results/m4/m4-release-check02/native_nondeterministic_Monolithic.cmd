read_model -i "<WORKSPACE_ROOT>/models/m3/nondeterministic.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal
export_comm_safe -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m4/m4-release-check02/native/nondeterministic_Monolithic.safe.smv"
quit
