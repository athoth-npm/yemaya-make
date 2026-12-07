## @file status.py
#  @brief Commande `yemaya-make status` : affiche la resolution du maitre Make/
#           (YEMAYA_MAKE_HOME, [make] home, MAKE_CMD) et sa validite.
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

from . import common


## @brief Affiche la resolution du maitre Make/.
#  @param args Arguments CLI (aucun option).
#  @return Code de sortie (0 = resolu et valide, 1 = sinon).
def cmd_status(args) -> int:
    print("yemaya home :", common.yemaya_home())
    steps = common.resolve()
    if not steps:
        print("maitre Make/ : non resolu (ni YEMAYA_MAKE_HOME, ni [make] home, ni MAKE_CMD).")
        print("A faire :")
        print("  git clone <repo yemaya-make> Make && cd Make && ./install.sh")
        print("  ou  : yemaya-make install <cible> [--repo URL]")
        return 1
    for label, raw, p, ok in steps:
        mark = "OK" if ok else "INVALIDE (Makefile + setup absents)"
        print("  %-26s %s  [%s]" % (label + " :", raw, mark))
    first = steps[0]
    print("resolution effective :", first[2], "OK" if first[3] else "INVALIDE")
    return 0 if first[3] else 1
