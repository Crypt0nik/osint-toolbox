# osint-toolbox — consignes pour Claude Code

Repo d'une équipe de CTF OSINT (Arthur, Patrick). Réponds en français, concis et opérationnel.
Pour résoudre un challenge : skill `osint-ctf` + serveur MCP `osint-toolbox` (base d'outils, fiches méthode, 265 challenges résolus).

## Travailler sur un challenge
- Un challenge = un dossier `ctf/<event>/<challenge>/` (`enonce.md`, `journal.md`, `trouvailles.md`, `preuves/`, `flag.md`, `agents/`). On le crée avec `/osint-new`. Le challenge en cours est dans `ctf/.current`.
- Tout ce que tu produis (images recadrées, téléchargements, exports, captures) va dans `preuves/` du challenge en cours.
- **Journal** : le hook ajoute tout seul tes commandes, recherches, pages lues et appels MCP à `journal.md`. Toi, tu y ajoutes (outil Edit, en fin de fichier) le raisonnement, une ligne par entrée :
  `- \`HH:MM\` **[hypothèse]** …` puis **[résultat]**, **[impasse]**, **[déclic]**, **[install]**, **[flag]**.
  Écris une entrée au moins à chaque changement de piste, et mets à jour le tableau « Pivots » quand tu trouves un identifiant. L'utilisateur suit ce fichier en direct dans VS Code : il doit pouvoir comprendre où tu en es sans lire le terminal.
- Avant de proposer un flag : relis la question et le format, valide par une source indépendante, remplis `flag.md`.
- Commandes : **`/osint`** (résolution complète : triage, calibrage rapide / approfondi / acharné, vagues d'agents), `/osint-stuck`, `/osint-tools`, `/osint-writeup`, `/osint-cleanup`.

## Multi-agents et sources
- Agents (`.claude/agents/`) : `osint-geoint`, `osint-people`, `osint-tech`, `osint-searcher`, `osint-verifier`. Lance-les **en parallèle** (plusieurs dans le même message), une piste précise chacun, avec ce qui a déjà été essayé. Rapports dans `agents/` du challenge.
- Un seul agent à la fois pilote le navigateur Playwright (profil persistant sur le SSD, partagé).
- **Multiplier puis consolider** : jamais un seul outil par question ; au moins 3 sources/outils en parallèle par piste, puis chaque trouvaille dans `trouvailles.md` (source, recoupement, confiance, pivot suivant). Résultats d'IA = indices à confirmer.
- Serveurs MCP (`.mcp.json`) : `osint-toolbox`, `media` (`reverse_image` Lens+Yandex+Bing via SerpApi, `video_ask` vidéo/YouTube via Gemini), `playwright` (navigateur pour outils en ligne et moteurs non couverts par WebSearch), `playwright-tor` (après `osint-tool tor start`), `perplexity`, `grok` et `media` (si clés dans `$OSINT_HOME/secrets.env`). S'ils ne répondent pas, continue sans eux.
- Lancer Claude via `tools/ctf` (charge l'environnement SSD et les clés).
- Captcha, connexion, paiement : jamais contournés ; demande à l'utilisateur d'agir dans la fenêtre du navigateur.
- `.onion` : uniquement ceux donnés par le challenge, en lecture seule, jamais de marketplace ni de téléchargement hors fichiers du challenge.

## Outils : uniquement sur le SSD externe, via `osint-tool`
- Rien ne s'installe sur le disque du Mac. L'environnement (`tools/env.sh`, chargé par le hook de session) redirige tout vers le SSD. Un hook bloque `brew install`, `pip install`, `go install`, `npm -g`, `cargo install`, `sudo`, `curl | sh`.
- Outils locaux du repo (sur le PATH, modèles en cache sur le SSD) : `ocr <image> [--lang ja-JP]` (OCR Apple), `transcribe <audio|vidéo>` (Whisper MLX, langue + texte horodaté), `geo-hint <image> [--labels ...]` (indice de pays StreetCLIP).
- Kit de base déjà installé et permanent (`tools/kit.conf`) : exiftool, ffmpeg, imagemagick, poppler, qpdf, tesseract, sherlock, maigret, holehe, ghunt, yt-dlp, unfurl, waybackurls, gau, subfinder…
- **Besoin d'un autre outil de la toolbox ? Installe-le sans hésiter, en temporaire** : `osint-tool add --temp <conda|uv|go|git|npm|cargo> <spec> [nom]` (la commande d'install est souvent dans la base : `search_tools`). Note **[install]** dans le journal.
- En fin de challenge (`/osint-writeup`) ou quand l'utilisateur le demande : `osint-tool cleanup` retire tous les temporaires. `osint-tool doctor` pour l'état.
- `.osint.conf` absent (première utilisation) : demande à l'utilisateur le chemin de son SSD (`/Volumes/...`), puis `tools/setup.sh <chemin>`. SSD débranché : préviens et n'installe rien.
- Outils qui demandent un compte ou une clé (GHunt, Shodan…) : explique à l'utilisateur ce qu'il doit faire, ne crée jamais de compte toi-même.

## Règles CTF
- Ne jamais interagir avec une cible : pas de message, pas de reset de mot de passe, pas de création de compte à son nom. Seule l'infrastructure du CTF est dans le périmètre.
- Les personnages sont fictifs ; si une piste mène vers une vraie personne privée, signale-le et arrête.
- Hors périmètre OSINT : pas de cassage de mot de passe ni d'exploitation de faille, sauf si le challenge est explicitement dans une autre catégorie et que l'utilisateur le demande.
- Si le règlement du CTF interdit l'IA, rappelle-le.

## Maintenance de la base
`raw/` → `scripts/merge.py`, `scripts/merge_patterns.py`, `scripts/build_reasoning.py` → `data/`, `playbooks/01-raisonnements.md` → `scripts/build.py` → `docs/` (GitHub Pages). Ne jamais éditer `docs/` à la main.
