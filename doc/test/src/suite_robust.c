/* suite_robust.c — ROUGE ici = CONSTAT reel a confirmer, pas une erreur de harness */
#include "test.h"
#include "math_ops.h"

static int hyp_pas_debordement(void) {
    /* 1e154^2 = 1e308 ; la somme 2e308 > DBL_MAX.
       Une implémentation naive sqrt(a*a+b*b) renvoie inf ; une saine, ~1.4142e154 fini. */
    double r = calculer_hypotenuse(1e154, 1e154);
    TASSERT(isfinite(r));
    TASSERT_NEAR(r, 1.4142135623730951e154, 1e142);
    TPASS();
}

static int hyp_signe(void) {
    TASSERT_NEAR(calculer_hypotenuse(-3.0, 4.0), 5.0, 1e-12);
    TPASS();
}

TSUITE(suite_robust, TC(hyp_pas_debordement), TC(hyp_signe));

/* suite_robust.c */
