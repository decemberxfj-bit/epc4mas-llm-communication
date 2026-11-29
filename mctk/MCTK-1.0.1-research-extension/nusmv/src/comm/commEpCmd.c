#include "commInt.h"
#include "commEp.h"
#include <stdlib.h>
extern StructModuleInstantiation *Eckl_lookup_ModInst(node_ptr);
extern node_ptr Comm_ParseExpression(char *);
extern bdd_ptr Comm_BooleanExpression(node_ptr);
#define COMM_EP_LIMIT 64
typedef struct {
  CommContext c;
  bdd_ptr term,target,result,all,relations[COMM_EP_LIMIT];
  CommAgent agents[COMM_EP_LIMIT];
  char *action_names[COMM_EP_LIMIT], *bindings, *action_buffer;
  int n,m;
  CommWinning *winning;
} EpQuery;

static bdd_ptr ep_bool(char *text)
{
  node_ptr parsed=Comm_ParseExpression(text);
  if(parsed==Nil) return NULL;
  return Comm_BooleanExpression(parsed);
}

static node_ptr ep_agent(char *name)
{
  node_ptr agent=Comm_ParseExpression(name);
  if(agent==Nil || node_get_type(agent)!=ATOM || !Eckl_lookup_ModInst(eval_struct(agent,Nil))) {
    fprintf(nusmv_stderr,"M2_ERROR UNKNOWN_AGENT\n"); return Nil;
  }
  return find_atom(agent);
}

static bdd_ptr ep_action(CommContext c,char *var,char *label)
{
  node_ptr variable=Comm_ParseExpression(var),literal=Comm_ParseExpression(label),symbol,los;
  bdd_ptr pred,relation;
  int found=0;
  if(variable==Nil || literal==Nil) return NULL;
  if(node_get_type(variable)!=ATOM && node_get_type(variable)!=DOT && node_get_type(variable)!=ARRAY) return NULL;
  variable=eval_struct(variable,Nil); symbol=lookup_symbol_hash(variable);
  for(los=state_variables;los!=Nil;los=cdr(los)) if(car(los)==variable) found=1;
  if(!found || symbol==Nil || node_get_type(symbol)!=VAR) return NULL;
  if(node_get_type(literal)==ATOM) literal=find_atom(literal);
  found=0;
  for(los=cdr(symbol);los!=Nil;los=cdr(los)) if(car(los)==literal) found=1;
  if(!found) { fprintf(nusmv_stderr,"M2_ERROR UNKNOWN_ACTION_VALUE\n"); return NULL; }
  pred=Comm_BooleanExpression(find_node(EQUAL,variable,literal));
  if(!pred) return NULL;
  relation=Comm_BuildActionRelation(c,pred); bdd_free(dd_manager,pred); return relation;
}

static void ep_free(EpQuery *q)
{
  int i;
  Comm_FreeWinning(q->winning,q->n,q->m);
  for(i=0;i<q->n;i++) if(q->agents[i].turn) bdd_free(dd_manager,q->agents[i].turn);
  for(i=0;i<q->m;i++) if(q->relations[i]) bdd_free(dd_manager,q->relations[i]);
  if(q->term) bdd_free(dd_manager,q->term);
  if(q->target) bdd_free(dd_manager,q->target);
  if(q->result) bdd_free(dd_manager,q->result);
  if(q->all) bdd_free(dd_manager,q->all);
  if(q->bindings) FREE(q->bindings);
  if(q->action_buffer) FREE(q->action_buffer);
  Comm_DestroyContext(q->c); FREE(q);
}

