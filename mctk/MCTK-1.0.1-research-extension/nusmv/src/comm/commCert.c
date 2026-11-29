/* M3: all observation-uniform, rank-decreasing actions and explicit CTL export. */
#include "commInt.h"
#include "commEp.h"
#include "commCert.h"

static int cc_subset(bdd_ptr a,bdd_ptr b)
{
  bdd_ptr nb=bdd_not(dd_manager,b),bad=bdd_and(dd_manager,a,nb);
  int ok=bdd_is_zero(dd_manager,bad);
  bdd_free(dd_manager,nb);bdd_free(dd_manager,bad);return ok;
}
static int cc_hit(bdd_ptr a,bdd_ptr b)
{
  bdd_ptr both=bdd_and(dd_manager,a,b);int hit=!bdd_is_zero(dd_manager,both);
  bdd_free(dd_manager,both);return hit;
}
static bdd_ptr cc_fresh(CommWinning *w,int k)
{
  bdd_ptr prev=bdd_not(dd_manager,w->layers[k-1]);
  bdd_ptr fresh=bdd_and(dd_manager,w->layers[k],prev);bdd_free(dd_manager,prev);return fresh;
}

CommCertificate *Comm_Certificate(CommContext c,CommAgent *agents,int n,bdd_ptr *actions,int m,bdd_ptr seed)
{
  int i,j,k;
  bdd_ptr covered=bdd_zero(dd_manager),live,ns,terminal_rel,enabled,closed;
  CommCertificate *v=ALLOC(CommCertificate,1);memset(v,0,sizeof(*v));
  v->w=Comm_Winning(c,agents,n,actions,m,seed);
  v->safe=ALLOC(bdd_ptr,n*m);v->safe_trans=bdd_zero(dd_manager);
  v->local_valid=v->w->uniform;
  for(i=0;i<n*m;i++) v->safe[i]=bdd_zero(dd_manager);
  for(k=1;k<v->w->count;k++) {
    bdd_ptr fresh=cc_fresh(v->w,k);
    for(i=0;i<n;i++) for(j=0;j<m;j++) {
      bdd_ptr ks=Comm_KSafe(c,agents[i].name,actions[j],v->w->layers[k-1]);
      bdd_ptr select=bdd_and(dd_manager,fresh,agents[i].turn),known,edges;
      bdd_and_accumulate(dd_manager,&select,ks);
      known=Comm_Know(c,agents[i].name,select);
      if(known!=select) v->local_valid=0;
      bdd_or_accumulate(dd_manager,&v->safe[i*m+j],select);
      bdd_or_accumulate(dd_manager,&covered,select);
      edges=bdd_and(dd_manager,select,actions[j]);bdd_or_accumulate(dd_manager,&v->safe_trans,edges);
      bdd_free(dd_manager,edges);bdd_free(dd_manager,known);bdd_free(dd_manager,select);bdd_free(dd_manager,ks);
    }
    bdd_free(dd_manager,fresh);
  }
  ns=bdd_not(dd_manager,v->w->layers[0]);
  live=bdd_and(dd_manager,v->w->layers[v->w->count-1],ns);
  if(covered!=live) v->local_valid=0;
  terminal_rel=bdd_and(dd_manager,v->w->layers[0],c->legal_trans);
  enabled=bdd_forsome(dd_manager,terminal_rel,next_state_variables_bdd);
  if(!cc_subset(v->w->layers[0],enabled)) v->local_valid=0;
  closed=bdd_shift_forward(dd_manager,v->w->layers[0]);
  if(!cc_subset(terminal_rel,closed)) v->local_valid=0;
  bdd_or_accumulate(dd_manager,&v->safe_trans,terminal_rel);
  v->initial=bdd_and(dd_manager,Compile_FsmBddGetInit(Prop_MasterGetBddFsm()),c->domain);
  v->initial_covered=cc_subset(v->initial,v->w->layers[v->w->count-1]);
  bdd_free(dd_manager,closed);bdd_free(dd_manager,enabled);bdd_free(dd_manager,terminal_rel);
  bdd_free(dd_manager,live);bdd_free(dd_manager,ns);bdd_free(dd_manager,covered);return v;
}
void Comm_FreeCertificate(CommCertificate *v,int n,int m)
{
  int i;if(!v)return;
  for(i=0;i<n*m;i++)bdd_free(dd_manager,v->safe[i]);
  FREE(v->safe);bdd_free(dd_manager,v->initial);bdd_free(dd_manager,v->safe_trans);
  Comm_FreeWinning(v->w,n,m);FREE(v);
}
void Comm_DumpCertificate(CommContext c,CommCertificate *v,int n,int m)
{
  int k,i,j;char label[80];
  Comm_DumpStateSet("DOMAIN",c->domain);Comm_DumpStateSet("INITIAL",v->initial);
  Comm_DumpStateSet("Winning",v->w->layers[v->w->count-1]);
  for(k=0;k<v->w->count;k++) {
    bdd_ptr fresh=k?cc_fresh(v->w,k):bdd_dup(v->w->layers[0]);
    sprintf(label,"RANK_%d",k);Comm_DumpStateSet(label,fresh);bdd_free(dd_manager,fresh);
  }
  for(i=0;i<n;i++)for(j=0;j<m;j++) {
    sprintf(label,"SAFE_%d_%d",i,j);Comm_DumpStateSet(label,v->safe[i*m+j]);
  }
}

