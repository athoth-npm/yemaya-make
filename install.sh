#!/bin/bash
# install.sh — enregistre ce Make/ dans la config yemaya ([make] home).
# Usage : ./install.sh   (depuis la racine du repo cloné)
# YEMAYA_HOME (env) permet de cibler une home yemaya non par défaut.
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
if [ ! -f "$ROOT/Makefile" ] || [ ! -f "$ROOT/setup" ]; then
    echo "install.sh : Makefile/setup introuvables dans $ROOT — lance ce script depuis la racine du repo Make." >&2
    exit 1
fi
HOME_DIR="${YEMAYA_HOME:-$HOME/.yemaya}"
CFG="$HOME_DIR/config.toml"
mkdir -p "$HOME_DIR"

TMP="$(mktemp)"
WROTE=0
if [ -f "$CFG" ]; then
    while IFS= read -r line || [ -n "$line" ]; do
        if [ "$line" = "[make]" ]; then
            echo "$line" >> "$TMP"
            echo "home = \"$ROOT\"" >> "$TMP"
            WROTE=1
            continue
        fi
        if [ "$WROTE" = "1" ]; then
            case "$line" in
                home[[:space:]]=*|home=*) continue ;;
            esac
        fi
        echo "$line" >> "$TMP"
    done < "$CFG"
fi
if [ "$WROTE" = "1" ]; then
    mv "$TMP" "$CFG"
else
    echo "" >> "$CFG"
    echo "[make]" >> "$CFG"
    echo "home = \"$ROOT\"" >> "$CFG"
    rm -f "$TMP"
fi

echo "OK : config yemaya a jour -> $CFG"
echo "     [make] home = \"$ROOT\""
echo "yemaya utilisera ce Make/ pour tous les builds c-master."
