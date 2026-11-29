# Makefile for codegen
# --------------------------------------------------

# ---- COMPILERS ----
# C++ compiler
CPP     = g++
# C compiler
CC 	= gcc
# CC compilation flags
CCFLAGS	= -g
# CPP compilation flags
CPPFLAGS = -g -W -Wall -Wconversion
# ---- END COMPILERS ----

MAIN		= dc_gencode

codegen : $(MAIN).cc
	$(CPP) $(CPPFLAGS) -o dc_gencode $(MAIN).cc

.PHONY : clean
clean:
	rm dc_gencode
