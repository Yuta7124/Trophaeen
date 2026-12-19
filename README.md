# Trophäen

**Live:** https://yuta7124.github.io/Trophaeen/

Trophäen-Checkliste je Spiel zum Abhaken, mit eigenen Notizen und einem Info-Fenster (Anleitung, Warnungen, Link zur YouTube-Suche). Läuft am PC und am Handy und lässt sich dort als App installieren.

- **Anmeldung:** E-Mail und Passwort, dasselbe Konto wie in der Spiele-App.
- **Daten:** Firebase-Projekt `alans-turnier-dc34c` (Zugangsdaten in `config.js`). Der Fortschritt liegt unter `spiele/{uid}/trophaeen/{spiel}_{trophäe}` und ist nur für das eigene Konto lesbar. Die passende Regel steht im Repo Alans-Turnier in `firestore.rules` (Abschnitt „Trophäen-Seite“).
- **Neues Spiel:** eine JSON-Datei im Aufbau von `gta6.json` anlegen und in `GAMES` in `index.html` eintragen. Ab zwei Spielen erscheint oben eine Auswahl.
