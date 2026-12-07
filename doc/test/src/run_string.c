/* run_string.c : idem avec suite_string */
#include "test.h"
extern const Tsuite suite_string;
int main(void) { const Tsuite *s[1] = { &suite_string }; return test_run_all(s, 1); }

/* run_string.x */
