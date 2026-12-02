#!/usr/bin/env bash
# Hook SessionStart : charge l'environnement SSD pour toutes les commandes de la session
# et rappelle à Claude l'état du projet (ce qui est affiché ici est ajouté à son contexte).
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$ROOT" || exit 0

if [ -f .osint.conf ]; then
  if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
    echo "source \"$ROOT/tools/env.sh\" >/dev/null 2>&1" >> "$CLAUDE_ENV_FILE"
  fi
  # shellcheck source=/dev/null
  if . tools/env.sh >/dev/null 2>&1; then
    echo "Environnement d'outils : OK ($OSINT_HOME). Installe uniquement via tools/osint-tool."
  else
    echo "⚠ Environnement d'outils indisponible : le SSD n'est peut-être pas branché. Préviens l'utilisateur avant toute installation."
  fi
else
  echo "⚠ Environnement d'outils non configuré (.osint.conf absent). Avant d'installer quoi que ce soit, demande à l'utilisateur le chemin de son SSD externe (/Volumes/...) puis lance tools/setup.sh <chemin>."
fi

if [ -f ctf/.current ]; then
  echo "Challenge en cours : $(cat ctf/.current) (journal : $(cat ctf/.current)/journal.md)"
fi
exit 0
