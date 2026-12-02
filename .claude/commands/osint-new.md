---
description: Démarre un challenge OSINT — dossier, journal en direct, triage et pistes classées
argument-hint: <event> | <titre du challenge> [| énoncé collé]
---

Démarre un nouveau challenge avec le skill `osint-ctf`.

Arguments reçus : $ARGUMENTS
(format : `event | titre | énoncé éventuel` ; s'il manque l'event ou le titre, demande-les en une question.)

1. Lance `tools/new-challenge.sh "<event>" "<titre>"`. Le dossier devient le challenge en cours ; à partir de maintenant le hook ajoute tes commandes et recherches à son `journal.md`.
2. Si l'énoncé n'est pas fourni, demande à l'utilisateur de le coller (et de déposer les fichiers dans `preuves/`), puis attends.
3. Recopie l'énoncé **brut** dans `enonce.md`, liste les fichiers de `preuves/`.
4. Triage (section « Triage » de `enonce.md`) : ce qu'on a, la question relue au mot près, ce qu'implique le format du flag, chaque indice de l'énoncé (titre, mots inhabituels, périphrases), les types d'entrée.
5. Consulte la base : `get_playbook("00-methode-generale")`, la fiche de chaque type d'entrée, puis `search_patterns` avec les indices clés (2 ou 3 requêtes). Note les challenges similaires et leur déclic.
6. Écris 2 à 4 **pistes classées** dans `enonce.md` (famille de raisonnement, action concrète, ce qui la confirmerait).
7. Ajoute au journal une entrée **[hypothèse]** par piste, puis attaque la première, sauf si l'utilisateur veut valider avant.

Pour les fichiers fournis : `exiftool -a -u -g1` sur chacun d'abord (noter le résultat).
