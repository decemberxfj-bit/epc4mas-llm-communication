#include "commInt.h"
#include "commEp.h"
#include "commCert.h"
#include <stdlib.h>
extern StructModuleInstantiation *Eckl_lookup_ModInst(node_ptr);
extern node_ptr Comm_ParseExpression(char *);
extern bdd_ptr Comm_BooleanExpression(node_ptr);
#define CERT_LIMIT 64
static bdd_ptr cert_bool(char *text)
{
  node_ptr parsed=Comm_ParseExpression(text);
  if(parsed==Nil) return NULL;
  return Comm_BooleanExpression(parsed);
}

static node_ptr cert_agent(char *name)
{
  node_ptr agent=Comm_ParseExpression(name);
  if(agent==Nil || node_get_type(agent)!=ATOM || !Eckl_lookup_ModInst(eval_struct(agent,Nil))) {
    fprintf(nusmv_stderr,"M3_ERROR UNKNOWN_AGENT\n"); return Nil;
  }
  return find_atom(agent);
}

static bdd_ptr cert_action(CommContext c,char *var,char *label)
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
  if(!found) { fprintf(nusmv_stderr,"M3_ERROR UNKNOWN_ACTION_VALUE\n"); return NULL; }
  pred=Comm_BooleanExpression(find_node(EQUAL,variable,literal));
  if(!pred) return NULL;
  relation=Comm_BuildActionRelation(c,pred); bdd_free(dd_manager,pred); return relation;
}

