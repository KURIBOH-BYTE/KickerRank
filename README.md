# KickerRank

Web-App für Tischkicker-Spiele (1 gegen 1) im Büro mit einer Elo-Rangliste wie im Schach.

**Szenario**

Im Büro steht ein Tischkicker, und jeder behauptet, der Beste zu sein. KickerRank erfasst die Spiele und berechnet eine faire Rangliste.

- Jeder Spieler startet mit **1200 Elo-Punkten**.
- Nach einem Spiel gibt man nur ein, **wer gegen wen** gespielt hat und **wie es ausging** (z. B. 10 : 7).
- Die App berechnet die neuen Punkte wie im Schach: Wer einen Stärkeren schlägt, gewinnt viel. Wer als Favorit verliert, verliert viel.

**Funktionen**

- Spiel erfassen, die Elo-Punkte werden automatisch berechnet
- Rangliste der aktiven Spieler anzeigen
- Letztes Spiel korrigieren oder löschen
- Spieler anlegen und bearbeiten (Name, Abteilung, aktiv/inaktiv)

Die Projektbeschreibung für den Dozenten (u. a. Reflexion und Quellen) wird separat als PDF abgegeben.

**Sprache**

Die Applikation und der Code sind auf Englisch geschrieben. Die Dokumentation ist auf Deutsch, weil der Kurs *Webbasierte Anwendungen* auf Deutsch gehalten wird.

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

## Ordnerstruktur

Die Ordner entsprechen den vier Schichten der Architektur.

```
KickerRank/
├── main.py                     # Startpunkt: App zusammenbauen, Tabellen und Demo-Daten beim Start
├── config.py                   # Zugangsdaten zur Datenbank aus .env bzw. Standardwerten
├── .env.example                # Vorlage für .env (die echte .env ist nicht im Repository)
├── requirements.txt            # Abhängigkeiten mit festen Versionen
│
├── docs/
│   ├── setup.sql               # legt Datenbank und Benutzer in MySQL an
│   └── er_modell.drawio.svg    # ER-Modell (Chen-Notation), in draw.io bearbeitbar
│
├── presentation/               # PRESENTATION LAYER (läuft im Browser)
│   ├── index.html              #   Views
│   ├── css/style.css           #   Gestaltung
│   └── js/main.js              #   View Logic: jQuery, AJAX-Aufrufe
│
├── service/                    # SERVICE LAYER (FastAPI)
│   ├── messages.py             #   Messages: Pydantic-Modelle für JSON
│   ├── player_endpoints.py     #   REST-Endpunkte für Rangliste, Abteilungen, Spieler
│   ├── game_endpoints.py       #   REST-Endpunkte für Spiele
│   └── error_handler.py        #   Fehler in HTTP-Antworten übersetzen (400, 404, 422)
│
├── business/                   # BUSINESS SERVICE LAYER (Geschäftslogik)
│   ├── player_service.py       #   Regeln für Spieler, Rangliste
│   ├── game_service.py         #   Regeln für Spiele, Elo anwenden, Transaktionen
│   ├── elo.py                  #   Elo-Formel
│   ├── dtos.py                 #   Data Transfer Objects: PlayerDTO, GameDTO
│   ├── errors.py               #   BusinessError, NotFoundError
│   ├── departments.py          #   feste Liste der Abteilungen
│   └── db_entries.py           #   Demo-Daten
│
├── persistence/                # PERSISTENCE LAYER (SQLAlchemy)
│   ├── entities.py             #   Entitäten: Player, Game
│   ├── data_access.py          #   Repositories: PlayerRepository, GameRepository
│   └── database.py             #   Engine, Session, Tabellen anlegen
│
└── tests/                      # automatische Tests (test_*.py) und manuelle_tests.md
```

## Architektur

Die Anwendung ist in die vier Schichten aus der Vorlesung aufgeteilt. Jede Schicht ruft nur die Schicht direkt darunter auf.

```
┌──────────────────────────────────────────────┐
│  Presentation Layer       (Browser)          │  HTML + CSS + jQuery
│  Views · View Logic                          │
└───────────────────────┬──────────────────────┘
                        │  HTTP + JSON (AJAX)
┌───────────────────────┴──────────────────────┐
│  Service Layer            (FastAPI)          │
│  Messages · REST Endpoints                   │
├──────────────────────────────────────────────┤
│  Business Service Layer   (Geschäftslogik)   │
│  Business Services · DTOs                    │
├──────────────────────────────────────────────┤
│  Persistence Layer        (SQLAlchemy)       │
│  Entities · Data Access (Repositories)       │
└───────────────────────┬──────────────────────┘
                        │  SQL
                 ┌──────┴──────┐
                 │    MySQL    │  kickerrank
                 └─────────────┘
```

