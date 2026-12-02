"""Serveur MCP « grok » : recherche sur X (Twitter) et sur le web via l'API xAI (Grok).

Utile en OSINT parce que X n'est presque plus lisible sans compte : Grok interroge X côté serveur
et renvoie les posts trouvés avec leurs liens. Nécessite une clé API xAI (payante, console.x.ai),
dans la variable XAI_API_KEY. Modèle réglable avec XAI_MODEL.

Lancement : uv run --with mcp --with httpx python mcp-server/grok_x.py
"""
from __future__ import annotations

import os

import httpx

try:  # SDK MCP 2.x
    from mcp.server.mcpserver import MCPServer as FastMCP
except ImportError:  # SDK MCP 1.x
    from mcp.server.fastmcp import FastMCP

API = "https://api.x.ai/v1/responses"
MODEL = os.environ.get("XAI_MODEL", "grok-4.7")
mcp = FastMCP("grok")


def _call(prompt: str, tool: dict) -> dict:
    key = os.environ.get("XAI_API_KEY", "")
    if not key:
        return {"error": "XAI_API_KEY absente : ajoute-la dans le fichier de secrets sur le SSD (voir README)."}
    body = {"model": MODEL, "input": [{"role": "user", "content": prompt}], "tools": [tool], "store": False}
    try:
        r = httpx.post(API, json=body, headers={"Authorization": f"Bearer {key}"}, timeout=180)
        r.raise_for_status()
        d = r.json()
    except Exception as e:  # noqa: BLE001
        return {"error": f"appel xAI échoué : {e}"}
    text, cites = [], set()
    for item in d.get("output", []):
        for c in item.get("content", []) or []:
            if c.get("type") in ("output_text", "text"):
                text.append(c.get("text", ""))
                for a in c.get("annotations", []) or []:
                    if a.get("url"):
                        cites.add(a["url"])
    for u in d.get("citations", []) or []:
        cites.add(u if isinstance(u, str) else u.get("url", ""))
    return {"answer": "\n".join(t for t in text if t), "sources": sorted(c for c in cites if c)}


@mcp.tool()
def x_search(question: str, handles: list[str] | None = None, from_date: str = "", to_date: str = "",
             with_media: bool = False) -> dict:
    """Cherche sur X (Twitter) : posts, profils, fils. Formule une question précise
    (ex. « posts de @pseudo qui mentionnent une gare entre mars et mai 2024, avec les liens »).
    handles : limiter à ces comptes (sans @). from_date / to_date : AAAA-MM-JJ.
    with_media : analyser aussi images et vidéos des posts.
    Renvoie la réponse de Grok et les URL des posts : vérifie toujours les posts eux-mêmes."""
    tool: dict = {"type": "x_search"}
    if handles:
        tool["allowed_x_handles"] = [h.lstrip("@") for h in handles][:10]
    if from_date:
        tool["from_date"] = from_date
    if to_date:
        tool["to_date"] = to_date
    if with_media:
        tool["enable_image_understanding"] = True
        tool["enable_video_understanding"] = True
    return _call(question + "\nDonne les URL exactes des posts et profils trouvés.", tool)


@mcp.tool()
def grok_web_search(question: str, allowed_domains: list[str] | None = None) -> dict:
    """Recherche web par Grok (second avis, autre index que Google). allowed_domains : limiter à ces sites."""
    tool: dict = {"type": "web_search"}
    if allowed_domains:
        tool["allowed_domains"] = allowed_domains[:5]
    return _call(question + "\nCite les URL des sources.", tool)


if __name__ == "__main__":
    mcp.run()
