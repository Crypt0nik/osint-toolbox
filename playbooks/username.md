# J'ai un pseudo

## Procédure
1. **Recherche exacte** entre guillemets sur Google, Bing, DuckDuckGo + `allintext:"pseudo"`.
2. **Énumération** : **WhatsMyName** (whatsmyname.app, moins de faux positifs ; repo archivé en novembre 2026, données figées à ~690 sites), puis `sherlock pseudo` et `maigret pseudo` (Maigret extrait aussi les ID liés dans les profils).
3. **Vérifier chaque hit à la main** : avatar, bio, date de création, liens croisés. Un dump d'énumération n'est pas une preuve.
4. **Tester les variantes** : avec/sans séparateurs, `Xx_nom_xX`, leetspeak, prénom+nom, chiffres/année de naissance, préfixe d'entreprise + prénom (Hexa : « nelexlian » = Nelexat + Lian → profil **eToro**).
5. **Plateformes hors des sentiers battus** : Root-Me, eToro, TripAdvisor, iFunny, instances Mastodon, Steam, Twitch, Reddit (`r/u_<pseudo>`), Steemit, Geocaching, Urban Dictionary (pour décoder un indice argotique).
6. **Le CTF lui-même** : liste des joueurs CTFd, Discord de l'événement.
7. **Regarder ce que le compte suit, étoile, like** : un client Mastodon étoilé sur GitHub → compte Mastodon.
8. Compte supprimé ou renommé → **Wayback / archive.today** sur l'URL du profil.

## Chaînes typiques vues en CTF
- Pseudo → **Root-Me** → site perso → Twitter → GitHub (autre pseudo !) → vieux commit → URL du flag (404CTF).
- Pseudo + « forbidden app » → Urban Dictionary → iFunny → profil supprimé → **Wayback** (SDCTF).
- Copyright EXIF → pseudo → Twitter (BSSID dans un post) → WiGLE → GitHub (e-mail) → blog WordPress (texte blanc caché) (TryHackMe OhSINT).
- Footer archivé « made by Olga Vokolska » → GitHub → alias dans la bio → repos étoilés → Mastodon (Hexa).
- Joueur CTFd → YouTube → Shorts → TikTok → invitation Discord → bot (Hexa).

## Pièges
- Même pseudo chez quelqu'un d'autre (leurre fréquent).
- Faux positifs de Sherlock sur les sites qui renvoient 200 pour tout.
- Le pseudo change d'une plateforme à l'autre : suivre les liens, pas seulement le pseudo.

Sources : [Sakura (TryHackMe)](https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup) · [404CTF](https://luhko.github.io/write-up/404ctf) · [SDCTF 2022](https://ctftime.org/writeup/33767) · [OhSINT](https://dev.to/kkaosninja/tryhackme-ohsint-room-walkthrough-j32) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [Trace Labs flag categories](https://www.github.com/C3n7ral051nt4g3ncy/TraceLabs-Flag-Categories-Guide)
