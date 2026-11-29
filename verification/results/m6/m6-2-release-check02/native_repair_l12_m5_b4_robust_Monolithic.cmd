read_model -i "<WORKSPACE_ROOT>/models/m6_2/repair_l12_m5_b4_robust.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "teach_0,teach_1,teach_2,teach_3,teach_4,teach_5,teach_6,teach_7,teach_8,teach_9,teach_10,teach_11,echo_0,echo_1,echo_2,echo_3,echo_4,echo_5,echo_6,echo_7,echo_8,echo_9,echo_10,echo_11,echo_12,inspect,pending_echo,repair,fix_0,fix_1,fix_2,fix_3,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal
export_comm_safe -v last_action -a "teach_0,teach_1,teach_2,teach_3,teach_4,teach_5,teach_6,teach_7,teach_8,teach_9,teach_10,teach_11,echo_0,echo_1,echo_2,echo_3,echo_4,echo_5,echo_6,echo_7,echo_8,echo_9,echo_10,echo_11,echo_12,inspect,pending_echo,repair,fix_0,fix_1,fix_2,fix_3,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/repair_l12_m5_b4_robust_Monolithic.safe.smv"
quit
