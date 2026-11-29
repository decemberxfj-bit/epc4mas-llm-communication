read_model -i "<WORKSPACE_ROOT>/models/m2/graph_self_contained.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c explain_cycle
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c ask_cycle
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_one
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_two
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_bad
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c verify_one_pass
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c verify_two_pass
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c verify_bad_fail
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c repeat_message
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c stop
show_safe_actions -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -s "last_action = explain_cycle & turn = t2_turn"
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c stop -s "last_action = explain_cycle & turn = t2_turn"
export_comm_safe -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m3/m3-release-check03/graph_self_contained_Monolithic.safe.smv"
quit
