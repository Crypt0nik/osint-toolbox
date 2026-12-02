# J'ai un numéro de téléphone

## Procédure
1. **Parser** : indicatif + format national → pays, opérateur, mobile/fixe (PhoneInfoga en passif, libphonenumber). France : 06/07 mobile, 01 IDF, 02 NO, 03 NE, 04 SE, 05 SO, 09 VoIP.
2. **Google dans tous les formats** : `"+33612345678"`, `"06 12 34 56 78"`, `"0612345678"`, `"06.12.34.56.78"`.
3. **Synchronisation de contacts** : enregistrer le numéro dans un carnet vide (émulateur Android de préférence) puis regarder **WhatsApp** (statut, à propos, photo), **Telegram**, **Signal**, **Viber**, WeChat, suggestions TikTok/Instagram. Récupérer un fragment dans **chaque champ** du profil : le flag peut être découpé.
4. Liens directs : `wa.me/<numéro>` (existence WhatsApp), `t.me/+<numéro>`.
5. Applis d'identification de l'appelant (Sync.me, Truecaller, GetContact via bots) : le nom que d'autres ont enregistré.
6. France : annuaire inversé PagesJaunes / PagesBlanches.

## Pièges
- Profils leurres (Viber dans BSides Athens).
- Ne jamais appeler ni écrire à la cible.

Sources : [BSides Athens 2022 (LAripping)](https://gist.github.com/LAripping/a33b895ad68a01a5b48d5e958fe66979)
