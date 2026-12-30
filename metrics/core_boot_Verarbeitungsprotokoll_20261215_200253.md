# core_boot - Verarbeitungsprotokoll

**Lauf:** `CBOT_20261215_200253` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-15T20:02:53.531+01:00 bis 2026-12-15T20:03:12.272+01:00  
**Zeitzone:** UTC+01:00 (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset  
**Quelle:** `metrics/messungen.jsonl` — generiert von `scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt  
**Methodik:** `Messmethodik_v2.md`  
**Herkunft der Zeitangaben:** gemessen: 1 Eintraege, 100 % der Zeit

---

## Batch 0

**Lauf:** `CBOT_20261215_200253` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-15T20:02:53.531+01:00 bis 2026-12-15T20:03:12.272+01:00

| # | Aktion | Kategorie | Menge | Dauer (s) | Methode | Status |
|---:|---|---|---|---:|---|---|
| 1 | Aktuelle Projektinventur mit Struktur-, Git- und Metrikprüfung | verifikation | python_dateien: 52, testfunktionen: 61, api_endpunkte: 23 | 19 | gebündelt | ok |

### Zwischensumme Batch 0

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| verifikation | 1 | 19 | 0.3 | ~100 |
| denken | 0 | - | - | nicht erfasst (s. Genauigkeitshinweis) |
| **gesamt** | **1** | **19** | **0.3** | **~100** |

---

## Gesamtsumme

### Zeit und Aufwand (Summe der JSONL-Eintraege)

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| verifikation | 1 | 19 | 0.3 | ~100 |
| denken | 0 | - | - | nicht erfasst |
| **gesamt** | **1** | **19** | **0.3** | **~100** |

Wanduhrzeit vom Laufbeginn bis Laufende: 0 min (enthaelt Pausen zwischen den Nutzer-Turns und ist deshalb groesser als die Summe der Eintraege).

### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Dateien im Projekt (ohne .git und Sperrzonen) | 9.560 | jetzt gezaehlt |
| Verzeichnisse | 946 | jetzt gezaehlt |
| Gesamtbelegung | 457,59 MB | jetzt gezaehlt |
| inventarisierte python dateien | 52 | aus `lauf_ende` |
| testfunktionen | 61 | aus `lauf_ende` |
| api endpunkte | 23 | aus `lauf_ende` |

Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).

## Methodik / Hinweis zur Genauigkeit

1. **Dauern sind gemessen.** Alle Eintraege tragen `dauer_quelle: "gemessen"`.
2. **Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist deklariert statt gefuellt.
3. **Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten *erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die tatsaechliche Gesamtzahl liegt deutlich hoeher.
