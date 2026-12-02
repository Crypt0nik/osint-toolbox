# J'ai un document ou un fichier

## Procédure
1. `exiftool -a -u -g1 fichier` sur tout (PDF, DOCX, XLSX, PPTX, images, audio, vidéo). Champs : Author, Creator, Last Modified By, Company, Producer, dates de création/modification, Title/Subject/Keywords, GPS, Copyright, historique XMP, **miniature**.
2. **Office (OOXML)** : `unzip -o doc.docx -d out/` → `docProps/core.xml` (créateur, dernier modificateur), `docProps/app.xml` (société, modèle), `word/document.xml`, commentaires, **suivi des modifications** (`w:del`), texte masqué, médias dans `word/media/`.
3. **PDF** : `pdfinfo`, `pdfimages -all`, `pdfdetach -list` (fichiers joints), `qpdf --qdf` / `strings` (révisions antérieures conservées), annotations, texte sous les rectangles noirs (copier-coller ou `pdftotext`).
4. `strings -n 6 fichier | grep -iE 'users|home'` : chemins `C:\Users\<nom>\…` laissés par les logiciels ; champs IPTC anciens.
5. **SVG** = XML : l'ouvrir en texte (le chemin d'export Inkscape donne le nom d'utilisateur Linux, Sakura).
6. **Nom de fichier** = horodatage possible.
7. Google Docs/Drive → ID du document → module `drive` de GHunt → propriétaire.
8. Horodatages exacts : Reddit (ajouter `.json` → `created_utc`), YouTube (mattw.io). Lire le format demandé (secondes ou millisecondes).
9. Wikimedia Commons : historique du fichier = uploader d'origine, coordonnées sur la page. Banques d'images : noms de fichiers d'origine, lieu et date.
10. Domaine entier : FOCA pour extraire en masse les métadonnées des documents publiés.

Sources : [Sector035 CTF 2020](https://warnerchad.medium.com/sector035-osint-ctf-2020-writeup-77332ec62ca3) · [Sakura (TryHackMe)](https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup) · [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/)
