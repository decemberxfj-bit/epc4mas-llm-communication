read_model -i "<WORKSPACE_ROOT>/models/m4/chain_l8_m5_b2.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "teach_0,teach_1,teach_2,teach_3,teach_4,teach_5,teach_6,teach_7,repeat_0,repeat_1,repeat_2,repeat_3,repeat_4,repeat_5,repeat_6,repeat_7,repeat_8,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal
export_comm_safe -v last_action -a "teach_0,teach_1,teach_2,teach_3,teach_4,teach_5,teach_6,teach_7,repeat_0,repeat_1,repeat_2,repeat_3,repeat_4,repeat_5,repeat_6,repeat_7,repeat_8,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m4/m4-release-check02/native/chain_l8_m5_b2_Monolithic.safe.smv"
quit
