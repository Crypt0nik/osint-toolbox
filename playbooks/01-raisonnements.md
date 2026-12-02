# Raisonnements récurrents des CTF OSINT

Synthèse de **265 challenges résolus** (writeups publics : DIVER, DownUnderCTF, UIUCTF, 404CTF, Hexa, Midnight Flag, UYBHYS, HeroCTF, WolvCTF, Maltego, HTB…). Chaque famille = un déclic qui revient. Quand tu bloques, passe la liste en revue de haut en bas.

## L'énoncé est un indice (37 challenges)

- **Quand y penser** : Toujours, en premier. Un mot bizarre, une majuscule, un titre en jeu de mots, un temps au passé.
- **Réflexe** : Lister chaque nom/adjectif de l'énoncé comme piste. « way back » = archives, « ID » = identifiant Google, « mapper » = Mapillary, « crop » = image recadrée, EXAMINE = EXIF. Lire la question au mot près (nationalité ≠ lieu de naissance).
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « mapper »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/investigation_request/mapper) : Une photo 'mise en ligne' de rue sans Street View correspondant vient souvent de Mapillary, dont la fiche donne date et heure exactes.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV IV: d4wgbyte262 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv4) : Un jeu de mots ('flicks') désigne la plateforme ; les EXIF GPS d'un album entier se triangulent avec un indice de proximité (caserne).
- *Exemple (hard)* — [HUNT v5 (AEGE) 2025 « Coup final »](https://www.aege.fr/docs/2025230819_1909846820_hunt-wu-qualifications.pdf) : Le nom de code (déesse de la Lune) indique que les coordonnées sont sélénographiques : le mot de passe est le cratère à cet endroit.

## Transport : l'identifiant qui ne change jamais (34 challenges)

- **Quand y penser** : Un avion, bateau, train, bus, véhicule ou satellite.
- **Réflexe** : Pivoter par l'identifiant qui ne change pas (IMO, MSN/hex ICAO, VIN, NORAD). Les données temps réel ont des archives (ADS-B Exchange replay, Global Fishing Watch, GTFS-RT, space-track).
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « satellite »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/military/satellite) : La position d'un satellite se calcule avec un TLE historique (space-track) propagé par une lib ; le bon TLE compte car le satellite avait manœuvré.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « suspicious_acft »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2026/report/suspicious_acft/README.md) : Le fichier FAA des immatriculations radiées indique le pays d'export ; les SPV de leasing se démasquent au registre des sociétés.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « italy »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/transportation/italy) : Le préfixe d'immatriculation sert de filtre, et le Replay d'ADS-B Exchange donne gratuitement l'historique à la seconde.

## Dater : soleil, météo, événement, imagerie historique (27 challenges)

- **Quand y penser** : La question demande une date, une heure, ou « au moment de la photo ».
- **Réflexe** : SunCalc (faire varier la date à lieu/heure fixés), objet rare = événement daté, météo historique pour trancher, Street View « plus de dates », Sentinel-2 / Esri Wayback / Worldview pour l'imagerie.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « construction »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/geo/construction) : Quand Google/Baidu n'ont pas l'objet, Sentinel-2 (EO Browser) montre les constructions récentes, et la longueur mesurée de la piste sert de filtre de recherche.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « satellite »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/military/satellite) : La position d'un satellite se calcule avec un TLE historique (space-track) propagé par une lib ; le bon TLE compte car le satellite avait manœuvré.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « container »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/transportation/container) : Le numéro de conteneur donne une fenêtre de dates via le suivi logistique, la météo horaire tranche le jour et la demi-journée.

## L'historique git fuit tout (27 challenges)

