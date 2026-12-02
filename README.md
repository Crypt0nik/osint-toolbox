<p align="center">
  <img src="assets/banner.svg" alt="OSINT Toolbox — pars de ce que tu as, on te dit quoi lancer" width="100%">
</p>

<p align="center">
  <a href="https://crypt0nik.github.io/osint-toolbox/"><img src="https://img.shields.io/badge/app-en%20ligne-e3120b?style=for-the-badge&logo=githubpages&logoColor=white" alt="App en ligne"></a>
  <img src="https://img.shields.io/badge/outils-844-22d3ee?style=for-the-badge" alt="844 outils">
  <img src="https://img.shields.io/badge/challenges%20résolus-265-22d3ee?style=for-the-badge" alt="265 challenges">
  <img src="https://img.shields.io/badge/agents-5-22d3ee?style=for-the-badge" alt="5 agents">
  <br>
  <img src="https://img.shields.io/badge/Claude%20Code-ready-d97757?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Code">
  <img src="https://img.shields.io/badge/MCP-6%20serveurs-8957e5?style=flat-square" alt="MCP">
  <img src="https://img.shields.io/badge/macOS-Apple%20Silicon-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/outils-sur%20SSD%20externe-3fb950?style=flat-square" alt="SSD">
  <img src="https://img.shields.io/badge/langue-français-0055a4?style=flat-square" alt="Français">
</p>

<p align="center">
  <a href="#-démarrage-en-3-commandes"><b>Démarrage</b></a> ·
  <a href="#-comment-claude-résout-un-challenge"><b>Fonctionnement</b></a> ·
  <a href="#️-commandes"><b>Commandes</b></a> ·
  <a href="#️-sources-branchées"><b>Sources</b></a> ·
  <a href="#-lapp-web"><b>App</b></a> ·
  <a href="#️-architecture"><b>Architecture</b></a>
</p>

---

> **Une boîte à outils OSINT pensée pour gagner des CTF.** Tu donnes l'énoncé, Claude calibre la difficulté : réponse en quelques minutes si c'est facile, vagues d'agents en parallèle jusqu'au flag si c'est dur. Tout ce qu'il fait s'écrit en direct dans un journal que tu suis dans VS Code.

<table>
<tr>
<td width="25%" valign="top">

### 🧰 844 outils
Dédoublonnés, notés de 1 à 3 pour leur utilité en CTF, avec commande d'install et état de maintenance (étoiles, archivé).

</td>
<td width="25%" valign="top">

### 🧠 265 challenges
Résolus et décortiqués depuis des writeups publics : énoncé, étapes, **déclic**, pièges, format du flag.

</td>
<td width="25%" valign="top">

### 🔑 24 déclics
Les familles de raisonnement qui reviennent d'un CTF à l'autre, classées par fréquence, avec exemples.

</td>
<td width="25%" valign="top">

### 🤖 5 agents
Géoloc, personnes, technique, recherche large, vérificateur. Lancés en parallèle, ils consolident tout.

</td>
</tr>
</table>

## 🎬 À quoi ça ressemble

<p align="center">
  <img src="assets/demo.svg" alt="Démo d'une session /osint (fictive)" width="88%">
</p>
<p align="center"><sub>Démo illustrative d'une session — challenge et flag fictifs.</sub></p>

---

## 🚀 Démarrage en 3 commandes

```bash
git clone https://github.com/Crypt0nik/osint-toolbox && cd osint-toolbox
tools/setup.sh /Volumes/<TonSSD>     # environnement + kit de base sur le SSD (10-15 min, une seule fois)
tools/ctf                            # lance Claude Code prêt pour le CTF
```

Puis, dans Claude :

```text
/osint 404CTF 2026 | Titre du challenge | <énoncé collé> | 50 pts, 300 solves
```

Ouvre `ctf/<event>/<challenge>/journal.md` dans VS Code et fais **`Cmd+K` puis `V`** : tu suis l'enquête en direct.

<details>
<summary><b>🔐 Clés API (optionnelles) — où et lesquelles</b></summary>
<br>

Le premier `tools/ctf` crée `$OSINT_HOME/secrets.env` **sur le SSD** (jamais dans le repo). Décommente ce que tu as :

