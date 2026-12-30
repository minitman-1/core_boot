# Changelog

Alle nennenswerten Aenderungen am parallelen AI-Tail-Air-Director-Pfad werden in
dieser Datei dokumentiert.

## 2026-12-30

### Verified

- `.venv` (Python 3.14.5) geprueft: vollstaendige Test-Suite gruen (`61 passed in 13.06s`, inklusive aller HTTP-`TestClient`-Tests; frueherer Python-3.14-Haenger tritt mit `fastapi 0.168.1` / `starlette 1.10.0` / `anyio 4.16.0` nicht mehr auf).
- Stack-Pruefungen gruen: `scripts/metrics_validieren.py` (keine Befunde), `scripts/test_buendelung.py` (`29/29`), `scripts/struktur_aktualisieren.py --pruefen` (Exit 0).

## 2026-12-28

### Changed

- Nachruestung agent_stack v10.5 am 28.12.2026 durch Claude Code (Commit `fee010a`): `scripts/metrics_protokoll_generieren.py` und `scripts/test_buendelung.py` (29 Pruefungen) berichtigt. Einzelheiten: `docs/01_Projektdokumentation/02_Planung/2026-12-28_Mitteilung_Nachruestung_v10_5_Metrikgenerator.md`.
- Versionierte Python-Cachedateien (`__pycache__/*.pyc`) aus Git entfernt (Commit `e93373d`).
- `.git`-Ordner nach FreeFileSync-Abgleich aus Sicherung wiederhergestellt (Commit `8e163b2`). Einzelheiten: `docs/01_Projektdokumentation/02_Planung/2026-12-28_Mitteilung_Git_Wiederherstellung.md`.

## 2026-12-27

### Added

- Nachrüstung agent_stack v10.4 am 27.12.2026 durch Claude Code: `docs/03_Technische_Systemdokumentation/06_Sicherheit/Sicherheitsbefunde.md`, Regeln in `AGENTS.md` Abschnitt 6. Einzelheiten: `docs/01_Projektdokumentation/02_Planung/2026-12-27_Mitteilung_Nachruestung_v10_4_Sicherheitsbefunde.md`.

## 2026-12-14

### Added

- Projektstruktur nach agent_stack v10.2 (Agent: Codex, Kuerzel CBOT) ergaenzt, ohne
  bestehende Dateien zu verschieben: `docs/01_`-`05_`, `data/`, `metrics/`, `scripts/`
  (Messung, Validator, Strukturbaum), `models/`, `src/`, Sperrzonen, `.meta/`,
  `README.md`, `STRUKTUR.md`, `Messmethodik_v2.md`, `pyproject.toml`, `.env.example`.

### Changed

- `AGENTS.md`: leerer Stub (Claude-Cowork-Import) durch die v10.2-Richtlinie ersetzt;
  der Stub liegt in `.not_necessary/AGENTS_stub_Claude_Cowork.md`.
- `.gitignore`: bestehende Regeln mit der Stack-Vorlage zusammengefuehrt, `.vs/` ergaenzt.
- `pyproject.toml`: pytest sammelt nur `tests/` (61 Tests gruen).

## 2026-12-15

### Added

- Vollständiges Dokumentationspaket: Projektbericht, Funktions- und
  Sicherheitsanforderungen, Systemarchitektur, API-Referenz, Betriebs- und
  Testdokumentation sowie Bedien- und Supporthandbuch.

## 2026-06-28

### Added

- Parametrisiertes manuelles PTZ-Verfahren ergaenzt:
  - API: `POST /ptz/manual`
  - UI-Parameter: Winkel und Geschwindigkeit
  - UI zeigt Maximalwerte aus `/config`
  - Winkel wird als begrenzte Schrittweite in eine Bewegungsdauer uebersetzt
  - Geschwindigkeit wird weiterhin durch den Safety Layer geklemmt

## 2026-06-27

### Added

- Echte PTZ-Nullstellung fuer die OBSBOT Tail Air ergaenzt:
  - API: `POST /ptz/reset`
  - Textkommando: `nullstellung`, `null`, `reset`, `zero`, `zentrieren`
  - UI-Button: `Nullstellung`
  - Live-Pfad nutzt OBSBOT REST `POST /camera/sdk/ptz/reset`
  - Mock-Pfad simuliert die Nullstellung ohne Hardwarezugriff
- Dokumentationspaket angelegt:
  - `CHANGELOG.md`
  - `docs/adr/0001-ai-tail-air-director-parallelpfad.md`
  - `docs/03_Technische_Systemdokumentation/01_Architektur_Design/ai_tail_air_director_umsetzungsbericht.md`
- Lokaler Follow-Modus mit einstellbarer Laufzeit und einstellbarem
  PTZ-Korrekturlimit dokumentiert.
- Zielverlust-Erkennung dokumentiert: Der lokale Tracker wird durch einen
  HSV-Farb-/Helligkeitsvergleich abgesichert, damit Drift auf Hintergrund nicht
  als gueltiges Ziel akzeptiert wird.
- Defaultwerte fuer Follow dokumentiert:
  - `max_duration_seconds: 30`
  - `max_corrections: 0`

### Changed

- Der AI-Tail-Air-Director-Pfad wird als eigenstaendiger Parallelpfad zur
  spaeteren Kleidungsanalyse beschrieben.
- Der Statusbericht bleibt die technische Momentaufnahme; Changelog und ADR
  fuehren nun Verlauf und Architekturentscheidungen getrennt.

### Verified

- Mock-Follow mit Tetra-Pak-Ziel:
  - Zielbox erscheint nach Zielauswahl.
  - Bei Entfernen des Ziels verschwindet die Box.
  - Status meldet `Target lost: appearance mismatch`.
- Teststand zuletzt: `61 passed, 1 warning`.

## 2026-06-19 bis 2026-06-20

### Added

- FastAPI-App-Schicht fuer den AI Tail Air Director.
- Web-UI fuer Status, PTZ, Director-Kommandos, Frames, Presets und Follow.
- Mock-PTZ-Controller als sicherer Default.
- Dry-Run-Controller fuer OBSBOT ohne echte VISCA-Bewegung.
- Live-OBSBOT-Controller fuer VISCA over IP.
- Safety Layer fuer PTZ-Bewegungen, Dauer- und Geschwindigkeitsgrenzen.
- OBSBOT-REST-Client fuer RTSP-Aktivierung, Preset-Lesen, Preset-Speichern und
  Preset-Aufruf.
- RTSP-Frame-Quelle ueber OpenCV.
- OpenAI-Vision-Director fuer strukturierte Szenenbeschreibung und
  Zielauswahl.
- Server-seitige, einmalige PTZ-Vorschlaege mit Bestaetigung in der UI.
- Lokaler Follow-Modus:
  - einmalige OpenAI-Zielauswahl
  - lokale OpenCV-MIL-Verfolgung
  - PTZ-Korrekturen nur ausserhalb einer Totzone
  - Stop bei Laufzeitende, Korrekturlimit, Frame-Verlust oder Tracker-Fehler

### Verified

- Web-UI wurde im Browser manuell getestet.
- REST-/Preset-Verhalten wurde mit OBSBOT Tail Air getestet.
- RTSP-Snapshot wurde visuell verifiziert.
- OpenAI-Vision-Aufruf wurde erfolgreich gegen einen Kameraframe getestet.
- Live-PTZ wurde gedrosselt getestet.
- Automatisierte Tests fuer API, Safety, Mock-PTZ, OBSBOT-Controller,
  VISCA-Pakete, Presets, Frame-API, Vision Director, Proposal Store und
  Follow-Service.
