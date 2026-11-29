read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n3_m5_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "learn_0_m1,learn_1_m2,learn_2_m4,learn_1_m3,learn_2_m5,learn_0_m3,learn_2_m6,learn_2_m7,learn_0_m5,learn_1_m6,learn_1_m7,learn_0_m7,echo_m0,echo_m1,echo_m2,echo_m3,echo_m4,echo_m5,echo_m6,echo_m7,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal
export_comm_safe -v last_action -a "learn_0_m1,learn_1_m2,learn_2_m4,learn_1_m3,learn_2_m5,learn_0_m3,learn_2_m6,learn_2_m7,learn_0_m5,learn_1_m6,learn_1_m7,learn_0_m7,echo_m0,echo_m1,echo_m2,echo_m3,echo_m4,echo_m5,echo_m6,echo_m7,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/curr_n3_m5_informed_Monolithic.safe.smv"
quit
