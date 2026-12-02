# OSINT Toolbox — CTF

Boîte à outils OSINT pour les CTF : **844 outils** triés par utilité en CTF, **19 fiches méthode**, **265 challenges résolus** analysés depuis des writeups publics (déclic, étapes, pièges), une app web, un serveur MCP et un skill pour qu'un assistant IA résolve avec la même méthode.

**Principe : on part de ce que le challenge nous donne** (une image, un pseudo, un e-mail, une adresse crypto…). L'app ouvre la fiche méthode correspondante et liste les outils, du plus utile au moins utile.

## Contenu

| Dossier | Rôle |
|---|---|
| `data/tools.json` | **La base** (source de vérité) : outils dédoublonnés, catégorisés, avec install, notes et sources |
| `playbooks/*.md` | Fiches méthode par type d'entrée + `00-methode-generale.md` (pièges, formats de flag, habitudes des CTF français, checklist « bloqué ») + `01-raisonnements.md` (les 24 familles de déclics, générée) |
| `data/patterns.json` | 265 challenges résolus : énoncé, étapes, déclic, famille de raisonnement, outils, pièges, format du flag, lien du writeup |
| `.claude/skills/osint-ctf/` | Skill de résolution (triage → hypothèses → pivots → checklist), chargé automatiquement par Claude Code |
| `.mcp.json` | Déclare le serveur MCP pour Claude Code (ouvrir le dossier suffit) |
| `CLAUDE.md`, `.claude/` | Consignes, hooks (journal auto, garde-fous, environnement SSD) et commandes `/osint-*` pour Claude Code |
| `tools/` | `setup.sh` (SSD), `env.sh`, `osint-tool` (installations tracées), `kit.conf` (kit de base), `new-challenge.sh` |
| `ctf/` | Un dossier par challenge (modèle dans `ctf/_template/`) ; `preuves/` n'est pas versionné |
| `app/index.html` | L'app web (une seule page, sans dépendance) |
| `docs/` | Site généré pour GitHub Pages (ne pas éditer à la main) |
| `mcp-server/server.py` | Serveur MCP : expose la base et les fiches à Claude / un client MCP |
| `raw/` | Collectes brutes (GitHub, web/Reddit, writeups, newsletters, `patterns-*.json`) + `methodology.md` |
| `scripts/merge.py` | Fusionne `raw/` → `data/tools.json` (dédoublonnage, métadonnées GitHub, vérification des liens) |
| `scripts/merge_patterns.py`, `families.py`, `build_reasoning.py` | Fusion des writeups, classement en familles, génération de la fiche des déclics |
| `scripts/build.py` | Génère `docs/` |

## En CTF avec Claude Code (recommandé)

**Première fois** (SSD externe branché) :
```bash
git clone https://github.com/Crypt0nik/osint-toolbox && cd osint-toolbox
tools/setup.sh /Volumes/<TonSSD>     # crée l'environnement sur le SSD + installe le kit de base (10-15 min)
tools/ctf                            # lance Claude Code avec l'environnement SSD et les clés API
```
`tools/ctf --tor` démarre aussi Tor (liens `.onion` donnés par un challenge).

**Résolution automatique** : `/osint 404CTF 2026 | Titre | énoncé | 50 pts, 300 solves`. Claude fait le triage puis **calibre l'effort** :
- **Rapide** (facile) : seul, réponse en quelques minutes ;
- **Approfondi** : vague de 2-3 agents en parallèle ;
- **Acharné** (dur) : vagues successives d'agents (`osint-geoint`, `osint-people`, `osint-tech`, `osint-searcher`) avec un `osint-verifier` qui conteste les hypothèses, jusqu'au flag validé. Point d'étape toutes les 3 vagues.

**Sources branchées** (`.mcp.json`) : base osint-toolbox · navigateur **Playwright** (Yandex, Bing, Baidu, Lens, TinEye, Epieos, Overpass… profil persistant sur le SSD : tu peux t'y connecter une fois à tes comptes d'enquête) · **playwright-tor** · **Perplexity** et **Grok** (recherche sur X) si tu mets les clés dans `$OSINT_HOME/secrets.env` (créé au premier `tools/ctf`). Les API Perplexity et xAI sont facturées à l'usage, à part des abonnements.

**Image et vidéo** : serveur `media` → `reverse_image` (Google Lens + Yandex + Bing en parallèle via SerpApi, offre gratuite 250/mois) et `video_ask` (Gemini : vidéo locale ou YouTube, image + son, horodatages). Outils locaux gratuits (modèles en cache sur le SSD) : `ocr` (OCR Apple, bien meilleur que tesseract), `transcribe` (Whisper MLX), `geo-hint` (indice de pays StreetCLIP). Clés `SERPAPI_API_KEY` et `GEMINI_API_KEY` dans `secrets.env`.

**Méthode** : Claude et ses agents ne s'arrêtent jamais à un seul outil : 3 sources minimum en parallèle par piste, tout est consolidé dans `trouvailles.md` (recoupements, confiance, pivot suivant).

**Obsidian (optionnel)** : ouvre le dossier `ctf/` comme coffre Obsidian pour relire les challenges, les journaux et les cartes de pivots (bloc Mermaid de chaque writeup) avec la vue graphe. Inutile pendant le CTF : VS Code suffit.

