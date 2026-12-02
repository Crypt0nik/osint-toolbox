# Raw collection schema

Each agent writes ONE JSON file in this folder: an array of objects.

```json
{
  "name": "Sherlock",
  "url": "https://github.com/sherlock-project/sherlock",
  "repo": "sherlock-project/sherlock",
  "description": "Recherche un pseudo sur 400+ réseaux sociaux.",
  "category": "username",
  "input_types": ["username"],
  "kind": "cli",
  "pricing": "free",
  "install": "pipx install sherlock-project",
  "ctf_relevance": 3,
  "stars": 60000,
  "last_commit": "2026-10-01",
  "archived": false,
  "notes": "Faux positifs fréquents, vérifier à la main.",
  "sources": ["github:awesome-osint"]
}
```

Fields:
- name, url: required. url = canonical (GitHub repo URL or official site).
- repo: "owner/name" if on GitHub, else null.
- description: one short sentence, in FRENCH.
- category: ONE of: username, email, phone, person, social-media, image-geoloc, image-forensics, maps-satellite, domain-dns, ip-network, web-archive, metadata-documents, company, crypto-blockchain, transport-aviation, transport-maritime, transport-vehicles, leaks-breaches, search-engines, telegram-discord-messaging, video, wifi-bssid, code-git, darkweb, framework-toolkit, browser-extension, methodology-guide, ctf-training, ai-osint, misc.
- input_types: list among: image, video, username, email, phone, person-name, domain, ip, url, coordinates, crypto-address, plate, aircraft, vessel, company, document, social-account, hash, wifi, text, any.
- kind: cli | web | extension | library | dataset | guide | toolkit | training.
- pricing: free | freemium | paid.
- install: install command if CLI/library, else null.
- ctf_relevance: 1 (rarely useful in CTF) to 3 (classic CTF OSINT weapon).
- stars, last_commit, archived: GitHub repos only (null otherwise).
- notes: optional, French, practical tip.
- sources: where you found it.

Exclusions: no malware/stalkerware, no marketplaces selling stolen data or credentials, no paid doxxing services.
