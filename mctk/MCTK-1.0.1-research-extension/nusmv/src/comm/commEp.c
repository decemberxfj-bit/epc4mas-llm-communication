/* Fixed raw-domain epistemic predecessors. Existing checker semantics unchanged. */
#include "commInt.h"
#include "commEp.h"
extern bdd_ptr CTLK_eval_K_bool_formula(node_ptr, bdd_ptr, bdd_ptr);

bdd_ptr Comm_Know(CommContext c, node_ptr agent, bdd_ptr target)
{
  bdd_ptr bounded = bdd_and(dd_manager, c->domain, target);
  bdd_ptr result = CTLK_eval_K_bool_formula(agent, c->domain, bounded);
  bdd_free(dd_manager, bounded);
  return result;
}

bdd_ptr Comm_KSafe(CommContext c, node_ptr agent, bdd_ptr relation, bdd_ptr target)
{
  bdd_ptr all = Comm_AllPostAction(c, relation, target);
  bdd_ptr result = Comm_Know(c, agent, all);
  bdd_free(dd_manager, all);
  return result;
}

bdd_ptr Comm_UCPre(CommContext c, CommAgent *agents, int n, bdd_ptr *actions, int m, bdd_ptr target)
{
  int i,j;
  bdd_ptr result = bdd_zero(dd_manager);
  for(i=0;i<n;i++) for(j=0;j<m;j++) {
    bdd_ptr safe = Comm_KSafe(c,agents[i].name,actions[j],target);
    bdd_ptr own = bdd_and(dd_manager,safe,agents[i].turn);
    bdd_or_accumulate(dd_manager,&result,own);
    bdd_free(dd_manager,own); bdd_free(dd_manager,safe);
  }
  return result;
}

int Comm_ValidateTurns(CommContext c, CommAgent *agents, int n, bdd_ptr term)
{
  int i,j,ok=1;
  bdd_ptr live,nt=bdd_not(dd_manager,term),covered=bdd_zero(dd_manager);
  live=bdd_and(dd_manager,c->domain,nt); bdd_free(dd_manager,nt);
  for(i=0;i<n;i++) {
    bdd_ptr known=Comm_Know(c,agents[i].name,agents[i].turn);
    bdd_ptr known_term=Comm_Know(c,agents[i].name,term);
    bdd_ptr bounded_term=bdd_and(dd_manager,c->domain,term);
    if(known!=agents[i].turn || known_term!=bounded_term) ok=0;
    bdd_free(dd_manager,known); bdd_free(dd_manager,known_term); bdd_free(dd_manager,bounded_term);
    for(j=0;j<i;j++) {
      bdd_ptr overlap=bdd_and(dd_manager,agents[i].turn,agents[j].turn);
      if(!bdd_is_zero(dd_manager,overlap)) ok=0;
      bdd_free(dd_manager,overlap);
    }
    bdd_or_accumulate(dd_manager,&covered,agents[i].turn);
  }
  if(covered!=live) ok=0;
  bdd_free(dd_manager,live); bdd_free(dd_manager,covered);
  if(!ok) fprintf(nusmv_stderr,"M2_ERROR TURN_PARTITION_OR_OBSERVABILITY\n");
  return ok;
}

CommWinning *Comm_Winning(CommContext c, CommAgent *agents, int n, bdd_ptr *actions, int m, bdd_ptr seed)
{
  int i,j,k,capacity=8;
  CommWinning *w=ALLOC(CommWinning,1);
  w->layers=ALLOC(bdd_ptr,capacity); w->count=1; w->uniform=1;
  w->policy=ALLOC(bdd_ptr,n*m);
  for(i=0;i<n*m;i++) w->policy[i]=bdd_zero(dd_manager);
  w->layers[0]=bdd_and(dd_manager,c->domain,seed);
  while(1) {
    bdd_ptr pre=Comm_UCPre(c,agents,n,actions,m,w->layers[w->count-1]);
    bdd_ptr next=bdd_or(dd_manager,w->layers[w->count-1],pre);
    bdd_free(dd_manager,pre);
    if(next==w->layers[w->count-1]) { bdd_free(dd_manager,next); break; }
    if(w->count==capacity) { capacity*=2; w->layers=REALLOC(bdd_ptr,w->layers,capacity); }
    w->layers[w->count++]=next;
  }
  /* A class enters at a common layer, then uses one ordered shared action. */
  for(k=1;k<w->count;k++) {
    bdd_ptr not_old=bdd_not(dd_manager,w->layers[k-1]);
    bdd_ptr fresh=bdd_and(dd_manager,w->layers[k],not_old);
    bdd_free(dd_manager,not_old);
    for(i=0;i<n;i++) {
      bdd_ptr active=bdd_and(dd_manager,fresh,agents[i].turn);
      bdd_ptr known=Comm_Know(c,agents[i].name,active);
      bdd_ptr chosen=bdd_zero(dd_manager);
      if(known!=active) w->uniform=0;
      bdd_free(dd_manager,known);
      for(j=0;j<m;j++) {
        bdd_ptr safe=Comm_KSafe(c,agents[i].name,actions[j],w->layers[k-1]);
        bdd_ptr not_chosen=bdd_not(dd_manager,chosen);
        bdd_ptr select=bdd_and(dd_manager,safe,active);
        bdd_ptr same;
        bdd_and_accumulate(dd_manager,&select,not_chosen);
        same=Comm_Know(c,agents[i].name,select);
        if(same!=select) w->uniform=0;
        bdd_or_accumulate(dd_manager,&chosen,select);
        bdd_or_accumulate(dd_manager,&w->policy[i*m+j],select);
        bdd_free(dd_manager,same); bdd_free(dd_manager,select);
        bdd_free(dd_manager,not_chosen); bdd_free(dd_manager,safe);
      }
      if(chosen!=active) w->uniform=0;
      bdd_free(dd_manager,chosen); bdd_free(dd_manager,active);
    }
    bdd_free(dd_manager,fresh);
  }
  return w;
}

void Comm_FreeWinning(CommWinning *w,int n,int m)
{
  int i;
  if(!w) return;
  for(i=0;i<w->count;i++) bdd_free(dd_manager,w->layers[i]);
  for(i=0;i<n*m;i++) bdd_free(dd_manager,w->policy[i]);
  FREE(w->layers); FREE(w->policy); FREE(w);
}
