#ifndef MCTK_COMM_INT_H
#define MCTK_COMM_INT_H
#include <stdio.h>
#include <string.h>
#include "sm.h"
#include "util.h"
#include "utils.h"
#include "node.h"
#include "set.h"
#include "dd.h"
#include "rbc.h"
#include "grammar.h"
#include "parser.h"
#include "compile.h"
#include "img.h"
#include "opt.h"
#include "prop.h"
#include "mc.h"
#include "cmd.h"
#include "error.h"
#include "eckl.h"
#include "comm.h"
extern DdManager *dd_manager;
extern FILE *nusmv_stdout, *nusmv_stderr;
extern bdd_ptr state_variables_bdd, next_state_variables_bdd;
extern bdd_ptr input_variables_bdd, reachable_states_bdd;
extern node_ptr state_variables, input_variables, zero_number, one_number;
extern cmp_struct_ptr cmps;
extern options_ptr options;
struct CommContext_TAG {
  /* Owned references. Original FSM and global reachable cache are borrowed. */
  bdd_ptr domain, next_domain, legal_trans, live_trans;
};
#endif
