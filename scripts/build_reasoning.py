#!/usr/bin/env python3
"""Génère playbooks/01-raisonnements.md : les familles de raisonnement des CTF OSINT,
avec quand y penser, le réflexe, et des exemples réels tirés de data/patterns.json."""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from families import FAMILIES  # noqa: E402

# (signal : quand y penser, réflexe : quoi faire)
GUIDE = {
    "enonce-indice": ("Toujours, en premier. Un mot bizarre, une majuscule, un titre en jeu de mots, un temps au passé.",
                      "Lister chaque nom/adjectif de l'énoncé comme piste. « way back » = archives, « ID » = identifiant Google, « mapper » = Mapillary, « crop » = image recadrée, EXAMINE = EXIF. Lire la question au mot près (nationalité ≠ lieu de naissance)."),
    "osm-contraintes": ("L'énoncé ou l'image donne plusieurs éléments proches (église + rivière + station) sans lieu précis.",
                        "Écrire la contrainte en Overpass Turbo (`around:`) ou dans Bellingcat OSM Search. La réponse peut être un ID de nœud OSM."),
    "chaine-succursales": ("Une enseigne de chaîne visible (hôtel, supérette, fast-food).",
                           "Exporter TOUTES les succursales (store locator, Overpass `brand=`) puis filtrer par un 2e indice (voisin typé, élément urbain). Penser que la chaîne peut être hors de son pays et que les listes peuvent être incomplètes."),
    "recherche-inversee": ("Une image sans texte exploitable, ou un extrait de vidéo.",
                           "Recadrer sur l'objet le plus insolite, multi-moteurs (Lens, Yandex, Bing, TinEye). Chercher la SOURCE : légende d'agence, Wikimedia Commons, vidéo d'origine, original pleine résolution (retirer les paramètres de taille de l'URL)."),
    "meta-pays": ("Aucun texte, il faut d'abord le pays ou la région.",
                  "Méta GeoGuessr : bornes, poteaux, plaques, marquages, égouts, antennes, côté de conduite. Éliminer pays par pays avant de zoomer."),
    "chronolocalisation": ("La question demande une date, une heure, ou « au moment de la photo ».",
                           "SunCalc (faire varier la date à lieu/heure fixés), objet rare = événement daté, météo historique pour trancher, Street View « plus de dates », Sentinel-2 / Esri Wayback / Worldview pour l'imagerie."),
    "point-de-vue": ("On voit la cible mais on cherche d'où la photo est prise (ou l'inverse).",
                     "Se retourner dans Street View. Identifier l'observateur (bâtiment, avion du filmeur) puis ce qu'il voyait. Aligner 2 repères de skyline pour trianguler."),
    "identifiant-dedie": ("Un code, numéro ou format reconnaissable apparaît (what3words, Plus Code, code-barres, numéro de poteau, de série…).",
                          "Identifier le format, puis le résoudre dans SA base dédiée (géocodeur, décodeur de symbologie, base de collectionneurs, registre d'infrastructure)."),
    "registre-public": ("Un lieu ou une entité est identifié et la question porte sur un détail administratif.",
                        "Aller au registre officiel lié : cadastre, DVF, BAN, Pappers/annuaire-entreprises, Légifrance (version datée), portails open data et appels d'offres, FCC ID pour un appareil. Chercher dans la langue locale."),
    "historique-git": ("Un compte ou un repo GitHub, un vocabulaire git dans l'énoncé.",
                       "Historique complet, commits supprimés/revert, `.patch` pour l'e-mail d'auteur, forks et leurs `git log`, gists, `git blame`, clés GPG → Keybase."),
    "archives-web": ("Contenu supprimé, renommé, modifié ; énoncé au passé.",
                     "Wayback (URL exacte ET variantes, CDX), archive.today, historique de révisions (wiki `?action=history`, posts édités), diff entre version archivée et actuelle."),
    "email-google": ("Une adresse e-mail (surtout Gmail) ou un document Google partagé.",
                     "Epieos/GHunt → Gaia ID → avis et photos Maps, agenda public. Doc partagé → propriétaire. Partie locale = pseudo. Holehe pour les inscriptions."),
    "pseudo-pivot": ("Un pseudo, ou un nom dont on peut dériver des pseudos.",
                     "Énumérer (WhatsMyName, Sherlock, Maigret) puis valider à la main. Variantes, alias, ancien pseudo visible sur une capture. Le pseudo change d'une plateforme à l'autre : suivre les liens."),
    "fonctions-plateforme": ("Un profil trouvé mais « rien dessus ».",
                             "Ouvrir chaque onglet et fonction secondaire : listes, likes, abonnements, starter packs, endorsements, événements LinkedIn, compte lié (Instagram → Threads), recherche native triée par date, uploader d'un média."),
    "metadonnees-fichier": ("Un fichier est fourni ou téléchargeable (image, PDF, Office, vidéo, 3D).",
                            "exiftool sur l'ORIGINAL, miniature, XMP (chemins de projet → nom d'utilisateur), Office = zip, calques de caviardage PDF déplaçables, texte invisible et commentaires dans le code source."),
    "crypto-onchain": ("Une adresse, un hash de transaction, un wallet, un NFT.",
                       "Tester toutes les chaînes et testnets, première transaction sortante → Input Data en UTF-8, la transaction atypique (calldata non vide), NFT et métadonnées, threads d'enquêteurs on-chain."),
    "transport-identifiant": ("Un avion, bateau, train, bus, véhicule ou satellite.",
                              "Pivoter par l'identifiant qui ne change pas (IMO, MSN/hex ICAO, VIN, NORAD). Les données temps réel ont des archives (ADS-B Exchange replay, Global Fishing Watch, GTFS-RT, space-track)."),
    "infra-web": ("Un domaine, une IP, un indicateur technique.",
                  "Domaine → IP → reverse IP → crt.sh → sous-domaines ; TOUS les records DNS (TXT, SPF, DMARC) ; pages par défaut (`/docs`, `/wp-json`) ; IDs analytics et favicon pour relier des sites."),
    "entourage": ("La cible est discrète ou n'a pas de compte.",
                  "Passer par l'entourage : famille qui publie, collègues (convention de nommage des e-mails), abonnés, témoins d'un lieu, auto-réponses d'absence."),
    "archives-patrimoine": ("Personnage historique, œuvre, objet de musée, fait ancien.",
                            "Presse numérisée (Gallica, RetroNews), bases muséales et patrimoniales, catalogues universitaires (thèses), annuaires anciens, fonds photo (ECPAD), bases mémorielles."),
    "donnees-activite": ("Traces sportives, photos géotaguées en série, webcams, IDs horodatés.",
                         "Strava (ruptures d'allure, départs répétés), nuage de points EXIF croisé avec un repère, IDs TikTok/Discord → date, archives de webcams."),
    "coherence-physique": ("Un résultat semble trop facile ou bizarre.",
                           "Vérifier que la donnée a un sens physique (un « avion » immobile = émetteur fixe), ne pas croire un champ auto-rempli, repérer les images générées par IA et les faux flags."),
    "darkweb": ("Un lien .onion ou une mention de Tor.",
                "Ouvrir avec Tor Browser, lire la source de la page ; chercher aussi les archives clearweb et les mentions publiques du service."),
    "wifi-antennes": ("Un SSID, un BSSID/MAC, des identifiants cellulaires.",
                      "WiGLE (SSID/BSSID), OUI → fabricant, OpenCelliD/CellMapper (Cartoradio en France)."),
}

