#ifndef MCTK_COMM_EP_H
#define MCTK_COMM_EP_H
typedef struct { node_ptr name; bdd_ptr turn; } CommAgent;
typedef struct {
  bdd_ptr *layers, *policy;
  int count, uniform;
} CommWinning;
EXTERN bdd_ptr Comm_Know ARGS((CommContext, node_ptr, bdd_ptr));
EXTERN bdd_ptr Comm_KSafe ARGS((CommContext, node_ptr, bdd_ptr, bdd_ptr));
EXTERN bdd_ptr Comm_UCPre ARGS((CommContext, CommAgent *, int, bdd_ptr *, int, bdd_ptr));
EXTERN int Comm_ValidateTurns ARGS((CommContext, CommAgent *, int, bdd_ptr));
EXTERN CommWinning *Comm_Winning ARGS((CommContext, CommAgent *, int, bdd_ptr *, int, bdd_ptr));
EXTERN void Comm_FreeWinning ARGS((CommWinning *, int, int));
EXTERN void CommEp_Init ARGS((void));
#endif
