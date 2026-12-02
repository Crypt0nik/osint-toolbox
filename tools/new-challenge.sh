#!/usr/bin/env bash
# Crée ctf/<event>/<challenge>/ depuis le modèle et en fait le challenge en cours.
#   tools/new-challenge.sh "404CTF 2026" "Un vol ?"
#   tools/new-challenge.sh --switch ctf/404ctf-2026/un-vol     (reprendre un challenge existant)
#   tools/new-challenge.sh --done                              (plus de challenge en cours)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

case "${1:-}" in
  --switch) [ -f "${2:-}/journal.md" ] || { echo "✗ ${2:-?} n'est pas un dossier de challenge" >&2; exit 1; }
            echo "${2%/}" > ctf/.current; echo "Challenge en cours : ${2%/}"; exit 0 ;;
  --done)   rm -f ctf/.current; echo "Plus de challenge en cours."; exit 0 ;;
esac

EVENT="${1:?usage : tools/new-challenge.sh <event> <challenge>}"
TITLE="${2:?usage : tools/new-challenge.sh <event> <challenge>}"
slug() { python3 -c 'import re,sys,unicodedata as u; s=u.normalize("NFKD",sys.argv[1]).encode("ascii","ignore").decode().lower(); print(re.sub(r"[^a-z0-9]+","-",s).strip("-") or "sans-nom")' "$1"; }
DIR="ctf/$(slug "$EVENT")/$(slug "$TITLE")"

if [ -d "$DIR" ]; then
  echo "= $DIR existe déjà, je le reprends."
else
  mkdir -p "$DIR"
  cp -R ctf/_template/. "$DIR/"
  NOW="$(date '+%d/%m/%Y %H:%M')"
  for f in "$DIR"/*.md; do
    python3 - "$f" "$TITLE" "$EVENT" "$NOW" <<'EOF'
import sys
p, t, e, d = sys.argv[1:]
s = open(p, encoding="utf-8").read().replace("{{TITRE}}", t).replace("{{EVENT}}", e).replace("{{DATE}}", d)
open(p, "w", encoding="utf-8").write(s)
EOF
  done
  echo "+ $DIR créé"
fi
echo "$DIR" > ctf/.current
echo "Challenge en cours : $DIR"
