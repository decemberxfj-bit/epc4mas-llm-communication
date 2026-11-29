/* M1: raw, non-fair, action-conditioned predecessors; no knowledge/synthesis. */
#include "commInt.h"

int Comm_StateSupportOnly(bdd_ptr f)
{
  bdd_ptr support = bdd_support(dd_manager, f);
  bdd_ptr extra = bdd_cube_diff(dd_manager, support, state_variables_bdd);
  int ok = bdd_is_one(dd_manager, extra);
  bdd_free(dd_manager, support);
  bdd_free(dd_manager, extra);
  return ok;
}

CommContext Comm_CreateContext(Fsm_BddPtr fsm, bdd_ptr term)
{
  CommContext c;
  bdd_ptr inv, next_inv, raw, temp, not_next, outside, not_term;
  if (!Comm_StateSupportOnly(term)) return NULL;
  if (input_variables_bdd != NULL && !bdd_is_one(dd_manager, input_variables_bdd)) {
    fprintf(nusmv_stderr, "M1_ERROR IVAR_UNSUPPORTED\n");
    return NULL;
  }
  if (reachable_states_bdd == NULL) compute_reachable_states(fsm);
  c = ALLOC(struct CommContext_TAG, 1);
  memset(c, 0, sizeof(*c));
  inv = Compile_FsmBddGetInvar(fsm); /* borrowed */
  c->domain = bdd_and(dd_manager, reachable_states_bdd, inv);
  c->next_domain = bdd_shift_forward(dd_manager, c->domain);
  raw = Eckl_GetTrans(fsm); /* newly referenced monolithic copy */
  next_inv = bdd_shift_forward(dd_manager, inv);
  temp = bdd_and(dd_manager, raw, inv);
  c->legal_trans = bdd_and(dd_manager, temp, next_inv);
  bdd_free(dd_manager, temp);
  bdd_free(dd_manager, raw);
  bdd_free(dd_manager, next_inv);
  /* Check closure BEFORE intersecting the relation with R'. */
  not_next = bdd_not(dd_manager, c->next_domain);
  temp = bdd_and(dd_manager, c->legal_trans, c->domain);
  outside = bdd_and(dd_manager, temp, not_next);
  bdd_free(dd_manager, not_next);
  if (!bdd_is_zero(dd_manager, outside)) {
    fprintf(nusmv_stderr, "M1_ERROR REACHABLE_DOMAIN_NOT_CLOSED\n");
    bdd_free(dd_manager, temp);
    bdd_free(dd_manager, outside);
    Comm_DestroyContext(c);
    return NULL;
  }
  bdd_free(dd_manager, outside);
  not_term = bdd_not(dd_manager, term);
  c->live_trans = bdd_and(dd_manager, temp, not_term);
  bdd_and_accumulate(dd_manager, &c->live_trans, c->next_domain);
  bdd_free(dd_manager, not_term);
  bdd_free(dd_manager, temp);
  return c;
}

void Comm_DestroyContext(CommContext c)
{
  if (c == NULL) return;
  if (c->domain) bdd_free(dd_manager, c->domain);
  if (c->next_domain) bdd_free(dd_manager, c->next_domain);
  if (c->legal_trans) bdd_free(dd_manager, c->legal_trans);
  if (c->live_trans) bdd_free(dd_manager, c->live_trans);
  FREE(c);
}

bdd_ptr Comm_BuildActionRelation(CommContext c, bdd_ptr current_action)
{
  bdd_ptr next_action = bdd_shift_forward(dd_manager, current_action);
  bdd_ptr result = bdd_and(dd_manager, c->live_trans, next_action);
  bdd_free(dd_manager, next_action);
  return result;
}

bdd_ptr Comm_EnabledAction(CommContext c, bdd_ptr relation)
{
  return bdd_forsome(dd_manager, relation, next_state_variables_bdd);
}

bdd_ptr Comm_PreAction(CommContext c, bdd_ptr relation, bdd_ptr target)
{
  bdd_ptr bounded = bdd_and(dd_manager, c->domain, target);
  bdd_ptr next = bdd_shift_forward(dd_manager, bounded);
  bdd_ptr selected = bdd_and(dd_manager, relation, next);
  bdd_ptr result = bdd_forsome(dd_manager, selected, next_state_variables_bdd);
  bdd_free(dd_manager, bounded);
  bdd_free(dd_manager, next);
  bdd_free(dd_manager, selected);
  return result;
}

bdd_ptr Comm_AllPostAction(CommContext c, bdd_ptr relation, bdd_ptr target)
{
  bdd_ptr not_target = bdd_not(dd_manager, target);
  bdd_ptr bad_domain = bdd_and(dd_manager, c->domain, not_target);
  bdd_ptr bad = Comm_PreAction(c, relation, bad_domain);
  bdd_ptr not_bad = bdd_not(dd_manager, bad);
  bdd_ptr enabled = Comm_EnabledAction(c, relation);
  bdd_ptr result = bdd_and(dd_manager, enabled, not_bad);
  bdd_free(dd_manager, not_target);
  bdd_free(dd_manager, bad_domain);
  bdd_free(dd_manager, bad);
  bdd_free(dd_manager, not_bad);
  bdd_free(dd_manager, enabled);
  return result;
}

/* Scalar encodings can map several bit minterms to the same logical value.
 * Remove the entire logical valuation after printing one representative. */
static bdd_ptr comm_logical_state_cube(bdd_ptr state)
{
  node_ptr vars;
  add_ptr add_state = bdd_to_add(dd_manager, state);
  bdd_ptr cube = bdd_one(dd_manager);
  for (vars = state_variables; vars != Nil; vars = cdr(vars)) {
    node_ptr var = car(vars), value;
    add_ptr encoding = eval(var, Nil);
    add_ptr selected = add_if_then(dd_manager, add_state, encoding);
    add_ptr equality;
    bdd_ptr part;
    value = add_value(dd_manager, selected);
    equality = eval(find_node(EQUAL, var, value), Nil);
    part = add_to_bdd(dd_manager, equality);
    bdd_and_accumulate(dd_manager, &cube, part);
    bdd_free(dd_manager, part);
    add_free(dd_manager, equality);
    add_free(dd_manager, selected);
    add_free(dd_manager, encoding);
  }
  add_free(dd_manager, add_state);
  return cube;
}

void Comm_DumpStateSet(char *name, bdd_ptr set)
{
  bdd_ptr remaining = bdd_dup(set);
  int count = 0;
  fprintf(nusmv_stdout, "M1_SET %s\n", name);
  clear_print_hash();
  while (!bdd_is_zero(dd_manager, remaining)) {
    bdd_ptr state = bdd_pick_one_state(dd_manager, remaining);
    bdd_ptr logical = comm_logical_state_cube(state);
    bdd_ptr not_state = bdd_not(dd_manager, logical);
    bdd_ptr rest = bdd_and(dd_manager, remaining, not_state);
    fprintf(nusmv_stdout, "M1_STATE %d\n", ++count);
    print_state(state, state_variables, 0); /* complete logical assignments */
    bdd_free(dd_manager, not_state);
    bdd_free(dd_manager, logical);
    bdd_free(dd_manager, state);
    bdd_free(dd_manager, remaining);
    remaining = rest;
  }
  bdd_free(dd_manager, remaining);
  clear_print_hash();
  fprintf(nusmv_stdout, "M1_END_SET %s %d\n", name, count);
}
