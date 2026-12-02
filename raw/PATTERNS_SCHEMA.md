# Writeup pattern schema

Each agent writes ONE JSON array: raw/patterns-<topic>.json. One object per solved challenge (from a public writeup):

```json
{
  "id": "404ctf-2023-un-vol",
  "title": "Un vol ?",
  "ctf": "404CTF",
  "year": 2023,
  "difficulty": "easy | medium | hard",
  "category": "geoint | people | social | technical | transport | crypto | documents | mixed",
  "input_types": ["image"],
  "statement_summary": "Ce que le challenge donne et demande (FR, 1-2 phrases).",
  "solve_path": ["Étape 1 concrète (outil + action + ce qu'on a vu)", "Étape 2 ...", "..."],
  "key_insight": "Le déclic qui débloque le challenge (FR, 1 phrase).",
  "reasoning_pattern": "Nom court et réutilisable du raisonnement, ex. 'itinéraire de photos -> forme géométrique', 'titre = indice de méthode', 'testnet oublié'.",
  "tools": ["Google Lens", "ScribbleMaps"],
  "traps": ["Fausse piste ou erreur rencontrée par l'auteur"],
  "flag_format": "404CTF{tombe_frédéric_chopin}",
  "url": "https://..."
}
```

Rules: French text, paraphrase (no long quotes), only challenges actually documented in a writeup you read, real URL. difficulty = as rated by the CTF, or your estimate from points/solves (say "estimate" is fine, no extra field).
