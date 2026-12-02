#!/usr/bin/env python3
"""Fusionne raw/*.json en data/tools.json : dédoublonnage, validation, enrichissement GitHub,
vérification des URL contre des listes OSINT de référence.

Usage : python3 scripts/merge.py [--refs DIR] [--no-github]
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
OUT = ROOT / "data" / "tools.json"
CACHE = ROOT / "raw" / ".github_cache.json"

CATEGORIES = {"username", "email", "phone", "person", "social-media", "image-geoloc", "image-forensics",
              "maps-satellite", "domain-dns", "ip-network", "web-archive", "metadata-documents", "company",
              "crypto-blockchain", "transport-aviation", "transport-maritime", "transport-vehicles",
              "leaks-breaches", "search-engines", "telegram-discord-messaging", "video", "wifi-bssid",
              "code-git", "darkweb", "framework-toolkit", "browser-extension", "methodology-guide",
              "ctf-training", "ai-osint", "misc"}
INPUTS = {"image", "video", "username", "email", "phone", "person-name", "domain", "ip", "url", "coordinates",
          "crypto-address", "plate", "aircraft", "vessel", "company", "document", "social-account", "hash",
          "wifi", "text", "any"}
KINDS = {"cli", "web", "extension", "library", "dataset", "guide", "toolkit", "training"}
PRICING = {"free", "freemium", "paid"}
# Priorité des sources pour le texte (la première non vide gagne)
PRIORITY = ["github", "writeups", "web", "gmail"]
EXCLUDE_DOMAINS = {"dehashed.com", "snusbase.com", "leak-lookup.com", "leakcheck.io", "p3wifi.com"}
UNSURE_MARKERS = ("url déduite", "non résolu", "url à vérifier", "url incertaine")

GH_RE = re.compile(r"^https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+)", re.I)


def host(u: str) -> str:
    h = (urlparse(u).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def norm_url(u: str) -> str:
    p = urlparse((u or "").strip())
    path = re.sub(r"/+$", "", p.path or "")
    q = "" if host(u) == "github.com" else (("?" + p.query) if p.query else "")
    return f"{host(u)}{path.lower() if host(u) == 'github.com' else path}{q}"


def repo_of(t: dict) -> str | None:
    r = t.get("repo")
    if not r:
        m = GH_RE.match(t.get("url") or "")
        if m and m.group(2).lower() not in {"topics", "search", "orgs"}:
            r = f"{m.group(1)}/{m.group(2)}"
    if r:
        r = r.strip().strip("/").removesuffix(".git")
        return r if r.count("/") == 1 else None
    return None


def name_key(n: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (n or "").lower())


def load_raw() -> list[tuple[str, dict]]:
    items = []
    for stem in PRIORITY:
        f = RAW / f"{stem}.json"
        if not f.exists():
            print(f"! manquant : {f.name}", file=sys.stderr)
            continue
        for t in json.loads(f.read_text(encoding="utf-8")):
            if isinstance(t, dict) and t.get("name") and t.get("url"):
                items.append((stem, t))
    return items


def clean(t: dict) -> dict:
    t = dict(t)
    if t.get("category") not in CATEGORIES:
        t["category"] = "misc"
    t["input_types"] = sorted({i for i in (t.get("input_types") or []) if i in INPUTS}) or ["any"]
    if t.get("kind") not in KINDS:
        t["kind"] = "web"
    if t.get("pricing") not in PRICING:
        t["pricing"] = "free"
    try:
        t["ctf_relevance"] = max(1, min(3, int(t.get("ctf_relevance") or 1)))
    except (TypeError, ValueError):
        t["ctf_relevance"] = 1
    return t


def merge(items: list[tuple[str, dict]]) -> list[dict]:
    groups: dict[str, dict] = {}
    alias: dict[str, str] = {}

    def keys_for(t):
        ks = []
        r = repo_of(t)
        if r:
            ks.append("repo:" + r.lower())
        ks.append("url:" + norm_url(t["url"]))
        if len(name_key(t["name"])) >= 4:
            ks.append("name:" + name_key(t["name"]))
        return ks

    for stem, raw in items:
        t = clean(raw)
        if host(t["url"]) in EXCLUDE_DOMAINS:
            continue
        ks = keys_for(t)
        gid = next((alias[k] for k in ks if k in alias), None)
        if gid is None:
            gid = ks[0]
            groups[gid] = {"_members": []}
        groups[gid]["_members"].append((stem, t))
        for k in ks:
            alias.setdefault(k, gid)

    out = []
    for g in groups.values():
        members = sorted(g["_members"], key=lambda m: PRIORITY.index(m[0]))
        first = lambda f: next((m[1].get(f) for m in members if m[1].get(f) not in (None, "", [])), None)
        repo = next((repo_of(m[1]) for m in members if repo_of(m[1])), None)
        notes = []
        words = lambda s: set(re.findall(r"\w{4,}", s.lower()))
        for _, m in members:
            n = (m.get("notes") or "").strip()
            if not n or len(notes) >= 2:
                continue
            if all(len(words(n) & words(o)) / max(1, len(words(n) | words(o))) < 0.35 for o in notes):
                notes.append(n)
        sources = sorted({s for _, m in members for s in (m.get("sources") or [])} | {f"collecte:{s}" for s, _ in members})
        url = f"https://github.com/{repo}" if repo and host(first("url") or "") == "github.com" else first("url")
        unsure = all(("agent-knowledge" in (m.get("sources") or []) or any(k in (m.get("notes") or "").lower() for k in UNSURE_MARKERS)) for _, m in members)
        tool = {
            "name": first("name"),
            "url": url,
            "repo": repo,
            "description": first("description") or "",
            "category": members[0][1]["category"],
            "input_types": sorted({i for _, m in members for i in m["input_types"]} - ({"any"} if len({i for _, m in members for i in m["input_types"]}) > 1 else set())),
            "kind": members[0][1]["kind"],
            "pricing": first("pricing") or "free",
            "install": first("install"),
            "ctf_relevance": max(m["ctf_relevance"] for _, m in members),
            "stars": None, "last_commit": None, "archived": None,
            "notes": " · ".join(notes)[:600] or None,
            "sources": sources,
            "verified": not unsure,
        }
        out.append(tool)
    return out


def gh_search_batch(repos: list[str]) -> dict | None:
    """Métadonnées de plusieurs repos en une requête (API de recherche GitHub)."""
    import time
    env = {k: v for k, v in os.environ.items() if k != "GH_TOKEN"}
    q = "+".join(f"repo:{r}" for r in repos)
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "-m", "30", f"https://api.github.com/search/repositories?q={q}&per_page=100"],
                           capture_output=True, text=True, env=env)
        try:
            d = json.loads(r.stdout)
        except json.JSONDecodeError:
            d = {}
        if "items" in d:
            return {i["full_name"].lower(): i for i in d["items"]}
        time.sleep(20 * (attempt + 1))  # limite de débit
    return None


def enrich_github(tools: list[dict]) -> None:
    import time
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    cache = {k: v for k, v in cache.items() if not v.get("message")}  # purge des erreurs proxy
    todo = sorted({t["repo"] for t in tools if t["repo"] and t["repo"] not in cache})
    print(f"GitHub : {len(todo)} repos à interroger ({len(cache)} en cache)")
    for i in range(0, len(todo), 8):
        batch = todo[i:i + 8]
        found = gh_search_batch(batch)
        if found is None:
            continue
        for repo in batch:
            d = found.get(repo.lower())
            cache[repo] = ({"missing": True} if d is None else
                           {"full_name": d["full_name"], "stars": d.get("stargazers_count"),
                            "pushed_at": (d.get("pushed_at") or "")[:10], "archived": d.get("archived")})
        time.sleep(2.2)
    CACHE.write_text(json.dumps(cache, indent=0))
    for t in tools:
        m = cache.get(t["repo"] or "")
        if not m:
            continue
        if m.get("missing"):
            t["verified"] = False
            t["notes"] = ((t["notes"] + " · ") if t["notes"] else "") + "Repo introuvable sur GitHub (supprimé ou renommé)."
            continue
        t["repo"] = m["full_name"]
        if host(t["url"]) == "github.com":
            t["url"] = f"https://github.com/{m['full_name']}"
        t["stars"], t["last_commit"], t["archived"] = m["stars"], m["pushed_at"] or None, m["archived"]
        t["verified"] = True


def check_refs(tools: list[dict], refs_dir: Path) -> None:
    corpus = " ".join(p.read_text(errors="ignore").lower() for p in refs_dir.glob("*") if p.is_file())
    hosts = set(re.findall(r"https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", corpus))
    confirmed = 0
    for t in tools:
        if t["verified"]:
            continue
        h = host(t["url"])
        if h in hosts or norm_url(t["url"]) in corpus:
            t["verified"] = True
            confirmed += 1
    print(f"Références : {confirmed} URL non vérifiées confirmées par les listes de référence")


def apply_corrections(tools: list[dict]) -> list[dict]:
    """Applique raw/corrections.json (vérification manuelle) : mise à jour ou suppression par URL."""
    f = RAW / "corrections.json"
    if not f.exists():
        return tools
    by_url = {norm_url(c["match_url"]): c for c in json.loads(f.read_text(encoding="utf-8")) if c.get("match_url")}
    out, upd, dele = [], 0, 0
    for t in tools:
        c = by_url.get(norm_url(t["url"]))
        if not c:
            out.append(t)
            continue
        if c.get("action") == "delete":
            dele += 1
            continue
        for k in ("url", "description", "install"):
            if k in c and (c[k] or k == "install"):
                t[k] = c[k]
        if "verified" in c:
            t["verified"] = bool(c["verified"])
        m = GH_RE.match(t["url"] or "")
        if m:
            t["repo"] = f"{m.group(1)}/{m.group(2)}"
        upd += 1
        out.append(t)
    print(f"Corrections : {upd} mises à jour, {dele} suppressions")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", default=str(Path.home() / "refs"))
    ap.add_argument("--no-github", action="store_true")
    a = ap.parse_args()
    items = load_raw()
    tools = merge(items)
    print(f"{len(items)} entrées brutes → {len(tools)} outils uniques")
    if not a.no_github:
        enrich_github(tools)
    if Path(a.refs).is_dir():
        check_refs(tools, Path(a.refs))
    tools = apply_corrections(tools)
    tools.sort(key=lambda t: (-t["ctf_relevance"], t["category"], t["name"].lower()))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(tools, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("Par catégorie :", dict(Counter(t["category"] for t in tools).most_common()))
    print("Non vérifiés :", sum(not t["verified"] for t in tools), "| archivés :", sum(bool(t["archived"]) for t in tools))
    print("Écrit :", OUT, date.today())


if __name__ == "__main__":
    main()
