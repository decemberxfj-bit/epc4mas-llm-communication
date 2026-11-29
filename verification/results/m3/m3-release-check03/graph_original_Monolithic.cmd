read_model -i "<WORKSPACE_ROOT>/models/m0/graph_communication.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c explain_cycle
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c ask_cycle
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_one
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_two
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c propose_bad
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c verify_candidate
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c repeat_message
check_comm_action -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -c stop
quit
