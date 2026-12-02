# J'ai un compte sur un réseau social

**Partout** : tous les onglets, les commentaires, les comptes tagués, ce que le compte suit/like, l'ID numérique (survit aux renommages), Wayback/archive.today sur l'URL du profil et sur les anciens pseudos. Indice de langue par l'écriture du rire : 555 thaï, 233 chinois, www japonais, kkk/rsrs brésilien, mdr français, wkwk indonésien, ㅋㅋ coréen.

## Instagram
- Posts, **commentaires** (conversations avec d'autres comptes), photos taguées, stories à la une, lien de bio, abonnements, lieux tagués.
- Ancien pseudo → archive.today de `instagram.com/<ancien>` pour la vieille bio.

## X / Twitter (connexion requise)
- Opérateurs : `from:`, `to:`, `since:AAAA-MM-JJ until:`, `filter:images`, `-filter:retweets`, `geocode:lat,lon,5km`, `near:"Ville" within:10km`, `lang:fr`, `(from:a to:b) OR (from:b to:a)`.
- Tweets supprimés : Wayback (`twitter.com/<user>*` et `x.com/<user>*`), archive.today. Pas d'EXIF sur pbs.twimg.com.

## Bluesky / Mastodon
- Bluesky : **tous les onglets** (Posts, Replies, Media, Likes, Feeds, Lists, **Starter Packs**). Handle en domaine perso → TXT `_atproto.<domaine>` → DID → `plc.directory/<did>` = historique des handles.
- Mastodon : chercher le handle sur plusieurs instances, liens vérifiés (rel=me).

## TikTok / YouTube
- TikTok : bio, comptes liés, descriptions, commentaires ; `id >> 32` = date de création de la vidéo ; vérificateurs d'âge de compte.
- YouTube : l'ID de chaîne (`UC…`) peut être le flag ; descriptions des Shorts → autres plateformes.

## Telegram
- `t.me/<user>`, `t.me/s/<canal>` (aperçu public sans compte), `t.me/+<numéro>`.
- Dorks : `site:t.me "terme"`, Telegago. Moteurs : TGStat, Telemetr, Lyzem.
- Bots : pseudo → ID, **SangMata** (historique des noms), date de création.

## Discord
- Les **snowflakes** (user, serveur, salon, message) encodent la date : `ms = (id >> 22) + 1420070400000`. Mode développeur → Copier l'ID.
- Invitation : `discord.com/api/v9/invites/<code>?with_counts=true` → serveur, inviteur, sans rejoindre. Widget : `discord.com/api/guilds/<id>/widget.json`.
- Le Discord du CTF est dans le périmètre : admins = personnages possibles ; bots du challenge.

## Google (avis Maps, agenda, Docs)
- E-mail → Gaia ID (Epieos/GHunt) → `google.com/maps/contrib/<GaiaID>` → avis et photos.
- **Horodatage exact d'un avis Maps** : devtools, requête qui commence par `pc`, valeur en microsecondes (deux valeurs différentes = avis modifié).

## Reddit
- Ajouter `.json` à toute URL. Profil : posts + commentaires + `r/u_<user>`. Posts supprimés/privés : PullPush, Arctic Shift, ghostddit.

## Strava
- Activités publiques, segments, clubs. Les zones de confidentialité masquent un rayon autour du domicile : les départs répétés autour du cercle trahissent le centre.

## LinkedIn
- Page entreprise → employés ; `site:linkedin.com/in "<société>" "<poste>"` ; formation et expériences = réponses fréquentes.

Sources : [JerseyCTF IV](https://ctftime.org/writeup/38931) · [X operators (nix4cyber)](https://nix4cyber.github.io/n4c/osint/twitter.html) · [UIUCTF 2025 Mr. Blue Sky](https://ganesh.icmc.usp.br/en/content/article/cmdtehxj20014jw0n6s9g8iz6) · [Telegram-OSINT](https://github.com/The-Osint-Toolbox/Telegram-OSINT) · [Discord OSINT](https://maxintel.org/discord-osint.html) · [Huntress CTF 2023](https://jjolley91.github.io/blog/huntress_ctf_2023/1.easy/discord_snowflake_scramble) · [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/) · [Strava heatmap](https://www.bleepingcomputer.com/news/security/strava-heatmap-feature-can-be-abused-to-find-home-addresses/)
