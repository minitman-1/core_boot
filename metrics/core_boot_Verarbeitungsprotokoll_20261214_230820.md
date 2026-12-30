# core_boot - Verarbeitungsprotokoll

**Lauf:** `CBOT_20261214_230820` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-14T23:08:20.917+01:00 bis 2026-12-14T23:08:51.974+01:00  
**Zeitzone:** UTC+01:00 (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset  
**Quelle:** `metrics/messungen.jsonl` — generiert von `scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt  
**Methodik:** `Messmethodik_v2.md`  
**Herkunft der Zeitangaben:** gemessen: 1 Eintraege, 100 % der Zeit

---

## Batch 0

**Lauf:** `CBOT_20261214_230820` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-14T23:08:20.917+01:00 bis 2026-12-14T23:08:51.974+01:00

| # | Aktion | Kategorie | Menge | Dauer (s) | Methode | Status |
|---:|---|---|---|---:|---|---|
| 1 | Technische Berichte in die Systemdokumentation eingeordnet und Verweise angepasst | coding | dokumente_verschoben: 16, verweise_aktualisiert: 3 | 31 | gebündelt | ok |

### Zwischensumme Batch 0

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 31 | 0.5 | ~100 |
| denken | 0 | - | - | nicht erfasst (s. Genauigkeitshinweis) |
| **gesamt** | **1** | **31** | **0.5** | **~100** |

---

## Gesamtsumme

### Zeit und Aufwand (Summe der JSONL-Eintraege)

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 31 | 0.5 | ~100 |
| denken | 0 | - | - | nicht erfasst |
| **gesamt** | **1** | **31** | **0.5** | **~100** |

Wanduhrzeit vom Laufbeginn bis Laufende: 1 min (enthaelt Pausen zwischen den Nutzer-Turns und ist deshalb groesser als die Summe der Eintraege).

### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Dateien im Projekt (ohne .git und Sperrzonen) | 9.559 | jetzt gezaehlt |
| Verzeichnisse | 946 | jetzt gezaehlt |
| Gesamtbelegung | 457,59 MB | jetzt gezaehlt |
| dokumente verschoben | 16 | aus `lauf_ende` |
| verweise aktualisiert | 3 | aus `lauf_ende` |

Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).

## Methodik / Hinweis zur Genauigkeit

1. **Dauern sind gemessen.** Alle Eintraege tragen `dauer_quelle: "gemessen"`.
2. **Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist deklariert statt gefuellt.
3. **Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten *erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die tatsaechliche Gesamtzahl liegt deutlich hoeher.
