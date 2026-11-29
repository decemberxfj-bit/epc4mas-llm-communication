read_model -i "<WORKSPACE_ROOT>/models/m0/graph_communication.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
export_comm_safe -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal -o "<WORKSPACE_ROOT>/results/m4/m4-release-check02/native/graph_original_Monolithic.safe.smv"
quit
