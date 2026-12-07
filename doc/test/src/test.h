/* test.h — harness de test minimal, data-oriented, sans allocation.
 * Sortie machine : 1 test = 1 ligne JSONL sur stdout. Traces libres -> stderr.
 * Codes retour : 0 = vert, 1 = >=1 echec, 2 = erreur interne (crash du harness). */
#ifndef __TEST_H__
#define __TEST_H__
#include <stdio.h>
#include <math.h>

typedef struct { const char *name; int (*run)(void); } Tcase;   /* run: 0=ok 1=echec */
typedef struct { const char *name; const Tcase *cases; int count; } Tsuite;

extern const char *test_current_suite;
extern const char *test_current_case;

static inline void test_emit(const char *status, const char *msg, const char *file, int line) {
    char m[512]; int o = 0; m[0] = 0;
    for (const char *p = msg; p && *p && o < (int)sizeof m - 2; p++) {
        char c = *p;
        if (c == '"' || c == '\\') m[o++] = '\\';
        if (c == '\n' || c == '\r' || c == '\t') c = ' ';
        m[o++] = c;
    }
    m[o] = 0;
    printf("{\"suite\":\"%s\",\"case\":\"%s\",\"status\":\"%s\",\"msg\":\"%s\",\"file\":\"%s\",\"line\":%d}\n",
           test_current_suite, test_current_case, status, m, file, line);
}

#define TC(fn) { #fn, fn }

#define TSUITE(nm, ...)                                        \
    static const Tcase nm##_cases[] = { __VA_ARGS__ };         \
    const Tsuite nm = { #nm, nm##_cases,                       \
        (int)(sizeof nm##_cases / sizeof nm##_cases[0]) }

#define TFAIL(msg) do { test_emit("fail",(msg),__FILE__,__LINE__); return 1; } while (0)
#define TPASS()    do { test_emit("pass","",   __FILE__,__LINE__); return 0; } while (0)
#define TASSERT(cond) if (!(cond)) TFAIL("assert: " #cond)
#define TASSERT_EQ(a,b) do { long long _a=(long long)(a),_b=(long long)(b); \
    if (_a!=_b){char m[200]; snprintf(m,sizeof m,"%s == %s : attendu %lld obtenu %lld",#a,#b,_b,_a); TFAIL(m);} } while (0)
#define TASSERT_NEAR(a, b, eps) do { double _a=(a), _b=(b); \
    if (fabs(_a - _b) > (double)(eps)) { char m[256]; \
      snprintf(m, sizeof m, "%s ~= %s : attendu %.9g obtenu %.9g (eps=%.3g)", \
               #a, #b, (double)_b, (double)_a, (double)(eps)); \
      TFAIL(m); } } while (0)

int test_run_all(const Tsuite **suites, int n);

#endif /* test.h */