| Clé | Débloque | Coût |
|---|---|---|
| `SERPAPI_API_KEY` | `reverse_image` : Google Lens + Yandex + Bing en parallèle | gratuit (250 recherches/mois) |
| `GEMINI_API_KEY` | `video_ask` : questions sur une vidéo ou un YouTube, image + son | offre gratuite |
| `PERPLEXITY_API_KEY` | `perplexity_search`, `perplexity_ask`, `perplexity_research` | API à l'usage |
| `XAI_API_KEY` | `x_search` (Grok fouille X), `grok_web_search` | API à l'usage |
| `SHODAN_API_KEY` | Shodan en ligne de commande | gratuit / payant |

Sans aucune clé, tout le reste fonctionne.
</details>

<details>
<summary><b>⚡ Moins de demandes d'autorisation</b></summary>
<br>

À ajouter toi-même dans `.claude/settings.local.json` (non versionné) :

```json
{ "permissions": { "allow": ["WebSearch", "WebFetch", "mcp__playwright", "mcp__perplexity", "mcp__grok", "mcp__media",
  "Bash(exiftool:*)", "Bash(magick:*)", "Bash(ffmpeg:*)", "Bash(yt-dlp:*)", "Bash(sherlock:*)", "Bash(maigret:*)",
  "Bash(holehe:*)", "Bash(dig:*)", "Bash(whois:*)", "Bash(curl:*)", "Bash(jq:*)", "Bash(ocr:*)", "Bash(transcribe:*)",
  "Bash(geo-hint:*)", "Bash(tools/new-challenge.sh:*)"] } }
```
Les garde-fous (hook) restent actifs : aucune installation hors SSD, pas de `sudo`.
</details>

---

## 🧠 Comment Claude résout un challenge

`/osint` fait le triage, **estime la difficulté** puis choisit le niveau d'effort. Il monte d'un cran dès qu'un mode stagne, et ne redescend jamais.

```mermaid
flowchart TD
    A["📥 /osint énoncé + fichiers"] --> B["🔎 Triage<br/>question au mot près · format du flag<br/>indices de l'énoncé · exiftool · challenges similaires"]
    B --> C{"⚖️ Difficulté ?"}
    C -->|"facile · 1 saut évident"| R["⚡ RAPIDE<br/>Claude seul · < 10 min"]
    C -->|"2-4 sauts · plusieurs pistes"| P["🔬 APPROFONDI<br/>1 vague de 2-3 agents"]
    C -->|"dur · peu de solves"| H["🔥 ACHARNÉ<br/>vagues successives d'agents"]
    R -->|"rien en 10 min"| P
    P -->|"2 vagues sans flag"| H
    R --> V
    P --> V
    H --> V{"🛡️ osint-verifier"}
    V -->|"DOUTEUX / REJETÉ"| H
    V -->|"VALIDÉ ✓"| F["🏁 Flag + preuve<br/>flag.md · /osint-writeup"]

    style R fill:#0f3d2e,stroke:#3fb950,color:#e6edf3
    style P fill:#3d2f0f,stroke:#e3b341,color:#e6edf3
    style H fill:#3d1414,stroke:#f85149,color:#e6edf3
    style F fill:#0b2a3a,stroke:#22d3ee,color:#e6edf3
```

### 🌊 Une vague d'agents

Chaque agent reçoit **une piste précise** et ce qui a déjà été essayé. Règle d'or : **jamais un seul outil par question**, au moins 3 sources en parallèle, puis tout est **consolidé** dans `trouvailles.md`.

```mermaid
sequenceDiagram
    autonumber
    participant O as 🎯 Orchestrateur
    participant G as 🗺️ osint-geoint
    participant S as 🌐 osint-searcher
    participant T as ⚙️ osint-tech
    participant V as 🛡️ osint-verifier
    O->>G: piste « lieu de la photo »
    O->>S: piste « texte du panneau »
    O->>T: piste « métadonnées + domaine »
    par en parallèle
        G->>G: reverse_image ×5 · ocr · geo-hint · Street View
        S->>S: WebSearch · Perplexity · Grok/X · Yandex · Wayback
        T->>T: exiftool · crt.sh · dig · waybackurls
    end
    G-->>O: rapport + trouvailles (confiance)
    S-->>O: rapport + trouvailles
    T-->>O: rapport + trouvailles
    O->>O: consolide trouvailles.md · met à jour les pivots
    O->>V: candidat de flag
    V-->>O: VALIDÉ ✓ / DOUTEUX → nouvelle vague
```

