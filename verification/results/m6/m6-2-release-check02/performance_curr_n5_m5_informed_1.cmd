read_model -i "<WORKSPACE_ROOT>/models/m6_2/curr_n5_m5_informed.smv"
flatten_hierarchy
encode_variables
build_model -m Monolithic
compute_reachable
show_safe_actions -v last_action -a "learn_0_m1,learn_1_m2,learn_2_m4,learn_3_m8,learn_4_m16,learn_1_m3,learn_2_m5,learn_3_m9,learn_4_m17,learn_0_m3,learn_2_m6,learn_3_m10,learn_4_m18,learn_2_m7,learn_3_m11,learn_4_m19,learn_0_m5,learn_1_m6,learn_3_m12,learn_4_m20,learn_1_m7,learn_3_m13,learn_4_m21,learn_0_m7,learn_3_m14,learn_4_m22,learn_3_m15,learn_4_m23,learn_0_m9,learn_1_m10,learn_2_m12,learn_4_m24,learn_1_m11,learn_2_m13,learn_4_m25,learn_0_m11,learn_2_m14,learn_4_m26,learn_2_m15,learn_4_m27,learn_0_m13,learn_1_m14,learn_4_m28,learn_1_m15,learn_4_m29,learn_0_m15,learn_4_m30,learn_4_m31,learn_0_m17,learn_1_m18,learn_2_m20,learn_3_m24,learn_1_m19,learn_2_m21,learn_3_m25,learn_0_m19,learn_2_m22,learn_3_m26,learn_2_m23,learn_3_m27,learn_0_m21,learn_1_m22,learn_3_m28,learn_1_m23,learn_3_m29,learn_0_m23,learn_3_m30,learn_3_m31,learn_0_m25,learn_1_m26,learn_2_m28,learn_1_m27,learn_2_m29,learn_0_m27,learn_2_m30,learn_2_m31,learn_0_m29,learn_1_m30,learn_1_m31,learn_0_m31,echo_m0,echo_m1,echo_m2,echo_m3,echo_m4,echo_m5,echo_m6,echo_m7,echo_m8,echo_m9,echo_m10,echo_m11,echo_m12,echo_m13,echo_m14,echo_m15,echo_m16,echo_m17,echo_m18,echo_m19,echo_m20,echo_m21,echo_m22,echo_m23,echo_m24,echo_m25,echo_m26,echo_m27,echo_m28,echo_m29,echo_m30,echo_m31,stop" -b "t1:turn = t1_turn;t2:turn = t2_turn;t3:turn = t3_turn;t4:turn = t4_turn;t5:turn = t5_turn" -t Term -p Goal
print_bdd_stats
quit
