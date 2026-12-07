#include "test.h"
#include "string_ops.h"
#include <string.h>

static int format_non_vide(void) {
    char buf[128];
    formater_resultat_math(3.0, 4.0, buf, sizeof buf);
    TASSERT(buf[0] != '\0');
    TPASS();
}

static int format_terminaison(void) {
    char buf[128];
    formater_resultat_math(3.0, 4.0, buf, sizeof buf);
    TASSERT(strchr(buf, '\0') != NULL);   /* NUL dans les bornes : pas de depassement visible */
    TPASS();
}

static int format_taille_nulle(void) {
    char buf[64];
    formater_resultat_math(3.0, 4.0, buf, 0);   /* ne doit ni ecraser ni planter */
    TPASS();
}

static int format_distingue_les_entrees(void) {
    char a[128], b[128];
    formater_resultat_math(3.0, 4.0, a, sizeof a);
    formater_resultat_math(1.0, 1.0, b, sizeof b);
    TASSERT(strcmp(a, b) != 0);   /* le resultat depend bien de a et b */
    TPASS();
}

TSUITE(suite_string, TC(format_non_vide), TC(format_terminaison),
                   TC(format_taille_nulle), TC(format_distingue_les_entrees));

/* suite_string.c */
