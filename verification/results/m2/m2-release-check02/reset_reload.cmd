read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_winning -t "Term" -p "Term & Goal" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
reset
read_model -i "<WORKSPACE_ROOT>/models/m0/graph_communication.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_winning -t "Term" -p "Term & Goal" -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn"
reset
read_model -i "<WORKSPACE_ROOT>/models/m2/graph_self_contained.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_winning -t "Term" -p "Term & Goal" -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_one_pass,verify_two_pass,verify_bad_fail,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn"
quit