**Moins de demandes d'autorisation** (optionnel, à ajouter toi-même dans `.claude/settings.local.json`) :
```json
{ "permissions": { "allow": ["WebSearch", "WebFetch", "mcp__playwright", "mcp__perplexity", "mcp__grok",
  "Bash(exiftool:*)", "Bash(magick:*)", "Bash(ffmpeg:*)", "Bash(yt-dlp:*)", "Bash(sherlock:*)", "Bash(maigret:*)",
  "Bash(holehe:*)", "Bash(dig:*)", "Bash(whois:*)", "Bash(curl:*)", "Bash(jq:*)", "Bash(tools/new-challenge.sh:*)"] } }
```
Tous les outils vont sur le SSD : un dossier `osint-env` si le SSD est en APFS, sinon un disque virtuel APFS `osint-env.sparsebundle` monté sur `/Volumes/OSINT-ENV`. Rien sur le disque du Mac. Tout supprimer = effacer ce dossier / ce fichier.

**Pendant le CTF** :
| Commande | Effet |
|---|---|
| `/osint 404CTF 2026 \| Un vol ? \| <énoncé>` | Résolution complète : dossier, triage, calibrage de la difficulté, agents en parallèle si besoin, vérification du flag |
| `/osint-stuck` | Relit le journal, passe la checklist et les 24 déclics, propose 3 pistes neuves |
| `/osint-tools image` | Outils de la base pour ce type d'entrée, avec ce qui est déjà installé |
| `/osint-writeup <flag>` | Writeup, ajout du challenge à la base de patterns (la toolbox apprend), nettoyage, commit |
| `/osint-cleanup` | Retire les outils installés en temporaire |

**Suivre Claude en direct** : ouvre `ctf/<event>/<challenge>/journal.md` en aperçu Markdown dans VS Code (Cmd+K V). Les commandes, recherches et appels à la base s'y ajoutent automatiquement (hook) ; Claude y écrit ses hypothèses, impasses, déclics et installations.

**Outils** : `osint-tool doctor | list | add [--temp] <conda|uv|go|git|npm|cargo> <spec> | rm <nom> | cleanup`. Claude installe lui-même les outils dont il a besoin, en temporaire, et les retire en fin de challenge. Un hook bloque toute installation hors SSD (`brew`, `pip`, `go install`, `npm -g`, `sudo`, `curl | sh`).

## Utiliser l'app

- En ligne : GitHub Pages (Settings → Pages → Branch `main`, dossier `/docs`).
- En local : `cd docs && python3 -m http.server 8000` puis http://localhost:8000
- Raccourci : `/` pour chercher. Les favoris restent dans le navigateur. L'URL `#image`, `#username`… ouvre directement une fiche.
- Le badge « lien à vérifier » signale un lien qui n'a pas pu être confirmé automatiquement.

## Brancher l'assistant IA (serveur MCP)

Prérequis : [uv](https://docs.astral.sh/uv/) (`brew install uv`).

**Claude Desktop** : Réglages → Développeur → Modifier la config, puis ajouter :

```json
{
  "mcpServers": {
    "osint-toolbox": {
      "command": "uv",
      "args": ["run", "--with", "mcp", "python", "/CHEMIN/VERS/osint-toolbox/mcp-server/server.py"]
    }
  }
}
```

Redémarrer Claude Desktop.

Outils exposés : `search_tools`, `tools_for_input`, `list_categories`, `list_playbooks`, `get_playbook`, `search_patterns` (challenges similaires déjà résolus), `list_reasoning_patterns` (les familles de déclics).

**Claude Code** : ouvrir le dossier du repo suffit, `.mcp.json` et le skill `osint-ctf` sont chargés automatiquement.

**App Claude (web/desktop)** : ajouter le skill `osint-ctf` (copie de `.claude/skills/osint-ctf/SKILL.md`) dans les réglages des skills.

Exemple de prompt en CTF : *« Voici l'énoncé et l'image. Lis d'abord la fiche méthode adaptée via osint-toolbox, puis propose-moi les pistes dans l'ordre. »*

### Option hors ligne (Ollama)
Sur un Mac M2 16 Go, un modèle 7-8B quantifié tourne correctement (ex. `ollama pull qwen2.5:7b`). Il réutilise le même serveur MCP via un client compatible (Open WebUI, LM Studio…). Il raisonne nettement moins bien que Claude, surtout sur la géolocalisation d'images : à garder comme dépannage sans connexion.

⚠️ Certains CTF interdisent l'IA : vérifier le règlement. L'app et les fiches suffisent alors.

## Mettre à jour la base

1. Ajouter des entrées dans un fichier de `raw/` (format : `raw/SCHEMA.md`), par exemple `raw/manual.json` à déclarer dans `PRIORITY` de `scripts/merge.py`.
2. `scripts/fetch_refs.sh refs` puis `python3 scripts/merge.py --refs refs`.
3. Writeups : ajouter un `raw/patterns-<thème>.json` (format `raw/PATTERNS_SCHEMA.md`), puis `python3 scripts/merge_patterns.py && python3 scripts/build_reasoning.py`.
4. `python3 scripts/build.py`.
5. Commit + push : GitHub Pages se met à jour.

## Règles
- Pas de marketplaces de données volées, pas de stalkerware, pas de services payants de doxxing.
- Outils de reconnaissance faciale signalés : usage limité aux personas fictifs de CTF.
- En CTF : ne jamais interagir avec les cibles (pas de DM, pas de reset de mot de passe).
