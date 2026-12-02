# J'ai une image : géolocaliser et dater

## 1. Premier passage (2 min)
- `exiftool -a -u -g1 img.jpg` : GPS, DateTimeOriginal, appareil, logiciel, copyright (pseudo !).
- **Miniature** : `exiftool -b -ThumbnailImage img.jpg > thumb.jpg`. Elle peut montrer l'image d'origine **non recadrée**.
- Images servies par X, Instagram, Facebook : EXIF supprimés, ne pas perdre de temps.
- Zoomer en pleine résolution sur chaque coin : petit texte, filigrane, reflets (retourner : `convert in.jpg -flop out.jpg`).
- Le **nom de fichier** peut être un horodatage (`20220901_091318.png`).

## 2. Recherche inversée (dans cet ordre, sur des recadrages)
1. **Google Lens** : recadrer sur l'élément discriminant (enseigne, panneau, monument). Meilleur pour lieux et commerces.
2. **Yandex Images** : visages, bâtiments, intérieurs, Europe de l'Est.
3. **Bing Visual Search** : autre index.
4. **TinEye** : trier par « oldest » pour trouver la source et la date d'origine.
5. **Baidu** : Chine.
- Plusieurs recadrages (sans ciel, sans personnes, panneau seul). Essayer l'image retournée.
- Si ça échoue : **décrire la scène en mots** (« statue cerf moto ») + Flickr, ou chercher les fragments de texte entre guillemets.

## 3. Identifier le pays (élimination)
- Côté de conduite, écriture/langue, style des panneaux, marquage au sol, **bornes**, **poteaux**, plaques, TLD sur les enseignes (.fr, .de), indicatifs téléphoniques sur les vitrines.
- **GeoHints** et **Plonkit** pour les bornes, poteaux, plaques et panneaux par pays.
- Exemples : panneaux autoroute bleus + kanji + glissières ondulées = Japon ; panneaux touristiques marron = France ; bornes à réflecteurs rouges = Pays-Bas.
- Végétation (Pl@ntNet), architecture, voitures de la Google Car (snorkel = Kenya).
- Trier les indices : **fixes** (bâtiments, routes, enseignes) avant **mobiles** (véhicules, personnes).

## 4. Trouver le point exact
- **Enseigne visible** : store locator de la marque ou « marque + ville » sur Maps, puis vérifier **chaque succursale** en Street View.
- **Onglet Photos** des lieux candidats sur Google Maps.
- **Panneau listant des villes** : chercher la paire de noms → identifier la route → la parcourir en Street View → lire `@lat,lon` dans l'URL.
- **Overpass Turbo / Bellingcat OSM Search** pour combiner les contraintes (« église à moins de 200 m d'une station-service et d'une rivière »). La réponse peut être un **ID de nœud OSM**.
- Lettres monumentales de ville, forme des côtes/lacs/rivières en satellite.
- France : **Mappy** (fiches commerces), **Géoportail** et « Remonter le temps » (IGN), Panoramax.
- Pas de Street View : Mapillary, KartaView, Yandex Panoramas, Apple Look Around, Google Earth Pro, Satellites.pro (imagerie Yandex/Apple).
- **Ligne de crête** : PeakVisor / PeakFinder / Google Earth 3D. **Skyline** : placer 2-3 bâtiments connus et trianguler la position de la caméra.
- Infrastructures : OpenInfraMap (lignes électriques), OpenRailwayMap.
- Plusieurs photos d'un parcours → les placer dans l'ordre sur une carte : la forme peut donner la réponse (404CTF « Un vol ? »).

## 5. Dater (chronolocalisation)
- **Ombres** : SunCalc (coordonnées + date + heure → azimut, élévation, longueur d'ombre). **ShadowFinder** (Bellingcat) : hauteur d'un objet + longueur d'ombre + date/heure → bande de positions possibles. Attention UTC vs heure locale.
- **Détails qui changent** : devantures, chantiers, bannières, peintures murales, feuillage/saison, mobilier urbain.
- Street View « **Voir plus de dates** », Google Earth Pro imagerie historique, **Esri World Imagery Wayback**.
- Chercher l'événement d'une bannière ou le pseudo d'un graffeur → date. Avis TripAdvisor/Foursquare = période d'existence d'un commerce.
- Construire une fenêtre [au plus tôt, au plus tard] et la resserrer.

## Formats de coordonnées à reconnaître
- **MGRS** (`4V FH 246 677`) → convertisseur. **Plus Code** (`XXXX+XX`) → coller dans Google Maps. **what3words** (carrés de 3 m, voisins sans rapport) → tester les carrés adjacents.

## Pièges
- Le GPS n'est pas toujours la réponse : relire la question.
- Aéroport ≠ ville (YVR est à Richmond, pas Vancouver).
- Mauvaise succursale d'une chaîne. Devantures changées, façades identiques.
- Lecture IA du texte flou non fiable.

Sources : [Bellingcat — soleil et ombres](https://www.bellingcat.com/resources/2020/12/03/using-the-sun-and-the-shadows-for-geolocation/) · [Bellingcat — chronolocalisation](https://bellingcat.com/resources/2023/05/08/chronolocation-determining-when-a-photo-was-taken-using-facebook-google-street-view-and-assorted-tiny-details) · [Bellingcat OSM Search](https://github.com/bellingcat/osm-search) · [Exposing the Invisible — géolocalisation](https://kit.exposingtheinvisible.org/en/geolocation.html) · [404CTF 2023](https://luhko.github.io/write-up/404ctf2023) · [TryHackMe Searchlight](https://www.jalblas.com/?p=14681) · [idekCTF NMPZ](https://www.ctfiot.com/92872.html) · [OSINT Industries 2025](https://cryptax.github.io/osindus2025) · [Quiztime (GIJN)](https://gijn.org/stories/the-daily-quiz-that-teaches-journalists-how-to-geolocate-images/)