typedef struct {
  CommContext c;CommCertificate *v;
  bdd_ptr term,goal,seed,selected,actions[CERT_LIMIT];
  CommAgent agents[CERT_LIMIT];
  char *action_names[CERT_LIMIT],*action_buffer,*binding_buffer;
  int n,m;
} CertQuery;
static void cert_free(CertQuery *q)
{
  int i;Comm_FreeCertificate(q->v,q->n,q->m);
  for(i=0;i<q->n;i++)if(q->agents[i].turn)bdd_free(dd_manager,q->agents[i].turn);
  for(i=0;i<q->m;i++)if(q->actions[i])bdd_free(dd_manager,q->actions[i]);
  if(q->term)bdd_free(dd_manager,q->term);if(q->goal)bdd_free(dd_manager,q->goal);
  if(q->seed)bdd_free(dd_manager,q->seed);if(q->selected)bdd_free(dd_manager,q->selected);
  if(q->action_buffer)FREE(q->action_buffer);if(q->binding_buffer)FREE(q->binding_buffer);
  Comm_DestroyContext(q->c);FREE(q);
}
static int cert_command(int argc,char **argv)
{
  char *var=NULL,*actions=NULL,*bindings=NULL,*term=NULL,*goal=NULL,*selected=NULL,*candidate=NULL,*path=NULL,*cursor,*token;
  int i,mode,failed=0,before,a=-1;CertQuery *q;
  mode=strcmp(argv[0],"show_safe_actions")==0?0:strcmp(argv[0],"check_comm_action")==0?1:2;
  if(!cmp_struct_get_build_model(cmps)||Img_CheckNoCone()==0){fprintf(nusmv_stderr,"M3_ERROR BUILD_MODEL_REQUIRED\n");return 1;}
  for(i=1;i<argc;i+=2) {
    if(i+1>=argc){failed=1;break;}
    if(!strcmp(argv[i],"-v")&&!var)var=argv[i+1];
    else if(!strcmp(argv[i],"-a")&&!actions)actions=argv[i+1];
    else if(!strcmp(argv[i],"-b")&&!bindings)bindings=argv[i+1];
    else if(!strcmp(argv[i],"-t")&&!term)term=argv[i+1];
    else if(!strcmp(argv[i],"-p")&&!goal)goal=argv[i+1];
    else if(!strcmp(argv[i],"-s")&&!selected)selected=argv[i+1];
    else if(!strcmp(argv[i],"-c")&&!candidate)candidate=argv[i+1];
    else if(!strcmp(argv[i],"-o")&&!path)path=argv[i+1];
    else {failed=1;break;}
  }
  if(failed||!var||!actions||!bindings||!term||!goal||(mode==1&&!candidate)||(mode!=1&&candidate)||(mode==2&&!path)||(mode!=2&&path)||(mode==2&&selected)) {
    fprintf(nusmv_stderr,"M3_ERROR USAGE: show_safe_actions/check_comm_action/export_comm_safe -v VAR -a CSV -b AGENT:TURN;... -t TERM -p GOAL; check adds -c ACTION [-s STATE]; export adds -o NEW_FILE\n");return 1;
  }
  q=ALLOC(CertQuery,1);memset(q,0,sizeof(*q));before=dd_checkzeroref(dd_manager);
  CATCH {
    q->term=cert_bool(term);q->goal=cert_bool(goal);
    if(!q->term||!q->goal)failed=1;
    if(!failed){q->c=Comm_CreateContext(Prop_MasterGetBddFsm(),q->term);if(!q->c)failed=1;}
    if(!failed) {
      bdd_ptr select=cert_bool(selected?selected:"TRUE");
      if(!select)failed=1;
      else{q->selected=bdd_and(dd_manager,q->c->domain,select);bdd_free(dd_manager,select);}
      if(!failed&&bdd_is_zero(dd_manager,q->selected)){fprintf(nusmv_stderr,"M3_ERROR EMPTY_SELECTION\n");failed=1;}
    }
    if(!failed) {
      q->action_buffer=util_strsav(actions);cursor=strtok(q->action_buffer,",");
      while(cursor&&!failed) {
        if(q->m==CERT_LIMIT){failed=1;break;}
        for(i=0;i<q->m;i++)if(!strcmp(cursor,q->action_names[i]))failed=1;
        q->action_names[q->m]=cursor;q->actions[q->m]=cert_action(q->c,var,cursor);
        if(!q->actions[q->m])failed=1;
        if(candidate&&!strcmp(cursor,candidate))a=q->m;
        q->m++;cursor=strtok(NULL,",");
      }
      if(!q->m||(mode==1&&a<0)){fprintf(nusmv_stderr,"M3_ERROR CANDIDATE_OR_ACTION_LIBRARY\n");failed=1;}
    }
    if(!failed) {
      q->binding_buffer=util_strsav(bindings);token=strtok(q->binding_buffer,";");
      while(token&&!failed) {
        char *colon=strchr(token,':');bdd_ptr predicate;
        if(!colon||q->n==CERT_LIMIT){failed=1;break;}
        *colon=0;q->agents[q->n].name=cert_agent(token);
        if(q->agents[q->n].name==Nil){failed=1;break;}
        for(i=0;i<q->n;i++)if(q->agents[i].name==q->agents[q->n].name)failed=1;
        predicate=cert_bool(colon+1);if(!predicate){failed=1;break;}
        q->agents[q->n].turn=bdd_and(dd_manager,q->c->domain,predicate);bdd_free(dd_manager,predicate);
        q->n++;token=strtok(NULL,";");
      }
      if(!q->n||!Comm_ValidateTurns(q->c,q->agents,q->n,q->term))failed=1;
    }
    if(!failed) {
      q->seed=bdd_and(dd_manager,q->term,q->goal);
      q->v=Comm_Certificate(q->c,q->agents,q->n,q->actions,q->m,q->seed);
      if(mode==1&&!q->v->local_valid){fprintf(nusmv_stderr,"M3_ERROR INVALID_LOCAL_CERTIFICATE\n");failed=1;}
    }
    if(!failed) {
      fprintf(nusmv_stdout,"M3_BEGIN %s\nM3_GOAL %s\nM3_TERM %s\nM3_ACTIONS %s\nM3_BINDINGS %s\nM3_DOMAIN FIXED_RAW_REACHABLE\nM3_LOCAL_VALID %s\nM3_INITIAL_COVERED %s\nM3_RANK_LAYERS %d\n",argv[0],goal,term,actions,bindings,q->v->local_valid?"TRUE":"FALSE",q->v->initial_covered?"TRUE":"FALSE",q->v->w->count);
      if(mode==1) {
        fprintf(nusmv_stdout,"M3_CANDIDATE %s\nM3_SELECTION %s\n",candidate,selected?selected:"TRUE");
        Comm_DumpStateSet("DOMAIN",q->c->domain);
        Comm_CheckAction(q->c,q->v,q->agents,q->n,q->actions,q->m,a,q->term,q->selected);
      }
      else {
        Comm_DumpCertificate(q->c,q->v,q->n,q->m);
        if(mode==0&&selected) {
          int j;char label[80];
          fprintf(nusmv_stdout,"M3_SELECTION %s\n",selected);Comm_DumpStateSet("SELECTED",q->selected);
          for(i=0;i<q->n;i++)for(j=0;j<q->m;j++) {
            bdd_ptr part=bdd_and(dd_manager,q->selected,q->v->safe[i*q->m+j]);
            sprintf(label,"SELECTED_SAFE_%d_%d",i,j);Comm_DumpStateSet(label,part);bdd_free(dd_manager,part);
          }
        }
        if(mode==2&&!Comm_ExportCertificate(q->c,q->v,q->actions,q->m,q->term,q->goal,path))failed=1;
      }
    }
  }
  FAIL{failed=1;fprintf(nusmv_stderr,"M3_ERROR PARSE_OR_EVALUATION\n");}
  cert_free(q);
  if(failed)fprintf(nusmv_stderr,"M3_ERROR QUERY_REJECTED\n");
  else fprintf(nusmv_stdout,"M3_END refs_before=%d refs_after=%d\n",before,dd_checkzeroref(dd_manager));
  return failed;
}
void CommCert_Init(void)
{
  Cmd_CommandAdd("show_safe_actions",cert_command,0);
  Cmd_CommandAdd("check_comm_action",cert_command,0);
  Cmd_CommandAdd("export_comm_safe",cert_command,0);
}

