read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n2_m3_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "learn_0_m1,learn_1_m2,learn_1_m3,learn_0_m3,echo_m0,echo_m1,echo_m2,echo_m3,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
check_comm_action -v last_action -a "learn_0_m1,learn_1_m2,learn_1_m3,learn_0_m3,echo_m0,echo_m1,echo_m2,echo_m3,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c stop -s "phase = learning"
check_comm_action -v last_action -a "learn_0_m1,learn_1_m2,learn_1_m3,learn_0_m3,echo_m0,echo_m1,echo_m2,echo_m3,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c echo_m0 -s "phase = learning"
export_comm_safe -v last_action -a "learn_0_m1,learn_1_m2,learn_1_m3,learn_0_m3,echo_m0,echo_m1,echo_m2,echo_m3,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m6/m6-2-release-check02/native/curr_n2_m3_informed_Monolithic.safe.smv"
quit