void Comm_CheckAction(CommContext c,CommCertificate *v,CommAgent *agents,int n,bdd_ptr *actions,int m,int a,bdd_ptr term,bdd_ptr selected)
{
  int i,k;char label[80];
  char *names[]={"TERMINATED","UNCERTIFIED","DISABLED","NOT_KNOWN_ENABLED","NOT_KNOWN_SAFE","NO_STRICT_PROGRESS","SAFE"};
  bdd_ptr reasons[7],enabled=Comm_EnabledAction(c,actions[a]);
  bdd_ptr nt=bdd_not(dd_manager,term),nw=bdd_not(dd_manager,v->w->layers[v->w->count-1]);
  bdd_ptr live=bdd_and(dd_manager,selected,nt),unc=bdd_and(dd_manager,live,nw);
  for(i=0;i<7;i++) reasons[i]=bdd_zero(dd_manager);
  bdd_free(dd_manager,reasons[0]);reasons[0]=bdd_and(dd_manager,selected,term);
  bdd_free(dd_manager,reasons[1]);reasons[1]=bdd_dup(unc);
  for(i=0;i<n;i++) {
    bdd_ptr active=bdd_and(dd_manager,live,agents[i].turn),ke,kw,rem,ne,tmp;
    bdd_and_accumulate(dd_manager,&active,v->w->layers[v->w->count-1]);
    ke=Comm_Know(c,agents[i].name,enabled);
    kw=Comm_KSafe(c,agents[i].name,actions[a],v->w->layers[v->w->count-1]);
    rem=bdd_dup(active);ne=bdd_not(dd_manager,enabled);tmp=bdd_and(dd_manager,rem,ne);
    bdd_or_accumulate(dd_manager,&reasons[2],tmp);bdd_free(dd_manager,tmp);bdd_free(dd_manager,ne);
    bdd_and_accumulate(dd_manager,&rem,enabled);ne=bdd_not(dd_manager,ke);tmp=bdd_and(dd_manager,rem,ne);
    bdd_or_accumulate(dd_manager,&reasons[3],tmp);bdd_free(dd_manager,tmp);bdd_free(dd_manager,ne);
    bdd_and_accumulate(dd_manager,&rem,ke);ne=bdd_not(dd_manager,kw);tmp=bdd_and(dd_manager,rem,ne);
    bdd_or_accumulate(dd_manager,&reasons[4],tmp);bdd_free(dd_manager,tmp);bdd_free(dd_manager,ne);
    bdd_and_accumulate(dd_manager,&rem,kw);ne=bdd_not(dd_manager,v->safe[i*m+a]);tmp=bdd_and(dd_manager,rem,ne);
    bdd_or_accumulate(dd_manager,&reasons[5],tmp);bdd_free(dd_manager,tmp);bdd_free(dd_manager,ne);
    tmp=bdd_and(dd_manager,active,v->safe[i*m+a]);bdd_or_accumulate(dd_manager,&reasons[6],tmp);bdd_free(dd_manager,tmp);
    for(k=1;k<v->w->count;k++) {
      bdd_ptr fresh=cc_fresh(v->w,k),badsel=bdd_and(dd_manager,active,fresh);
      bdd_ptr nsafe=bdd_not(dd_manager,v->safe[i*m+a]),nsel,known,possible,all,nall,world,nextlow,nlow,edge,post,nextpost;
      bdd_and_accumulate(dd_manager,&badsel,nsafe);
      nsel=bdd_not(dd_manager,badsel);known=Comm_Know(c,agents[i].name,nsel);
      possible=bdd_not(dd_manager,known);bdd_and_accumulate(dd_manager,&possible,c->domain);
      all=Comm_AllPostAction(c,actions[a],v->w->layers[k-1]);nall=bdd_not(dd_manager,all);
      world=bdd_and(dd_manager,possible,nall);
      sprintf(label,"WITNESS_WORLD_%d_%d",i,k);Comm_DumpStateSet(label,world);
      nextlow=bdd_shift_forward(dd_manager,v->w->layers[k-1]);nlow=bdd_not(dd_manager,nextlow);
      edge=bdd_and(dd_manager,world,actions[a]);bdd_and_accumulate(dd_manager,&edge,nlow);
      nextpost=bdd_forsome(dd_manager,edge,state_variables_bdd);post=bdd_shift_backward(dd_manager,nextpost);
      sprintf(label,"WITNESS_POST_%d_%d",i,k);Comm_DumpStateSet(label,post);
      bdd_free(dd_manager,post);bdd_free(dd_manager,nextpost);bdd_free(dd_manager,edge);bdd_free(dd_manager,nlow);bdd_free(dd_manager,nextlow);
      bdd_free(dd_manager,world);bdd_free(dd_manager,nall);bdd_free(dd_manager,all);bdd_free(dd_manager,possible);bdd_free(dd_manager,known);
      bdd_free(dd_manager,nsel);bdd_free(dd_manager,nsafe);bdd_free(dd_manager,badsel);bdd_free(dd_manager,fresh);
    }
    bdd_free(dd_manager,rem);bdd_free(dd_manager,kw);bdd_free(dd_manager,ke);bdd_free(dd_manager,active);
  }
  Comm_DumpStateSet("SELECTED",selected);
  for(i=0;i<7;i++){sprintf(label,"REASON_%s",names[i]);Comm_DumpStateSet(label,reasons[i]);bdd_free(dd_manager,reasons[i]);}
  bdd_free(dd_manager,unc);bdd_free(dd_manager,live);bdd_free(dd_manager,nw);bdd_free(dd_manager,nt);bdd_free(dd_manager,enabled);
}

