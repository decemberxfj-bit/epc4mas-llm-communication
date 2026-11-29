read_model -i "<WORKSPACE_ROOT>/models/m3/epistemic_disabled.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal
check_comm_action -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal -c partial
check_comm_action -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal -c finish
check_comm_action -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal -c wait
check_comm_action -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal -c stop
export_comm_safe -v last_action -a "partial,finish,wait,stop" -b "t1:!Term" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m3/m3-release-check03/epistemic_disabled_Monolithic.safe.smv"
quit