<table>
<tr>
<td width="20%" align="center">🗺️<br><b>osint-geoint</b><br><sub>image · vidéo · lieu · date</sub></td>
<td width="20%" align="center">👤<br><b>osint-people</b><br><sub>pseudo · e-mail · tél · réseaux</sub></td>
<td width="20%" align="center">⚙️<br><b>osint-tech</b><br><sub>DNS · git · crypto · avions · bateaux · .onion</sub></td>
<td width="20%" align="center">🌐<br><b>osint-searcher</b><br><sub>multi-moteurs · Perplexity · Grok · writeups</sub></td>
<td width="20%" align="center">🛡️<br><b>osint-verifier</b><br><sub>contradicteur · valide le flag</sub></td>
</tr>
</table>

---

## ⌨️ Commandes

| Commande | Ce qu'elle fait |
|---|---|
| **`/osint`** `event \| titre \| énoncé \| pts, solves` | Résolution complète : dossier, triage, calibrage, agents, vérification du flag |
| **`/osint-stuck`** | Relit le journal, passe la checklist « bloqué » et les 24 déclics, propose 3 pistes **neuves** |
| **`/osint-tools`** `image` | Outils de la base pour ce type d'entrée, avec ce qui est déjà installé |
| **`/osint-writeup`** `<flag>` | Writeup + **carte Mermaid des pivots**, ajout du challenge à la base (la toolbox apprend), nettoyage, commit |
| **`/osint-cleanup`** | Retire les outils installés en temporaire |

### 👀 Suivre en direct

Chaque challenge a son dossier. Le journal se remplit **tout seul** (hook) avec les commandes, recherches, pages lues et agents lancés ; Claude y ajoute ses hypothèses et déclics.

```text
ctf/404ctf-2026/le-tour-du-quartier/
├── enonce.md        énoncé brut · triage · pistes classées
├── journal.md       chronologie horodatée  ← à ouvrir en aperçu
├── trouvailles.md   tout ce qui a été trouvé, recoupé, noté
├── agents/          rapport de chaque agent, vague par vague
├── preuves/         images, recadrages, captures (non versionné)
└── flag.md          flag · preuve · validation indépendante
```

```markdown
- `14:32:05` [agent] osint-geoint : géoloc de la devanture
- `14:32:41` [cmd] `ocr preuves/crop-enseigne.jpg --lang fr-FR` → 0.98  BOULANGERIE …
- `14:33:02` [outil] reverse_image preuves/crop-facade.jpg → 12 correspondances
- `14:34` **[déclic]** même façade sur Street View 2019, plaque de rue lisible
```

---

## 🛰️ Sources branchées

```mermaid
flowchart LR
    C(("🤖 Claude Code<br/>+ 5 agents"))
    C --- K["📚 osint-toolbox<br/>outils · fiches · 265 challenges"]
    C --- M["🖼️ media<br/>reverse_image · video_ask"]
    C --- W["🌐 playwright<br/>Yandex · Baidu · Lens · Epieos · Overpass"]
    C --- TOR["🧅 playwright-tor<br/>.onion du challenge"]
    C --- P["🔎 perplexity"]
    C --- X["𝕏 grok<br/>recherche sur X"]
    C --- L["💻 local · SSD<br/>ocr · transcribe · geo-hint<br/>exiftool · sherlock · maigret…"]

    style C fill:#2b1d0e,stroke:#d97757,color:#fff
    style K fill:#0b2a3a,stroke:#22d3ee,color:#e6edf3
    style L fill:#0f3d2e,stroke:#3fb950,color:#e6edf3
```

