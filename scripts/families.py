"""Familles de raisonnement OSINT : taxonomie canonique + classement des patterns par mots-clés.
Importé par merge_patterns.py. Chaque pattern reçoit 1 à 3 familles."""
import re
import unicodedata

FAMILIES = {
    "enonce-indice": ("L'énoncé est un indice",
        r"titre|enonce|jeu(x)? de mots|periphrase|argot|au mot pres|nom de code|theme|au passe|vocabulaire|question '"),
    "osm-contraintes": ("Traduire les contraintes en requête OSM",
        r"overpass|osm|co-localisation|contraintes? (geometriques|textuelles|de co)|jointure spatiale|requete cartographique|par proximite"),
    "chaine-succursales": ("Chaîne : lister toutes les succursales puis filtrer",
        r"chaine|succursale|enseigne de"),
    "recherche-inversee": ("Remonter à la source de l'image",
        r"recherche inversee|multi-moteurs|legende|source primaire|original|photo celebre|video source|autres angles|photos d'autres"),
    "meta-pays": ("Éliminer par les méta (pays, région)",
        r"\bmeta\b|plaques? (non-ue|->|region)|elimination|par lois|immatriculation regionale|reglementaire"),
    "chronolocalisation": ("Dater : soleil, météo, événement, imagerie historique",
        r"suncalc|ombres?|soleil|meteo|date|chronolocalisation|imagerie (historique|trop vieille|quotidienne)|street view historique|historique google earth|evenement (ponctuel|unique)|signaletique temporaire"),
    "point-de-vue": ("Localiser l'observateur / se retourner",
        r"se retourner|observateur|point de vue|belvedere|angle de vue|vis-a-vis|skyline|perspective|batiment d'observation|rue du photographe"),
    "identifiant-dedie": ("Un identifiant visible se résout dans sa base dédiée",
        r"what3words|plus code|identifiants? (osm|d'infrastructure)|geocod|code-barres|symbologie|code de mobilier|numero de (serie|coque|ligne|vehicule)|base (dediee|specialisee)|decodeur|coordonnees"),
    "registre-public": ("Lieu ou entité → registre public / open data",
        r"cadastre|registre|open data|portail|pappers|dvf|legifrance|adresse nationale|siret|siv|bdnb|appels? d'offres|transparence|parcelle|iban|fcc|documentation officielle"),
    "historique-git": ("L'historique git fuit tout",
        r"git|commit|\.patch|fork|gist|blame|github"),
    "archives-web": ("Le contenu supprimé reste archivé",
        r"wayback|archive|supprime|revision|page morte|edite|historique des versions|diff page"),
    "email-google": ("E-mail → compte Google (avis, agenda, Docs)",
        r"e-?mail|ghunt|epieos|google|agenda|calendar"),
    "pseudo-pivot": ("Pivoter sur le pseudo et ses variantes",
        r"pseudo|variantes|enumeration|alias|identifiants secondaires|multi-plateformes|nom d'affichage"),
    "fonctions-plateforme": ("Fouiller les fonctions secondaires des plateformes",
        r"fonctionnalite|listes|abonnements|likes|endorsement|compte lie|parametre cache|reponses|flux d'activite|recherche native|uploader|carrousel|champ"),
    "metadonnees-fichier": ("Métadonnées du fichier original",
        r"exif|xmp|metadonnee|miniature|chemin|zip|calque|caviardage|code source|texte invisible"),
    "crypto-onchain": ("Adresse crypto : chaînes, testnets, input data",
        r"crypto|wallet|testnet|input data|calldata|transaction|token|nft|on-chain|adresse multi"),
    "transport-identifiant": ("Transport : l'identifiant qui ne change jamais",
        r"\bimo\b|mmsi|icao|immatriculation|\bvin\b|ads-b|\bais\b|\btle\b|norad|callsign|avion|navire|ferroviaire|gtfs|aeroport|compagnie aerienne|piste|aip|asn"),
    "infra-web": ("Domaine → IP → certificats → sous-domaines",
        r"domaine|dns|crt\.sh|reverse ip|certificat|spf|dmarc|ioc|typosquat|headers|cve|cdn"),
    "entourage": ("Cible discrète : passer par l'entourage",
        r"famille|collegue|ex-employe|anciens|cible discrete|convention de nommage|auto-reponse|abonnes|employes|temoins|relation cachee"),
    "archives-patrimoine": ("Archives, presse numérisée, patrimoine",
        r"presse|archive d'|archives? numerise|musee|collection|catalogue|bibliograph|these|patrimon|memoriel|ecpad|annuaires historiques|cote d'archive|collectionneurs"),
    "donnees-activite": ("Les traces d'activité donnent heure et lieu",
        r"strava|trace|activite sportive|nuage de points|timestamp|anomalie de vitesse|webcam|camera fixe"),
    "coherence-physique": ("Vérifier que la donnée a un sens physique",
        r"anomalie physique|ne pas croire|ce n'est pas|faux flags|images? ia|verifier la trace"),
    "darkweb": ("Liens .onion et Tor",
        r"onion|tor\b"),
    "wifi-antennes": ("Wi-Fi, BSSID, antennes",
        r"bssid|wigle|\bmac\b|\boui\b|cellulaire|antennes?|wardriving"),
}


def _n(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def classify(p: dict) -> list[str]:
    primary = _n(p.get("reasoning_pattern", ""))
    secondary = _n(" ".join([p.get("key_insight", ""), p.get("title", "")]))
    prim = sorted(((len(re.findall(rx, primary)), k) for k, (_, rx) in FAMILIES.items()), reverse=True)
    prim = [k for s, k in prim if s][:3]
    if prim:
        return prim
    sec = sorted(((len(re.findall(rx, secondary)), k) for k, (_, rx) in FAMILIES.items()), reverse=True)
    return [k for s, k in sec if s][:1] or ["enonce-indice"]
