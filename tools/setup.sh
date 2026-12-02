#!/usr/bin/env bash
# Installation unique de l'environnement d'outils OSINT sur un disque externe.
#
#   tools/setup.sh /Volumes/MonSSD [taille]      (taille du disque virtuel, défaut 60g)
#
# - SSD en APFS/HFS+ : crée le dossier  <SSD>/osint-env
# - SSD en exFAT/FAT : crée un disque virtuel APFS <SSD>/osint-env.sparsebundle, monté sur /Volumes/OSINT-ENV
#   (exFAT ne gère pas les liens symboliques ni les permissions : les environnements Python/Go y cassent).
# Rien n'est installé sur le disque interne du Mac. Tout se supprime en effaçant ce dossier / ce fichier.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CONF="$ROOT/.osint.conf"
DEST="${1:-}"
SIZE="${2:-60g}"

die() { echo "✗ $*" >&2; exit 1; }
[ "$(uname -s)" = "Darwin" ] || die "Ce script vise macOS (hdiutil/diskutil)."
[ -n "$DEST" ] || die "Usage : tools/setup.sh /Volumes/<NomDuSSD> [taille]"
[ -d "$DEST" ] || die "$DEST n'existe pas (SSD branché ?)."
case "$DEST" in /Volumes/*) ;; *) echo "⚠ $DEST n'est pas sous /Volumes : est-ce bien le SSD externe ?";; esac

FS="$(diskutil info "$DEST" 2>/dev/null | awk -F: '/Type \(Bundle\)/{gsub(/ /,"",$2); print tolower($2)}')"
echo "→ Système de fichiers de $DEST : ${FS:-inconnu}"

IMAGE=""
case "$FS" in
  apfs|hfs)
    OSINT_HOME="$DEST/osint-env"
    mkdir -p "$OSINT_HOME"
    ;;
  *)
    IMAGE="$DEST/osint-env.sparsebundle"
    if [ ! -d "$IMAGE" ]; then
      echo "→ Création du disque virtuel APFS ($SIZE max, ne prend que la place utilisée) : $IMAGE"
      hdiutil create -size "$SIZE" -type SPARSEBUNDLE -fs APFS -volname OSINT-ENV "$IMAGE" >/dev/null
    fi
    [ -d /Volumes/OSINT-ENV ] || hdiutil attach "$IMAGE" >/dev/null
    OSINT_HOME="/Volumes/OSINT-ENV/osint-env"
    mkdir -p "$OSINT_HOME"
    ;;
esac

cat > "$CONF" <<EOF
# Généré par tools/setup.sh — ne pas versionner
OSINT_HOME="$OSINT_HOME"
OSINT_IMAGE="$IMAGE"
EOF
echo "→ Config écrite : $CONF"

mkdir -p "$OSINT_HOME"/{bin,state,src,cache}
ARCH="$(uname -m)"; [ "$ARCH" = "x86_64" ] && PLAT="osx-64" || PLAT="osx-arm64"
if [ ! -x "$OSINT_HOME/bin/micromamba" ]; then
  echo "→ Téléchargement de micromamba ($PLAT)"
  curl -fsSL "https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-$PLAT" -o "$OSINT_HOME/bin/micromamba"
  chmod +x "$OSINT_HOME/bin/micromamba"
fi

# shellcheck source=/dev/null
source "$ROOT/tools/env.sh"
if [ ! -d "$MAMBA_ROOT_PREFIX/envs/osint" ]; then
  echo "→ Création de l'environnement de base (python, uv, go, node)"
  micromamba create -y -q -n osint -c conda-forge python=3.12 uv go nodejs git >/dev/null
fi

echo "→ Installation du kit de base (tools/kit.conf). Ça peut prendre 10-15 min la première fois."
"$ROOT/tools/osint-tool" kit || true
"$ROOT/tools/osint-tool" doctor || true
echo "→ Préparation des serveurs MCP (Playwright, Perplexity) sur le SSD"
npx -y @playwright/mcp@0.0.86 --help >/dev/null 2>&1 || echo "  ⚠ Playwright MCP : sera téléchargé au premier lancement"
npx -y @perplexity-ai/mcp-server@1.5.0 --help >/dev/null 2>&1 </dev/null & sleep 5; kill $! 2>/dev/null || true
echo "✓ Terminé. Lance Claude Code avec : tools/ctf   (clés API optionnelles : $OSINT_HOME/secrets.env)"