static int ep_command(int argc,char **argv)
{
  char *var=NULL,*actions=NULL,*term=NULL,*target=NULL,*agent=NULL,*bindings=NULL;
  char *token,*cursor;
  int i,j,failed=0,refs_before,mode;
  EpQuery *q;
  if(!cmp_struct_get_build_model(cmps) || Img_CheckNoCone()==0) {
    fprintf(nusmv_stderr,"M2_ERROR BUILD_MODEL_REQUIRED\n");return 1;
  }
  mode=strcmp(argv[0],"compute_comm_knowledge")==0?0:
       strcmp(argv[0],"compute_comm_ksafe")==0?1:strcmp(argv[0],"compute_comm_ucpre")==0?2:3;
  for(i=1;i<argc;i+=2) {
    if(i+1>=argc) { failed=1;break; }
    if(strcmp(argv[i],"-v")==0 && !var) var=argv[i+1];
    else if(strcmp(argv[i],"-a")==0 && !actions) actions=argv[i+1];
    else if(strcmp(argv[i],"-t")==0 && !term) term=argv[i+1];
    else if(strcmp(argv[i],"-p")==0 && !target) target=argv[i+1];
    else if(strcmp(argv[i],"-g")==0 && !agent) agent=argv[i+1];
    else if(strcmp(argv[i],"-b")==0 && !bindings) bindings=argv[i+1];
    else { failed=1;break; }
  }
  if(failed || !term || !target || (mode<2 && (!agent || bindings)) ||
     (mode==0 && (var || actions)) || (mode>0 && (!var || !actions)) || (mode>1 && (!bindings || agent))) {
    fprintf(nusmv_stderr,"M2_ERROR USAGE: knowledge -g AGENT -t TERM -p TARGET; ksafe adds -v VAR -a ACTION; ucpre/winning use -b AGENT:TURN;... -v VAR -a CSV -t TERM -p TARGET\n");return 1;
  }
  q=ALLOC(EpQuery,1);memset(q,0,sizeof(*q));refs_before=dd_checkzeroref(dd_manager);
  CATCH {
    q->term=ep_bool(term);
    q->target=ep_bool(target);
    if(!q->term || !q->target) failed=1;
    if(!failed) { q->c=Comm_CreateContext(Prop_MasterGetBddFsm(),q->term); if(!q->c) failed=1; }
    if(!failed && mode<2) {
      q->agents[0].name=ep_agent(agent); q->n=1;
      if(q->agents[0].name==Nil) failed=1;
    }
    if(!failed && mode>0) {
      q->action_buffer=util_strsav(actions);
      cursor=strtok(q->action_buffer,",");
      while(cursor && !failed) {
        if(q->m==COMM_EP_LIMIT) { failed=1;break; }
        for(i=0;i<q->m;i++) if(strcmp(cursor,q->action_names[i])==0) failed=1;
        q->action_names[q->m]=cursor;
        q->relations[q->m]=ep_action(q->c,var,cursor);
        if(!q->relations[q->m]) failed=1;
        q->m++; cursor=strtok(NULL,",");
      }
      if(!q->m || (mode==1 && q->m!=1)) failed=1;
    }
    if(!failed && mode>1) {
      q->bindings=util_strsav(bindings);token=strtok(q->bindings,";");
      while(token && !failed) {
        char *colon=strchr(token,':');
        bdd_ptr predicate;
        if(!colon || q->n==COMM_EP_LIMIT) { failed=1;break; }
        *colon=0;q->agents[q->n].name=ep_agent(token);
        if(q->agents[q->n].name==Nil) { failed=1;break; }
        for(i=0;i<q->n;i++) if(q->agents[i].name==q->agents[q->n].name) failed=1;
        predicate=ep_bool(colon+1);
        if(!predicate) { failed=1;break; }
        q->agents[q->n].turn=bdd_and(dd_manager,q->c->domain,predicate);
        bdd_free(dd_manager,predicate);q->n++;token=strtok(NULL,";");
      }
      if(!q->n || !Comm_ValidateTurns(q->c,q->agents,q->n,q->term)) failed=1;
    }
    if(!failed) {
      if(mode==0) q->result=Comm_Know(q->c,q->agents[0].name,q->target);
      else if(mode==1) {
        q->all=Comm_AllPostAction(q->c,q->relations[0],q->target);
        q->result=Comm_KSafe(q->c,q->agents[0].name,q->relations[0],q->target);
      }
      else if(mode==2) q->result=Comm_UCPre(q->c,q->agents,q->n,q->relations,q->m,q->target);
      else {
        bdd_ptr nt=bdd_not(dd_manager,q->term),live_seed=bdd_and(dd_manager,q->target,nt);
        bdd_and_accumulate(dd_manager,&live_seed,q->c->domain);
        if(!bdd_is_zero(dd_manager,live_seed)) { failed=1;fprintf(nusmv_stderr,"M2_ERROR SUCCESS_MUST_BE_TERMINAL\n"); }
        bdd_free(dd_manager,live_seed);bdd_free(dd_manager,nt);
        if(!failed) q->winning=Comm_Winning(q->c,q->agents,q->n,q->relations,q->m,q->target);
      }
      if(q->result && !Comm_StateSupportOnly(q->result)) failed=1;
    }
    if(!failed) {
      fprintf(nusmv_stdout,"M2_BEGIN %s\nM2_TARGET %s\nM2_TERM %s\nM2_DOMAIN FIXED_RAW_REACHABLE\n",argv[0],target,term);
      if(agent) fprintf(nusmv_stdout,"M2_AGENT %s\n",agent);
      if(actions) fprintf(nusmv_stdout,"M2_ACTIONS %s\n",actions);
      if(bindings) fprintf(nusmv_stdout,"M2_BINDINGS %s\n",bindings);
      Comm_DumpStateSet("DOMAIN",q->c->domain);
      if(mode==1) Comm_DumpStateSet("AllPost",q->all);
      if(mode<3) Comm_DumpStateSet(mode==0?"Knowledge":mode==1?"KSafe":"UCPre",q->result);
      else {
        char label[100];bdd_ptr initial,not_w,outside;
        for(i=0;i<q->winning->count;i++) { sprintf(label,"LAYER_%d",i);Comm_DumpStateSet(label,q->winning->layers[i]); }
        Comm_DumpStateSet("Winning",q->winning->layers[q->winning->count-1]);
        for(i=0;i<q->n;i++) for(j=0;j<q->m;j++) { sprintf(label,"POLICY_%d_%d",i,j);Comm_DumpStateSet(label,q->winning->policy[i*q->m+j]); }
        initial=bdd_and(dd_manager,Compile_FsmBddGetInit(Prop_MasterGetBddFsm()),q->c->domain);
        not_w=bdd_not(dd_manager,q->winning->layers[q->winning->count-1]);
        outside=bdd_and(dd_manager,initial,not_w);
        fprintf(nusmv_stdout,"M2_INITIAL_ALL_WINNING %s\nM2_POLICY_UNIFORM %s\nM2_LAYERS %d\n",bdd_is_zero(dd_manager,outside)?"TRUE":"FALSE",q->winning->uniform?"TRUE":"FALSE",q->winning->count);
        bdd_free(dd_manager,outside);bdd_free(dd_manager,not_w);bdd_free(dd_manager,initial);
      }
    }
  }
  FAIL { failed=1;fprintf(nusmv_stderr,"M2_ERROR PARSE_OR_EVALUATION\n"); }
  ep_free(q);
  if(failed) fprintf(nusmv_stderr,"M2_ERROR QUERY_REJECTED\n");
  else fprintf(nusmv_stdout,"M2_END refs_before=%d refs_after=%d\n",refs_before,dd_checkzeroref(dd_manager));
  return failed;
}

extern void CommCert_Init(void);

void CommEp_Init(void)
{
  Cmd_CommandAdd("compute_comm_knowledge",ep_command,0);
  Cmd_CommandAdd("compute_comm_ksafe",ep_command,0);
  Cmd_CommandAdd("compute_comm_ucpre",ep_command,0);
  Cmd_CommandAdd("compute_comm_winning",ep_command,0);
  CommCert_Init();
}
