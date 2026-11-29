CSRC += bmcCmd.c \
bmcInt.c \
bmcBmc.c bmcPkg.c bmcFsm.c \
bmcGen.c bmcDimacs.c bmcSat.c \
bmcModel.c \
bmcTableau.c \
bmcTableauLTLformula.c \
bmcTableauPLTLformula.c \
bmcConv.c bmcWff.c \
bmcVarsMgr.c \
bmcCheck.c bmcTest.c bmcUtils.c 

HEADERS += bmc.h bmcInt.h \
bmcCmd.h \
bmcBmc.h bmcPkg.h bmcFsm.h \
bmcGen.h bmcDimacs.h bmcSat.h \
bmcTableau.h \
bmcModel.h \
bmcTableau.h \
bmcConv.h bmcWff.h \
bmcVarsMgr.h \
bmcCheck.h bmcUtils.h 

DEPENDENCYFILES = $(CSRC)

