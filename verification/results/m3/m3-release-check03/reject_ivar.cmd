read_model -i "<WORKSPACE_ROOT>/models/m1/unsupported_ivar.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p TRUE
quit
