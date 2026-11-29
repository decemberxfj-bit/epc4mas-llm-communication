#include "commInt.h"
#include "commEp.h"

struct CommQuery_TAG {
  CommContext context;
  bdd_ptr term, target, action, relation, enabled, pre, allpost;
};

static int comm_current_expression(node_ptr n, node_ptr context, int depth)
{
  node_ptr def;
  if (n == Nil) return 1;
  if (depth > 512) return 0;
  switch (node_get_type(n)) {
  case NUMBER: case TRUEEXP: case FALSEEXP: return 1;
  case ATOM: case DOT: case ARRAY:
    def = lookup_symbol_hash(eval_struct(n, context));
    if (def != Nil && node_get_type(def) == CONTEXT)
      return comm_current_expression(cdr(def), car(def), depth + 1);
    return 1;
  case CONTEXT:
    return comm_current_expression(cdr(n), car(n), depth + 1);
  case AND: case OR: case NOT: case XOR: case XNOR: case IFF: case IMPLIES:
  case EQUAL: case NOTEQUAL: case LT: case GT: case LE: case GE:
  case PLUS: case MINUS: case TIMES: case DIVIDE: case MOD: case UMINUS:
  case UNION: case SETIN: case CASE: case COLON: case CONS:
    return comm_current_expression(car(n), context, depth + 1) &&
           comm_current_expression(cdr(n), context, depth + 1);
  default: return 0; /* NEXT, CTL, LTL, knowledge and unsupported syntax */
  }
}

static int comm_boolean_add(add_ptr value)
{
  if (add_isleaf(value)) {
    node_ptr leaf = add_get_leaf(dd_manager, value);
    return leaf == zero_number || leaf == one_number;
  }
  return comm_boolean_add(add_then(dd_manager, value)) &&
         comm_boolean_add(add_else(dd_manager, value));
}

node_ptr Comm_ParseExpression(char *text)
{
  node_ptr parsed = Nil;
  char *args[2];
  args[0] = "compute_comm_pre";
  args[1] = text;
  if (Parser_ReadCmdFromString(2, args, "SIMPWFF ", ";\n", &parsed) != 0 ||
      parsed == Nil || node_get_type(parsed) != SIMPWFF) return Nil;
  parsed = car(parsed);
  if (node_get_type(parsed) == CONTEXT && car(parsed) == Nil) return cdr(parsed);
  return parsed;
}

bdd_ptr Comm_BooleanExpression(node_ptr expression)
{
  add_ptr value;
  bdd_ptr result;
  if (!comm_current_expression(expression, Nil, 0)) {
    fprintf(nusmv_stderr, "M1_ERROR CURRENT_STATE_EXPRESSION_REQUIRED\n");
    return NULL;
  }
  value = eval(expression, Nil);
  if (!comm_boolean_add(value)) {
    fprintf(nusmv_stderr, "M1_ERROR BOOLEAN_EXPRESSION_REQUIRED\n");
    add_free(dd_manager, value);
    return NULL;
  }
  result = add_to_bdd(dd_manager, value);
  add_free(dd_manager, value);
  if (!Comm_StateSupportOnly(result)) {
    fprintf(nusmv_stderr, "M1_ERROR CURRENT_STATE_SUPPORT_REQUIRED\n");
    bdd_free(dd_manager, result);
    return NULL;
  }
  return result;
}

static void comm_cleanup(struct CommQuery_TAG *q)
{
  if (q->term) bdd_free(dd_manager, q->term);
  if (q->target) bdd_free(dd_manager, q->target);
  if (q->action) bdd_free(dd_manager, q->action);
  if (q->relation) bdd_free(dd_manager, q->relation);
  if (q->enabled) bdd_free(dd_manager, q->enabled);
  if (q->pre) bdd_free(dd_manager, q->pre);
  if (q->allpost) bdd_free(dd_manager, q->allpost);
  Comm_DestroyContext(q->context);
  FREE(q);
}

static int comm_usage(void)
{
  fprintf(nusmv_stderr, "usage: compute_comm_pre -v state-label-var -a enum-value -t current-term -p current-target\n");
  return 1;
}

