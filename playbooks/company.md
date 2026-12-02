# J'ai une entreprise

## France
- **annuaire-entreprises.data.gouv.fr** (officiel, gratuit) : SIREN, dirigeants, établissements.
- **Pappers** : dirigeants, actes et statuts PDF, comptes, historique BODACC, liens entre sociétés. Societe.com, Infogreffe.
- **BODACC** : annonces légales (création, cession, liquidation). **INPI** : RNE, marques.
- SIRET sur une facture → registre → adresse.

## International
- **OpenCorporates**, UK Companies House (gratuit, dirigeants + PDF de dépôts), registres nationaux (Zefix en Suisse…).

## Pivots utiles en CTF
- Personne → registre → société → dork pour une décision de justice en PDF.
- Société → groupe → domaine → **Hunter.io** pour le format des e-mails.
- Plus ancien snapshot Wayback → ancienne page tarifs, équipe, **mentions légales** (nom du responsable légal).
- Date d'immatriculation vs date WHOIS (calculs de jours demandés parfois).
- **Offres d'emploi** → stack technique interne.
- Page LinkedIn de l'entreprise → employés → adresses des bureaux.
- ID Google Analytics / AdSense, hash du favicon → sites liés (voir fiche domaine).

Sources : [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/) · [Pappers — fonctionnalités](https://www.pappers.fr/fonctionnalites) · [FortID CTF 2025](https://ctftime.org/writeup/40679) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2)
