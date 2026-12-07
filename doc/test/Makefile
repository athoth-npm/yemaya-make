# ==============================================================================
# Makefile du module de test Math (pattern Expression/test)
# ==============================================================================
# Un binaire par suite. L'ordre (math/string puis test) n'est PAS gere ici :
# c'est l'orchestrateur qui fait make math.so && make string.so AVANT make test,
# dans la meme session shell.
#
# Les dependances de la cible test sont portees au maitre par TARGET_DEPS ($^ de
# la regle) : les headers publics (../include/*.h) donnent -I../include ; les
# libs, listees par ../bin/*.so (phony), donnent a la fois le -L../bin et le
# -l<name>64. LDFLAGS ne porte que les options du linker et les refs standard
# (-lm). Si une lib manque, la regle FORCE du maitre (../bin/lib%64.so) la
# construirait via make -C .. (option B, non utilisée ici — voir MEMORY).
#
.PHONY: test clean ../bin/math.so ../bin/string.so ../include/math_ops.h ../include/string_ops.h

test: ../bin/math.so ../bin/string.so ../include/math_ops.h ../include/string_ops.h
	$(MAKE_CMD) test_math    "SRC=run_math.c suite_math.c runner.c"     "LDFLAGS=-lm"
	$(MAKE_CMD) test_string  "SRC=run_string.c suite_string.c runner.c" "LDFLAGS=-lm"
	$(MAKE_CMD) test_robust  "SRC=run_robust.c suite_robust.c runner.c" "LDFLAGS=-lm"
clean:
	$(MAKE_CMD) clean
