#include "test.h"
const char *test_current_suite = "?";
const char *test_current_case  = "?";
int test_run_all(const Tsuite **s, int n) {
    int total = 0, fails = 0;
    for (int i = 0; i < n; i++)
        for (int c = 0; c < s[i]->count; c++) {
            total++;
            test_current_suite = s[i]->name;
            test_current_case  = s[i]->cases[c].name;
            if (s[i]->cases[c].run() != 0) fails++;
        }
    printf("{\"suite\":\"__run__\",\"case\":\"summary\",\"total\":%d,\"fail\":%d,\"status\":\"%s\"}\n",
           total, fails, fails ? "fail" : "pass");
    return fails ? 1 : 0;
}

/* runner.c */
