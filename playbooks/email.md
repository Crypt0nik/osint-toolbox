# J'ai un e-mail

## Procédure
1. **Epieos** (epieos.com) : compte Google (Gaia ID), avis Maps, **agenda Google public**, services liés.
2. **GHunt** (avec les cookies d'un compte Google jetable) sur une adresse Gmail → Gaia ID → contributions Google Maps (`google.com/maps/contrib/<GaiaID>` : avis et photos), chaîne YouTube, agenda. **Le flag est souvent dans un avis, une photo ou une invitation d'agenda.**
3. **Holehe** : sur quels sites l'adresse est inscrite. Sortie passive uniquement, ne jamais déclencher de vrai reset.
4. Google l'adresse entre guillemets. Utiliser la **partie locale** comme pseudo → fiche pseudo.
5. **Gravatar** : md5(adresse en minuscules) → `gravatar.com/<md5>.json`.
6. **Proton** : serveurs de clés PGP (keys.openpgp.org, `api.protonmail.ch/pks/lookup?op=get&search=<email>`) → date de création de la clé.
7. Fuites : Have I Been Pwned (services touchés, pas les mots de passe).
8. Domaine de l'adresse → fiche domaine (WHOIS, MX, site).

## Où trouver l'e-mail quand on ne l'a pas
- Commits GitHub (`.patch` sur un commit), clés `github.com/<user>.gpg`, certificats exposés, mentions légales, `security.txt`, PDF du site.

## Chaînes typiques
- E-mail dans l'historique GitHub (commit « Create security.txt ») → GHunt → profil Maps → la seule photo contient le flag (UIUCTF 2021).
- Titre « ID Exposed » → ajouter l'e-mail aux contacts Google → `data-personid` dans les devtools → Gaia ID → avis Maps d'un musée → flag caché après du padding `%` sous « Plus » (HTB).
- Epieos → agenda public → invitation Meet avec une URL `.onion` → flag dans la source (Hexa « Herbaceous »).

Sources : [UIUCTF 2021](https://ctftime.org/writeup/29644) · [HTB ID Exposed](https://network47.org/?p=260) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2)
