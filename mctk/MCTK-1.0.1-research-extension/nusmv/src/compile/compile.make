CSRC += compileCmd.c compileEval.c compileStruct.c compileCheck.c \
	compileEncode.c compileOrd.c compileFlatten.c compileUtil.c\
	compileMono.c compileThreshold.c compileIwls95.c \
        compileCheckWff.c compileWriteFlat.c compileBEval.c compileCone.c \
        compileFsm.c compileWriteBool.c compileAffinity.c \
	compileCP.c compileCPUtil.c 

HEADERS += compile.h compileInt.h

DEPENDENCYFILES = $(CSRC)
