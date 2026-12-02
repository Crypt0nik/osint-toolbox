# J'ai une adresse crypto

## Identifier la chaîne
- `1…` / `3…` / `bc1…` = Bitcoin · `0x` + 40 hex = Ethereum/EVM (**mais aussi tous les testnets et chaînes EVM** : Sepolia, Hoodi, anciens Holesky/Ropsten/Goerli, Polygon, BSC) · `T…` = Tron · `r…` = XRP · `addr1` = Cardano · `.eth` = nom ENS (records texte : twitter, url, e-mail).

## Le pattern n°1 en CTF : le flag dans l'Input Data
1. Ouvrir l'adresse sur Etherscan (ou l'explorer du testnet).
2. **Ignorer les transactions entrantes** (n'importe qui peut envoyer).
3. Ouvrir la **première transaction sortante** → « Input Data » → **View Input As UTF-8**.
4. Rien ? Tester les autres réseaux (Sepolia, Ropsten…) avec la même adresse.

## Tracer
- Bitcoin : **WalletExplorer** (clusters, exchanges tagués), mempool.space, blockchair, blockchain.com. Chercher les adresses d'entrée réutilisées et les montants exacts.
- Ransomware : RansomLook, ransomwhe.re.
- Breadcrumbs, Arkham pour la visualisation. OpenSea si l'adresse détient des NFT.

## Où trouver l'adresse
- Historique git (config de mining pool), pastes, bios, posts Steemit/Reddit.
- Phrase mnémonique BIP-39 incomplète → brute-force du mot manquant (seuls ceux qui valident le checksum) → dériver `m/44'/60'/0'/0/0` → l'adresse active (Midnight Flag 2025).

Sources : [HTB Money Flowz](https://medium.com/mycrypto/hackthebox-money-flowz-osint-challenge-df9ee05b25ce) · [Midnight Flag 2025 Sepolia Heist](https://anormalstick.github.io/CTF-Writeups/MCTF25/Sepolia%20Heist/) · [Maltego CTF qualifier](https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/) · [Bellingcat — blockchain](https://bellingcat.com/resources/how-tos/2019/02/01/tracking-illicit-transactions-with-blockchain-a-guide-featuring-mueller)
