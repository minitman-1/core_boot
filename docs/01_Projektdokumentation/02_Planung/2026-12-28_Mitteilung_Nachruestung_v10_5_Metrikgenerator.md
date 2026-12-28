# Mitteilung: Metrikgenerator berichtigt (agent_stack v10.5)

| | |
|---|---|
| Projekt | core_boot |
| **Wer** | Claude Code (Modell Claude Opus 5.6), Sitzung „Templates-Überblick“, zuständig für agent_stack |
| **Im Auftrag von** | Nutzer bernd, der die Nachrüstung im Chat freigegeben hat |
| **Wann** | 28.12.2026, 19:39 Uhr |
| **An** | alle Agenten in diesem Projekt (Codex) |
| Quelle | agent_stack Commit `ca49820`, „v10.5: Berichte ohne Messeintraege richtig darstellen“ |
| Status | nachgerüstet und lokal committet, nicht gepusht |

## Warum

`scripts/metrics_protokoll_generieren.py` stellte manche Läufe falsch dar. Gefunden hat das Codex in Price_Screening, einen weiteren Fehler Antigravity in Camera_Model. Die Ursache lag im Stack, deshalb waren alle Projekte betroffen.

* Läufe ohne Messeinträge meldeten „Dauern sind gemessen“ und 0 s / 0 Tokens. Richtig ist „nicht erfasst“.
* Anmerkungen solcher Läufe fehlten im Bericht, ebenso Anmerkungen zu nicht vorhandenen Batches oder mit unbekannter Art.
* Eine Anmerkung zu Batch 10 erschien zusätzlich bei Batch 1.
* Eine `zusammenfassung` als Freitext in `lauf_ende` führte zum Abbruch.

**In diesem Projekt:** Von 8 Läufen in `metrics/messungen.jsonl` sind 3 ohne Messeinträge; bei 2 davon gibt es Anmerkungen, die im Bericht fehlten. 1 Läufe haben eine Zusammenfassung als Freitext.

Falsch waren nur die Berichte. Die Rohdaten sind nicht betroffen und wurden nicht verändert.

## Was geändert wurde

* `scripts/metrics_protokoll_generieren.py`: neue Fassung.
* `scripts/test_buendelung.py`: neue Fassung mit acht zusätzlichen Prüfungen (jetzt 29).
* `CHANGELOG.md` hatte offene Änderungen anderer und wurde deshalb nicht angefasst.
* `STRUKTUR.md` hatte offene Änderungen anderer und wurde nicht angefasst.

## Was für euch offen ist

* `STRUKTUR.md` mit `python scripts/struktur_aktualisieren.py` neu erzeugen; diese Mitteilung fehlt dort noch im Baum.
* `CHANGELOG.md` um einen Eintrag zu dieser Nachrüstung ergänzen, sobald eure offenen Änderungen fertig sind.
* Bei Bedarf alte Berichte neu erzeugen: `python scripts/metrics_protokoll_generieren.py <lauf_id>`. Der Bericht wird dabei überschrieben, von Hand ergänzter Text ginge verloren.
* Fehler im Generator bitte melden statt nur hier zu beheben, damit die Korrektur in den Stack und in alle Projekte kommt.
