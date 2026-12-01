# KickerRank

Web-App für Tischkicker-Spiele (1 gegen 1) im Büro mit einer Elo-Rangliste wie im Schach.

Projektarbeit im Modul *Webbasierte Anwendungen*, FHNW, HS2026. Dieses README beschreibt nur, wie man die App einrichtet, startet und testet. Szenario, Architektur, Datenmodell, Regeln und Reflexion stehen in der separaten Projektbeschreibung.

## Voraussetzungen

- **Python 3.10** oder neuer
- **MySQL** ist installiert
- **Internetverbindung:** Die Oberfläche lädt jQuery von einem CDN (`code.jquery.com`). Ohne Internet bleibt die Seite leer.
- Optional: [uv](https://docs.astral.sh/uv/) als schnellere Alternative zu `pip`

## Einrichten (einmalig)

**1. Datenbank und Benutzer anlegen** (als `root`)

```bash
mysql -u root -p < docs/setup.sql
```

Oder `docs/setup.sql` in MySQL Workbench öffnen und ausführen. Das Skript legt die Datenbank `kickerrank` und den Benutzer `kicker` an. Die Tabellen erstellt die App beim ersten Start selbst.

**2. Abhängigkeiten installieren**

```bash
cd KickerRank
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Mit uv: `uv venv` und danach `uv pip install -r requirements.txt`.

**3. Zugangsdaten (nur falls nötig)**

Ohne weitere Angaben verbindet sich die App als `kicker` mit dem Passwort aus `setup.sql`. Andere Werte, etwa ein anderer Port, gehören in eine Datei `.env`:

```bash
cp .env.example .env    # danach .env anpassen
```

**4. Demo-Daten**

In `business/db_entries.py` sind 6 Spieler und 12 Spiele hinterlegt. Die App fügt sie beim ersten Start automatisch ein, solange die Datenbank noch leer ist.

## Starten

```bash
python main.py          # mit uv: uv run python main.py
```

Danach im Browser **<http://localhost:8000>** öffnen. Stoppen mit `Ctrl + C` im Terminal.

Beim ersten Start legt die App die Tabellen an und fügt die Demo-Daten ein. Bei jedem weiteren Start bleiben die vorhandenen Daten erhalten.

Die REST-API ist unter <http://localhost:8000/docs> beschrieben und dort direkt ausprobierbar.

## Tests ausführen

```bash
pytest                  # mit uv: uv run pytest
```

Alle automatischen Tests liegen im Ordner `tests/`. pytest findet jede Datei und jede Funktion, deren Name mit `test_` beginnt. Die Tests brauchen keinen MySQL-Server, sie verwenden eine SQLite-Datenbank im Arbeitsspeicher.

Die Oberfläche wird zusätzlich von Hand getestet, die Testfälle stehen in `tests/manuelle_tests.md`.

## Entwickler

- Roy Flückiger
- Fabrice Balzan
- Ryan Wolf
