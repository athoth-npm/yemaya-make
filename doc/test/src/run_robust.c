/* run_robust.c */
#include "test.h"
extern const Tsuite suite_robust;
int main(void) { const Tsuite *s[1] = { &suite_robust }; return test_run_all(s, 1); }

/* run_robust.c */
