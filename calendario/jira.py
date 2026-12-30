"""Copy the upcoming rows of publicaciones.csv and historias.csv to one Jira task.

The task's description is overwritten each time. The lists in this folder are the source.
Needs JIRA_EMAIL and JIRA_TOKEN (scopes read:jira-work and write:jira-work).
Use --dry-run to print the description without sending it.
"""
import base64
import csv
import io
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
ISSUE = "BIT-1"
CLOUD = "dc009666-10e9-430d-acdd-273cd283177a"
URL = f"https://api.atlassian.com/ex/jira/{CLOUD}/rest/api/3/issue/{ISSUE}"
NOTE = ("Copia automática de las listas de GitHub (jonpe05/bitxi-bat-media, carpeta calendario). "
        "No editar a mano: se sobrescribe con cada cambio de las listas.")
LISTS = {"publicaciones.csv": ["fecha", "hora", "titulo", "tipo", "redes", "video"],
         "historias.csv": ["fecha", "hora", "titulo", "archivo", "modo"]}
MAX_CHARS = 30000   # Jira allows 32,767 in a description


def upcoming(name, fields, today):
    with open(HERE / name, encoding="utf-8-sig", newline="") as f:
        rows = [{k: " ".join((r.get(k) or "").split()) for k in fields} for r in csv.DictReader(f)]
    return sorted((r for r in rows if r["fecha"] >= today), key=lambda r: (r["fecha"], r["hora"]))


def as_csv(rows, fields):
    out = io.StringIO()
    writer = csv.DictWriter(out, fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().rstrip("\n")


def texts(today):
    lists = {name: upcoming(name, fields, today) for name, fields in LISTS.items()}
    dropped = 0
    while True:
        result = {name: as_csv(rows, LISTS[name]) for name, rows in lists.items()}
        if sum(map(len, result.values())) <= MAX_CHARS:
            break
        # Too long for Jira: leave out the row that is furthest away.
        last = max((n for n in lists if lists[n]), key=lambda n: lists[n][-1]["fecha"])
        lists[last].pop()
        dropped += 1
    if dropped:
        print(f"AVISO: no caben {dropped} filas, las más lejanas")
    print(", ".join(f"{name}: {len(rows)} filas" for name, rows in lists.items()))
    return result


def document(result):
    blocks = [{"type": "paragraph", "content": [{"type": "text", "text": NOTE}]}]
    for name, text in result.items():
        blocks.append({"type": "heading", "attrs": {"level": 3}, "content": [{"type": "text", "text": name}]})
        blocks.append({"type": "codeBlock", "attrs": {}, "content": [{"type": "text", "text": text}]})
    return {"type": "doc", "version": 1, "content": blocks}


def main():
    today = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d")
    result = texts(today)
    if "--dry-run" in sys.argv:
        print("\n\n".join(result.values()))
        return
    email, token = (os.environ.get(k, "").strip() for k in ("JIRA_EMAIL", "JIRA_TOKEN"))
    if not email or not token:
        raise SystemExit("ERROR: faltan los secretos JIRA_EMAIL o JIRA_TOKEN")
    auth = base64.b64encode(f"{email}:{token}".encode()).decode()
    body = json.dumps({"fields": {"description": document(result)}}).encode()
    request = urllib.request.Request(URL, data=body, method="PUT", headers={
        "Authorization": f"Basic {auth}", "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"{ISSUE} actualizada ({response.status})")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ERROR: Jira responde {e.code}: {e.read().decode(errors='replace')[:300]}")


if __name__ == "__main__":
    main()
