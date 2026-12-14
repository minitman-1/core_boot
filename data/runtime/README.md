# 📂 data/runtime (vom Programm selbst erzeugt)

Alles, was das laufende Programm bei der Ausführung erzeugt: Aufnahmen, Sitzungs-Logs, Messreihen, Exporte, Zwischenergebnisse.

**Grundsatz:** Dieser Ordner ist vollständig `.gitignore`t. Nichts hier darf für den Programmstart oder für andere Entwickler
zwingend nötig sein - beim nächsten Lauf entsteht alles neu. Löschen ist jederzeit sicher (nichts geht dauerhaft verloren, was
nicht auch anderswo — z.B. `data/reference/` oder eine externe Ablage — gesichert ist).

### 📁 Unterordner (vom Strukturskript angelegt)
* **`logs/`** - Sitzungs-/Debug-Logs.
* **`captures/`** - Einzelbild-/Messaufnahmen der Kernfunktion.
* **`recordings/`** - Videoaufzeichnungen.
* **`snapshots/`** - Schnappschüsse aus dem Livebild.

Weitere Unterordner nach Bedarf anlegen (z.B. `exports/`, `metrics_cache/` für Zwischenstände, die sich aus
`../../metrics/messungen.jsonl` ableiten lassen). Git verfolgt diese Ordner nicht; ein frischer Checkout bekommt sie durch
erneuten Lauf des Strukturskripts oder beim ersten Start des Programms.

Pfade nicht hart codieren - zentral in einer Konfigurationsdatei (z.B. `src/config.py`) definieren, per Umgebungsvariable
überschreibbar, damit ein Wechsel der Struktur später an einer einzigen Stelle passiert.