| Schicht | Dateien | Aufgabe |
| --- | --- | --- |
| **Presentation** | `index.html`, `main.js`, `style.css` | Daten anzeigen, Eingaben per AJAX an die REST-API schicken, Fehlermeldungen des Servers anzeigen. Keine eigenen Regeln. |
| **Service** | `messages.py`, `*_endpoints.py`, `error_handler.py` | JSON annehmen und das Format prüfen, Business Service aufrufen, Ergebnis als JSON zurückgeben, Fehler in HTTP-Statuscodes übersetzen |
| **Business Service** | `*_service.py`, `elo.py`, `dtos.py`, `errors.py` | Alle Regeln, Elo-Berechnung, `commit` am Ende eines Arbeitspakets, Rückgabe als DTO |
| **Persistence** | `entities.py`, `data_access.py`, `database.py` | Tabellen als Klassen, Daten lesen und speichern |

Die Schichten werden über `Depends` von FastAPI verbunden: Pro Anfrage erhält der Business Service eine Session und gibt sie an seine Repositories weiter.

## Datenmodell

Zwei Tabellen: `player` und `game`. Jedes Spiel verweist zweimal auf die Tabelle `player`, einmal für Spieler A und einmal für Spieler B.

![ER-Modell in Chen-Notation](docs/er_modell.drawio.svg)

**Tabelle `player`**

| Spalte | Typ | Regeln |
| --- | --- | --- |
| id | Integer | Primärschlüssel, AUTO_INCREMENT |
| first_name, last_name | String(50) | NOT NULL, Kombination eindeutig |
| department | String(50) | NOT NULL, aus fester Liste |
| elo | Integer | NOT NULL, Start 1200 |
| games_played | Integer | NOT NULL, Start 0 |
| created_at | DateTime | automatisch |
| active | Boolean | NOT NULL, Start `true`; `false` = inaktiv (aus Rangliste und Dropdowns ausgeblendet) |

**Tabelle `game`**

| Spalte | Typ | Regeln |
| --- | --- | --- |
| id | Integer | Primärschlüssel, AUTO_INCREMENT |
| played_at | DateTime | automatisch |
| player_a_id | Integer | Fremdschlüssel → player.id |
| player_b_id | Integer | Fremdschlüssel → player.id, ≠ player_a_id |
| goals_a, goals_b | Integer | 0–10, genau ein Spieler hat 10 |
| elo_a_before, elo_b_before | Integer | Elo der Spieler vor dem Spiel |
| elo_change | Integer | Punkte, die der Gewinner erhält und der Verlierer abgibt |

**Bewusste Vereinfachung**

Das Modell ist absichtlich einfach gehalten und nicht vollständig normalisiert, wie es in der Datenbanktechnologie üblich wäre. Die Aufgabenstellung verlangt ein «stark vereinfachtes Szenario», und ein Spiel hat bei uns immer genau zwei Spieler.

## Business-Regeln

**Spiel erfassen**

1. Spieler A und Spieler B müssen gewählt, verschieden, vorhanden und aktiv sein.
2. Die Tore sind ganze Zahlen; genau ein Spieler hat 10 Tore, der andere 0 bis 9.
3. Der Gewinner ergibt sich aus den Toren.
4. Spiel und beide Spieler werden in einer Transaktion gespeichert.

**Elo-Berechnung** (`business/elo.py`, K = 32)

```
Erwartung von A:     E_A = 1 / (1 + 10^((Elo_B − Elo_A) / 400))
Punkteänderung:      Δ   = round(32 × (1 − E_Gewinner))
```

| Situation | Sieg | Niederlage |
| --- | --- | --- |
| 1200 gegen 1200 | +16 | −16 |
| 1200 gegen 1400 (Aussenseiter) | +24 | −8 |
| 1400 gegen 1200 (Favorit) | +8 | −24 |

**Spiel korrigieren und löschen**

1. Nur das **neuste** Spiel darf korrigiert oder gelöscht werden, weil alle späteren Spiele auf dessen Elo-Werten aufbauen.
2. **Korrigieren:** Nur das Resultat ist änderbar. Die Elo wird mit den gespeicherten Werten von vor dem Spiel neu berechnet.
3. **Löschen:** Beide Spieler erhalten ihre Elo von vor dem Spiel zurück, die Anzahl Spiele sinkt um 1.

**Spieler anlegen und bearbeiten**

1. Vor- und Nachname dürfen nicht leer sein (Leerzeichen am Anfang und Ende werden entfernt) und höchstens 50 Zeichen lang sein.
2. Die Abteilung muss aus der festen Liste stammen (`business/departments.py`).
3. Die Kombination aus Vor- und Nachname darf es noch nicht geben, auch nicht bei einem inaktiven Spieler. Beim Bearbeiten darf ein Spieler seinen eigenen Namen behalten.
4. Beim Bearbeiten ändern sich Name, Abteilung und Status (aktiv/inaktiv). Elo und Anzahl Spiele entstehen aus den Spielen und lassen sich nicht bearbeiten.

