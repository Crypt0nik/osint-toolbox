# J'ai un domaine, une URL ou une IP

## Inspecter le site comme un pentesteur (léger)
- Source de la page, commentaires HTML, fichiers JS (listes et endpoints en dur), `robots.txt`, `sitemap.xml`, `security.txt`, `/.well-known/`.
- **WordPress** : `/wp-json/wp/v2/users` (auteurs), `/wp-json/wp/v2/pages`, `/wp-json/wp/v2/media`.
- **FastAPI / Swagger** : `/docs`, `/openapi.json`, `/redoc`.
- **Devtools > Network** : les réponses JSON contiennent des champs non affichés (Midnight Flag : l'acheteur dans le JSON produit). Chercher une valeur connue pour trouver la variable.
- Mentions légales, CGU, footer « made by » → personnes et société.

## Domaine
- **Sous-domaines** : crt.sh (`%.domaine.fr`), `subfinder -d domaine.fr`, DNSDumpster, SecurityTrails.
- **WHOIS** actuel et historique (whoxy, ViewDNS), AFNIC pour le .fr. Comparer la date de création WHOIS à la date d'immatriculation de la société.
- **DNS** : `dig ANY`, `dig TXT` (flags découpés dans SPF/DMARC !), MX, historique DNS, reverse IP.
- **Archives** : Wayback `web.archive.org/web/*/domaine.fr/*`, API CDX (`/cdx/search/cdx?url=domaine.fr/*&output=json&collapse=urlkey`, filtre `&filter=mimetype:application/pdf`), contenu brut avec `id_` après le timestamp, archive.today, Memento TimeTravel.
- **urlscan.io** : scans historiques avec en-têtes HTTP et captures.
- **Pivots** : ID Google Analytics (`UA-`, `G-`) / AdSense (`pub-`) → autres domaines ; **hash du favicon** (mmh3) → Shodan `http.favicon.hash:` ; certificats → Censys.
- Domaines dynamiques (duckdns.org, no-ip) trouvés dans des commits = souvent le dernier saut.

## URL
- **Unfurl** décode les paramètres (`fbclid` → heure exacte du clic, IDs à timestamp, etc.).
- Raccourcisseurs : ajouter `+` (bit.ly) ou utiliser un expandeur avant de cliquer.

## IP
- `curl ipinfo.io/<ip>/json`, ASN (bgp.he.net), **Shodan** / **Censys** (bannières, certificats, favicons), reverse DNS, GreyNoise.

## Pièges
- Orthographe du domaine ≠ nom de l'entreprise (« Nexelat » vs `nelexat.ch`) ; deviner le ccTLD selon le pays.
- Rester dans le périmètre : en CTF, seule l'infra du challenge s'« attaque ».

Sources : [Midnight Flag finals](https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [404CTF 2024](https://s1lver-lining.github.io/wu/404ctf2024) · [HTB Easy Phish](https://twseptian.github.io/hackthebox%20challenge/htb-challenge-osint-easy-phisy) · [EBU — Wayback avancé](https://spotlight.ebu.ch/p/advanced-wayback-machine-and-archival)
