read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n4_m3_aliased.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
export_comm_safe -v last_action -a "learn_0,learn_1,learn_2,learn_3,echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/curr_n4_m3_aliased_Monolithic.safe.smv"
quit
