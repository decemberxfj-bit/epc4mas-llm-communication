/* M1 action-conditioned predecessors. All returned BDDs own one reference. */
#ifndef MCTK_COMM_H
#define MCTK_COMM_H
typedef struct CommContext_TAG *CommContext;
EXTERN void Comm_Init ARGS((void));
EXTERN void Comm_End ARGS((void));
EXTERN CommContext Comm_CreateContext ARGS((Fsm_BddPtr, bdd_ptr));
EXTERN void Comm_DestroyContext ARGS((CommContext));
EXTERN bdd_ptr Comm_BuildActionRelation ARGS((CommContext, bdd_ptr));
EXTERN bdd_ptr Comm_EnabledAction ARGS((CommContext, bdd_ptr));
EXTERN bdd_ptr Comm_PreAction ARGS((CommContext, bdd_ptr, bdd_ptr));
EXTERN bdd_ptr Comm_AllPostAction ARGS((CommContext, bdd_ptr, bdd_ptr));
EXTERN int Comm_StateSupportOnly ARGS((bdd_ptr));
EXTERN void Comm_DumpStateSet ARGS((char *, bdd_ptr));
#endif
