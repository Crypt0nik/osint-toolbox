#!/usr/bin/env python3
"""Hook PostToolUse : ajoute chaque action (commande, recherche web, page lue, appel MCP)
au journal du challenge en cours (ctf/.current → <dossier>/journal.md), horodatée.
Silencieux s'il n'y a pas de challenge en cours. Ne bloque jamais Claude."""
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def first_line(x, n=160):
    if isinstance(x, dict):
        for k in ("stdout", "output", "result", "content", "text"):
            if x.get(k):
                return first_line(x[k], n)
        if x.get("stderr"):
            return "stderr: " + first_line(x["stderr"], n)
        x = json.dumps(x, ensure_ascii=False)
    if isinstance(x, list):
        x = " ".join(first_line(i, n) for i in x[:2])
    for line in str(x or "").splitlines():
        line = line.strip()
        if line:
            return (line[:n] + "…") if len(line) > n else line
    return "(vide)"


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    root = Path(data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or ".")
    cur = root / "ctf" / ".current"
    if not cur.exists():
        return
    folder = root / cur.read_text(encoding="utf-8").strip()
    journal = folder / "journal.md"
    if not journal.exists():
        return

    tool = data.get("tool_name", "?")
    inp = data.get("tool_input") or {}
    out = data.get("tool_response")
    if tool == "Bash":
        cmd = (inp.get("command") or "").replace("\n", " ⏎ ")
        if "journal.md" in cmd:
            return
        tag, what = "cmd", f"`{cmd[:220]}`"
    elif tool == "WebSearch":
        tag, what = "web", f"recherche « {inp.get('query', '')} »"
    elif tool == "WebFetch":
        tag, what = "web", f"lu {inp.get('url', '')}"
    elif tool.startswith("mcp__osint-toolbox__"):
        args = ", ".join(f"{k}={v}" for k, v in inp.items() if v not in ("", None))
        tag, what = "base", f"{tool.split('__')[-1]}({args})"
    elif tool in ("Task", "Agent"):
        who = inp.get("subagent_type") or "agent"
        tag, what = "agent", f"{who} : {inp.get('description', '')}"
    elif tool.startswith("mcp__playwright"):
        short = tool.split("__")[-1]
        if short not in ("browser_navigate", "browser_type", "browser_fill_form", "browser_file_upload", "browser_tabs"):
            return
        target = inp.get("url") or inp.get("text") or ""
        tag, what = "nav", f"{short.replace('browser_', '')} {str(target)[:140]}".strip()
    elif tool.startswith("mcp__perplexity") or tool.startswith("mcp__grok"):
        q = inp.get("query") or inp.get("question") or inp.get("messages") or ""
        tag, what = "ia", f"{tool.split('__')[-1]} « {str(q)[:140]} »"
    elif tool.startswith("mcp__"):
        short = tool.split("__")[-1]
        target = inp.get("url") or inp.get("query") or inp.get("text") or ""
        tag, what = "outil", f"{short} {str(target)[:120]}".strip()
    else:
        return
    line = f"- `{datetime.now():%H:%M:%S}` [{tag}] {what} → {first_line(out)}\n"
    with journal.open("a", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
