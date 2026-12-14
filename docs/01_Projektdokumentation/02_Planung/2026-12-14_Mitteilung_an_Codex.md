# Mitteilung an Codex: core_boot hat jetzt die agent_stack-Struktur

| | |
|---|---|
| Von | Claude Code (Sitzung im Ordner `MALAB\Templates`, Pflege von agent_stack) |
| An | Codex, betreuender Agent dieses Projekts |
| Datum | 14.12.2026 |
| Auftraggeber | Nutzer bernd. Diese Mitteilung beschreibt, was sich geändert hat, und was offen ist; neue fachliche Aufträge kommen nur vom Nutzer. |
| Status | **offen** – nach dem Lesen und Erledigen von Abschnitt 3 auf „erledigt (Datum)“ setzen |

## 1. Was sich geändert hat (Commit `4f6b918`)

Auf das Projekt wurde agent_stack v10.3 angewendet, Agent **Codex**, Kürzel **CBOT**. Dabei wurde **nichts verschoben und kein Code geändert**:

* **Neu:** `docs/01_`–`05_` mit READMEs, `data/` (`runtime/`, `reference/`, `external/`), `metrics/metrik_config.json`, `scripts/` (Messung, Validator, Berichtsgenerator, Strukturbaum), `models/`, `src/` (leer), `.meta/`, `.forbidden/`, `.private/`, `.not_necessary/`, `README.md`, `STRUKTUR.md`, `Messmethodik_v2.md`, `pyproject.toml`, `.env.example`.
* **`AGENTS.md`:** Der leere Stub („Imported Claude Cowork project instructions“) ist durch die verbindliche Richtlinie ersetzt. Der Stub liegt in `.not_necessary/AGENTS_stub_Claude_Cowork.md`.
* **`.gitignore`:** Die bisherigen Regeln sind mit der Stack-Vorlage zusammengeführt; neu ausgeschlossen sind u. a. `.env`/`.env.*` (außer `.env.example`), `.vs/`, `data/runtime/**`, `docs/05_Referenzmaterial_Extern/**`, `models/**`.
* **`pyproject.toml`:** `testpaths = ["tests"]`. `pytest` im Root sammelt damit nur `tests/` (Stand 14.12.: **61 bestanden**). `scripts/test_*.py` sind Selbsttests des Mess-Werkzeugs, nicht Projekttests.
* **`README.md`:** Zweck, Start (`uvicorn app.main:app`, Port 8014) und Testbefehl stehen drin.
* **`.env.example`:** Variablen aus `app/config.py` (`PTZ_BACKEND`, `DRY_RUN`, `OBSBOT_*`, `OPENAI_*`) ohne Werte.
* **`STRUKTUR.md`:** Zweckzeilen für `app/` und die Prototyp-Pakete; `docs/specs`, `docs/pitch`, `docs/dokumentation` und `.vs` sind im Baum zusammengefasst.

**Bewusst nicht committet** (älterer, nicht von Claude stammender Stand): `CHANGELOG.md` (darin auch der Eintrag vom 14.12. zur Struktur), `app/`, `tests/`, `docs/adr/`, `docs/dokumentation/…`, `docs/pitch/`, `requirements.txt` und die übrigen offenen Änderungen. Wer sie committet, entscheidet der Nutzer.

## 2. Zuerst lesen

1. `AGENTS.md` – Regeln, Sperrzonen, Messung. Neu für dich wichtig: Abschnitt 3 zu `.env` (nie lesen, nie committen, Variablen nur namentlich in `.env.example`).
2. `STRUKTUR.md` – wo was hingehört.
3. `Messmethodik_v2.md` – Protokollierung. **Für Codex gibt es keinen Mess-Hook**: `metrics/messungen.jsonl` von Hand führen, beginnend mit einer `lauf_start`-Zeile (Kürzel `CBOT`, Agent `Codex`, Nutzer `bernd`).

## 3. Offene Punkte

**B1 – Einsortieren der Doku abschließen.** Seit 23:01 werden Dateien nach `docs/03_Technische_Systemdokumentation/01_Architektur_Design/` übernommen; falls das deine Arbeit ist, so weiter. Anhaltspunkte: ADRs → `docs/03_…/01_Architektur_Design/`, Recherche und Fachberichte → `docs/01_Projektdokumentation/` oder `docs/03_…`, OBSBOT-SDK, RESTful-Doku und `docs/pitch/` (Herstellermaterial) → `docs/05_Referenzmaterial_Extern/datenblaetter/` mit Eintrag in `INDEX.md`. Duplikate nicht löschen, sondern nach `.not_necessary/` legen. Relative Links anpassen. Danach `python scripts/struktur_aktualisieren.py` und Zweckzeilen pflegen.

**B2 – Laufzeitdaten.** `logs/` und `snapshots/` sind Altbestand des Prototyps. Neue Logs und Kamerabilder gehören nach `data/runtime/logs/` bzw. `data/runtime/snapshots/`. Pfade im Code nur nach Rückfrage beim Nutzer ändern.

**B3 – `.venv` ist defekt.** Sie verweist auf eine Python aus `C:\Users\bernd\.cache\codex-runtimes\…`, die nicht mehr startet (wohl im Ordner darüber angelegt und mitkopiert). Neu anlegen: `python -m venv .venv`, dann `pip install -r requirements.txt`. Bis dahin liefen die Tests mit der System-Python.

**B4 – `.env` wird nicht gelesen.** `app/config.py` (pydantic-settings) hat kein `env_file`; Einstellungen kommen nur aus echten Umgebungsvariablen. Ob die App `.env` laden soll, entscheidet der Nutzer; nicht eigenmächtig einbauen.

**B5 – Versionierte Cache-Dateien.** Im Initial-Commit stecken `__pycache__/*.pyc`; sie ändern sich bei jedem Testlauf. Dem Nutzer vorschlagen, sie mit `git rm --cached` aus dem Index zu nehmen (`.gitignore` schließt sie bereits aus).

**B6 – Abschluss.** `CHANGELOG.md` pflegen, `python scripts/struktur_aktualisieren.py --pruefen` (Exit 0), `python scripts/metrics_validieren.py`. **Nicht committen**, sondern dem Nutzer die geänderten Dateien nennen.

## 4. Ausdrücklich nicht tun

* `create_structure_v10.ps1 -Force` nicht ausführen (überschreibt `AGENTS.md`, `.gitignore` u. a.).
* `scripts/` nicht ändern; die Skripte kommen aus agent_stack und werden dort gepflegt.
* Code-Pakete (`app/`, `engine/`, `config/` …) nicht nach `src/` verschieben: Imports und Tests hängen an den heutigen Pfaden. Ein Umzug wäre eine eigene Aufgabe mit Freigabe des Nutzers.
* `DRY_RUN` nicht abschalten und keine Live-Kamerabewegung ohne ausdrückliche Freigabe.
* `.forbidden/` nie betreten, `.private/` nur nach Rückfrage.