## @file cli.py
#  @brief Interface en ligne de commande de l'installateur yemaya-make (install / status).
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

import argparse


## @brief Point d'entree CLI (entry point yemaya-make).
#  @param argv Arguments CLI optionnels.
#  @return Code de sortie du processus.
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="yemaya-make",
        description="Installateur du maitre de build C/C++ (repo yemaya-make) pour yemaya.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser(
        "install",
        help="clone (ou reutilise) Make/ et l'enregistre dans la config yemaya",
    )
    pi.add_argument(
        "path",
        nargs="?",
        default="",
        help="cible du clone (ou checkout deja present) ; omis = repertoire courant",
    )
    pi.add_argument(
        "--repo",
        default="",
        help="URL du repo yemaya-make (defaut : constante a finaliser avant publication)",
    )

    sub.add_parser(
        "status",
        help="affiche la resolution du maitre (env, config, MAKE_CMD) et sa validite",
    )

    args = parser.parse_args(argv)
    if args.cmd == "install":
        from .install import cmd_install
        return cmd_install(args)
    from .status import cmd_status
    return cmd_status(args)
