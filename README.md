# Trophäen

**Live:** https://yuta7124.github.io/Trophaeen/

App mit zwei Bereichen, läuft am PC und am Handy und lässt sich dort als App installieren:

- **Bibliothek** (Start, `#bibliothek`): deine Spiele als Hüllen im Holzregal, mit eigenen Regalen, Wunschliste, Test-Wertungen und Angeboten. Antippen zieht die Hülle heraus, sie klappt auf und zeigt die Details. Gleiche Daten wie die Spiele-App in Alans-Turnier (`spiele/`), beide bleiben synchron.
- **Trophäen** (`#trophaeen`): erst eine Übersicht mit allen Spielen, die eine Trophäenliste haben, darunter die Spiele „Noch ohne Liste“. Ein Tipp öffnet die Liste (`#<liste>`): Checkliste mit Notizen und Info-Fenster (Anleitung, Warnungen, Link zur YouTube-Suche). Steht das Spiel in der Bibliothek, zeigt seine Hülle den Fortschritt und führt direkt zur Liste.
- **Trophäen anfragen:** Im Spiel-Formular „Unter Trophäen anzeigen“ anhaken. Das Spiel erscheint dann in der Übersicht unter „Noch ohne Liste“, mit einem Text zum Kopieren für Claude, der die Liste online raussucht und als JSON hier einträgt. Gespeichert als `spiele/{uid}/trophaeen/_wunsch_<spiel>`.

- **Anmeldung:** E-Mail und Passwort, dasselbe Konto wie in der Spiele-App.
- **Daten:** Firebase-Projekt `alans-turnier-dc34c` (Zugangsdaten in `config.js`): `spiele/{uid}/games`, `spiele/{uid}/regale`, `spiele/{uid}/trophaeen/{liste}_{trophäe}`, nur für das eigene Konto lesbar. Die Regeln stehen im Repo Alans-Turnier in `firestore.rules`.
- **Listen:** GTA VI (`gta6.json`, PS5-Trophäen), Elden Ring (`elden.json`, Steam-Erfolge), Death Stranding 2 (`ds2.json`, Steam-Erfolge). Neue Listen kommen künftig immer als Steam-Erfolge.
- **Neue Trophäenliste:** eine JSON-Datei im Aufbau von `gta6.json` anlegen und in `LISTS` in `index.html` eintragen (mit den Namen, unter denen das Spiel in der Bibliothek stehen kann). Ab zwei Listen erscheint oben eine Auswahl.
