read_model -i "<WORKSPACE_ROOT>/models/m6_2/repair_l2_m3_b2_robust.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
check_comm_action -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c repair -s "phase = pending"
check_comm_action -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c fix_0 -s "phase = pending"
check_comm_action -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c pending_echo -s "phase = pending"
export_comm_safe -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/repair_l2_m3_b2_robust_Monolithic.safe.smv"
quit
