ZCHAFF_C = satZChaffSolver.c
ZCHAFF_H = satZChaffSolver.h

CSRC += satPkg.c \
satSolver.c \
satSimSolver.c \
satResult.c \
satUtils.c 

HEADERS += sat.h  \
satInt.h \
satSolver.h satSolverInt.h \
satSimSolver.h \
satUtils.h

ifeq ($(HAVE_SAT_ZCHAFF),yes)
CSRC += $(ZCHAFF_C)
HEADERS += $(ZCHAFF_H)
endif

DEPENDENCYFILES = $(CSRC)

