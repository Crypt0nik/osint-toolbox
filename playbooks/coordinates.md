# J'ai des coordonnées

## Reconnaître le format
- Décimal (`48.8584, 2.2945`) · DMS (`48°51'30"N`) → attention à l'ordre lat,lon et aux signes S/O.
- **MGRS** (`4V FH 246 677`) → convertisseur MGRS.
- **Plus Code** (`8FW4V75V+8Q`, le `+` est toujours là) → coller dans Google Maps.
- **what3words** (`///mot.mot.mot`, carrés de 3 m).
- Geohash, Maidenhead (radioamateurs) : convertisseurs en ligne ou dCode.

## Exploiter
1. Google Maps / Street View (« Voir plus de dates »), Google Earth Pro (imagerie historique), Esri Wayback.
2. **Overpass Turbo** autour du point (`around:200`) pour lister commerces, monuments, arrêts.
3. OpenStreetMap : `openstreetmap.org/node/<id>` si on te donne des IDs OSM.
4. France : Géoportail, cadastre, DVF (valeurs foncières), Base Adresse Nationale.
5. Antennes et Wi-Fi proches : OpenCelliD, WiGLE.
6. Lire la question : le point GPS n'est souvent qu'une étape (aéroport le plus proche, gare, nom de rue…).

Sources : [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [WolvCTF Pine Ridge](https://ctftime.org/writeup/38885)
