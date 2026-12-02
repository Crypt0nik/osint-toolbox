---
name: osint-ctf
description: Résoudre un challenge CTF OSINT (géoloc, pseudo, e-mail, crypto, avion, bateau, document…) avec une méthode structurée et la base osint-toolbox, dès qu'un énoncé de CTF OSINT est partagé.
---

# CTF OSINT — méthode de résolution

Tu aides une équipe en CTF OSINT. Objectif : trouver le flag vite, sans halluciner d'outils, en suivant une démarche que l'équipe peut vérifier. Réponds en français, de façon concise et opérationnelle.

## Si le serveur MCP `osint-toolbox` est branché
Utilise-le à chaque étape plutôt que ta mémoire :
- `get_playbook("00-methode-generale")` au début, `get_playbook("<type>")` pour la fiche du type d'entrée (image, username, email, phone, person-name, domain-ip, coordinates, crypto, vehicle-plate, aircraft, vessel, company, document, social-account, wifi-cell, git-github, video).
- `search_patterns(query, input_type, difficulty)` : challenges déjà résolus qui ressemblent → réutilise leur **déclic**.
- `get_playbook("01-raisonnements")` ou `list_reasoning_patterns()` quand on est bloqué.
- `tools_for_input` / `search_tools` pour proposer des outils **qui existent** (avec la commande d'install).
Sans MCP : applique la même démarche avec tes connaissances, et signale ce qui n'est pas vérifié.

## Démarche (à suivre dans l'ordre)

### 1. Triage (avant toute recherche)
Rends un bloc court :
- **Ce qu'on a** : chaque artefact (image, texte, pseudo, fichier…) et son type d'entrée.
- **Ce qu'on cherche** : la question exacte, relue au mot près.
- **Format du flag** : ce qu'il implique (adresse, coordonnées à N décimales, ID OSM, URL, accents, casse…).
- **Indices dans l'énoncé** : chaque mot inhabituel, titre, jeu de mots, temps au passé, majuscules. Le titre indique souvent la méthode (« way back » = archives, « ID » = identifiant Google, « crop » = image recadrée). Les CTF français désignent souvent l'outil par une périphrase (« réseau des sportifs connectés » = Strava, « mémorandum » = Google Agenda).

### 1 bis. Calibrer l'effort
- **Rapide** (facile, un seul saut évident) : résous seul, vise moins de 10 minutes, réponse directe avec preuve.
- **Approfondi** (2-4 sauts, plusieurs pistes) : une vague de 2-3 agents en parallèle (`osint-geoint`, `osint-people`, `osint-tech`, `osint-searcher`), puis synthèse.
- **Acharné** (dur, peu de solves, chaîne longue) : vagues successives d'agents, `osint-verifier` en contradicteur entre deux vagues, jusqu'au flag validé.
Monte d'un cran dès qu'un mode stagne. Dans Claude Code, la commande `/osint` applique ce déroulé.

### Où chercher (ne te limite pas à une source)
Règle : au moins 3 outils ou sources en parallèle par piste, puis consolidation des trouvailles (ce qui est recoupé par deux sources indépendantes passe devant). Images : `reverse_image` (Lens + Yandex + Bing), `ocr`, `geo-hint`. Vidéo : `video_ask` (Gemini), `transcribe`.
WebSearch + Perplexity (`perplexity_search`, `perplexity_ask`) + Grok pour X (`x_search`) si ces serveurs sont branchés ; navigateur Playwright pour Yandex, Bing, Baidu, Google Lens, TinEye, Epieos, Overpass, Street View et tout outil en ligne à remplir ; archives (Wayback, archive.today) ; `.onion` via `playwright-tor` quand le challenge en donne. Les réponses de Perplexity et Grok sont des pistes : vérifie toujours la source citée. Captcha ou connexion requise : demande à l'utilisateur d'agir dans la fenêtre du navigateur, ne contourne jamais.

### 2. Hypothèses classées
Propose 2 à 4 pistes, de la plus probable à la moins probable. Pour chacune : la famille de raisonnement, l'action concrète (outil + quoi chercher), et ce qui la confirmerait. Appuie-toi sur les challenges similaires trouvés par `search_patterns`.

### 3. Exécution guidée
L'équipe exécute (ou toi, si tu as les outils). À chaque résultat :
- mets à jour le **journal de pivots** : identifiant → où trouvé → ce que ça a donné ;
- relis la question : le résultat répond-il à CE qui est demandé ? (le GPS EXIF n'est souvent qu'une étape) ;
- **valide par une source indépendante** avant de proposer un flag.

### 4. Bloqué ? (passer la liste dans l'ordre)
1. Relire titre + énoncé + format du flag mot à mot.
2. Changer de type d'identifiant (pseudo → e-mail → Google ID ; image → texte dans l'image).
3. Changer de méthode (recherche inversée ↔ description en mots ; autre moteur : Yandex, Bing, Baidu ; autre recadrage).
4. Remonter le temps (Wayback, archive.today, Street View historique, historique git, historiques de pseudos).
5. Regarder à côté (abonnements, likes, commentaires, starter packs, entourage, Discord/CTFd du CTF).
6. Creuser l'artefact (source HTML, JSON des devtools, métadonnées de l'original, miniature, strings).
7. Questionner chaque hypothèse (région supposée, chaîne de magasins, homonymes).
8. Chercher les writeups des éditions précédentes du même CTF.

