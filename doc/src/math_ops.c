#include <math.h>
#include <math_ops.h>

 double calculer_hypotenuse(double a, double b) {
    double fa = fabs(a);
    double fb = fabs(b);
    return fa < fb ? hypot(fb, fa) : hypot(fa, fb);
}

/* math_ops.h */