**Spieler aktiv/inaktiv**

1. Spieler werden nie gelöscht. Stattdessen werden sie unter «Edit player» auf inaktiv gesetzt und lassen sich dort jederzeit wieder aktivieren.
2. Inaktive Spieler erscheinen nicht in der Rangliste und nicht in den Dropdowns bei «New game» und können keine neuen Spiele bestreiten.
3. Ihre bisherigen Spiele bleiben erhalten.

## Validierung und Fehlerbehandlung

Geprüft wird nur auf dem Server, in zwei Stufen. Jeder Fehler kommt im gleichen Format `{"error": "…"}` zurück, und der Browser zeigt diesen Text unter dem Formular an.

| Stufe | Wo | Was wird geprüft | Fehler wird zu |
| --- | --- | --- | --- |
| 1. Format | Service Layer, `service/messages.py` (Pydantic) | Sind alle Felder da und haben den richtigen Typ? Zum Beispiel ist ein leeres Torfeld kein `int`. | `validation_error_handler` → **422** mit `"Please fill in all fields."` |
| 2. Regeln | Business Layer, `player_service.py` und `game_service.py` | alle Business-Regeln (siehe oben) | `BusinessError` → `business_error_handler` → **400** |
| | | Spieler oder Spiel gibt es nicht | `NotFoundError` → **404** |

**So läuft ein Fehler ab**

1. Der Business Layer erkennt einen Regelverstoss und wirft eine eigene Exception, zum Beispiel `BusinessError("A player cannot play against themselves.")`. Er kennt weder HTTP noch Statuscodes.
2. Weil kein `commit` mehr erfolgt, wird nichts gespeichert. Beim Schliessen der Session wird alles verworfen.
3. `service/error_handler.py` fängt die Exception ab und macht daraus die HTTP-Antwort mit Statuscode und `{"error": "…"}`. Die Handler werden in `main.py` angemeldet.
4. In `main.js` landet die Antwort in `.fail(...)`. `errorMessage()` liest den Text aus `error` und zeigt ihn unter dem Formular an. Fehlt er, zum Beispiel bei einem Serverfehler, erscheint eine allgemeine Meldung.

Der Browser prüft bewusst nichts selbst (die Formulare haben `novalidate`). So liegt jede Regel an genau einer Stelle und kann nicht über den Browser umgangen werden.

## REST-API

| Methode | Endpunkt | Anfrage (JSON) | Antwort |
| --- | --- | --- | --- |
| GET | `/api/ranking` | – | aktive Spieler, nach Elo sortiert |
| GET | `/api/departments` | – | Liste der erlaubten Abteilungen |
| POST | `/api/players` | `first_name`, `last_name`, `department` | neuer Spieler (201) |
| GET | `/api/players` | – | alle Spieler inkl. inaktive, nach Name sortiert |
| PUT | `/api/players/{id}` | `first_name`, `last_name`, `department`, `active` | bearbeiteter Spieler |
| POST | `/api/games` | `player_a_id`, `player_b_id`, `goals_a`, `goals_b` | erfasstes Spiel (201) |
| GET | `/api/games/last` | – | neustes Spiel oder `null` |
| PUT | `/api/games/{id}` | `goals_a`, `goals_b` | korrigiertes Spiel |
| DELETE | `/api/games/{id}` | – | leer (204) |

## Sicherheit

Umgesetzt nach *Datenbanken, Kapitel 11* und der Übung «SQL Injection».

- **SQL Injection:** Alle Abfragen laufen über SQLAlchemy (`select(...).where(...)`). Eingaben werden nie in SQL-Text eingesetzt, sondern getrennt an die Datenbank geschickt.
- **Eigener Datenbankbenutzer:** Die App verbindet sich als `kicker`, nicht als `root`. Dieser Benutzer hat nur Rechte auf die Datenbank `kickerrank` (`SELECT, INSERT, UPDATE, DELETE, CREATE, REFERENCES`), also zum Beispiel kein `DROP`.
- **Zugangsdaten:** Benutzer und Passwort `kicker` stehen bewusst als Standardwerte in `config.py` und `docs/setup.sql`, damit die App ohne weitere Einrichtung startet. Andere Zugangsdaten gehören in `.env`, die per `.gitignore` nicht ins Repository kommt.
- **Verbindungen:** Jede Session wird nach der Anfrage geschlossen, auch bei einem Fehler.
- **Nicht abgedeckt:** Spielernamen werden im Browser als HTML eingefügt. Ein Schutz gegen Cross-Site-Scripting (XSS) ist nicht umgesetzt.

## Entwickler

- Roy Flückiger
- Fabrice Balzan
- Ryan Wolf
