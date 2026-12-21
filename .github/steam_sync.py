"""Holt die freigeschalteten Steam-Erfolge von der öffentlichen Profilseite (kein API-Key nötig)
und schreibt sie als {t, games:{appid:{api_name:unlocktime}}}. Aufruf: steam_sync.py alt.json neu.json"""
import glob, json, os, re, sys, time, urllib.request

SID = os.environ["STEAM_ID"]

def parse(html, app):
    m = re.search(r'"queryData":"((?:[^"\\]|\\.)*)"', html)
    q = {json.dumps(x["queryKey"]): x["state"]["data"] for x in json.loads(json.loads('"' + m.group(1) + '"'))["queries"]}
    user = q.get(json.dumps(["achievements", app, "user_achievements", SID]))
    schema = q.get(json.dumps(["achievements", app, "schema_v2"]))
    if not user or not schema:
        return None  # Spiel nicht im Besitz oder Spieldetails privat
    key = {a["internal_key"]: a["api_name"] for g in schema["groups"] for a in g["achievements"]}
    out = {key[int(k)]: a["unlock_time"] for k, a in user["achievements"].items() if a.get("unlocked")}
    assert len(out) <= len(key)
    return out

old = json.load(open(sys.argv[1])).get("games", {}) if os.path.exists(sys.argv[1]) else {}
apps = set()
for f in glob.glob("*.json"):
    d = json.load(open(f, encoding="utf-8"))
    if isinstance(d, dict) and d.get("app"):
        apps.add(int(d["app"]))
games = {}
for app in sorted(apps):
    url = f"https://steamcommunity.com/profiles/{SID}/stats/{app}/achievements/?l=english"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Trophaeen-Abgleich)"})
        got = parse(urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace"), app)
    except Exception as e:
        got = None
        print(f"::warning::{app}: {e}")
    if got is None:
        got = old.get(str(app), {})  # alten Stand behalten statt Häkchen zu verlieren
    games[str(app)] = got
    print(app, len(got), "freigeschaltet")
    time.sleep(2)
json.dump({"t": int(time.time()), "games": games}, open(sys.argv[2], "w"), separators=(",", ":"))
