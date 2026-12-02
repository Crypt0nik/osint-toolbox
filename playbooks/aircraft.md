# J'ai un avion (photo, immatriculation, vol)

## Identifiants
- **Immatriculation** sur la dérive/fuselage : F-xxxx France, N… USA, G-xxxx UK, D-xxxx Allemagne, HB-xxx Suisse.
- **Indicatif / callsign** (`FSF145P`), **code hexa ICAO 24 bits** (Mode-S), numéro de vol.

## Procédure
1. Photo → livrée → compagnie ; immatriculation → **JetPhotos**, **Planespotters**, airport-data.com (historique, anciens opérateurs).
2. Historique de vols : **FlightAware**, **Flightradar24** (> 7 jours payant), **ADS-B Exchange** (non filtré, militaires inclus), **OpenSky** (API historique).
3. Registres : FAA (N-numbers), registre français DGAC, G-INFO (UK).
4. **Numéros de piste** peints au sol (« 14 32 ») → aéroport dont les pistes correspondent.
5. **Carte d'embarquement** : décoder le code-barres BCBP (PNR, nom, vol, siège, date en jour julien) → vol du jour → immatriculation → flotte.
6. Liste des destinations d'une compagnie parfois en dur dans le JS de son site.

Sources : [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/) · [Hexa OSINT CTF v2](https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2) · [GIJN — suivre les avions](https://gijn.org/how-to-track-airplanes/)
