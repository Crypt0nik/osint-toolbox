#!/usr/bin/env python3
"""Construit le site statique dans docs/ (servi par GitHub Pages) à partir de app/, data/ et playbooks/."""
import json
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# type d'entrée -> fiche méthode
MAP = {
    "methode": "00-methode-generale", "raisonnements": "01-raisonnements",
    "image": "image", "video": "video", "username": "username", "email": "email", "phone": "phone",
    "person-name": "person-name", "domain": "domain-ip", "ip": "domain-ip", "url": "domain-ip",
    "coordinates": "coordinates", "crypto-address": "crypto", "plate": "vehicle-plate",
    "aircraft": "aircraft", "vessel": "vessel", "company": "company", "document": "document",
    "social-account": "social-account", "wifi": "wifi-cell",
}

DOCS.mkdir(exist_ok=True)
shutil.copy(ROOT / "app" / "index.html", DOCS / "index.html")
shutil.copy(ROOT / "data" / "tools.json", DOCS / "tools.json")
if (ROOT / "data" / "patterns.json").exists():
    shutil.copy(ROOT / "data" / "patterns.json", DOCS / "patterns.json")
playbooks = {p.stem: p.read_text(encoding="utf-8") for p in sorted((ROOT / "playbooks").glob("*.md"))}
missing = [v for v in MAP.values() if v not in playbooks]
if missing:
    raise SystemExit(f"Fiches manquantes : {missing}")
(DOCS / "playbooks.json").write_text(json.dumps(
    {"updated": date.today().strftime("%d/%m/%Y"), "map": MAP, "playbooks": playbooks,
     "families": json.loads((ROOT / "data" / "families.json").read_text(encoding="utf-8")) if (ROOT / "data" / "families.json").exists() else {}},
    ensure_ascii=False), encoding="utf-8")
(DOCS / ".nojekyll").touch()
print(f"docs/ prêt : {len(json.loads((DOCS / 'tools.json').read_text()))} outils, {len(playbooks)} fiches")
