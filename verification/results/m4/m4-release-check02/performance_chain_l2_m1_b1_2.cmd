read_model -i "<WORKSPACE_ROOT>/models/m4/chain_l2_m1_b1.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "teach_0,teach_1,repeat_0,repeat_1,repeat_2,stop" -b "t1:turn = t1_turn" -t Term -p Goal
print_bdd_stats
quit
