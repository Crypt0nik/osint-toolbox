---
description: Outils de la base pour un type d'entrée, avec état d'installation sur le SSD
argument-hint: <type d'entrée ou mots-clés> (image, username, email, crypto-address, "telegram"...)
---

Demande : $ARGUMENTS

1. Si c'est un type d'entrée (image, video, username, email, phone, person-name, domain, ip, url, coordinates, crypto-address, plate, aircraft, vessel, company, document, social-account, wifi), appelle `tools_for_input`. Sinon `search_tools` avec ces mots-clés.
2. Pour chaque outil CLI ou librairie, vérifie s'il est disponible : `osint-tool has <commande>`.
3. Rends un tableau court : outil · ce qu'il fait · web / CLI · installé ? · commande `osint-tool add --temp ...` à lancer si besoin.
4. N'installe rien sans que ce soit utile au challenge en cours ; si c'est utile, installe en `--temp` et note **[install]** dans le journal.
