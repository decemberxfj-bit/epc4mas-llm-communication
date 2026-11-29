read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE" -t Term -p Goal
reset
read_model -i "<WORKSPACE_ROOT>/models/m0/graph_communication.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "explain_cycle,ask_cycle,propose_one,propose_two,propose_bad,verify_candidate,repeat_message,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn" -t Term -p Goal
reset
read_model -i "<WORKSPACE_ROOT>/models/m3/nondeterministic.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "go,finish,stay,stop" -b "t1:!Term" -t Term -p Goal
quit
