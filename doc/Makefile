# ==============================================================================
# Makefile du module Math — contrat TARGET_DEPS (maitre reecrit, decision 21)
#modele: Expression/Makefile (contrat valide VERT 22/22)
# ==============================================================================

# Pas de lib externe : math/string n'utilisent ni dl ni psapi ni ws2_32
# (legacy). -ldl est absent de MinGW (MSYS2) et ifeq(OS,Windows_NT) ne
# distingue pas MSYS2 de Linux -> -lm seulement (portable sur les 3 voies).
DLL_LDFLAGS =

.PHONY: clean app math.so string.so

# libmath — aucune dependance ; LDFLAGS pur (options linker + libs standard)
math.so:
	$(MAKE_CMD) math.so "SRC=math_ops.c" "MANIFEST=math_ops.h" "LDFLAGS=$(DLL_LDFLAGS) -lm"

# libstring — depend de libmath (meme projet) : le prereq nu math.so conduit
# -lmath64 (filtre %.so) et -Lbin (defaut, meme projet) ; l'ordre est le prereq.
string.so: math.so
	$(MAKE_CMD) string.so "SRC=string_ops.c" "MANIFEST=string_ops.h" "LDFLAGS=$(DLL_LDFLAGS) -lm"

# app — depend de libstring ; -lstring64 derive
app: string.so
	$(MAKE_CMD) app "SRC=main.c" "CFLAGS=-fno-strict-aliasing"

# 'clean' fonctionne de la meme maniere sous Windows et Linux
clean:
	$(MAKE_CMD) clean

# Fin Makefile