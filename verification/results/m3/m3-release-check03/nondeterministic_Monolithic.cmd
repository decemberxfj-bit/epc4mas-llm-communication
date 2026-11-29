read_model -i "<WORKSPACE_ROOT>/models/m3/nondeterministic.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal
check_comm_action -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -c go
check_comm_action -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -c finish
check_comm_action -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -c stay
check_comm_action -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -c stop
export_comm_safe -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m3/m3-release-check03/nondeterministic_Monolithic.safe.smv"
quit
