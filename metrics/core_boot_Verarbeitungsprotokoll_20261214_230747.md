# core_boot - Verarbeitungsprotokoll

**Lauf:** `CBOT_20261214_230747` — **Nutzer:** bernd — **Agent:** Codex  
**Zeitraum:** 2026-12-14T23:07:47.669+01:00 bis 2026-12-14T23:07:47.669+01:00  
**Zeitzone:** UTC+01:00 (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset  
**Quelle:** `metrics/messungen.jsonl` — generiert von `scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt  
**Methodik:** `Messmethodik_v2.md`  

> Dieser Lauf **ersetzt** `CBOT_20261214_230539` (fuer ungueltig erklaert um 2026-12-14T23:07:47.669+01:00, entdeckt durch: metrics_protokoll_generieren.py).

---

## Gesamtsumme

### Zeit und Aufwand (Summe der JSONL-Eintraege)

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| denken | 0 | - | - | nicht erfasst |
| **gesamt** | **0** | **0** | **0.0** | **~0** |

Wanduhrzeit vom Laufbeginn bis Laufende: 0 min (enthaelt Pausen zwischen den Nutzer-Turns und ist deshalb groesser als die Summe der Eintraege).

### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Dateien im Projekt (ohne .git und Sperrzonen) | 9.558 | jetzt gezaehlt |
| Verzeichnisse | 946 | jetzt gezaehlt |
| Gesamtbelegung | 457,59 MB | jetzt gezaehlt |
| korrektur | CBOT_20261214_230539 wegen eines unzulässigen Zusammenfassungsformats für den Berichtsgenerator ersetzt. | aus `lauf_ende` |

Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).

## Methodik / Hinweis zur Genauigkeit

1. **Dauern sind gemessen.** Alle Eintraege tragen `dauer_quelle: "gemessen"`.
2. **Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist deklariert statt gefuellt.
3. **Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten *erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die tatsaechliche Gesamtzahl liegt deutlich hoeher.
