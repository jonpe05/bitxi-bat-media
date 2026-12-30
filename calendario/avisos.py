"""Build a private calendar of due dates from Jira and save it to a secret gist.

The logs of this repository are public: never print a title, a count or the gist's id.
Needs JIRA_EMAIL, JIRA_TOKEN (scope read:jira-work), GIST_ID and GIST_TOKEN (gists: write).
"""
import base64
import json
import os
import re
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from generar import event, fold, local

PROJECTS = {"TS": "TFG", "HER": "Herrisare"}
CLOUD = "dc009666-10e9-430d-acdd-273cd283177a"
JIRA = f"https://api.atlassian.com/ex/jira/{CLOUD}/rest/api/3/search/jql"
BROWSE = "https://jpenaimh.atlassian.net/browse/"
FILE = "jarvis-avisos.ics"
MORNING, EVENING = "08:45", "21:00"
NAMES = ("JIRA_EMAIL", "JIRA_TOKEN", "GIST_ID", "GIST_TOKEN")


def send(service, url, body, authorization, method="POST"):
    request = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=method, headers={
        "Authorization": authorization, "Content-Type": "application/json", "Accept": "application/json",
        "User-Agent": "calendario"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ERROR: {service} responde {e.code}") from None
    except Exception as e:
        raise SystemExit(f"ERROR: {service}: {type(e).__name__}") from None


def tasks(email, token, today):
    auth = "Basic " + base64.b64encode(f"{email}:{token}".encode()).decode()
    body = {"jql": f"project in ({', '.join(PROJECTS)}) AND statusCategory != Done AND issuetype != Epic "
                   f"AND duedate >= \"{today}\" ORDER BY duedate ASC",
            "fields": ["summary", "duedate"], "maxResults": 100}
    found = []
    while True:
        page = send("Jira", JIRA, body, auth)
        found += page["issues"]
        if page.get("isLast", True) or not page.get("nextPageToken"):
            return found
        body["nextPageToken"] = page["nextPageToken"]


def build(issues):
    lines = []
    for issue in issues:
        key, fields = issue["key"], issue["fields"]
        name, title = PROJECTS[key.split("-")[0]], " ".join(fields["summary"].split())
        due = date.fromisoformat(fields["duedate"])
        lines += event(f"{key}-manana", local(str(due - timedelta(days=1)), EVENING),
                       f"🔔 {name} · Vence mañana: {title}", BROWSE + key)
        lines += event(f"{key}-hoy", local(str(due), MORNING), f"⏰ {name} · Vence hoy: {title}", BROWSE + key)
    head = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Jarvis//Avisos//ES", "CALSCALE:GREGORIAN",
            "X-WR-CALNAME:Jarvis", "X-WR-TIMEZONE:Europe/Madrid",
            "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H"]
    return "\r\n".join(map(fold, head + lines + ["END:VCALENDAR"])) + "\r\n"


def main():
    values = {k: os.environ.get(k, "").strip() for k in NAMES}
    missing = [k for k, v in values.items() if not v]
    if missing:
        print("Faltan secretos: " + ", ".join(missing) + ". No se hace nada.")
        return
    # The secret can hold the whole address of the gist: take the code out of it.
    gist = re.search(r"(?<![0-9a-f])[0-9a-f]{20,40}(?![0-9a-f])", values["GIST_ID"])
    if not gist:
        raise SystemExit("ERROR: GIST_ID no contiene el código del gist (32 letras y números)")
    address, token = "https://api.github.com/gists/" + gist.group(), "Bearer " + values["GIST_TOKEN"]
    # Titles are private: write only to a gist that says it is secret.
    if send("GitHub", address, None, token, "GET").get("public") is not False:
        raise SystemExit("ERROR: el gist es público. No se guarda nada: bórralo y crea uno secreto")
    today = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d")
    text = build(tasks(values["JIRA_EMAIL"], values["JIRA_TOKEN"], today))
    send("GitHub", address, {"files": {FILE: {"content": text}}}, token, "PATCH")
    print("Calendario actualizado")


if __name__ == "__main__":
    main()
