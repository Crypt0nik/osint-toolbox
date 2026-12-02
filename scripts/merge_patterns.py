#!/usr/bin/env python3
"""Fusionne raw/patterns-*.json en data/patterns.json (dédoublonnage par id/url+titre, validation légère)."""
import json
import re
from collections import Counter
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from families import FAMILIES, classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "patterns.json"
DIFF = {"easy", "medium", "hard"}
# Hors périmètre OSINT (cassage de mot de passe, exploitation de CVE) : exclus de la base
EXCLUDE_IDS = {"404ctf-2025-dposint", "tsukuctf2025-hidden-wpath"}
CATS = {"geoint", "people", "social", "technical", "transport", "crypto", "documents", "mixed"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")


items, seen = [], set()
for f in sorted((ROOT / "raw").glob("patterns-*.json")):
    for p in json.loads(f.read_text(encoding="utf-8")):
        if not (p.get("title") and p.get("solve_path") and p.get("url")):
            continue
        if p.get("id") in EXCLUDE_IDS:
            continue
        key = slug(f"{p.get('ctf')}-{p.get('year')}-{p.get('title')}")
        if key in seen:
            continue
        seen.add(key)
        p["id"] = p.get("id") or key
        d = str(p.get("difficulty", "")).lower()
        p["difficulty"] = next((x for x in DIFF if x in d), "medium")
        if p.get("category") not in CATS:
            p["category"] = "mixed"
        p["input_types"] = p.get("input_types") or []
        p["tools"] = p.get("tools") or []
        p["traps"] = p.get("traps") or []
        p["source_file"] = f.stem
        p["families"] = classify(p)
        items.append(p)

order = {"hard": 0, "medium": 1, "easy": 2}
items.sort(key=lambda p: (p["category"], order[p["difficulty"]], str(p.get("ctf")), p["title"]))
OUT.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(items)} patterns → {OUT}")
print("Difficulté :", dict(Counter(p["difficulty"] for p in items)))
print("Catégorie :", dict(Counter(p["category"] for p in items)))
fam = Counter(f for p in items for f in p["families"])
print("Familles :", dict(fam.most_common()))
(ROOT / "data" / "families.json").write_text(json.dumps(
    {k: {"label": v[0], "count": fam.get(k, 0)} for k, v in FAMILIES.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
