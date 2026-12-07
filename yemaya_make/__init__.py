## @file __init__.py
#  @brief Paquet yemaya-make : installateur du maitre de build C/C++ (repo yemaya-make).
#  @details Le wheel ne contient QUE le code installateur — jamais les donnees Make/
#           (Makefile, setup, ...). Les donnees s'obtiennent uniquement par git clone
#           du repo yemaya-make ; l'installateur les localise puis les enregistre dans
#           la config de yemaya ([make] home).
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

__version__ = "0.1.0"
