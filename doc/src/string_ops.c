#include <stdio.h>
#include <math_ops.h>
#include <string_ops.h>

void formater_resultat_math(double a, double b, char* buffer, size_t size) {
    double hyp = calculer_hypotenuse(a, b);
    snprintf(buffer, size, "[libString] Hypotenuse de %.1f et %.1f = %.2f", a, b, hyp);
}

/* string_ops.c */