static int CommandComputeCommPre(int argc, char **argv)
{
  char *var = NULL, *action = NULL, *term = NULL, *target = NULL;
  int i, failed = 0, refs_before;
  node_ptr variable, literal, term_expr, target_expr, symbol, los;
  int found;
  struct CommQuery_TAG *q;
  if (!cmp_struct_get_build_model(cmps) || Img_CheckNoCone() == 0) {
    fprintf(nusmv_stderr, "M1_ERROR BUILD_MODEL_REQUIRED\n");
    return 1;
  }
  if (input_variables_bdd != NULL && !bdd_is_one(dd_manager, input_variables_bdd)) {
    fprintf(nusmv_stderr, "M1_ERROR IVAR_UNSUPPORTED\n");
    return 1;
  }
  for (i = 1; i < argc; i += 2) {
    if (i + 1 >= argc) return comm_usage();
    if (strcmp(argv[i], "-v") == 0 && var == NULL) var = argv[i+1];
    else if (strcmp(argv[i], "-a") == 0 && action == NULL) action = argv[i+1];
    else if (strcmp(argv[i], "-t") == 0 && term == NULL) term = argv[i+1];
    else if (strcmp(argv[i], "-p") == 0 && target == NULL) target = argv[i+1];
    else return comm_usage();
  }
  if (!var || !action || !term || !target) return comm_usage();
  q = ALLOC(struct CommQuery_TAG, 1);
  memset(q, 0, sizeof(*q));
  refs_before = dd_checkzeroref(dd_manager);
  CATCH {
    variable = Comm_ParseExpression(var);
    literal = Comm_ParseExpression(action);
    term_expr = Comm_ParseExpression(term);
    target_expr = Comm_ParseExpression(target);
    if (variable == Nil || literal == Nil || term_expr == Nil || target_expr == Nil) failed = 1;
    if (!failed && node_get_type(variable) != ATOM && node_get_type(variable) != DOT && node_get_type(variable) != ARRAY) failed = 1;
    if (!failed) {
      variable = eval_struct(variable, Nil);
      symbol = lookup_symbol_hash(variable);
      found = 0;
      for (los = state_variables; los != Nil; los = cdr(los)) if (car(los) == variable) found = 1;
      if (!found || symbol == Nil || node_get_type(symbol) != VAR) failed = 1;
      if (!failed) {
        if (node_get_type(literal) == ATOM) literal = find_atom(literal);
        found = 0;
        for (los = cdr(symbol); los != Nil; los = cdr(los)) if (car(los) == literal) found = 1;
        if (!found) {
          fprintf(nusmv_stderr, "M1_ERROR UNKNOWN_ACTION_VALUE\n");
          failed = 1;
        }
      }
    }
    if (!failed) {
      q->term = Comm_BooleanExpression(term_expr);
      q->target = Comm_BooleanExpression(target_expr);
      q->action = Comm_BooleanExpression(find_node(EQUAL, variable, literal));
      if (!q->term || !q->target || !q->action) failed = 1;
    }
    if (!failed) {
      q->context = Comm_CreateContext(Prop_MasterGetBddFsm(), q->term);
      if (!q->context) failed = 1;
    }
    if (!failed) {
      q->relation = Comm_BuildActionRelation(q->context, q->action);
      q->enabled = Comm_EnabledAction(q->context, q->relation);
      q->pre = Comm_PreAction(q->context, q->relation, q->target);
      q->allpost = Comm_AllPostAction(q->context, q->relation, q->target);
      if (!Comm_StateSupportOnly(q->enabled) || !Comm_StateSupportOnly(q->pre) || !Comm_StateSupportOnly(q->allpost)) {
        fprintf(nusmv_stderr, "M1_ERROR OUTPUT_SUPPORT\n");
        failed = 1;
      }
    }
    if (!failed) {
      fprintf(nusmv_stdout, "M1_BEGIN %s\nM1_TARGET %s\nM1_TERM %s\nM1_VARIABLE %s\n", action, target, term, var);
      fprintf(nusmv_stdout, "M1_MODE RAW_TRANSITIONS CLOSURE_PASS SUPPORT_PASS\n");
      Comm_DumpStateSet("DOMAIN", q->context->domain);
      Comm_DumpStateSet("Enabled", q->enabled);
      Comm_DumpStateSet("Pre", q->pre);
      Comm_DumpStateSet("AllPost", q->allpost);
    }
  }
  FAIL {
    failed = 1;
    fprintf(nusmv_stderr, "M1_ERROR PARSE_OR_EVALUATION\n");
  }
  comm_cleanup(q);
  if (failed) fprintf(nusmv_stderr, "M1_ERROR QUERY_REJECTED\n");
  else fprintf(nusmv_stdout, "M1_END refs_before=%d refs_after=%d\n", refs_before, dd_checkzeroref(dd_manager));
  return failed;
}

void Comm_Init(void)
{
  Cmd_CommandAdd("compute_comm_pre", CommandComputeCommPre, 0);
  CommEp_Init();
}

void Comm_End(void) { /* Contexts are local to each command, never cached. */ }