- **Quand y penser** : Un compte ou un repo GitHub, un vocabulaire git dans l'énoncé.
- **Réflexe** : Historique complet, commits supprimés/revert, `.patch` pour l'e-mail d'auteur, forks et leurs `git log`, gists, `git blame`, clés GPG → Keybase.
- *Exemple (hard)* — [HEXA OSINT CTF 2023 « Tell me owl your secrets / Owlmost there »](https://zenn.dev/ryo_a/articles/eff1e46fd22e07) : Un préfixe MAC (OUI) identifie le fabricant, ce qui réduit l'espace de recherche WiGLE ; chaque plateforme a son mode 'développeur' ou de recherche par ID.
- *Exemple (hard)* — [WolvCTF 2023 « WannaFlag V: The Mastermind »](https://github.com/WolvSec/WolvCTF-2023-Challenges-Public/tree/main/osint/WannaFlag-V-The-Mastermind) : Un identifiant fragmenté (invitation Discord) est reconstitué en combinant plusieurs plateformes du même pseudo, dont une version archivée.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « suspicious_acft »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2026/report/suspicious_acft/README.md) : Le fichier FAA des immatriculations radiées indique le pays d'export ; les SPV de leasing se démasquent au registre des sociétés.

## Un identifiant visible se résout dans sa base dédiée (26 challenges)

- **Quand y penser** : Un code, numéro ou format reconnaissable apparaît (what3words, Plus Code, code-barres, numéro de poteau, de série…).
- **Réflexe** : Identifier le format, puis le résoudre dans SA base dédiée (géocodeur, décodeur de symbologie, base de collectionneurs, registre d'infrastructure).
- *Exemple (hard)* — [HUNT v5 (AEGE) 2025 « Coup final »](https://www.aege.fr/docs/2025230819_1909846820_hunt-wu-qualifications.pdf) : Le nom de code (déesse de la Lune) indique que les coordonnées sont sélénographiques : le mot de passe est le cratère à cet endroit.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « howmany »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2024/misc/howmany/README.md) : Une API JSON à URL fixe peut avoir été archivée par archive.today/Wayback : c'est un historique gratuit de données temps réel.
- *Exemple (hard)* — [CTF Bleuet de France (AEGE) 2024 « Encodage »](https://www.aege.fr/docs/2025144422_1074445902_retour-sur-le-ctf-bleuet-de-france-2024.pdf) : Coordonnées -> monument aux morts le plus proche -> nom -> sources mémorielles locales.

## Lieu ou entité → registre public / open data (25 challenges)

- **Quand y penser** : Un lieu ou une entité est identifié et la question porte sur un détail administratif.
- **Réflexe** : Aller au registre officiel lié : cadastre, DVF, BAN, Pappers/annuaire-entreprises, Légifrance (version datée), portails open data et appels d'offres, FCC ID pour un appareil. Chercher dans la langue locale.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « elevator »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/geo/elevator) : Une chaîne japonaise peut être à l'étranger : un export Overpass de toutes les succursales évite le biais, puis la Corée publie le registre des ascenseurs.
- *Exemple (hard)* — [HEXA OSINT CTF 2023 « Tell me owl your secrets / Owlmost there »](https://zenn.dev/ryo_a/articles/eff1e46fd22e07) : Un préfixe MAC (OUI) identifie le fabricant, ce qui réduit l'espace de recherche WiGLE ; chaque plateforme a son mode 'développeur' ou de recherche par ID.
- *Exemple (hard)* — [HUNT v5 (AEGE) 2025 « Coup de jus »](https://www.aege.fr/docs/2025230819_1909846820_hunt-wu-qualifications.pdf) : L'open data énergie (Agence ORE) cartographie les infrastructures par gestionnaire ; il faut d'abord savoir quel GRD dessert le point.

## Le contenu supprimé reste archivé (22 challenges)

- **Quand y penser** : Contenu supprimé, renommé, modifié ; énoncé au passé.
- **Réflexe** : Wayback (URL exacte ET variantes, CDX), archive.today, historique de révisions (wiki `?action=history`, posts édités), diff entre version archivée et actuelle.
- *Exemple (hard)* — [CTF Bleuet de France (AEGE) 2025 « Aux origines du CTF 2/2 »](https://www.aege.fr/docs/2025145156_511490732_write-up-ctf-bleuet.pdf) : Les bases mémorielles publiques (Maitron, Mémoire des hommes) se recoupent pour valider une identité et obtenir une cote d'archive.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « howmany »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2024/misc/howmany/README.md) : Une API JSON à URL fixe peut avoir été archivée par archive.today/Wayback : c'est un historique gratuit de données temps réel.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV V: luvh4ck573 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv5) : Les profils Tinder ont une URL publique tinder.com/@pseudo ; une description YouTube modifiée survit dans la Wayback Machine.

## E-mail → compte Google (avis, agenda, Docs) (21 challenges)

- **Quand y penser** : Une adresse e-mail (surtout Gmail) ou un document Google partagé.
- **Réflexe** : Epieos/GHunt → Gaia ID → avis et photos Maps, agenda public. Doc partagé → propriétaire. Partie locale = pseudo. Holehe pour les inscriptions.
- *Exemple (hard)* — [WolvCTF 2023 « WannaFlag V: The Mastermind »](https://github.com/WolvSec/WolvCTF-2023-Challenges-Public/tree/main/osint/WannaFlag-V-The-Mastermind) : Un identifiant fragmenté (invitation Discord) est reconstitué en combinant plusieurs plateformes du même pseudo, dont une version archivée.
- *Exemple (hard)* — [PatriotCTF 2024 « Dirty Laundry »](https://github.com/MasonCompetitiveCyber/PatriotCTF2024/tree/main/osint/dirtylaundry) : Un seul email pro trouvé suffit à déduire la convention de nommage et générer l'adresse de la cible ; son message d'absence fuit l'info.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV V: luvh4ck573 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv5) : Les profils Tinder ont une URL publique tinder.com/@pseudo ; une description YouTube modifiée survit dans la Wayback Machine.

## Pivoter sur le pseudo et ses variantes (21 challenges)

- **Quand y penser** : Un pseudo, ou un nom dont on peut dériver des pseudos.
- **Réflexe** : Énumérer (WhatsMyName, Sherlock, Maigret) puis valider à la main. Variantes, alias, ancien pseudo visible sur une capture. Le pseudo change d'une plateforme à l'autre : suivre les liens.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « Akeome »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2024/crypto/Akeome/README.md) : Une identité crypto condamnée laisse un dossier judiciaire public (CourtListener/PACER) indexable en plein texte : chercher le mot-clé dans les pièces du docket.
- *Exemple (hard)* — [WolvCTF 2023 « WannaFlag V: The Mastermind »](https://github.com/WolvSec/WolvCTF-2023-Challenges-Public/tree/main/osint/WannaFlag-V-The-Mastermind) : Un identifiant fragmenté (invitation Discord) est reconstitué en combinant plusieurs plateformes du même pseudo, dont une version archivée.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV V: luvh4ck573 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv5) : Les profils Tinder ont une URL publique tinder.com/@pseudo ; une description YouTube modifiée survit dans la Wayback Machine.

## Fouiller les fonctions secondaires des plateformes (19 challenges)

- **Quand y penser** : Un profil trouvé mais « rien dessus ».
- **Réflexe** : Ouvrir chaque onglet et fonction secondaire : listes, likes, abonnements, starter packs, endorsements, événements LinkedIn, compte lié (Instagram → Threads), recherche native triée par date, uploader d'un média.
- *Exemple (hard)* — [UIUCTF 2024 « The Weakest Link »](https://github.com/sigpwny/UIUCTF-2024-Public/blob/main/challenges/osint/the-weakest-link/challenge/SOLVE.MD) : Une playlist collaborative non listée fuit via l'activité d'écoute des amis, visible après un simple follow unilatéral.
- *Exemple (hard)* — [BYUCTF 2023 « Legoclones 3 »](https://github.com/BYU-CSA/BYUCTF-2023/tree/main/legoclones) : MediaWiki/Fandom expose ?action=info (créateur, date de création, nb de modifs) pour toute page.
- *Exemple (hard)* — [UIUCTF 2021 « Chaplin's PR Nightmare - 6 »](https://github.com/sigpwny/UIUCTF-2021-Public/blob/main/osint/SOLUTIONS.md) : Sur LinkedIn, les pages entreprise ont des 'Événements' séparés des posts, rarement consultés.

## Métadonnées du fichier original (15 challenges)

- **Quand y penser** : Un fichier est fourni ou téléchargeable (image, PDF, Office, vidéo, 3D).
- **Réflexe** : exiftool sur l'ORIGINAL, miniature, XMP (chemins de projet → nom d'utilisateur), Office = zip, calques de caviardage PDF déplaçables, texte invisible et commentaires dans le code source.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « mapper »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/investigation_request/mapper) : Une photo 'mise en ligne' de rue sans Street View correspondant vient souvent de Mapillary, dont la fiche donne date et heure exactes.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV IV: d4wgbyte262 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv4) : Un jeu de mots ('flicks') désigne la plateforme ; les EXIF GPS d'un album entier se triangulent avec un indice de proximité (caserne).
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « 05_designer »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/recon/05_designer) : Les MP4 exportés depuis Adobe gardent du XMP avec le chemin du projet, donc le nom de session macOS du créateur.

## Archives, presse numérisée, patrimoine (15 challenges)

- **Quand y penser** : Personnage historique, œuvre, objet de musée, fait ancien.
- **Réflexe** : Presse numérisée (Gallica, RetroNews), bases muséales et patrimoniales, catalogues universitaires (thèses), annuaires anciens, fonds photo (ECPAD), bases mémorielles.
- *Exemple (hard)* — [CTF Bleuet de France (AEGE) 2025 « Aux origines du CTF 2/2 »](https://www.aege.fr/docs/2025145156_511490732_write-up-ctf-bleuet.pdf) : Les bases mémorielles publiques (Maitron, Mémoire des hommes) se recoupent pour valider une identité et obtenir une cote d'archive.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « 0802 »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/military/0802) : La presse en langue locale donne un point de repère précis (poste de police) que les médias étrangers omettent.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « kaitai3 »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/geo/kaitai3) : Pour le passé d'une adresse, chercher l'adresse elle-même (toutes graphies) dans les annuaires numérisés.

## Remonter à la source de l'image (14 challenges)

- **Quand y penser** : Une image sans texte exploitable, ou un extrait de vidéo.
- **Réflexe** : Recadrer sur l'objet le plus insolite, multi-moteurs (Lens, Yandex, Bing, TinEye). Chercher la SOURCE : légende d'agence, Wikimedia Commons, vidéo d'origine, original pleine résolution (retirer les paramètres de taille de l'URL).
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « 0802 »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/military/0802) : La presse en langue locale donne un point de repère précis (poste de police) que les médias étrangers omettent.
- *Exemple (hard)* — [CTF Bleuet de France (AEGE) 2025 « Du sang et des larmes »](https://www.aege.fr/docs/2025145156_511490732_write-up-ctf-bleuet.pdf) : Revenir à la publication d'origine (magazine numérisé) pour lire la légende exacte plutôt que les reprises.
- *Exemple (medium)* — [DIVER OSINT CTF 2026 « evacuation »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/geo/evacuation) : Le géoblocage d'un média se contourne via un proxy d'aperçu (Discord) ; la légende réduit la recherche à une poignée d'hôtels.

## Éliminer par les méta (pays, région) (12 challenges)

- **Quand y penser** : Aucun texte, il faut d'abord le pays ou la région.
- **Réflexe** : Méta GeoGuessr : bornes, poteaux, plaques, marquages, égouts, antennes, côté de conduite. Éliminer pays par pays avant de zoomer.
- *Exemple (hard)* — [Simulations Arcade Hack CTF 2022 « Finding Megan Again »](https://ctftime.org/writeup/33504) : Quand une recherche exhaustive échoue, remettre en cause la source : le localisateur de la chaîne était incomplet.
- *Exemple (hard)* — [BYUCTF 2023 « Legoclones 2 »](https://github.com/BYU-CSA/BYUCTF-2023/tree/main/legoclones) : L'histoire d'une communauté en ligne se lit dans les méta-wikis et pages utilisateur, pas dans l'accueil du site.
- *Exemple (hard)* — [Maltego Community OSINT CTF 2026 « Bad Manners – 1 & 2 »](https://www.maltego.com/blog/osint-ctf-challenge-walkthroughs/) : Il faut un maillon intermédiaire (enchères municipales) pour convertir un VIN en plaque, clé des bases d'amendes.

## Chaîne : lister toutes les succursales puis filtrer (11 challenges)

- **Quand y penser** : Une enseigne de chaîne visible (hôtel, supérette, fast-food).
- **Réflexe** : Exporter TOUTES les succursales (store locator, Overpass `brand=`) puis filtrer par un 2e indice (voisin typé, élément urbain). Penser que la chaîne peut être hors de son pays et que les listes peuvent être incomplètes.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « elevator »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/geo/elevator) : Une chaîne japonaise peut être à l'étranger : un export Overpass de toutes les succursales évite le biais, puis la Corée publie le registre des ascenseurs.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « night_street »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/geo/night_street) : Quand OSM est incomplet, refaire soi-même la jointure spatiale avec des jeux officiels (liste de magasins géocodée x base des établissements médicaux).
- *Exemple (hard)* — [SWIMMER OSINT CTF 2026 « ops_swimmer »](https://github.com/diver-osint-ctf/writeups/tree/main/swimmer2026/ops_swimmer/ops_swimmer) : Chaque compte donne un fragment (lieu, heure, chaîne) ; un même objet visible sur deux photos prouve le rendez-vous commun.

## Localiser l'observateur / se retourner (10 challenges)

- **Quand y penser** : On voit la cible mais on cherche d'où la photo est prise (ou l'inverse).
- **Réflexe** : Se retourner dans Street View. Identifier l'observateur (bâtiment, avion du filmeur) puis ce qu'il voyait. Aligner 2 repères de skyline pour trianguler.
- *Exemple (medium)* — [DIVER OSINT CTF 2026 « air2air2 »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2026/transportation/air2air2/README.md) : Les approches parallèles simultanées sur aéroports à pistes doubles expliquent un 'air-to-air' ; on identifie d'abord l'avion du filmeur.
- *Exemple (medium)* — [DIVER OSINT CTF 2025 « air2air »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/transportation/air2air) : Quand la cible est invisible, géolocaliser l'observateur (son avion) puis chercher qui était à côté de lui.
- *Exemple (medium)* — [Sector035 OSINT CTF 2020 « Q18 - Azimut du soleil à Holzmarkt »](https://warnerchad.medium.com/sector035-osint-ctf-2020-writeup-77332ec62ca3) : Distinguer le lieu nommé du point de vue exact avant le calcul solaire.

## Les traces d'activité donnent heure et lieu (10 challenges)

- **Quand y penser** : Traces sportives, photos géotaguées en série, webcams, IDs horodatés.
- **Réflexe** : Strava (ruptures d'allure, départs répétés), nuage de points EXIF croisé avec un repère, IDs TikTok/Discord → date, archives de webcams.
- *Exemple (hard)* — [WolvCTF 2024 « WOLPHV IV: d4wgbyte262 »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv4) : Un jeu de mots ('flicks') désigne la plateforme ; les EXIF GPS d'un album entier se triangulent avec un indice de proximité (caserne).
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « uploader »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2024/investigation_request/uploader) : Les IDs TikTok (type Snowflake) encodent l'horodatage, et les liens de partage peuvent identifier le partageur.
- *Exemple (medium)* — [UIUCTF 2024 « An Unlikely Partnership »](https://github.com/sigpwny/UIUCTF-2024-Public/tree/main/challenges/osint/an-unlikely-partnership) : Les recommandations de compétences LinkedIn révèlent des liens entre comptes même quand la liste de relations est cachée.

## Traduire les contraintes en requête OSM (9 challenges)

- **Quand y penser** : L'énoncé ou l'image donne plusieurs éléments proches (église + rivière + station) sans lieu précis.
- **Réflexe** : Écrire la contrainte en Overpass Turbo (`around:`) ou dans Bellingcat OSM Search. La réponse peut être un ID de nœud OSM.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « elevator »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/geo/elevator) : Une chaîne japonaise peut être à l'étranger : un export Overpass de toutes les succursales évite le biais, puis la Corée publie le registre des ascenseurs.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « night_street »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2025/geo/night_street) : Quand OSM est incomplet, refaire soi-même la jointure spatiale avec des jeux officiels (liste de magasins géocodée x base des établissements médicaux).
- *Exemple (hard)* — [Hexa OSINT CTF 2026 « Final Countdown »](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) : Empiler les contraintes en une requête Overpass réduit les candidats à un seul.

## Adresse crypto : chaînes, testnets, input data (9 challenges)

- **Quand y penser** : Une adresse, un hash de transaction, un wallet, un NFT.
- **Réflexe** : Tester toutes les chaînes et testnets, première transaction sortante → Input Data en UTF-8, la transaction atypique (calldata non vide), NFT et métadonnées, threads d'enquêteurs on-chain.
- *Exemple (hard)* — [DIVER OSINT CTF 2024 « Akeome »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2024/crypto/Akeome/README.md) : Une identité crypto condamnée laisse un dossier judiciaire public (CourtListener/PACER) indexable en plein texte : chercher le mot-clé dans les pièces du docket.
- *Exemple (hard)* — [San Diego CTF 2022 « Paypal Playboy »](https://ctftime.org/writeup/33771) : Une adresse 0x vide sur mainnet peut être active sur un testnet ; l'adresse qui ne fait que recevoir est le collecteur.
- *Exemple (hard)* — [HEXA OSINT CTF 2023 « Kanagawa »](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) : Un wallet se pivote vers les marketplaces NFT (OpenSea) où l'image et la description sont publiques.

## Cible discrète : passer par l'entourage (9 challenges)

- **Quand y penser** : La cible est discrète ou n'a pas de compte.
- **Réflexe** : Passer par l'entourage : famille qui publie, collègues (convention de nommage des e-mails), abonnés, témoins d'un lieu, auto-réponses d'absence.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « elevation »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/geo/elevation) : Lister systématiquement les familles de sources officielles d'altitude, puis comparer les campagnes LiDAR historiques (certaines masquent le site militaire, d'autres non).
- *Exemple (hard)* — [PatriotCTF 2024 « Dirty Laundry »](https://github.com/MasonCompetitiveCyber/PatriotCTF2024/tree/main/osint/dirtylaundry) : Un seul email pro trouvé suffit à déduire la convention de nommage et générer l'adresse de la cible ; son message d'absence fuit l'info.
- *Exemple (medium)* — [UIUCTF 2024 « An Unlikely Partnership »](https://github.com/sigpwny/UIUCTF-2024-Public/tree/main/challenges/osint/an-unlikely-partnership) : Les recommandations de compétences LinkedIn révèlent des liens entre comptes même quand la liste de relations est cachée.

## Domaine → IP → certificats → sous-domaines (8 challenges)

- **Quand y penser** : Un domaine, une IP, un indicateur technique.
- **Réflexe** : Domaine → IP → reverse IP → crt.sh → sous-domaines ; TOUS les records DNS (TXT, SPF, DMARC) ; pages par défaut (`/docs`, `/wp-json`) ; IDs analytics et favicon pour relier des sites.
- *Exemple (medium)* — [DIVER OSINT CTF 2025 « 04_internal »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2025/recon/04_internal/README.md) : Reverse IP trouve les domaines frères, et la Certificate Transparency révèle les sous-domaines internes.
- *Exemple (easy)* — [Hack The Box (challenge) 2019 « Easy Phish »](https://7rocky.github.io/en/ctf/htb-challenges/osint/easy-phish) : Le spoofing est possible car SPF softfail + DMARC p=none : les records TXT de messagerie sont le premier endroit où regarder.
- *Exemple (easy)* — [WolvCTF 2024 « WOLPHV II: Infiltrate »](https://github.com/WolvSec/WolvCTF-2024-Challenges-Public/tree/main/OSINT/wolphv2) : Lire les frames de fin d'une vidéo et corriger le domaine d'invitation (discord.gg) grâce à un indice textuel du groupe.

## Wi-Fi, BSSID, antennes (6 challenges)

- **Quand y penser** : Un SSID, un BSSID/MAC, des identifiants cellulaires.
- **Réflexe** : WiGLE (SSID/BSSID), OUI → fabricant, OpenCelliD/CellMapper (Cartoradio en France).
- *Exemple (hard)* — [HEXA OSINT CTF 2023 « Tell me owl your secrets / Owlmost there »](https://zenn.dev/ryo_a/articles/eff1e46fd22e07) : Un préfixe MAC (OUI) identifie le fabricant, ce qui réduit l'espace de recherche WiGLE ; chaque plateforme a son mode 'développeur' ou de recherche par ID.
- *Exemple (hard)* — [DIVER OSINT CTF 2026 « houses »](https://github.com/diver-osint-ctf/writeups/tree/main/diver2026/geo/houses) : Les antennes TV pointent vers l'émetteur régional : leur direction donne l'orientation de la photo.
- *Exemple (medium)* — [UYBHYS OSINT CTF (OSINT-FR) 2021 « B4RB13 »](https://github.com/0xN0x/UYBHYS2021-OSINT-CTF/blob/main/Writeups/Investigations%20principales/10_B4RB13.md) : L'interface WiGLE masque les réseaux non géolocalisés que l'API renvoie ; le SSID lui-même contenait un Plus Code.

## Vérifier que la donnée a un sens physique (4 challenges)

- **Quand y penser** : Un résultat semble trop facile ou bizarre.
- **Réflexe** : Vérifier que la donnée a un sens physique (un « avion » immobile = émetteur fixe), ne pas croire un champ auto-rempli, repérer les images générées par IA et les faux flags.
- *Exemple (hard)* — [DIVER OSINT CTF 2025 « unknown_aircraft »](https://github.com/diver-osint-ctf/writeups/blob/main/diver2025/report/unknown_aircraft/README.md) : Un 'avion' immobile à très basse altitude est un émetteur fixe ; le callsign encode le nom de la plateforme.
- *Exemple (medium)* — [SWIMMER OSINT CTF 2026 « rain_02_region »](https://github.com/diver-osint-ctf/writeups/tree/main/swimmer2026/tgt_rain/rain_02_region) : Trier vraies et fausses photos (SynthID, texte cassé) avant de géolocaliser ; seul le vrai texte est cherchable.
- *Exemple (easy)* — [Hack The Box (challenge OSINT) 2019 « Infiltration »](https://vivian-dai.github.io/Hack-the-Box-Writeups/OSINT/Infiltration) : Les employés exposent badges et étiquettes sur leurs photos perso ; un flag 'trop facile' sur la page corporate est un leurre.

## Liens .onion et Tor (4 challenges)

- **Quand y penser** : Un lien .onion ou une mention de Tor.
- **Réflexe** : Ouvrir avec Tor Browser, lire la source de la page ; chercher aussi les archives clearweb et les mentions publiques du service.
- *Exemple (hard)* — [HUNT v5 (AEGE) 2025 « Le terrier du lapin »](https://www.aege.fr/docs/2025230819_1909846820_hunt-wu-qualifications.pdf) : Quand la Wayback Machine ne suffit pas, archive.today conserve aussi les pages et leur source.
- *Exemple (hard)* — [UYBHYS OSINT CTF (OSINT-FR) 2021 « CU1CU1 »](https://github.com/0xN0x/UYBHYS2021-OSINT-CTF/blob/main/Writeups/Investigations%20principales/12_CU1CU1.md) : Texte caché blanc sur blanc : inspecter le source ou inverser les couleurs.
- *Exemple (medium)* — [HEXA OSINT CTF 2023 « Herbaceous »](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) : Un Gmail peut exposer un agenda public dont les invitations contiennent des liens sensibles.
