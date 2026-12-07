#include "test.h"
#include "math_ops.h"

static int hyp_3_4_5(void) {
    TASSERT_NEAR(calculer_hypotenuse(3.0, 4.0), 5.0, 1e-12);
    TPASS();
}

static int hyp_nuls(void) {
    TASSERT_NEAR(calculer_hypotenuse(0.0, 0.0), 0.0, 0.0);
    TPASS();
}

static int hyp_un_axe(void) {
    TASSERT_NEAR(calculer_hypotenuse(5.0, 0.0), 5.0, 0.0);
    TASSERT_NEAR(calculer_hypotenuse(0.0, 5.0), 5.0, 0.0);
    TPASS();
}

static int hyp_symetrie(void) {
    /* l'addition IEEE est commutative -> les deux resultats sont bit-a-bit identiques */
    TASSERT(calculer_hypotenuse(3.0, 4.0) == calculer_hypotenuse(4.0, 3.0));
    TPASS();
}

TSUITE(suite_math, TC(hyp_3_4_5), TC(hyp_nuls), TC(hyp_un_axe), TC(hyp_symetrie));

/* suite_math.c */