| Source | Ce qu'elle apporte | Clé |
|---|---|---|
| **osint-toolbox** (MCP) | `search_tools`, `tools_for_input`, `get_playbook`, `search_patterns`, `list_reasoning_patterns` | — |
| **media** (MCP) | `reverse_image` : Lens + Yandex + Bing en un appel · `video_ask` : Gemini lit image **et** son, horodatages | SerpApi · Gemini |
| **playwright** (MCP) | Un vrai navigateur piloté : tous les outils en ligne à remplir. Profil persistant sur le SSD | — |
| **playwright-tor** (MCP) | Même navigateur via Tor (`tools/ctf --tor`), pour les `.onion` donnés par un challenge | — |
| **perplexity** (MCP) | Recherche web avec sources, deuxième avis | Perplexity |
| **grok** (MCP) | `x_search` : fouille X sans compte, posts et liens · `grok_web_search` | xAI |
| **ocr** (local) | OCR d'Apple (Vision / Live Text) : texte flou, en biais, écritures asiatiques | — |
| **transcribe** (local) | Whisper sur la puce Apple : langue détectée + texte horodaté | — |
| **geo-hint** (local) | StreetCLIP : indice de pays ou choix parmi tes hypothèses | — |

> [!NOTE]
> Les réponses d'IA (Perplexity, Grok, Gemini, StreetCLIP) sont des **indices**. Elles ne comptent comme preuve qu'une fois recoupées par une source ouvrable.

---

## 💾 Tout sur le SSD, rien sur le Mac

```mermaid
flowchart LR
    S["tools/setup.sh /Volumes/SSD"] --> Q{"SSD en APFS ?"}
    Q -->|oui| D["📁 SSD/osint-env"]
    Q -->|"non (exFAT…)"| I["💿 disque virtuel APFS<br/>osint-env.sparsebundle<br/>monté sur /Volumes/OSINT-ENV"]
    D --> E["micromamba · uv · go · node<br/>kit de base · modèles · navigateur · clés"]
    I --> E
```

- **Kit permanent** (`tools/kit.conf`) : exiftool, exiv2, ffmpeg, imagemagick, poppler, qpdf, mediainfo, tesseract, jq, tor, sherlock, maigret, holehe, ghunt, instaloader, yt-dlp, unfurl, waybackurls, gau, subfinder.
- **Outils ponctuels** : Claude installe lui-même ce qui manque, en **temporaire**, et le retire en fin de challenge.
- **Garde-fous** : un hook bloque `brew install`, `pip install`, `go install`, `npm -g`, `cargo install`, `sudo`, `curl | sh`.

```bash
osint-tool doctor                                   # état du SSD et du kit
osint-tool add --temp uv socialscan                 # outil ponctuel (Python)
osint-tool add --temp go github.com/sundowndev/phoneinfoga/v2@latest phoneinfoga
osint-tool cleanup                                  # retire tous les temporaires
osint-tool tor start                                # Tor local sur 127.0.0.1:9050
```

Tout supprimer = effacer `osint-env` (ou `osint-env.sparsebundle`) sur le SSD.

---

## 🌐 L'app web

