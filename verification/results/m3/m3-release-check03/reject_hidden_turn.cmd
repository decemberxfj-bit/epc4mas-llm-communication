read_model -i "<WORKSPACE_ROOT>/models/m2/knowledge_hidden.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "a,b" -b "t1:!Term & h;t2:!Term & !h" -t Term -p Goal
quit
