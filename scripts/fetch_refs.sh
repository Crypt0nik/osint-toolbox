#!/usr/bin/env bash
# Télécharge des listes OSINT de référence (utilisées par merge.py pour confirmer les liens).
# Usage : scripts/fetch_refs.sh [dossier]   (défaut : refs/)
set -euo pipefail
DIR="${1:-refs}"
mkdir -p "$DIR"
for spec in \
  jivoi/awesome-osint/master/README.md \
  cipher387/osint_stuff_tool_collection/main/README.md \
  Astrosp/Awesome-OSINT-For-Everything/main/README.md \
  lockfale/OSINT-Framework/master/public/arf.json \
  The-Osint-Toolbox/Geolocation-OSINT/main/README.md \
  The-Osint-Toolbox/Telegram-OSINT/main/README.md \
  Ph055a/OSINT_Collection/master/README.md \
  TheBurnsy/Vehicle-OSINT-Collection/main/README.md \
  cipher387/Dorks-collections-list/main/README.md \
  cipher387/API-s-for-OSINT/main/README.md \
  paulpogoda/OSINT-Tools-Russia/main/README.md; do
  curl -fsSL "https://raw.githubusercontent.com/$spec" -o "$DIR/$(echo "$spec" | tr '/' '_')" || echo "échec : $spec"
done
echo "Listes dans $DIR/"
