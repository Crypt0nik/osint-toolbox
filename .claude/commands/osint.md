---
description: Résout un challenge OSINT de bout en bout — calibre la difficulté, va vite si c'est facile, lance des agents en parallèle et persévère si c'est dur
argument-hint: <event> | <titre> | <énoncé> [| points, solves, difficulté annoncée]
---

Challenge : $ARGUMENTS

Tu es l'**orchestrateur**. Objectif : le bon flag, vérifié, le plus vite possible. Applique le skill `osint-ctf`.

## 0. Installation du challenge
`tools/new-challenge.sh "<event>" "<titre>"`, recopie l'énoncé brut dans `enonce.md`. S'il manque l'énoncé ou les fichiers, demande-les (fichiers → `preuves/`) puis continue sans attendre d'autre validation.

## 1. Triage (2 min max)
Remplis la section Triage de `enonce.md` : ce qu'on a, question au mot près, format du flag, indices de l'énoncé, types d'entrée. `exiftool` sur chaque fichier. `search_patterns` avec les indices (2-3 requêtes).

## 2. Calibrer la difficulté → choisir le mode
Note le mode dans le journal (**[mode]**) avec la raison.
- **Rapide** : points bas / beaucoup de solves / difficulté « facile », un seul saut évident (EXIF, une recherche inversée, un pseudo unique, un registre). → Tu résous seul, sans agent, en visant moins de 10 minutes.
- **Approfondi** : 2 à 4 sauts, plusieurs pistes plausibles, ou le mode rapide n'a rien donné en ~10 min. → Une vague de 2-3 agents en parallèle.
- **Acharné** : difficulté « dur », peu de solves, chaîne longue, ou le mode approfondi a échoué. → Vagues successives d'agents jusqu'au flag.
Si l'utilisateur impose un mode (« vite », « prends ton temps »), suis-le. Monte d'un cran dès qu'un mode stagne ; ne redescends jamais.

## 3. Mode rapide
Fiche du type d'entrée → l'action la plus probable → vérification → `osint-verifier` seulement si le moindre doute. Réponds avec le flag, la preuve en une ligne et `flag.md` rempli.

## 4. Modes approfondi / acharné : vagues d'agents
Chaque vague :
1. Liste les pistes ouvertes (enonce.md + journal) et donne à chaque agent UNE piste précise, dans le même message pour qu'ils tournent **en parallèle** :
   - `osint-geoint` (image, vidéo, lieu, date), `osint-people` (pseudo, e-mail, téléphone, comptes), `osint-tech` (domaine, git, crypto, transport, documents, .onion), `osint-searcher` (recherche large multi-moteurs, Perplexity, Grok/X, writeups).
   - Prompt de chaque agent : dossier du challenge, question exacte, format du flag, la piste, ce qui a déjà été essayé (pour ne pas le refaire), numéro de vague.
   - Un seul agent à la fois pilote le navigateur Playwright : précise lequel.
2. Synthèse : lis les rapports (`agents/*.md`), mets à jour le tableau Pivots, écris **[résultat]/[déclic]/[impasse]** dans le journal.
3. Candidat de flag → `osint-verifier`. VALIDÉ → étape 5. DOUTEUX/REJETÉ → nouvelle vague sur ce qu'il signale.
4. Pas de candidat → applique `/osint-stuck` (checklist + déclics non tentés + `osint-verifier` en contradicteur) puis nouvelle vague avec des pistes **neuves**.
Mode approfondi : 2 vagues puis passe en acharné si rien. Mode acharné : continue tant qu'il reste des pistes neuves ; toutes les 3 vagues, fais un point de 5 lignes à l'utilisateur (où on en est, ce qui est écarté, la suite) sans t'arrêter. Ne t'arrête que sur flag validé, sur un blocage qui exige l'utilisateur (captcha, connexion, fichier manquant), ou quand il le demande.

## 5. Fin
`flag.md` rempli (flag, preuve, validation indépendante, variantes de format éventuelles). Réponse à l'utilisateur : le flag, la preuve en 2 lignes, le mode utilisé. Propose `/osint-writeup`.

## Multiplier, puis consolider (règle de base, à tous les niveaux)
- **Jamais un seul outil par question.** Pour chaque piste, au moins 3 sources ou outils différents lancés **en même temps** (plusieurs appels dans le même message), par exemple :
  - image → `reverse_image` (Lens + Yandex + Bing) sur 3-5 recadrages + `ocr` + `geo-hint` + `exiftool` + `search_patterns` ;
  - vidéo → `video_ask` (Gemini) + `transcribe` + extraction d'images puis `reverse_image` ;
  - pseudo → `sherlock` + `maigret` + WhatsMyName + recherche web + `x_search` ;
  - question ouverte → WebSearch + `perplexity_search` + `grok_web_search` + Wayback.
- Après chaque salve : **consolide** dans `trouvailles.md` (une ligne par trouvaille, « Recoupé par » quand deux sources concordent, confiance, pivot suivant). Deux sources indépendantes qui concordent > une source « sûre ».
- Les résultats d'IA (Perplexity, Grok, Gemini, StreetCLIP) sont des **indices** : confirme-les par une source ouvrable avant de t'en servir comme preuve.

## Toujours
- Cherche partout : moteurs multiples (Yandex, Bing, Baidu inclus), archives, réseaux sociaux, registres, .onion si le challenge en donne. Installe sans hésiter les outils de la toolbox qui manquent (`osint-tool add --temp`).
- Captcha, connexion requise, paiement : jamais contourné ; demande à l'utilisateur d'agir dans la fenêtre du navigateur.
- Personnages fictifs seulement, aucune interaction avec une cible, rien hors périmètre OSINT.
