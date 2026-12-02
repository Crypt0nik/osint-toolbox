"""Serveur MCP « media » : recherche inversée d'images (SerpApi) et analyse vidéo/audio (Gemini).

- reverse_image : Google Lens (+ Yandex et Bing si l'image a une URL publique) en un appel.
  Clé : SERPAPI_API_KEY (offre gratuite 250 recherches/mois).
- video_ask : pose une question sur une vidéo locale ou une URL YouTube (image + son, horodatage).
  Clé : GEMINI_API_KEY (Google AI Studio). Modèle : GEMINI_MODEL.

Lancement : uv run --with mcp --with httpx python mcp-server/media.py
"""
from __future__ import annotations

import mimetypes
import os
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

try:  # SDK MCP 2.x
    from mcp.server.mcpserver import MCPServer as FastMCP
except ImportError:  # SDK MCP 1.x
    from mcp.server.fastmcp import FastMCP

mcp = FastMCP("media")
SERP = "https://serpapi.com"
GEM = "https://generativelanguage.googleapis.com"


def _shrink(path: Path) -> Path:
    """SerpApi refuse les images > 500 Ko : on réduit (sans toucher à l'original)."""
    if path.stat().st_size <= 480_000:
        return path
    out = Path(tempfile.mkstemp(suffix=".jpg")[1])
    for size, q in ((1600, 85), (1200, 80), (900, 75)):
        subprocess.run(["magick", str(path), "-resize", f"{size}x{size}>", "-quality", str(q), str(out)],
                       check=False, capture_output=True)
        if out.exists() and 0 < out.stat().st_size <= 480_000:
            return out
    return out


def _public_url(path: Path) -> str:
    """Hébergement temporaire (1 h) pour les moteurs qui exigent une URL. Images de CTF uniquement."""
    with path.open("rb") as f:
        r = httpx.post("https://litterbox.catbox.moe/resources/internals/api.php",
                       data={"reqtype": "fileupload", "time": "1h"}, files={"fileToUpload": f}, timeout=60)
    r.raise_for_status()
    return r.text.strip()


def _serp(params: dict) -> dict:
    params = {**params, "api_key": os.environ.get("SERPAPI_API_KEY", "")}
    r = httpx.get(f"{SERP}/search.json", params=params, timeout=90)
    return r.json()


def _trim(items, keys, n):
    return [{k: it.get(k) for k in keys if it.get(k)} for it in (items or [])[:n]]


@mcp.tool()
def reverse_image(image_path: str = "", image_url: str = "", engines: list[str] | None = None,
                  allow_public_upload: bool = False, max_results: int = 12) -> dict:
    """Recherche inversée d'une image sur plusieurs moteurs EN PARALLÈLE (SerpApi).

    image_path : fichier local (idéalement un recadrage sur l'élément discriminant).
    image_url : URL publique de l'image si elle en a une (ex. image hébergée par le CTF).
    engines : parmi "lens", "yandex", "bing" (défaut : les trois).
    allow_public_upload : pour Yandex/Bing sans URL, autorise l'hébergement temporaire (1 h) de l'image
        sur litterbox.catbox.moe. À n'utiliser que pour des images fournies par le CTF.
    Renvoie, par moteur, les correspondances (titre, lien, source) à ouvrir et vérifier.
    """
    if not os.environ.get("SERPAPI_API_KEY"):
        return {"error": "SERPAPI_API_KEY absente : ajoute-la dans $OSINT_HOME/secrets.env (serpapi.com, offre gratuite)."}
    engines = engines or ["lens", "yandex", "bing"]
    path = Path(image_path) if image_path else None
    if path and not path.exists():
        return {"error": f"fichier introuvable : {image_path}"}
    small = _shrink(path) if path else None
    url = image_url
    notes = []
    if not url and small and any(e in engines for e in ("yandex", "bing")):
        if allow_public_upload:
            try:
                url = _public_url(small)
                notes.append(f"image hébergée 1 h : {url}")
            except Exception as e:  # noqa: BLE001
                notes.append(f"hébergement temporaire impossible ({e}) : Yandex et Bing ignorés")
        else:
            notes.append("Yandex et Bing ignorés : pas d'URL publique (relancer avec allow_public_upload=true si c'est une image du CTF)")

    def lens():
        p = {"engine": "google_lens", "type": "all", "hl": "fr"}
        if url:
            p["url"] = url
        else:
            with small.open("rb") as f:
                up = httpx.post(f"{SERP}/image", files={"image": f},
                                data={"api_key": os.environ["SERPAPI_API_KEY"]}, timeout=60).json()
            if "image_id" not in up:
                return {"error": up}
            p["image_id"] = up["image_id"]
        d = _serp(p)
        return {"visual_matches": _trim(d.get("visual_matches"), ("title", "link", "source"), max_results),
                "exact_matches": _trim(d.get("exact_matches"), ("title", "link", "source"), max_results),
                "texte_reconnu": d.get("text_results") or d.get("ocr") or None,
                "error": d.get("error")}

    def yandex():
        d = _serp({"engine": "yandex_images", "url": url})
        return {"results": _trim(d.get("images_results"), ("title", "link", "source", "snippet"), max_results),
                "error": d.get("error")}

    def bing():
        d = _serp({"engine": "bing_reverse_image", "image_url": url})
        return {"pages_with_this_image": _trim(d.get("pages_with_this_image"), ("title", "link", "source"), max_results),
                "related_content": _trim(d.get("related_content"), ("title", "link", "source"), max_results),
                "error": d.get("error")}

    jobs = {"lens": lens}
    if url:
        jobs.update({"yandex": yandex, "bing": bing})
    jobs = {k: v for k, v in jobs.items() if k in engines}
    out: dict = {"notes": notes}
    with ThreadPoolExecutor(len(jobs) or 1) as ex:
        futs = {k: ex.submit(f) for k, f in jobs.items()}
        for k, fu in futs.items():
            try:
                out[k] = fu.result()
            except Exception as e:  # noqa: BLE001
                out[k] = {"error": str(e)}
    return out


