---
description: Clôt le challenge — writeup, ajout à la base de patterns, nettoyage des outils temporaires
argument-hint: [flag si pas encore noté]
---

Le challenge en cours (`ctf/.current`) est terminé. Flag éventuel : $ARGUMENTS

1. Mets à jour `flag.md` (flag, source, validation indépendante).
2. Écris `writeup.md` dans le dossier du challenge, en français, à partir de `enonce.md` et `journal.md` :
   énoncé résumé · démarche étape par étape (outil + action + ce qu'on a vu) · **le déclic** · impasses utiles à retenir · pièges · outils utilisés · flag · **carte des pivots** en bloc ```mermaid``` (`graph LR`, un nœud par identifiant, flèches = « a mené à ») — lisible sur GitHub, dans Obsidian et dans VS Code.
3. Ajoute le challenge à la base d'apprentissage : un objet au format de `raw/PATTERNS_SCHEMA.md` à la fin du tableau JSON `raw/patterns-team.json` (crée le fichier avec `[]` s'il n'existe pas). Mets `url` = chemin du writeup dans le repo (`ctf/.../writeup.md`) si le writeup n'est pas public, et `difficulty` selon le CTF. Vérifie que le JSON reste valide.
4. Régénère : `python3 scripts/merge_patterns.py && python3 scripts/build_reasoning.py && python3 scripts/build.py`.
5. Si des outils de la toolbox ont manqué ou se sont révélés très utiles, propose de les ajouter au kit (`tools/kit.conf`) ou à `raw/` ; ne modifie qu'avec l'accord de l'utilisateur.
6. Liste les outils temporaires (`osint-tool list`) et demande s'il faut les retirer maintenant (`osint-tool cleanup`) ou les garder pour un autre challenge du même CTF.
7. Lance `tools/new-challenge.sh --done`, puis propose un commit (`git add ctf/ raw/patterns-team.json data/ docs/ playbooks/` + message).
