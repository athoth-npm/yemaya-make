/* run_math.c */
#include "test.h"
extern const Tsuite suite_math;
int main(void) { const Tsuite *s[1] = { &suite_math }; return test_run_all(s, 1); }

/* run_math.c */
