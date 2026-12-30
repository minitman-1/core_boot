# core_boot - Verarbeitungsprotokoll

**Lauf:** `CBOT_20261230_194853` — **Nutzer:** bernd — **Agent:** Antigravity<br>
**Zeitraum:** 2026-12-30T19:48:53+01:00 bis 2026-12-30T19:50:40.287+01:00<br>
**Zeitzone:** UTC+01:00 (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset<br>
**Quelle:** `metrics/messungen.jsonl` — generiert von `scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt<br>
**Methodik:** `Messmethodik_v2.md`<br>
**Herkunft der Zeitangaben:** gemessen: 1 Eintraege, 100 % der Zeit

---

## Batch 0

**Lauf:** `CBOT_20261230_194853` — **Nutzer:** bernd — **Agent:** Antigravity<br>
**Zeitraum:** 2026-12-30T19:48:53+01:00 bis 2026-12-30T19:50:40.287+01:00

| # | Aktion | Kategorie | Menge | Dauer (s) | Methode | Status |
|---:|---|---|---|---:|---|---|
| 1 | Stack-Nacharbeiten (v10.4/v10.5) abgeschlossen, Test-Suite in .venv ausgefuehrt und offene Git-Aenderungen gesichtet | coding | dateien_geaendert: 3, pytest_bestanden: 61, selbsttests_bestanden: 83, git_eintraege_gesichtet: 123 | 107 | gebündelt | ok |

**Anmerkung** (coding): Ohne Live-Hook wurden Werkzeug- und Denkzeit nicht getrennt erfasst; alle 61 Projekttests (inkl. HTTP-TestClient unter Python 3.14.5) sowie 29+54 Stack-Selbsttests bestanden.

### Zwischensumme Batch 0

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 107 | 1.8 | ~100 |
| denken | 0 | - | - | nicht erfasst (s. Genauigkeitshinweis) |
| **gesamt** | **1** | **107** | **1.8** | **~100** |

---

## Gesamtsumme

### Zeit und Aufwand (Summe der JSONL-Eintraege)

| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |
|---|---:|---:|---:|---:|
| coding | 1 | 107 | 1.8 | ~100 |
| denken | 0 | - | - | nicht erfasst |
| **gesamt** | **1** | **107** | **1.8** | **~100** |

Wanduhrzeit vom Laufbeginn bis Laufende: 2 min (Zeitspanne aus lauf_start/lauf_ende; kann Pausen enthalten und ist kein Ersatz fuer fehlende Einzelmessungen).

### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Dateien im Projekt (ohne .git und Sperrzonen) | 5.993 | jetzt gezaehlt |
| Verzeichnisse | 721 | jetzt gezaehlt |
| Gesamtbelegung | 493,76 MB | jetzt gezaehlt |
| pytest bestanden | 61 | aus `lauf_ende` |
| stack selbsttests bestanden | 83 | aus `lauf_ende` |
| struktur pruefung | ok | aus `lauf_ende` |
| dateien geaendert | 3 | aus `lauf_ende` |

Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).

## Methodik / Hinweis zur Genauigkeit

1. **Dauern sind gemessen.** Alle Eintraege tragen `dauer_quelle: "gemessen"`.
2. **Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist deklariert statt gefuellt.
3. **Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten *erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die tatsaechliche Gesamtzahl liegt deutlich hoeher.
