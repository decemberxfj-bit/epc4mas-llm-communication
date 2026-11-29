# TO BE USED ONLY FOR DEBUG
# CSRC += utils.c ustring.c assoc.c error.c io.c ucmd.c
# HEADERS += ustring.h assoc.h error.h io.h ucmd.h

CSRC    += array.c avl.c ustring.c assoc.c error.c io.c utils.c list.c ucmd.c heap.c
HEADERS += array.h avl.h ustring.h assoc.h error.h io.h utils.h list.h lsort.h ucmd.h heap.h
MISC += avl.doc avl_bench1.c

DEPENDENCYFILES = $(CSRC)
