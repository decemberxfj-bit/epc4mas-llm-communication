read_model -i "<WORKSPACE_ROOT>/models/m0/graph_communication.smv"
go
compute_reachable
check_trans
print_reachable_states -v
print_bdd_stats
quit