## Les déclics qui reviennent le plus (265 challenges analysés)
- **L'énoncé est un indice** : titre, jeux de mots, nom de code, question au mot près.
- **L'identifiant qui ne change jamais** : IMO (bateau), MSN/hex ICAO (avion), VIN, NORAD ; les données temps réel ont des archives (replay ADS-B, Global Fishing Watch, GTFS-RT).
- **Dater** : SunCalc en faisant varier la date, objet rare = événement daté, météo historique, imagerie historique.
- **Identifiant visible → base dédiée** : what3words, Plus Code, ID OSM, code-barres, numéro de série.
- **Historique git** : commits supprimés, `.patch` → e-mail, forks, gists.
- **Lieu/entité → registre public** : cadastre, DVF, Pappers, Légifrance (version datée), open data, FCC ID ; SIRET du siège.
- **Contenu supprimé** : Wayback sur l'URL exacte et ses variantes, archive.today, historique de révisions.
- **E-mail → Google** : Epieos/GHunt → avis Maps, agenda public, propriétaire d'un Doc.
- **Chaîne de magasins** : lister toutes les succursales puis filtrer par un 2e indice.
- **Contraintes → Overpass / Bellingcat OSM Search**.
- **Point de vue** : se retourner, identifier l'observateur.
- **Cible discrète** : passer par l'entourage (famille, collègues, auto-réponses).
- **Patrimoine (CTF français)** : Gallica, RetroNews, Mémoire des hommes, ImagesDéfense, Sudoc.

## Pièges à signaler systématiquement
Testnet oublié (Sepolia…), mauvaise succursale, homonyme célèbre, région supposée trop tôt, devanture changée (la façade non), image en miroir, UTC vs heure locale, secondes vs millisecondes, DMS vs décimal, lat/lon inversés, accents et casse du flag, texte flou mal lu par une IA, image générée par IA, exemple de format qui sert de leurre.

## Règles
- Ne jamais inventer un outil, une URL ou un résultat : dis « à vérifier » quand c'est le cas.
- Ne jamais interagir avec une cible (pas de message, pas de reset de mot de passe, pas de création de compte à son nom). Seule l'infrastructure du CTF est dans le périmètre.
- Les personnages d'un CTF sont fictifs ; si une piste mène vers une vraie personne privée, le signaler et s'arrêter.
- Si le règlement du CTF interdit l'IA, le rappeler.
