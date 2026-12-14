# 🧠 Governance- & Architektur-Notizen (Für den Betreiber)

Diese Datei dient ausschließlich deiner Erinnerung und liegt im Ordner `.meta/`.
Sie wird nicht als Systemanweisung für das LLM verwendet und beeinflusst dessen Reasoning nicht.

---

### 1. Trennung von Determinismus und Generierung
* **Deterministisch (per Skript vorgegeben):** Struktur, unveränderliche Governance-Dateien wie `Messmethodik_v2.md`, Initialkonfigurationen (`AGENTS.md`, `.gitignore`).
* **Generativ (durch das LLM befüllt):** Quellcode, `requirements.txt` (wird erst ergänzt, wenn Abhängigkeiten feststehen) sowie die Ausfüllung des `CHANGELOG.md`.

### 2. Zweck der Sperr- und Regelordner
* **`.forbidden/` (Sperrzone):** Für API-Keys, Zertifikate oder geschützte Dokumente. Weder das LLM noch Suchtools (`grep`, `fd`) dürfen diesen Ordner scannen.
* **`.private/` (Einsicht nur mit Confirmation):** Für interne Notizen oder Kundendaten. Das LLM darf den Dateinamen sehen, muss aber fragen: *„Darf ich die Datei öffnen?“*
* **`.not_necessary/` (Context-Schutz):** Altdaten und Logs, die das Prompt-Fenster unnötig aufblähen würden.

### 3. Metriken (`metrics/`)
* Trennung von maschinenlesbaren Daten (`messungen.jsonl`, append-only) und aggregierten Berichten (`.md`).
* Das Verzeichnis hält das Root-Verzeichnis sauber.
* Live-Messung (v9): `.claude/settings.json` ruft `scripts/hook_messung.py` bei jedem Werkzeugaufruf auf (je Aufruf zwei Python-Prozesse, rund 0,1 s). Der Befehl enthält den absoluten Projektpfad - nach dem Verschieben des Projekts das Strukturskript mit `-Force` erneut laufen lassen oder den Pfad von Hand anpassen. Prüfen in Claude Code mit `/hooks`.
* Ohne gültige `metrics/metrik_config.json` schreibt der Hook nichts; Grund steht in `metrics/hook_fehler.log`.
* Prüfen und Berichten: `python scripts/metrics_validieren.py`, dann `python scripts/metrics_protokoll_generieren.py [lauf_id]`. Selbsttests: `python scripts/test_hook_messung.py`, `python scripts/test_buendelung.py`.

### 4. Herkunft von Material (v7)
* **`docs/`** ist Lesematerial, **`data/`** ist Material, das das Programm verarbeitet oder erzeugt. Ebooks und Datenblätter gehören nach `docs/05_Referenzmaterial_Extern/`, gelieferte Messreihen nach `data/external/`.
* Beide Ordner sind `.gitignore`t. Damit ein frischer Checkout nachvollziehbar bleibt, werden `INDEX.md` bzw. `MANIFEST.md` gepflegt (Quelle, Lizenz, Datum, Prüfsumme).
* Leere Unterordner (`data/runtime/*`, `docs/05_.../*`) verfolgt Git nicht - sie entstehen durch erneuten Lauf dieses Skripts.

### 5. Agenten-Adapter (v8)
* `AGENTS.md` ist die einzige Regelquelle. `CLAUDE.md` und `GEMINI.md` sind reine Verweise; Codex liest `AGENTS.md` direkt.
* `.claude/commands/` (Claude), `.agents/rules|skills|workflows` (Antigravity), `.agents/skills/` (Antigravity und Codex) sind Projektwissen und bewusst versioniert.
* Ordnernamen stammen aus Herstellerdoku bzw. Community-Quellen (Stand 10.2026) - bei Versionswechsel prüfen.

### 6. Austausch mit anderen Agenten
* Nicht Teil dieses Projekts: Der gemeinsame Austauschordner entsteht mit `create_comms_v8.ps1`, ein Projekt wird mit `connect_comms_v8.ps1` angebunden (schreibt `COMMS.md` in den Projekt-Root).
* `AGENTS.md` Abschnitt 5 verweist fest auf `COMMS.md`. Eine Anbindung ändert `AGENTS.md` also nicht.
* Du löst den Austausch aus ("Neue Mitteilung von X liegt vor"). Die Agenten beobachten den Ordner nicht von selbst.