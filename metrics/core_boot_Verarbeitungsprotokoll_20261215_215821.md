# core_boot - Verarbeitungsprotokoll

**Lauf:** `CBOT_20261215_215821` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-15T21:58:21.260+01:00 bis 2026-12-15T22:00:46.063+01:00  
**Zeitzone:** UTC+01:00 (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset  
**Quelle:** `metrics/messungen.jsonl` — generiert von `scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt  
**Methodik:** `Messmethodik_v2.md`  
**Herkunft der Zeitangaben:** gemessen: 1 Eintraege, 100 % der Zeit

---

## Batch 0

**Lauf:** `CBOT_20261215_215821` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-15T21:58:21.260+01:00 bis 2026-12-15T22:00:46.063+01:00

| # | Aktion | Kategorie | Menge | Dauer (s) | Methode | Status |
|---:|---|---|---|---:|---|---|
| 1 | Sitzungsbericht v6 erstellt und formal geprüft | coding | berichtdateien: 1, abschnitte: 8, selbstbeschreibungszeilen: 19 | 145 | gebündelt | ok |

### Zwischensumme Batch 0

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 145 | 2.4 | ~100 |
| denken | 0 | - | - | nicht erfasst (s. Genauigkeitshinweis) |
| **gesamt** | **1** | **145** | **2.4** | **~100** |

---

## Gesamtsumme

### Zeit und Aufwand (Summe der JSONL-Eintraege)

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 145 | 2.4 | ~100 |
| denken | 0 | - | - | nicht erfasst |
| **gesamt** | **1** | **145** | **2.4** | **~100** |

Wanduhrzeit vom Laufbeginn bis Laufende: 2 min (enthaelt Pausen zwischen den Nutzer-Turns und ist deshalb groesser als die Summe der Eintraege).

### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Dateien im Projekt (ohne .git und Sperrzonen) | 9.571 | jetzt gezaehlt |
| Verzeichnisse | 946 | jetzt gezaehlt |
| Gesamtbelegung | 457,63 MB | jetzt gezaehlt |
| berichtdateien | 1 | aus `lauf_ende` |
| formale pruefung | bestanden | aus `lauf_ende` |

Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).

## Methodik / Hinweis zur Genauigkeit

1. **Dauern sind gemessen.** Alle Eintraege tragen `dauer_quelle: "gemessen"`.
2. **Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist deklariert statt gefuellt.
3. **Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten *erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die tatsaechliche Gesamtzahl liegt deutlich hoeher.
