# J'ai un bateau

## Identifiants
- **IMO** (7 chiffres) : permanent pour la coque, survit aux changements de nom et de pavillon. **Toujours pivoter par l'IMO.**
- **MMSI** (9 chiffres) : change avec le pavillon. Indicatif radio. Le nom change.

## Procédure
1. Positions et escales : MarineTraffic, VesselFinder, MyShipTracking.
2. **Global Fishing Watch** : AIS historique gratuit, filtre zone + fenêtre de dates.
3. **Equasis** (compte gratuit) : propriétaires, historique de pavillons, inspections, détentions.
4. **ShipSpotting** : photos par IMO pour valider.
5. Conteneur : le préfixe du numéro = code propriétaire → site du transporteur → navire.

## Exemple (Bellingcat « Frozen North »)
Image satellite d'un port arctique → horodatage dans le nom de fichier → ombres (midi local) + neige → latitude 65-70°N → port absent de MarineTraffic → carte des bases arctiques → Global Fishing Watch sur la fenêtre de dates → 2 navires → IMO → vérification ShipSpotting.

Sources : [Frozen North writeup](https://0x4ndr0m3da.github.io/posts/osintfrozennorth) · [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/) · [Pulitzer Center — suivre les navires](https://pulitzercenter.org/resource/how-track-ships-pro-using-osint-part-I)
