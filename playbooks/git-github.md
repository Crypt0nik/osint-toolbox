# J'ai un compte ou un repo GitHub / Git

## Procédure
1. **Tout l'historique** : premiers commits (secrets ajoutés puis supprimés), diffs, messages, autres branches, tags, forks, issues/PR, gists, repo `user.github.io`.
2. **Graphe de contributions** : il révèle des **repos supprimés** (Sakura : repo « ETH » supprimé → premier commit avec un wallet).
3. **E-mail de l'auteur** : ajouter `.patch` à l'URL d'un commit → ligne `From:`. Ou `api.github.com/users/<user>/events/public` → `payload.commits[].author.email`. Outils : git2mail, osgint.
4. **Clés** : `github.com/<user>.keys`, `github.com/<user>.gpg` (l'UID GPG contient souvent nom + e-mail ; décoder le base64).
5. **Date de création** : `api.github.com/users/<user>` (`created_at`, `id`).
6. **Repos étoilés / suivis** : indiquent la prochaine plateforme.
7. Repo fourni en local : `git log --all -p | grep -iE 'flag|key|pass|@'`, `git reflog`, `git fsck --lost-found`.

Sources : [Sakura (TryHackMe)](https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup) · [404CTF](https://luhko.github.io/write-up/404ctf) · [git2mail](https://github.com/exti0p/git2mail) · [osgint](https://github.com/hippiiee/osgint)
