# Trophäen

**Live:** https://yuta7124.github.io/Trophaeen/

App mit zwei Bereichen, läuft am PC und am Handy und lässt sich dort als App installieren:

- **Bibliothek** (Start, `#bibliothek`): deine Spiele als Hüllen im Holzregal, mit eigenen Regalen, Wunschliste, Test-Wertungen und Angeboten. Antippen zieht die Hülle heraus, sie klappt auf und zeigt die Details. Gleiche Daten wie die Spiele-App in Alans-Turnier (`spiele/`), beide bleiben synchron.
- **Trophäen** (`#trophaeen` oder `#<liste>`): Checkliste je Spiel mit Notizen, Info-Fenster (Anleitung, Warnungen, Link zur YouTube-Suche). Steht das Spiel in der Bibliothek, zeigt seine Hülle den Fortschritt und führt direkt zur Liste.

- **Anmeldung:** E-Mail und Passwort, dasselbe Konto wie in der Spiele-App.
- **Daten:** Firebase-Projekt `alans-turnier-dc34c` (Zugangsdaten in `config.js`): `spiele/{uid}/games`, `spiele/{uid}/regale`, `spiele/{uid}/trophaeen/{liste}_{trophäe}`, nur für das eigene Konto lesbar. Die Regeln stehen im Repo Alans-Turnier in `firestore.rules`.
- **Neue Trophäenliste:** eine JSON-Datei im Aufbau von `gta6.json` anlegen und in `LISTS` in `index.html` eintragen (mit den Namen, unter denen das Spiel in der Bibliothek stehen kann). Ab zwei Listen erscheint oben eine Auswahl.
