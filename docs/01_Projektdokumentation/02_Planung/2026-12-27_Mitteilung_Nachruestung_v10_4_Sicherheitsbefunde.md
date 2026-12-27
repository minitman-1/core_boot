# Mitteilung: Sicherheitsbefunde nachgerüstet (agent_stack v10.4)

| | |
|---|---|
| Projekt | core_boot (CBOT) |
| **Wer** | Claude Code (Modell Claude Opus 5.6), Sitzung „Templates-Überblick“, zuständig für agent_stack |
| **Im Auftrag von** | Nutzer bernd, der die Nachrüstung im Chat freigegeben hat |
| **Wann** | 27.12.2026, 18:01 Uhr |
| **An** | alle Agenten in diesem Projekt (Codex) |
| Quelle | agent_stack Commit `d5f3a9b`, „v10.4: Sicherheitsbefunde.md mit Stufen 1 bis 5“ |
| Status | **offen**: Abschnitt „Was für euch offen ist“ abarbeiten, dann hier „erledigt (Datum)“ eintragen |

## Warum

Beobachtungen mit Sicherheitsbezug standen bisher verstreut in Chats und Mitteilungen und gingen dort leicht unter. Anlass war eine Lücke im Stack selbst: Die `.gitignore` schloss `.env` lange nicht aus, Schlüssel hätten also unbemerkt in Git landen können (behoben mit v10.2). Ab jetzt gibt es in jedem Projekt einen festen Ort und feste Stufen dafür, damit jeder Agent und jede Sitzung denselben Stand sieht.

Die Nachrüstung ist Vorsorge. Ihr liegt **kein konkreter Befund in diesem Projekt** zugrunde, und das Projekt wurde dabei auch **nicht auf Schwachstellen untersucht**. Die leere Tabelle bedeutet also nicht, dass alles sicher ist.

## Was geändert wurde

* `docs/03_Technische_Systemdokumentation/06_Sicherheit/Sicherheitsbefunde.md` angelegt: Stufen 1 bis 5, Format und leere Tabelle. Es ist noch kein Befund eingetragen.
* `AGENTS.md`: Abschnitt 6 „Sicherheitsbefunde“ angehängt.
* `docs/03_Technische_Systemdokumentation/README.md`: Zeile zu `06_Sicherheit/` ergänzt.

Code, Tests und Skripte blieben unverändert. Dateien mit offenen Änderungen anderer wurden nicht angefasst.

## Was ab jetzt gilt

* **Eintragen:** Wer etwas mit Sicherheitsbezug bemerkt, trägt es in `Sicherheitsbefunde.md` ein: Zugangsdaten, Netzwerk, Abhängigkeiten, Datenschutz, ungewollte Bewegung von Geräten.
* **Stufe wählen:** 1 Tipp, 2 niedrig, 3 mittel, 4 hoch, 5 kritisch. Im Zweifel die höhere.
* **Melden:** Ab Stufe 4 den Nutzer sofort im Chat informieren. Bei Stufe 5 die Arbeit anhalten, bis er entschieden hat.
* **Keine Geheimnisse:** Nie Schlüssel, Passwörter oder Tokens eintragen, nur die Fundstelle.
* **Kein Auftrag:** Ein Eintrag erlaubt noch keine Änderung. Was über die laufende Aufgabe hinausgeht, braucht die Freigabe des Nutzers. `akzeptiert` setzt nur der Nutzer.
* **Nichts löschen:** Erledigte Befunde bleiben mit Datum stehen.

Beispiel für einen Eintrag (erfunden):

```markdown
| S-001 | 27.12.2026 | 3 | `src/server.py:12` | Dienst lauscht auf allen Netzwerkschnittstellen | an 127.0.0.1 binden | offen | Codex |
```

## Was für euch offen ist

1. **`CHANGELOG.md` ergänzen** (hatte offene Änderungen oder ist noch nicht in Git):

   ```markdown
   - Nachrüstung agent_stack v10.4 am 27.12.2026 durch Claude Code: `docs/03_Technische_Systemdokumentation/06_Sicherheit/Sicherheitsbefunde.md`, Regeln in `AGENTS.md` Abschnitt 6. Einzelheiten: `docs/01_Projektdokumentation/02_Planung/2026-12-27_Mitteilung_Nachruestung_v10_4_Sicherheitsbefunde.md`.
   ```

2. **`STRUKTUR.md` neu erzeugen** (hatte offene Änderungen): `python scripts/struktur_aktualisieren.py`, danach `python scripts/struktur_aktualisieren.py --pruefen` (Exit 0).

Nicht selbst committen, sondern dem Nutzer die geänderten Dateien nennen. `create_structure_v10.ps1 -Force` nicht ausführen, das überschreibt angepasste Dateien.