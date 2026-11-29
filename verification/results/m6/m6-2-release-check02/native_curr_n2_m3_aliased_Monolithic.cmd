read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n2_m3_aliased.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "learn_0,learn_1,echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
check_comm_action -v last_action -a "learn_0,learn_1,echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c stop -s "phase = learning"
check_comm_action -v last_action -a "learn_0,learn_1,echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c echo -s "phase = learning"
quit