def _gem_upload(path: Path, key: str) -> dict:
    mime = mimetypes.guess_type(path.name)[0] or "video/mp4"
    size = path.stat().st_size
    start = httpx.post(f"{GEM}/upload/v1beta/files", params={"key": key}, timeout=60,
                       headers={"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                                "X-Goog-Upload-Header-Content-Length": str(size),
                                "X-Goog-Upload-Header-Content-Type": mime},
                       json={"file": {"display_name": path.name}})
    start.raise_for_status()
    up_url = start.headers["x-goog-upload-url"]
    with path.open("rb") as f:
        r = httpx.post(up_url, content=f.read(), timeout=600,
                       headers={"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"})
    r.raise_for_status()
    info = r.json()["file"]
    for _ in range(120):
        if info.get("state") == "ACTIVE":
            break
        if info.get("state") == "FAILED":
            raise RuntimeError("traitement de la vidéo échoué côté Gemini")
        time.sleep(5)
        info = httpx.get(f"{GEM}/v1beta/{info['name']}", params={"key": key}, timeout=30).json()
    return {"file_uri": info["uri"], "mime_type": info.get("mimeType", mime)}


@mcp.tool()
def video_ask(question: str, video_path: str = "", youtube_url: str = "") -> dict:
    """Pose une question à Gemini sur une vidéo (image ET son) : lieux, panneaux, plaques, langue parlée,
    annonces, texte à l'écran, moment précis. Demande toujours les horodatages (mm:ss).
    video_path : fichier local (ex. téléchargé avec yt-dlp dans preuves/). youtube_url : vidéo YouTube publique.
    Aussi utilisable pour un fichier audio. La réponse est une piste : vérifie sur les images extraites."""
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        return {"error": "GEMINI_API_KEY absente : ajoute-la dans $OSINT_HOME/secrets.env (Google AI Studio)."}
    model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
    try:
        if youtube_url:
            part = {"file_data": {"file_uri": youtube_url}}
        elif video_path and Path(video_path).exists():
            part = {"file_data": _gem_upload(Path(video_path), key)}
        else:
            return {"error": "donne video_path (fichier existant) ou youtube_url"}
        prompt = (question + "\nRéponds en français. Pour chaque élément, donne l'horodatage (mm:ss) "
                  "et distingue ce qui est vu/entendu de ce qui est déduit.")
        r = httpx.post(f"{GEM}/v1beta/models/{model}:generateContent", params={"key": key}, timeout=600,
                       json={"contents": [{"parts": [part, {"text": prompt}]}]})
        d = r.json()
        if "error" in d:
            return {"error": d["error"].get("message", d["error"])}
        text = "".join(p.get("text", "") for c in d.get("candidates", []) for p in c.get("content", {}).get("parts", []))
        return {"model": model, "answer": text}
    except Exception as e:  # noqa: BLE001
        return {"error": f"Gemini : {e}"}


if __name__ == "__main__":
    mcp.run()
