# Le maître de build C/C++ (`Make/`)

Ce répertoire est le **maître de build C/C++** — le contrat de build unique de
tous les projets C/C++ du workspace (« la fabrique »). C'est la **source de
vérité** et un **outil standalone** : il compile du C/C++ avec ou sans yemaya.
yemaya ne l'embarque jamais — il le **référence** : l'adaptateur `c-master`
localise ce répertoire dans cet ordre : variable d'environnement
`YEMAYA_MAKE_HOME`, puis `[make] home` dans la config de yemaya (écrite une
fois par `install.sh` / `install.bat`), puis `MAKE_CMD` (si `Make/setup` est
déjà sourcé). Il copie le répertoire dans chaque scratch de build.

> **Repo GitHub : [`yemaya-make`](https://github.com/athoth-npm/yemaya-make).** Clonez-le **en `Make/`**
> (`git clone https://github.com/athoth-npm/yemaya-make Make`) : le contrat de build est écrit pour un
> répertoire nommé `Make/`.

## Fichiers

| Fichier | Rôle |
|---------|------|
| `Makefile` | Le « maître ». Les Makefiles projet sont de fins wrappers qui délèguent leurs cibles via `$(MAKE_CMD)`. |
| `setup` | Script shell POSIX (bash, **fins de ligne LF**). Initialise une session de build : `REGISTER_SIZE`, `DEBUG`, `SUBDIR`, `MAKE_CMD`, `MAKE_PE_LIBS`, et étend `PATH` / `LD_LIBRARY_PATH` avec chaque sous-répertoire contenant un `Makefile`. Modes : `debug` / `nodebug` (initialisation), `make <cible>` (lance `<cible>` dans chaque sous-répertoire ayant un `Makefile`). |
| `setup.bat` | Équivalent Windows natif (cmd) — legacy. Non utilisé par la voie windows/POSIX, qui exécute toujours `setup` sous un shell POSIX. |
| `install.sh` | Installateur POSIX en une fois : enregistre le chemin de ce clone dans la config de yemaya (`[make] home`). |
| `install.bat` | Installateur Windows en une fois : même effet, sous cmd + PowerShell. |
| `pyproject.toml` + `yemaya_make/` | Paquet installateur Python (pip-installable) : `yemaya-make install` / `yemaya-make status`. Ne contient **aucune donnée Make/** — le git clone est le seul canal de données. |
| `include/declare.h` | Macros de visibilité `__PUBLIC__` / `__PRIVATE__` utilisées par les headers publics générés. |

## Comment un projet se construit

Un projet garde un petit `Makefile` (et éventuellement un `test/Makefile`) qui
déclare ses cibles et délègue le travail au maître :

```make
.PHONY: clean calc.so
calc.so:
	$(MAKE_CMD) calc.so "SRC=main.c calc_ops.c" "MANIFEST=calc_ops.h"
clean:
	$(MAKE_CMD) clean
```

`setup` définit `MAKE_CMD` comme :

```
make --no-print-directory -f <Make>/Makefile "TARGET_DEPS=$^"
```

ainsi chaque prérequis d'une règle projet est transmis au maître en
`TARGET_DEPS`.

## Variables de session (exportées par `setup`)

| Variable | Valeurs | Effet |
|----------|---------|-------|
| `REGISTER_SIZE` | `32`, `64` (défaut : architecture de la machine) | `-m32`/`-m64` et le suffixe `64`/`32` de tous les binaires. |
| `DEBUG` | `yes`, `no` | `debug/bin` + `-g -D_DEBUG`, vs `bin` + `-O2 -Wl,-s`. |
| `SUBDIR` | `debug/bin`, `bin` | Répertoire de sortie ajouté à `PATH` / `LD_LIBRARY_PATH`. |
| `MAKE_CMD` | — | La commande de délégation (voir ci-dessus). |
| `MAKE_PE_LIBS` | `yes` (sinon absente) | Posée quand `gcc -dumpmachine` signale MinGW / w64 / Cygwin. Fait émettre au maître un `.a` compagnon pour les DLL `.so` : le `ld` MinGW résout `-l<name>` via ce compagnon, alors qu'un `.dll` Windows natif lie directement (auto-import, sans compagnon). No-op sous Linux natif. |

> Les variables sont **portées par la session** : 1 build = 1 session shell
> (`source Make/setup <mode> && make <cible> && ...` dans un seul shell).

## `TARGET_DEPS` — le contrat unique de dépendances

Les prérequis d'une cible projet sont interprétés par le maître :

- chemins contenant `include/` → ajoutés au chemin d'inclusion (`-I<dir>`);
- chemins contenant `/bin/` → ajoutés au chemin de recherche des libs (`-L<dir>`);
- `*.so` / `*.dll` → liés en `-l<name><bits>` **et** (re)construits d'abord
  dans leur propre répertoire (`make -C <dir> <name>`);
- `*.a` → liés en `-l<name><bits><suffixe>`, le suffixe étant `x` sous POSIX
  et `w` sous Windows (cohérent avec le nommage objet/archives du maître);
- `*.h` → dépendances headers du lien final.

> **Changement cassant (2026) :** les variables legacy `IDIR` / `LDIR` et le
> build implicite de `Common` ont **disparu**. `TARGET_DEPS` est le seul moyen
> d'exprimer les dépendances. Les Makefiles projets utilisant `IDIR=` /
> `LDIR=` doivent être migrés vers des prérequis simples.

> **Note plateforme :** sous windows/POSIX (MSYS2), faire `export OS=` avant
> `source Make/setup` pour prendre la branche POSIX (sinon le shell enfant
> hérite de `OS=Windows_NT`). MinGW n'a pas de `libdl` : les `LDFLAGS` projet
> ne doivent pas reposer sur `-ldl` (voir `doc/Makefile`).

## Sorties

| Mode | Binaires | Objets |
|------|----------|--------|
| `DEBUG=yes` | `debug/bin/` | `debug/tmp/` |
| `DEBUG=no` | `bin/` | `tmp/` |

Nommage : `calc64.exe` (exécutable), `libcalc64.so` / `libcalc64.dll`
(bibliothèque partagée), `libcalc64.a` (archive statique). Sous MinGW, une
bibliothèque partagée reçoit aussi un compagnon `libcalc64.so.a` (fichier PE
nommé `.a`, accepté par `ld`).

## Headers publics (`MANIFEST`)

`MANIFEST=hdr1.h hdr2.h` demande au maître de générer `include/<hdr>.h` depuis
`src/<hdr>.h`, enveloppé de :

- `#define __OWNER__ <hash>` — hash MD5 32 bits du nom de base de la cible;
- `#include <declare.h>` — fournit `__PUBLIC__` / `__PRIVATE__`.

`__TARGET__` est défini sur la ligne de compilation. `declare.h` bascule
`__PUBLIC__` entre *export* (`dllexport` / `visibility("default")`) quand
`__OWNER__ == __TARGET__` (construction de la lib elle-même) et *import*
(`dllimport` / simple) quand on la consomme ailleurs. `src/` reste privé à
chaque projet ; `include/` est la surface publique. Quand un header
`TARGET_DEPS` manque localement, la règle générique `%.h` le copie depuis le
`src/` de l'autre projet (`../proj/src/h.h` → `include/h.h`).

Les `include/` générés sont **régénérés à chaque build** et ne sont jamais
copiés entre machines (le hash `__OWNER__` dépend de la plateforme).

## `doc/` — le projet de référence (« Math »)

`doc/` est un petit projet autonome (lib `math` + lib `string` + `app`) qui
exerce le contrat complet, y compris le **pattern du module de test**
(`doc/test/`) : `test.h` + `runner.c` + une paire `run_<suite>.c` /
`suite_<suite>.c` par suite, un binaire de test par suite, JSONL sur stdout.
Lancement :

```sh
source Make/setup nodebug
cd Make/doc
make math.so && make string.so && make app
make -C test test
```

Attendu : `bin/app64(.exe)` tourne, et `test/bin/test_{math,string,robust}64`
émettent 10 cas JSONL passés (4 + 4 + 2).

## Relation avec Yemaya

À chaque étape de build, l'adaptateur `c-master` exécute, dans un shell POSIX
fraîche à l'intérieur d'une scratch de build :

```sh
source Make/setup nodebug   # ou : debug
make <cible>
```

Ce repo est l'unique lieu du maître : yemaya le copie dans chaque scratch de
build (une copie temporaire, pas un second domicile).

Après le clone, enregistrez-le pour que yemaya sache où il se trouve.
Installateur pip (cross-platform, pur Python) :

```sh
pip install yemaya-make
yemaya-make install /chemin/vers/Make     # clone + enregistrement (ou enregistrement d
un checkout existant)
yemaya-make status                    # vérification de la résolution (env / config / MAKE_CMD)
```

… ou les scripts en une fois du repo (sans pip) :

```sh
./install.sh        # POSIX
install.bat         # Windows
```

Tous ces moyens écrivent `[make] home = "<ce repo>"` dans la config de yemaya (en
respectant `YEMAYA_HOME` si elle est définie). La variable d'environnement
`YEMAYA_MAKE_HOME` reste une surcharge par session.

## Historique du maître (en-tête de `Makefile`)

- **01/05/2005** — création : règles de compilation générales Linux et Windows.
- **14/11/2026** — headers publics `MANIFEST` avec `__TARGET__` / `__OWNER__`
  (MD5) ; headers publics déplacés dans `include/` (par projet) ; `SRC`
  optionnel (défaut : tout `src/`).
- **16/11/2026** — les headers publics inter-projets sont copiés depuis le
  `src/` de l'autre projet quand manquants ; nettoyage automatique après build.
- **17/11/2026** — contrat `TARGET_DEPS` : les prérequis d'une règle projet
  sont transmis au maître (`IDIR` / `LDIR` / `Common` implicite supprimés).
