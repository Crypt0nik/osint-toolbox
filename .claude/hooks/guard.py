#!/usr/bin/env python3
"""Hook PreToolUse (Bash) : garde-fous.
- Aucune installation sur le disque du Mac : tout passe par tools/osint-tool (sur le SSD, tracé).
- Pas de sudo.
Code de sortie 2 = commande bloquée, le message est renvoyé à Claude."""
import json
import re
import sys

RULES = [
    (r"(^|[;&|]\s*|\s)sudo\s", "sudo est interdit dans ce projet."),
    (r"\bbrew\s+(install|reinstall|upgrade|tap)\b",
     "Pas de Homebrew : installe sur le SSD avec `osint-tool add [--temp] conda <paquet>`."),
    (r"\b(pip3?|python3?\s+-m\s+pip)\s+install\b",
     "Pas de pip global : `osint-tool add [--temp] uv <paquet>` (outil CLI) ou un venv sur le SSD."),
    (r"\bpipx\s+install\b", "Utilise `osint-tool add [--temp] uv <paquet>` (installé sur le SSD et tracé)."),
    (r"\buv\s+tool\s+install\b", "Utilise `osint-tool add [--temp] uv <paquet>` pour que l'outil soit tracé."),
    (r"\bgo\s+install\b", "Utilise `osint-tool add [--temp] go <module@version> [nom]`."),
    (r"\bnpm\s+(i|install)\s+(-g|--global)\b", "Utilise `osint-tool add [--temp] npm <paquet>`."),
    (r"\bcargo\s+install\b", "Utilise `osint-tool add [--temp] cargo <crate>`."),
    (r"\bgem\s+install\b", "Pas de gem global : cherche un équivalent conda/uv, ou demande à l'utilisateur."),
    (r"curl[^|]*\|\s*(ba|z)?sh\b", "Pas de script d'installation exécuté depuis Internet (curl | sh)."),
]


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("tool_name") != "Bash":
        return 0
    cmd = (data.get("tool_input") or {}).get("command", "")
    if "osint-tool" in cmd or "tools/setup.sh" in cmd:
        return 0
    for rx, msg in RULES:
        if re.search(rx, cmd):
            print(f"Bloqué par le garde-fou osint-toolbox : {msg}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
