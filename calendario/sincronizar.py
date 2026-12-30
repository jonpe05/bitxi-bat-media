"""Bring publicaciones.csv in line with Metricool. Run daily by a Claude scheduled task.

Usage: python3 calendario/sincronizar.py HASTA respuesta1.json [respuesta2.json ...]
HASTA (AAAA-MM-DD) is the last day the Metricool answers cover, counting from now.
Only future rows change. Stories are compared, never edited.
"""
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
FIELDS = ["fecha", "hora", "titulo", "tipo", "redes", "video"]
NETS = {"instagram": "Instagram", "tiktok": "TikTok", "youtube": "YouTube"}
MAX_REMOVED = 6     # more than this looks like an incomplete answer, not a change


def rows(name):
    with open(HERE / name, encoding="utf-8-sig", newline="") as f:
        return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)
                if any(r.values())]


def when(r):
    return f"{r['fecha']}T{r['hora']}"


def label(r):
    return f"{r['fecha']} {r['hora']} {r['titulo']} ({r.get('redes', 'historia')})"


def load(paths):
    posts = {}
    for path in paths:
        data = json.loads(Path(path).read_text(encoding="utf-8")).get("data")
        if not isinstance(data, list):
            raise SystemExit(f"ERROR: {path} no es una respuesta de Metricool")
        for p in data:
            if p["publicationDate"]["timezone"] != "Europe/Madrid":
                raise SystemExit("ERROR: pide las fechas con timezone Europe/Madrid")
            posts[p["id"]] = p
    return posts.values()


def main(until, paths):
    now = os.environ.get("AHORA") or datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%dT%H:%M")
    end = until + "T23:59"
    inside = lambda t: now < t <= end
    old = rows("publicaciones.csv")
    fresh, stories, warnings = [], [], []

    for p in load(paths):
        at = p["publicationDate"]["dateTime"][:16]
        if not inside(at):
            continue
        ig, yt, tk = (p.get(k) or {} for k in ("instagramData", "youtubeData", "tiktokData"))
        nets = [NETS.get(x["network"], x["network"]) for x in p["providers"]]
        nets.sort(key=lambda n: list(NETS.values()).index(n) if n in NETS.values() else 9)
        title = " ".join((tk.get("title") or yt.get("title") or "").split())
        if p.get("draft") or not p.get("autoPublish"):
            warnings.append(f"No saldrá sola (borrador o sin publicación automática): {at} {title}")
            continue
        if ig.get("type") == "STORY":
            stories.append(at)
            continue
        kind = ("Reel" if "Instagram" in nets or "TikTok" in nets
                else "Vídeo largo" if yt.get("type") == "video" else "Short")
        row = dict(zip(FIELDS, [at[:10], at[11:], title, kind, " + ".join(nets),
                                (p.get("media") or [""])[0]]))
        # Titles in the list may have been polished by hand: keep them for the same video.
        same = [o for o in old if o.get("video") and o["video"] == row["video"]]
        if same:
            row["titulo"] = same[0]["titulo"]
        if not row["titulo"]:
            row["titulo"] = " ".join((p.get("text") or "Sin título").split())[:60]
        fresh.append(row)

    current = [o for o in old if inside(when(o))]
    if current and not fresh:
        raise SystemExit("ERROR: Metricool no devuelve ninguna publicación. No se cambia nada.")
    key = lambda r: tuple(r.get(k, "") for k in FIELDS)
    before, after = {key(r) for r in current}, {key(r) for r in fresh}
    added = [r for r in fresh if key(r) not in before]
    removed = [r for r in current if key(r) not in after]
    lost = len(current) - len(fresh)
    if lost > MAX_REMOVED and os.environ.get("FORZAR") != "si":
        raise SystemExit(f"ERROR: faltarían {lost} publicaciones. No se cambia nada: revisar con Jon.")

    listed = {when(h) for h in rows("historias.csv")
              if h.get("modo", "").lower() == "auto" and inside(when(h))}
    warnings += [f"Historia en Metricool que no está en historias.csv: {t}" for t in sorted(set(stories) - listed)]
    warnings += [f"Historia «auto» que no está en Metricool: {t}" for t in sorted(listed - set(stories))]

    if added or removed:
        new = sorted([o for o in old if not inside(when(o))] + fresh, key=lambda r: (when(r), r["redes"]))
        with open(HERE / "publicaciones.csv", "w", encoding="utf-8", newline="") as f:
            out = csv.DictWriter(f, FIELDS, extrasaction="ignore", lineterminator="\n")
            out.writeheader()
            out.writerows(new)
    print(f"{len(fresh)} publicaciones y {len(stories)} historias en Metricool hasta {until}")
    print("CAMBIOS" if added or removed else "SIN CAMBIOS")
    for r in removed:
        print("- " + label(r))
    for r in added:
        print("+ " + label(r))
    for w in warnings:
        print("AVISO: " + w)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2:])
