## @file common.py
#  @brief Communs : home yemaya, [make] home de la config, resolution du maitre Make/.
#  @details La resolution est identique a celle de yemaya (make_home) :
#             1. YEMAYA_MAKE_HOME (env, override de session) ;
#             2. [make] home de config.toml (pose une fois par cet installateur) ;
#             3. MAKE_CMD (si Make/setup est deja source) ;
#             4. sinon rien.
#  @author Romain Légault
#  @version 0.1.0
#  @copyright (c) Copyright Romain Légault. Tous droits réservés.

from __future__ import annotations

import os
import re
from pathlib import Path

BS = chr(92)

# URL du repo yemaya-make sur GitHub — A FINALISER avant publication.
DEFAULT_REPO_URL = "https://github.com/<you>/yemaya-make"


## @brief Renvoie le repertoire home de yemaya (env YEMAYA_HOME, sinon ~/.yemaya).
#  @return Chemin du home yemaya.
def yemaya_home() -> Path:
    home = os.environ.get("YEMAYA_HOME", "").strip()
    if home:
        return Path(home).expanduser()
    return Path.home() / ".yemaya"


## @brief Renvoie le chemin du fichier de configuration globale config.toml.
#  @return Chemin de config.toml (peut ne pas exister).
def config_path() -> Path:
    return yemaya_home() / "config.toml"


## @brief Reconvertit un chemin en forme MSYS (/u/...) en forme Windows (U:/...).
#  @details No-op sous Linux et sur les chemins deja valides pour la plateforme.
#  @param s Chemin brut.
#  @return Path interpretable par la plateforme.
def coerce(s: str) -> Path:
    if os.name == "nt":
        m = re.fullmatch(r"/([A-Za-z])/(.*)", s)
        if m:
            return Path(m.group(1).upper() + ":/" + m.group(2).replace("/", BS))
    return Path(s)


## @brief Vrai si le repertoire est un checkout du maitre Make/ (Makefile + setup).
#  @param p Repertoire a verifier.
#  @return bool.
def is_make_dir(p: Path) -> bool:
    return (p / "Makefile").is_file() and (p / "setup").is_file()


## @brief Lit [make] home dans config.toml (ligne par ligne, robuste CRLF/echappements).
#  @return Valeur de home (vide si absente).
def read_make_home() -> str:
    cfg = config_path()
    if not cfg.is_file():
        return ""
    in_make = False
    for line in cfg.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("["):
            in_make = (s == "[make]")
            continue
        if in_make:
            m = re.match(BS + "s*home" + BS + "s*=" + BS + "s*(.*)", line)
            if m:
                return m.group(1).strip().strip('"').strip("'")
    return ""


## @brief Ecrit [make] home = "<chemin>" dans config.toml (remplacement, sans doublon).
#  @details Le chemin est stocke avec des barres (/) : valide en TOML sous Windows
#           (les barres obliques inversees sont des sequences d'echappement) et lu
#           sans probleme par yemaya (Path + coercion MSYS).
#  @param p Repertoire Make/ a enregistrer.
#  @return Chemin du config.toml ecrit.
def write_make_home(p: Path) -> Path:
    cfg = config_path()
    cfg.parent.mkdir(parents=True, exist_ok=True)
    value = str(Path(p).expanduser().resolve()).replace(BS, "/")
    lines = cfg.read_text(encoding="utf-8").splitlines() if cfg.is_file() else []
    out: list[str] = []
    in_make = False
    have_home = False
    for line in lines:
        s = line.strip()
        if s.startswith("["):
            if in_make and not have_home:
                out.append('home = "' + value + '"')
            in_make = (s == "[make]")
            out.append(line)
            continue
        if in_make and re.match(BS + "s*home" + BS + "s*=", line):
            have_home = True
            continue
        out.append(line)
    if in_make and not have_home:
        out.append('home = "' + value + '"')
    if not any(l.strip() == "[make]" for l in lines):
        if out:
            out.append("")
        out.append("[make]")
        out.append('home = "' + value + '"')
    cfg.write_text("\n".join(out) + "\n", encoding="utf-8")
    return cfg


## @brief Resout le maitre Make/ dans l'ordre de yemaya (env, config, MAKE_CMD).
#  @return Liste de (libelle, valeur brute, Path, valide) — dans l'ordre de precedence.
def resolve() -> list[tuple[str, str, Path, bool]]:
    steps: list[tuple[str, str, Path, bool]] = []
    env = os.environ.get("YEMAYA_MAKE_HOME", "").strip()
    if env:
        p = coerce(env).expanduser()
        steps.append(("YEMAYA_MAKE_HOME (env)", env, p, is_make_dir(p)))
    cfg_val = read_make_home()
    if cfg_val:
        p = coerce(cfg_val).expanduser()
        steps.append(("[make] home (config)", cfg_val, p, is_make_dir(p)))
    m = re.search("-f" + BS + "s+(" + BS + "S+/)Makefile", os.environ.get("MAKE_CMD", ""))
    if m:
        p = coerce(m.group(1))
        steps.append(("MAKE_CMD (setup source)", m.group(1), p, is_make_dir(p)))
    return steps