patterns = json.loads((ROOT / "data" / "patterns.json").read_text(encoding="utf-8"))
cnt = Counter(f for p in patterns for f in p["families"])
diff_order = {"hard": 0, "medium": 1, "easy": 2}

lines = ["# Raisonnements récurrents des CTF OSINT", "",
         f"Synthèse de **{len(patterns)} challenges résolus** (writeups publics : DIVER, DownUnderCTF, UIUCTF, 404CTF, Hexa, "
         "Midnight Flag, UYBHYS, HeroCTF, WolvCTF, Maltego, HTB…). Chaque famille = un déclic qui revient. "
         "Quand tu bloques, passe la liste en revue de haut en bas.", ""]
for key in sorted(FAMILIES, key=lambda k: -cnt.get(k, 0)):
    label = FAMILIES[key][0]
    signal, reflex = GUIDE[key]
    ex = sorted((p for p in patterns if key in p["families"]), key=lambda p: (diff_order[p["difficulty"]], -len(p.get("key_insight", ""))))[:3]
    lines += [f"## {label} ({cnt.get(key, 0)} challenges)", "", f"- **Quand y penser** : {signal}", f"- **Réflexe** : {reflex}"]
    for p in ex:
        lines.append(f"- *Exemple ({p['difficulty']})* — [{p.get('ctf')} {p.get('year')} « {p['title']} »]({p['url']}) : {p.get('key_insight', '')}")
    lines.append("")
(ROOT / "playbooks" / "01-raisonnements.md").write_text("\n".join(lines), encoding="utf-8")
print("playbooks/01-raisonnements.md écrit,", len(FAMILIES), "familles")
