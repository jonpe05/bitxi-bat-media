"""Build bitxi-bat.ics from publicaciones.csv and historias.csv."""
import csv
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
TZ = ZoneInfo("Europe/Madrid")
CHECK_DELAY = 5            # minutes after each post
STORY_LEAD = 15            # minutes of notice before each story
MORNING, EVENING = "08:45", "21:00"
RAW = "https://raw.githubusercontent.com/jonpe05/bitxi-bat-media/main/"


def read(name, required):
    with open(HERE / name, encoding="utf-8-sig", newline="") as f:
        for n, row in enumerate(csv.DictReader(f), start=2):
            row = {k: (v or "").strip() for k, v in row.items() if k}
            if not any(row.values()):
                continue
            missing = [k for k in required if not row.get(k)]
            if missing:
                raise SystemExit(f"{name}, fila {n}: falta {', '.join(missing)}")
            try:
                row["at"] = local(row["fecha"], row["hora"])
            except ValueError:
                raise SystemExit(f"{name}, fila {n}: fecha AAAA-MM-DD y hora HH:MM")
            yield row


def local(day, hour):
    return datetime.strptime(f"{day} {hour}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)


def esc(text):
    return (text.replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def fold(line):
    """Fold at 75 bytes without splitting a character (RFC 5545)."""
    out, size = "", 0
    for ch in line:
        b = len(ch.encode())
        if size + b > 73:
            out, size = out + "\r\n ", 1
        out, size = out + ch, size + b
    return out


def event(uid, start, title, notes="", lead=0):
    utc = lambda d: d.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return ["BEGIN:VEVENT", f"UID:{uid}@bitxibat", f"DTSTAMP:{utc(start)}",
            f"DTSTART:{utc(start)}", f"DTEND:{utc(start + timedelta(minutes=10))}",
            f"SUMMARY:{esc(title)}", f"DESCRIPTION:{esc(notes)}", "TRANSP:TRANSPARENT",
            "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(title)}",
            f"TRIGGER:-PT{lead}M" if lead else "TRIGGER:PT0S", "END:VALARM", "END:VEVENT"]


def build():
    days, lines, seen = defaultdict(list), [], defaultdict(int)

    def add(kind, at, title, notes="", lead=0):
        base = f"{kind}-{at:%Y%m%d-%H%M}"
        seen[base] += 1
        suffix = f"-{seen[base]}" if seen[base] > 1 else ""
        lines.extend(event(base + suffix, at, title, notes, lead))

    for p in read("publicaciones.csv", ["fecha", "hora", "titulo", "redes"]):
        kind = p.get("tipo") or "Publicación"
        days[p["at"].date()].append((p["at"], f"{p['hora']} {p['titulo']}",
                                     f"{p['hora']} {kind}: {p['titulo']} ({p['redes']})", p.get("video")))
        add("post", p["at"] + timedelta(minutes=CHECK_DELAY),
            f"✅ ¿Se ha subido? {p['titulo']}", f"{kind} de las {p['hora']} en {p['redes']}.")

    for h in read("historias.csv", ["fecha", "hora", "titulo"]):
        auto = h.get("modo", "").lower() == "auto"
        image = h.get("boceto") or h.get("archivo")
        days[h["at"].date()].append(
            (h["at"], f"{h['hora']} Historia: {h['titulo']}",
             f"{h['hora']} Historia{' (sale sola)' if auto else ' A MANO'}: {h['titulo']}",
             RAW + image if image else ""))
        add("story", h["at"], ("✅ Historia programada, sale sola: " if auto else "📲 SUBE LA HISTORIA: ") + h["titulo"],
            "\n".join(x for x in (h.get("archivo"), h.get("nota")) if x), STORY_LEAD)

    for day, items in days.items():
        items.sort(key=lambda i: i[0])
        text = "\n".join(i[2] for i in items)
        links = "\n\n".join("\n".join(x for x in i[2:] if x) for i in items)
        add("today", local(str(day), MORNING), f"☀️ Bitxi Bat hoy: {len(items)} por salir", text)
        add("review", local(str(day - timedelta(days=1)), EVENING),
            f"🔎 Revisa lo de mañana ({len(items)}): " + " · ".join(i[1] for i in items), links)

    head = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Bitxi Bat//Calendario//ES",
            "CALSCALE:GREGORIAN", "X-WR-CALNAME:Bitxi Bat", "X-WR-TIMEZONE:Europe/Madrid",
            "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H"]
    body = "\r\n".join(map(fold, head + lines + ["END:VCALENDAR"])) + "\r\n"
    (HERE / "bitxi-bat.ics").write_bytes(body.encode())
    print(f"{body.count('BEGIN:VEVENT')} avisos en bitxi-bat.ics")


if __name__ == "__main__":
    build()
