read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
compute_comm_knowledge -t "Term" -p "FALSE" -g t1
compute_comm_ksafe -t "Term" -p "FALSE" -g t1 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "FALSE" -g t1 -v last_action -a "b"
compute_comm_knowledge -t "Term" -p "FALSE" -g t2
compute_comm_ksafe -t "Term" -p "FALSE" -g t2 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "FALSE" -g t2 -v last_action -a "b"
compute_comm_ucpre -t "Term" -p "FALSE" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
compute_comm_knowledge -t "Term" -p "TRUE" -g t1
compute_comm_ksafe -t "Term" -p "TRUE" -g t1 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "TRUE" -g t1 -v last_action -a "b"
compute_comm_knowledge -t "Term" -p "TRUE" -g t2
compute_comm_ksafe -t "Term" -p "TRUE" -g t2 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "TRUE" -g t2 -v last_action -a "b"
compute_comm_ucpre -t "Term" -p "TRUE" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
compute_comm_knowledge -t "Term" -p "Goal" -g t1
compute_comm_ksafe -t "Term" -p "Goal" -g t1 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "Goal" -g t1 -v last_action -a "b"
compute_comm_knowledge -t "Term" -p "Goal" -g t2
compute_comm_ksafe -t "Term" -p "Goal" -g t2 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "Goal" -g t2 -v last_action -a "b"
compute_comm_ucpre -t "Term" -p "Goal" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
compute_comm_knowledge -t "Term" -p "h" -g t1
compute_comm_ksafe -t "Term" -p "h" -g t1 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "h" -g t1 -v last_action -a "b"
compute_comm_knowledge -t "Term" -p "h" -g t2
compute_comm_ksafe -t "Term" -p "h" -g t2 -v last_action -a "a"
compute_comm_ksafe -t "Term" -p "h" -g t2 -v last_action -a "b"
compute_comm_ucpre -t "Term" -p "h" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
compute_comm_winning -t "Term" -p "Term & Goal" -v last_action -a "a,b" -b "t1:turn = t1_turn;t2:FALSE"
check_spec
quit
