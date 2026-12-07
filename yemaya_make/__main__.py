## @file __main__.py
#  @brief Point d'entree `python -m yemaya_make`.
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
