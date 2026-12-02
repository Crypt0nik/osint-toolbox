"""OSINT Toolbox — serveur MCP.

Expose la base d'outils (data/tools.json) et les fiches méthode (playbooks/*.md)
à un assistant IA (Claude Desktop, Claude Code, ou un client MCP local avec Ollama).

Lancement : uv run --with mcp python mcp-server/server.py
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path

try:  # SDK MCP 2.x
    from mcp.server.mcpserver import MCPServer as FastMCP
except ImportError:  # SDK MCP 1.x
    from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parent.parent
TOOLS_FILE = ROOT / "data" / "tools.json"
PLAYBOOKS_DIR = ROOT / "playbooks"

mcp = FastMCP("osint-toolbox")


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return s.lower()


def _load_tools() -> list[dict]:
    with TOOLS_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def _brief(t: dict) -> dict:
    keys = ("name", "url", "description", "category", "input_types", "kind",
            "pricing", "install", "ctf_relevance", "notes")
    return {k: t.get(k) for k in keys if t.get(k) not in (None, [], "")}


def _score(t: dict, terms: list[str]) -> int:
    hay = {
        "name": _norm(t.get("name", "")),
        "desc": _norm(t.get("description", "") + " " + (t.get("notes") or "")),
        "meta": _norm(" ".join([t.get("category", "")] + t.get("input_types", []))),
    }
    score = 0
    for term in terms:
        if term in hay["name"]:
            score += 5
        if term in hay["meta"]:
            score += 3
        if term in hay["desc"]:
            score += 2
    return score


def _rank(t: dict) -> float:
    """Utilité en CTF, avec un bonus pour les outils spécialisés (peu de types d'entrée)."""
    n = len(t.get("input_types", []))
    return t.get("ctf_relevance", 1) * 2 + (1.5 if n <= 2 else 0.5 if n <= 4 else -1)


@mcp.tool()
def search_tools(query: str = "", category: str = "", input_type: str = "",
                 kind: str = "", free_only: bool = False, limit: int = 20) -> list[dict]:
    """Cherche des outils OSINT dans la base de l'équipe.

    query: mots-clés libres (ex. "telegram", "plaque", "exif").
    category: filtre exact (voir list_categories).
    input_type: ce qu'on a en entrée (image, username, email, phone, domain, coordinates...).
    kind: cli | web | extension | library | dataset | guide | toolkit | training.
    free_only: ne garder que les outils gratuits.
    Résultats triés par pertinence puis par utilité en CTF.
    """
    terms = [w for w in _norm(query).split() if len(w) > 1]
    out = []
    for t in _load_tools():
        if category and t.get("category") != category:
            continue
        if input_type and input_type not in t.get("input_types", []) and "any" not in t.get("input_types", []):
            continue
        if kind and t.get("kind") != kind:
            continue
        if free_only and t.get("pricing") != "free":
            continue
        s = _score(t, terms) if terms else 1
        if s > 0:
            out.append((s, _rank(t), t))
    out.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [_brief(t) for _, _, t in out[:max(1, min(limit, 100))]]


@mcp.tool()
def tools_for_input(input_type: str, limit: int = 30) -> list[dict]:
    """Les meilleurs outils pour un type d'entrée (ce qu'on a au départ du challenge),
    triés par utilité en CTF. Ex: image, username, email, phone, person-name, domain, ip,
    url, coordinates, crypto-address, plate, aircraft, vessel, company, document."""
    return search_tools(input_type=input_type, limit=limit)


@mcp.tool()
def list_categories() -> dict:
    """Liste les catégories et types d'entrée disponibles, avec le nombre d'outils."""
    cats: dict[str, int] = {}
    inputs: dict[str, int] = {}
    for t in _load_tools():
        cats[t.get("category", "misc")] = cats.get(t.get("category", "misc"), 0) + 1
        for i in t.get("input_types", []):
            inputs[i] = inputs.get(i, 0) + 1
    return {"categories": cats, "input_types": inputs}


@mcp.tool()
def list_playbooks() -> list[str]:
    """Liste les fiches méthode disponibles (une par type d'entrée / situation)."""
    return sorted(p.stem for p in PLAYBOOKS_DIR.glob("*.md"))


@mcp.tool()
def get_playbook(name: str) -> str:
    """Renvoie une fiche méthode complète (procédure pas à pas, pivots, pièges).
    Utiliser list_playbooks pour les noms. À lire AVANT de proposer une démarche."""
    p = PLAYBOOKS_DIR / f"{Path(name).stem}.md"
    if not p.exists():
        return f"Fiche inconnue. Disponibles : {', '.join(list_playbooks())}"
    return p.read_text(encoding="utf-8")


PATTERNS_FILE = ROOT / "data" / "patterns.json"


def _load_patterns() -> list[dict]:
    if not PATTERNS_FILE.exists():
        return []
    with PATTERNS_FILE.open(encoding="utf-8") as f:
        return json.load(f)


@mcp.tool()
def search_patterns(query: str = "", input_type: str = "", category: str = "",
                    difficulty: str = "", limit: int = 8) -> list[dict]:
    """Cherche des challenges CTF OSINT déjà résolus (tirés de writeups publics) qui ressemblent
    au challenge en cours, pour réutiliser leur raisonnement.

    query: indices du challenge en mots-clés (ex. "photo gare panneau japonais", "adresse eth testnet").
    input_type: ce qu'on a (image, username, email, crypto-address...).
    category: geoint | people | social | technical | transport | crypto | documents | mixed.
    difficulty: easy | medium | hard.
    Renvoie titre, CTF, déclic, schéma de raisonnement, étapes, outils, pièges, format du flag, URL.
    """
    terms = [w for w in _norm(query).split() if len(w) > 2]
    out = []
    for p in _load_patterns():
        if input_type and input_type not in p.get("input_types", []):
            continue
        if category and p.get("category") != category:
            continue
        if difficulty and p.get("difficulty") != difficulty:
            continue
        hay = _norm(" ".join([p.get("title", ""), p.get("statement_summary", ""), p.get("key_insight", ""),
                              p.get("reasoning_pattern", ""), " ".join(p.get("tools", [])),
                              " ".join(p.get("solve_path", [])), " ".join(p.get("input_types", []))]))
        key = _norm(p.get("reasoning_pattern", "") + " " + p.get("key_insight", ""))
        s = sum(2 if w in key else 1 for w in terms if w in hay) if terms else 1
        if s > 0:
            out.append((s, p))
    out.sort(key=lambda x: x[0], reverse=True)
    keys = ("title", "ctf", "year", "difficulty", "category", "statement_summary", "key_insight",
            "reasoning_pattern", "solve_path", "tools", "traps", "flag_format", "url")
    return [{k: p.get(k) for k in keys} for _, p in out[:max(1, min(limit, 30))]]


@mcp.tool()
def list_reasoning_patterns() -> dict:
    """Les familles de raisonnement récurrentes des CTF OSINT (tirées de 265 writeups), avec leur fréquence
    et deux exemples de déclic. À passer en revue en début de challenge ou quand on est bloqué.
    Détail complet : get_playbook("01-raisonnements")."""
    fams_file = ROOT / "data" / "families.json"
    labels = json.loads(fams_file.read_text(encoding="utf-8")) if fams_file.exists() else {}
    agg: dict[str, dict] = {}
    for p in _load_patterns():
        for f in p.get("families", []):
            a = agg.setdefault(f, {"label": labels.get(f, {}).get("label", f), "count": 0, "examples": []})
            a["count"] += 1
            if len(a["examples"]) < 2 and p.get("difficulty") != "easy":
                a["examples"].append(f"{p.get('ctf')} {p.get('year')} « {p.get('title')} » : {p.get('key_insight')}")
    return dict(sorted(agg.items(), key=lambda kv: -kv[1]["count"]))


if __name__ == "__main__":
    mcp.run()
