# J'ai une vidéo

## Procédure
1. **Métadonnées** : `exiftool video.mp4`, `mediainfo video.mp4` (date de création, GPS sur les vidéos de téléphone, encodeur).
2. **Extraire des images** : `ffmpeg -i video.mp4 -r 1 frames/%04d.png` (1 image/s), puis recherche inversée des plus nettes → fiche image. Extension **InVID-WeVerify** : images clés, recherche inversée, métadonnées.
3. **Skyline** : placer 2-3 bâtiments connus sur la carte et trianguler la position de la caméra.
4. **Audio** : identifier la musique (Shazam, recherche par son de Google). Langue entendue, annonces, accents. Le bruit d'un **avion** peut se recouper avec les données ADS-B (courbe Doppler) pour situer et dater l'enregistrement.
5. **Vidéos de réseaux sociaux** :
   - Télécharger tout de suite avec `yt-dlp` (stories éphémères).
   - Un live montre sa date de diffusion ; un upload normal a pu être filmé avant.
   - **YouTube** : horodatage exact d'upload via le YouTube Metadata Tool (mattw.io). Vidéos géotaguées : MW Geofind.
   - **TikTok** : l'ID de la vidéo encode sa date de création (`id >> 32` = timestamp Unix).

## Pièges
- Date d'upload ≠ date de tournage.
- Recadrer et retourner les images comme pour une photo.

Sources : [TryHackMe Searchlight](https://www.jalblas.com/?p=14681) · [Image geospatial OSINT](https://infosecwriteups.com/image-geospatial-osint-7cf8560b54f6) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [Sector035 CTF 2020](https://warnerchad.medium.com/sector035-osint-ctf-2020-writeup-77332ec62ca3)