**→ [crypt0nik.github.io/osint-toolbox](https://crypt0nik.github.io/osint-toolbox/)** — sans IA, utilisable même quand le règlement l'interdit.

<table>
<tr>
<td width="50%"><img src="assets/app-outils.png" alt="Outils et fiche méthode pour une image"></td>
<td width="50%"><img src="assets/app-challenges.png" alt="Challenges résolus, du plus dur au plus facile"></td>
</tr>
<tr>
<td align="center"><sub>« J'ai une image » → fiche méthode + 124 outils triés</sub></td>
<td align="center"><sub>Challenges résolus : déclic, étapes, pièges</sub></td>
</tr>
</table>

- Clique sur ce que le challenge te donne, ou **« Bloqué ? »** / **« Les 24 déclics »**.
- `/` pour chercher · favoris gardés dans le navigateur · `#image`, `#username`… ouvre directement une fiche.
- Badge « lien à vérifier » : lien non confirmé automatiquement.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    subgraph COLLECTE["1 · Collecte"]
        GH["GitHub<br/>awesome-lists + niches"]
        WEB["Web · Reddit<br/>Bellingcat · OSINT Framework"]
        NL["Newsletters OSINT"]
        WU["Writeups CTF<br/>DIVER · 404CTF · UIUCTF…"]
    end
    subgraph BASE["2 · Base"]
        TJ[("data/tools.json")]
        PJ[("data/patterns.json")]
        PB["playbooks/*.md"]
    end
    subgraph USAGE["3 · Usage"]
        APP["🌐 App GitHub Pages"]
        MCP["🔌 Serveur MCP"]
        CC["🤖 Claude Code<br/>skill · agents · hooks"]
    end
    GH & WEB & NL --> MERGE["merge.py<br/>dédoublonnage · stars · liens vérifiés"] --> TJ
    WU --> MP["merge_patterns.py<br/>familles de déclics"] --> PJ
    PJ --> PB
    TJ & PJ & PB --> APP & MCP
    MCP --> CC
    CC -->|"/osint-writeup"| PJ
```

<details>
<summary><b>📂 Contenu du repo</b></summary>
<br>

| Chemin | Rôle |
|---|---|
| `data/tools.json` | **La base** : outils dédoublonnés, catégorisés, install, notes, sources |
| `data/patterns.json` | 265 challenges résolus : énoncé, étapes, déclic, famille, outils, pièges, flag, lien |
| `playbooks/` | Fiches par type d'entrée · `00-methode-generale` (pièges, formats, habitudes des CTF français, checklist) · `01-raisonnements` (24 déclics, générée) |
| `CLAUDE.md` · `.claude/` | Consignes, skill `osint-ctf`, 5 agents, commandes `/osint*`, hooks (journal, garde-fous, environnement) |
| `.mcp.json` · `mcp-server/` | Serveurs MCP : `server.py` (base), `media.py` (SerpApi, Gemini), `grok_x.py` (xAI) |
| `tools/` | `setup.sh`, `ctf`, `env.sh`, `osint-tool`, `kit.conf`, `new-challenge.sh`, `ocr`, `transcribe`, `geo-hint` |
| `ctf/` | Un dossier par challenge (modèle dans `_template/`) |
| `app/` · `docs/` | App web · site généré pour GitHub Pages (ne pas éditer à la main) |
| `raw/` · `scripts/` | Collectes brutes et scripts de fusion / génération |
| `assets/` | Images du README |
</details>

<details>
<summary><b>🔄 Mettre à jour la base</b></summary>
<br>

```bash
# Outils : ajouter des entrées dans raw/*.json (format raw/SCHEMA.md)
scripts/fetch_refs.sh refs && python3 scripts/merge.py --refs refs

# Challenges : ajouter raw/patterns-<thème>.json (format raw/PATTERNS_SCHEMA.md)
python3 scripts/merge_patterns.py && python3 scripts/build_reasoning.py

# Site
python3 scripts/build.py && git commit -am "maj base" && git push   # GitHub Pages se met à jour
```
`/osint-writeup` fait tout ça automatiquement pour chaque challenge que vous résolvez.
</details>

<details>
<summary><b>🔌 Utiliser sans Claude Code (Claude Desktop, autre client MCP)</b></summary>
<br>

Claude Desktop → Réglages → Développeur → Modifier la config :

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

Pour l'app Claude, ajoute le skill `osint-ctf` (copie de `.claude/skills/osint-ctf/SKILL.md`). Un client local (Open WebUI, LM Studio + Ollama) peut réutiliser le même serveur MCP hors ligne, avec un raisonnement nettement plus faible.
</details>

---

## ⚖️ Règles du jeu

> [!IMPORTANT]
> - **Aucune interaction avec une cible** : pas de message, pas de reset de mot de passe, pas de création de compte. Seule l'infrastructure du CTF est dans le périmètre.
> - **Personnages fictifs uniquement** : si une piste mène à une vraie personne privée, on s'arrête.
> - **Captcha, connexion, paiement** : jamais contournés, l'humain agit dans la fenêtre du navigateur.
> - **`.onion`** : seulement ceux donnés par le challenge, en lecture seule.
> - **Hors base** : pas de marketplace de données volées, pas de stalkerware, pas de doxxing.
> - Certains CTF **interdisent l'IA** : vérifier le règlement. L'app et les fiches suffisent alors.

<p align="center">
  <br>
  <sub>Construit pour la team <b>Crypt0nik</b> · sources : GitHub, communautés OSINT, writeups publics, The OSINT Newsletter</sub>
</p>
