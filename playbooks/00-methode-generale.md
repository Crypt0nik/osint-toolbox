# Méthode générale (tout challenge)

## Les 5 premières minutes
1. **Lire l'énoncé 3 fois.** Chaque mot est un indice : le titre (« ID Exposed » = Google ID, « way back » = archives, « forbidden app »), les noms, les dates, les jeux de mots, les détails « inutiles » (« il adore son chat » = nom du chat = réponse secrète).
2. **Lire le format du flag AVANT de chercher.** Il dit quel type de réponse est attendu : `MCTF{numero_rue_ville}` = adresse précise, `wctf{46.546,-87.389}` = coordonnées à 3 décimales, `HEXA{3975813161}` = ID de nœud OSM, URL complète, ID de chaîne YouTube…
3. **Inventorier chaque artefact** : coins de l'image, métadonnées, source de la page, réponses JSON, pseudos visibles sur les captures, avatars.
4. Ouvrir un **journal de pivots** (identifiant → où trouvé → ce que ça a donné). Les impasses resservent quand on bloque.

## Démarche
- **Investigation → élimination → validation** : pays → région → ville → rue → point exact.
- Ne jamais soumettre sans **valider par une source indépendante** (correspondance Street View, 2e photo, page archivée).
- Relier chaque profil à la cible par **au moins 2 liens indépendants** (même photo, mêmes amis, mêmes centres d'intérêt).
- Le contexte du CTF est un indice (ville de l'événement, langue des auteurs)… mais ne pas s'y enfermer.

## Pièges récurrents
- **S'arrêter à la première réponse plausible** : le GPS EXIF pointait vers La Canée, la réponse était l'aéroport à 142 km (Hexa « Bonbon »). Relire la question après chaque résultat.
- **Biais régional** : Google te sert des résultats locaux, et on suppose trop tôt la région du CTF. Tester Yandex, Bing, Baidu (Chine), Naver (Corée), Seznam (Tchéquie).
- **Mauvais réseau** : une adresse `0x…` peut vivre sur un testnet (Sepolia, Ropsten).
- **Fausses pistes** : homonymes célèbres, comptes leurres, même pseudo chez quelqu'un d'autre.
- **Données périmées** : prix sur TheFork/TripAdvisor anciens, devantures qui changent (les **façades**, elles, ne changent pas), date du Street View ≠ date de la photo.
- **Plusieurs succursales** d'une même enseigne : les vérifier toutes.
- **L'IA lit mal le texte flou** : vérifier à la main.
- **Orthographe** : nom d'entreprise ≠ nom de domaine, translittérations, accents conservés dans le flag (`frédéric`).
- **Unités** : UTC vs heure locale, secondes vs millisecondes, DMS vs décimal, lat/lon inversés, signe S/O.
- **Image en miroir** (selfies, reflets) : retourner avant de lire le texte.
- **Énumérer ≠ valider** : chaque hit de Sherlock/Maigret se vérifie à la main.
- **Ne jamais interagir avec la cible** (pas de DM, pas de reset de mot de passe : disqualification chez Trace Labs).

## Habitudes de format de flag
- Minuscules/majuscules, `_` vs `-`, apostrophes devenues `_` (`avenue_de_l_europe`), accents gardés.
- Coordonnées : arrondi vs troncature, nombre de décimales, ordre lat,lon.
- Flag parfois **assemblé** à partir de fragments (TXT SPF + DMARC, morceaux base64, commandes de bot Discord).
- Soumissions illimitées → tester les variantes. Limitées → demander une précision aux admins.

## Gagner du temps
- Ouvrir en parallèle Google Lens + Yandex + Bing + TinEye sur le **même recadrage**.
- Chercher les **fragments de texte entre guillemets**, en testant les deux lectures des lettres ambiguës.
- Utiliser les **vues JSON/API natives** : Reddit `.json`, WordPress `/wp-json/`, FastAPI `/docs`, `api.github.com/users/<u>/events/public`, onglet Network des devtools.
- Street View « Voir plus de dates » et Esri Wayback pour « au moment de la photo ».
- Overpass Turbo dès qu'on peut exprimer une contrainte (A à moins de X m de B dans la zone R).
- Wikimedia Commons (coordonnées sur les pages de fichiers), Flickr, légendes de banques d'images (lieu + date).
- Capture d'écran de tout. Prendre les flags faciles en premier.

## Habitudes des CTF français (404CTF, Bleuet de France, HUNT, UYBHYS, Hexa)
- **Scénarios à épisodes** autour d'un personnage fictif : l'indice de l'étape suivante est souvent dans les réponses, abonnements ou likes d'un compte.
- **L'outil est désigné par une périphrase** : « réseau des sportifs connectés » = Strava, « mémorandum » = Google Agenda, « n'apparaît plus » = archives web, thème du vin = Vivino.
- **Patrimoine et culture française** : Gallica, RetroNews, Maitron, Mémoire des hommes, ImagesDéfense (ECPAD), Sudoc/IdRef (thèses), Légifrance (version datée d'un article), WikiTimbres.
- **Données publiques françaises** : plaques SIV, DVF, Pappers Immobilier (identifiant BDNB), open data de l'Agence ORE, Base Adresse Nationale, SIRET **du siège** (pas d'un établissement).
- **Codes de localisation cachés** : Plus Code (jusque dans un SSID), what3words, IDs OSM, coordonnées dans un poème ou en morse.
- **GitHub comme réseau social** : `git log` / `.patch` → e-mail → Epieos → agenda ou avis Maps.
- **Pièges de format** : nationalité ≠ pays de naissance, arrondi exact, exemple de format qui sert de leurre.
- Quand Google ne donne rien : dorks `site:` sur Bing, DuckDuckGo, Qwant.

## Bloqué ? Checklist de pivot
1. Relire titre + énoncé mot à mot, lister chaque nom/adjectif comme pivot possible.
2. Relire le format du flag : implique-t-il un type de réponse non envisagé ?
3. **Changer de type d'identifiant** : pseudo → e-mail (commits, clés PGP) → Google ID → Maps ; image → texte dans l'image → recherche descriptive.
4. **Changer de méthode** : recherche inversée ↔ description en mots-clés ; Google ↔ Yandex/Bing/Baidu ; autre recadrage.
5. **Remonter le temps** : Wayback/archive.today sur chaque URL (profils, robots.txt), Street View historique, historique git, historique de pseudos Telegram/Discord.
6. **Regarder à côté** : commentaires, abonnés, repos étoilés, starter packs, comptes tagués, avis, autres joueurs, Discord/CTFd du CTF lui-même.
7. **Creuser chaque artefact** : source de la page, JSON, tous les onglets du profil, miniature EXIF, `strings` du fichier.
8. Lire les **writeups des éditions précédentes** du même CTF : les auteurs réutilisent leurs tricks.
9. Élargir la zone si tu as supposé une région.
10. Pause / changer de coéquipier. « Large avant profond ».

Sources : [Midnight Flag finals](https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [Trace Labs TOFM](https://github.com/tracelabs/tofm/blob/main/tofm.md) · [Stratégie CTF OSINT](https://drsh0.writeas.com/osint-ctf-strategy-and-tactics-notes) · [WolvCTF Pine Ridge](https://ctftime.org/writeup/38885)
