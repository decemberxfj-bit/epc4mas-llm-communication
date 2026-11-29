#ifndef MCTK_COMM_CERT_H
#define MCTK_COMM_CERT_H
typedef struct {
  CommWinning *w;
  bdd_ptr *safe, initial, safe_trans;
  int local_valid, initial_covered;
} CommCertificate;
EXTERN CommCertificate *Comm_Certificate ARGS((CommContext, CommAgent *, int, bdd_ptr *, int, bdd_ptr));
EXTERN void Comm_FreeCertificate ARGS((CommCertificate *, int, int));
EXTERN void Comm_DumpCertificate ARGS((CommContext, CommCertificate *, int, int));
EXTERN void Comm_CheckAction ARGS((CommContext, CommCertificate *, CommAgent *, int, bdd_ptr *, int, int, bdd_ptr, bdd_ptr));
EXTERN int Comm_ExportCertificate ARGS((CommContext, CommCertificate *, bdd_ptr *, int, bdd_ptr, bdd_ptr, char *));
EXTERN void CommCert_Init ARGS((void));
#endif
