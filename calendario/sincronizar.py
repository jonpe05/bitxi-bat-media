"""Bring publicaciones.csv in line with Metricool and Buffer. Run daily by a Claude scheduled task.

Usage: python3 calendario/sincronizar.py HASTA respuesta1.json [respuesta2.json ...]
HASTA (AAAA-MM-DD) is the last day the answers cover, counting from now.
Pass the answers of both apps, in any order: Metricool getScheduledPosts and Buffer
list_posts (status scheduled). Without one of them nothing changes.
A video that is in both apps at the same time, on different networks, is one row.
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


def flat(text):
    return " ".join((text or "").split())


def load(paths):
    """Return the Metricool posts and the Buffer posts found in the files."""
    metricool, buffer = {}, {}
    seen = set()
    for path in paths:
        data, _ = json.JSONDecoder().raw_decode(Path(path).read_text(encoding="utf-8").lstrip())
        if isinstance(data, list):      # Buffer adds its rate limit as a second item
            data = next((d for d in data if isinstance(d, dict) and "edges" in d), {})
        if isinstance(data.get("data"), list):
            seen.add("Metricool")
            for p in data["data"]:
                if p["publicationDate"]["timezone"] != "Europe/Madrid":
                    raise SystemExit("ERROR: pide las fechas con timezone Europe/Madrid")
                metricool[p["id"]] = p
        elif isinstance(data.get("edges"), list):
            seen.add("Buffer")
            if data.get("pageInfo", {}).get("hasNextPage"):
                raise SystemExit("ERROR: la respuesta de Buffer no está completa: pide más por página")
            for e in data["edges"]:
                buffer[e["node"]["id"]] = e["node"]
        else:
            raise SystemExit(f"ERROR: {path} no es una respuesta de Metricool ni de Buffer")
    for app in ("Metricool", "Buffer"):
        if app not in seen:
            raise SystemExit(f"ERROR: falta la respuesta de {app}. No se cambia nada.")
    return list(metricool.values()), list(buffer.values())


def main(until, paths):
    now = os.environ.get("AHORA") or datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%dT%H:%M")
    end = until + "T23:59"
    inside = lambda t: now < t <= end
    old = rows("publicaciones.csv")
    stories, warnings, drafts = [], [], []
    slots = {}      # (time, text) -> one row of the list, whatever app each network is in

    def slot(at, text):
        return slots.setdefault((at, flat(text)), {"nets": set(), "title": "", "video": "", "long": False})

    metricool, buffer = load(paths)
    for p in metricool:
        at = p["publicationDate"]["dateTime"][:16]
        if not inside(at):
            continue
        ig, yt, tk = (p.get(k) or {} for k in ("instagramData", "youtubeData", "tiktokData"))
        nets = {NETS.get(x["network"], x["network"]) for x in p["providers"]}
        title = flat(tk.get("title") or yt.get("title"))
        video = (p.get("media") or [""])[0]
        if p.get("draft") or not p.get("autoPublish"):
            drafts.append((at, flat(p.get("text")), nets, title, video))
            continue
        if ig.get("type") == "STORY":
            stories.append(at)
            continue
        s = slot(at, p.get("text"))
        s["nets"] |= nets
        s["title"], s["video"] = title or s["title"], video or s["video"]
        s["long"] = s["long"] or yt.get("type") == "video"

    moved = []      # what Buffer publishes: (time, text, network)
    for p in buffer:
        if p.get("status") != "scheduled" or not p.get("dueAt"):
            continue
        at = (datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00"))
              .astimezone(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%dT%H:%M"))
        if not inside(at):
            continue
        net = NETS.get(p["channelService"], p["channelService"])
        asset = (p.get("assets") or [{}])[0]
        if net == "Instagram" and asset.get("type") == "image":
            stories.append(at)
            continue
        text = flat(p.get("text"))
        s = slot(at, text)
        if net in s["nets"]:
            warnings.append(f"DUPLICADA: activa dos veces en {net}: {at} {s['title'] or text[:60]}")
        s["nets"].add(net)
        s["source"] = asset.get("source", "")
        moved.append((at, text, net))

    # A Metricool draft is fine when Buffer publishes it; otherwise nobody will.
    for at, text, nets, title, video in drafts:
        missing = [n for n in NETS.values() if n in nets and (at, text, n) not in moved]
        if missing:
            warnings.append("No saldrá sola (borrador o sin publicación automática) en "
                            f"{' + '.join(missing)}: {at} {title}")
        s = slots.get((at, text))
        if s:
            s["title"], s["video"] = s["title"] or title, s["video"] or video

    fresh = []
    for (at, text), s in slots.items():
        nets = sorted(s["nets"], key=lambda n: list(NETS.values()).index(n) if n in NETS.values() else 9)
        # Buffer gives neither the title nor the original link: take them from the list.
        if not s["video"]:
            same = [o for o in old if when(o) == at and set(o["redes"].split(" + ")) & s["nets"]]
            if same:
                s["title"], s["video"] = same[0]["titulo"], same[0].get("video", "")
        video = s["video"] or s.get("source", "")
        kind = ("Reel" if s["nets"] & {"Instagram", "TikTok"} else "Vídeo largo" if s["long"] else "Short")
        # Titles in the list may have been polished by hand: keep them for the same video.
        same = [o for o in old if o.get("video") and o["video"] == video]
        title = (same[0]["titulo"] if same else s["title"]) or text[:60] or "Sin título"
        fresh.append(dict(zip(FIELDS, [at[:10], at[11:], title, kind, " + ".join(nets), video])))

    current = [o for o in old if inside(when(o))]
    if current and not fresh:
        raise SystemExit("ERROR: Metricool y Buffer no devuelven ninguna publicación. No se cambia nada.")
    key = lambda r: tuple(r.get(k, "") for k in FIELDS)
    before, after = {key(r) for r in current}, {key(r) for r in fresh}
    added = [r for r in fresh if key(r) not in before]
    removed = [r for r in current if key(r) not in after]
    lost = len(current) - len(fresh)
    if lost > MAX_REMOVED and os.environ.get("FORZAR") != "si":
        raise SystemExit(f"ERROR: faltarían {lost} publicaciones. No se cambia nada: revisar con Jon.")

    listed = {when(h) for h in rows("historias.csv")
              if h.get("modo", "").lower() == "auto" and inside(when(h))}
    warnings += [f"Historia programada que no está en historias.csv: {t}" for t in sorted(set(stories) - listed)]
    warnings += [f"Historia «auto» que no está programada: {t}" for t in sorted(listed - set(stories))]

    if added or removed:
        new = sorted([o for o in old if not inside(when(o))] + fresh, key=lambda r: (when(r), r["redes"]))
        with open(HERE / "publicaciones.csv", "w", encoding="utf-8", newline="") as f:
            out = csv.DictWriter(f, FIELDS, extrasaction="ignore", lineterminator="\n")
            out.writeheader()
            out.writerows(new)
    print(f"{len(fresh)} publicaciones y {len(stories)} historias programadas hasta {until}, "
          f"{len(moved)} envíos por Buffer")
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
