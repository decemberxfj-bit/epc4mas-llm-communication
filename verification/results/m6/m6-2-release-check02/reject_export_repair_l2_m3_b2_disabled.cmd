read_model -i "<WORKSPACE_ROOT>/models/m6_2/repair_l2_m3_b2_disabled.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
export_comm_safe -v last_action -a "teach_0,teach_1,echo_0,echo_1,echo_2,inspect,pending_echo,repair,fix_0,fix_1,cert_echo,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/repair_l2_m3_b2_disabled_Monolithic.safe.smv"
quit
