## @file install.py
#  @brief Commande `yemaya-make install` : clone (ou reutilise) le maitre Make/ et
#           l'enregistre dans la config yemaya ([make] home).
#  @details Le wheel ne contient pas les donnees : le clone git est le seul canal
#           d'obtention du maitre. Trois modes :
#             - `yemaya-make install <cible>`  : git clone <repo> <cible> + enregistrement ;
#             - `yemaya-make install <cible>` (cible deja checkout) : enregistrement seul ;
#             - `yemaya-make install` (depuis la racine du repo) : enregistrement du
#               repertoire courant (pas de clone).
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

import subprocess
from pathlib import Path

from . import common


## @brief Clone (ou reutilise) le maitre Make/ puis l'enregistre dans la config yemaya.
#  @param args Arguments CLI (path, repo).
#  @return Code de sortie (0 = OK).
def cmd_install(args) -> int:
    target = (args.path or "").strip()
    if target:
        p = Path(target).expanduser()
        if p.exists() and not p.is_dir():
            print("erreur : %s existe et n'est pas un repertoire." % target)
            return 1
        if p.is_dir():
            if not common.is_make_dir(p):
                print("erreur : %s n'est pas un checkout du maitre Make/ (Makefile + setup attendus)." % target)
                print("Astuce : clone d'abord (git clone <repo yemaya-make> %s), puis relance." % target)
                return 1
            print("Make/ deja present : %s (pas de clone)." % p)
        else:
            url = (args.repo or "").strip() or common.DEFAULT_REPO_URL
            if "<you>" in url:
                print("erreur : l'URL de clone par defaut n'est pas encore finalisee.")
                print("Relance avec : yemaya-make install %s --repo <URL-du-repo-yemaya-make>" % target)
                return 1
            p.parent.mkdir(parents=True, exist_ok=True)
            print("clone de %s vers %s ..." % (url, p))
            res = subprocess.run(["git", "clone", url, str(p)])
            if res.returncode != 0:
                print("erreur : le clone a echoue.")
                return 1
            if not common.is_make_dir(p):
                print("erreur : le clone ne contient pas Makefile + setup.")
                return 1
    else:
        p = Path.cwd()
        if not common.is_make_dir(p):
            print("erreur : le repertoire courant (%s) n'est pas un checkout du maitre Make/." % p)
            print("Relance depuis la racine du repo, ou donne une cible : yemaya-make install <cible> [--repo URL]")
            return 1

    cfg = common.write_make_home(p)
    print("OK : [make] home = \"%s\" ecrit dans %s" % (str(p).replace(chr(92), "/"), cfg))
    print("yemaya utilisera ce maitre pour tous les builds c-master.")
    return 0
