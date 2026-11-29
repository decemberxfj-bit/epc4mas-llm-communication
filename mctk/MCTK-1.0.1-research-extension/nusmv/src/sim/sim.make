CSRC += simLookBack.c simError.c simSolve.c simCons.c simParse.c simData.c simProp.c simClause.c simLookAhead.c simTime.c simMemory.c simOutput.c simHeur.c simTrace.c
HEADERS += sim.h simInt.h simVector.h
MISC += sim.doc

DEPENDENCYFILES = $(CSRC)
#CFLAGS += -DBACKJUMPING -DLEARNING -DTRACE -DCHECK
CFLAGS += -DBACKJUMPING -DLEARNING -DCHECK
