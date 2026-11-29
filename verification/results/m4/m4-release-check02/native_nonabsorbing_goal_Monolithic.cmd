read_model -i "<WORKSPACE_ROOT>/models/m3/nonabsorbing_goal.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "advance,reopen" -b "t1:!Term" -t Term -p Goal
quit