/* One complete logical state cube, including scalar encoding aliases. */
static bdd_ptr cc_logical_cube(bdd_ptr state)
{
  node_ptr vars;add_ptr add_state=bdd_to_add(dd_manager,state);bdd_ptr cube=bdd_one(dd_manager);
  for(vars=state_variables;vars!=Nil;vars=cdr(vars)) {
    node_ptr var=car(vars),value;add_ptr encoding=eval(var,Nil),selected=add_if_then(dd_manager,add_state,encoding),eq;
    bdd_ptr part;value=add_value(dd_manager,selected);eq=eval(find_node(EQUAL,var,value),Nil);part=add_to_bdd(dd_manager,eq);
    bdd_and_accumulate(dd_manager,&cube,part);bdd_free(dd_manager,part);add_free(dd_manager,eq);add_free(dd_manager,selected);add_free(dd_manager,encoding);
  }
  add_free(dd_manager,add_state);return cube;
}
static void cc_pred(FILE *f,char *name,bdd_ptr *states,int count,bdd_ptr predicate)
{
  int i;fprintf(f,"  %s := FALSE",name);
  for(i=0;i<count;i++)if(cc_hit(states[i],predicate))fprintf(f," | sid = %d",i);
  fprintf(f,";\n");
}
static void cc_header(FILE *f,int restricted,bdd_ptr *states,int count,CommCertificate *v,bdd_ptr term,bdd_ptr goal)
{
  int i,k;fprintf(f,"-- M3 C-generated explicit CTL state encoding; sid mapping in export stdout.\nMODULE main\nVAR sid : 0..%d;\nDEFINE\n",count-1);
  cc_pred(f,"Term",states,count,term);cc_pred(f,"Goal",states,count,goal);cc_pred(f,"Certified",states,count,v->w->layers[v->w->count-1]);
  fprintf(f,"  comm_rank := case\n");
  for(i=0;i<count;i++) {
    int rank=-1;for(k=0;k<v->w->count;k++)if(cc_hit(states[i],v->w->layers[k])){rank=k;break;}
    fprintf(f,"    sid = %d : %d;\n",i,rank);
  }
  fprintf(f,"    TRUE : -1;\n  esac;\nINIT FALSE");
  for(i=0;i<count;i++)if(cc_hit(states[i],v->initial))fprintf(f," | sid = %d",i);
  fprintf(f,"\n");if(restricted)fprintf(f,"INVAR Certified\n");fprintf(f,"TRANS FALSE\n");
}
int Comm_ExportCertificate(CommContext c,CommCertificate *v,bdd_ptr *actions,int m,bdd_ptr term,bdd_ptr goal,char *path)
{
  bdd_ptr *states=NULL,remaining,union_actions;int count=0,capacity=64,i,j,k,failed=0;
  FILE *safe_file=NULL,*raw_file=NULL;char *raw_path;char label[80];
  if(!v->local_valid || !v->initial_covered) {fprintf(nusmv_stderr,"M3_ERROR CERTIFICATE_OR_INITIAL_COVERAGE\n");return 0;}
  union_actions=bdd_zero(dd_manager);for(i=0;i<m;i++)bdd_or_accumulate(dd_manager,&union_actions,actions[i]);
  i=cc_subset(c->live_trans,union_actions);bdd_free(dd_manager,union_actions);
  if(!i){fprintf(nusmv_stderr,"M3_ERROR ACTION_LIBRARY_INCOMPLETE\n");return 0;}
  raw_path=ALLOC(char,strlen(path)+9);sprintf(raw_path,"%s.raw.smv",path);
  /* Exclusive creation: never silently replace a previous reader's model. */
  safe_file=fopen(path,"wx");
  if(safe_file)raw_file=fopen(raw_path,"wx");
  if(!safe_file || !raw_file) {fprintf(nusmv_stderr,"M3_ERROR OUTPUT_EXISTS_OR_UNWRITABLE\n");failed=1;}
  if(!failed) {
    states=ALLOC(bdd_ptr,capacity);remaining=bdd_dup(c->domain);
    while(!bdd_is_zero(dd_manager,remaining)) {
      bdd_ptr one=bdd_pick_one_state(dd_manager,remaining),logical=cc_logical_cube(one),nl,rest;
      if(count==4096){bdd_free(dd_manager,one);bdd_free(dd_manager,logical);failed=1;break;}
      if(count==capacity){capacity*=2;states=REALLOC(bdd_ptr,states,capacity);}
      states[count++]=logical;nl=bdd_not(dd_manager,logical);rest=bdd_and(dd_manager,remaining,nl);
      bdd_free(dd_manager,nl);bdd_free(dd_manager,one);bdd_free(dd_manager,remaining);remaining=rest;
    }
    bdd_free(dd_manager,remaining);
    if(!count)failed=1;
    if(!failed) {
      cc_header(safe_file,1,states,count,v,term,goal);cc_header(raw_file,0,states,count,v,term,goal);
      for(i=0;i<count;i++) {
        bdd_ptr from=bdd_and(dd_manager,c->legal_trans,states[i]);
        sprintf(label,"STATE_%d",i);Comm_DumpStateSet(label,states[i]);
        for(j=0;j<count;j++) {
          bdd_ptr next=bdd_shift_forward(dd_manager,states[j]),edge=bdd_and(dd_manager,from,next);
          if(!bdd_is_zero(dd_manager,edge)) {
            int a=-1,permit=cc_hit(edge,v->safe_trans);
            if(!cc_hit(states[i],term))for(k=0;k<m;k++)if(cc_hit(edge,actions[k])){a=k;break;}
            fprintf(nusmv_stdout,"M3_EDGE %d %d %d %d\n",i,a,j,permit);
            fprintf(raw_file," | (sid = %d & next(sid) = %d)\n",i,j);
            if(permit)fprintf(safe_file," | (sid = %d & next(sid) = %d)\n",i,j);
          }
          bdd_free(dd_manager,edge);bdd_free(dd_manager,next);
        }
        bdd_free(dd_manager,from);
      }
      { char *spec="SPEC AF (Term & Goal)\nSPEC AG (Term -> Goal)\nSPEC EG !Term\nSPEC AG (EX TRUE)\n";
        fprintf(safe_file,"%s",spec);fprintf(raw_file,"%s",spec); }
      if(ferror(safe_file)||ferror(raw_file))failed=1;
      fprintf(nusmv_stdout,"M3_EXPORTED %s\nM3_RAW_EXPORTED %s\n",path,raw_path);
    }
    else fprintf(nusmv_stderr,"M3_ERROR EXPLICIT_EXPORT_LIMIT_OR_EMPTY_DOMAIN\n");
  }
  if(states){for(i=0;i<count;i++)bdd_free(dd_manager,states[i]);FREE(states);}
  if(safe_file && fclose(safe_file)!=0)failed=1;
  if(raw_file && fclose(raw_file)!=0)failed=1;
  FREE(raw_path);return !failed;
}
