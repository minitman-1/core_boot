"""Funktionstest der Buendelung im Protokollgenerator.

Baut eine synthetische JSONL mit Hook-Eintraegen, laesst den Generator darauf
laufen und prueft die Policy aus Messmethodik_v2.md Abschnitt 8. Dazu Laeufe ohne
Messeintraege: fehlende Werte sind keine Nullwerte, Anmerkungen gehen nicht verloren.
"""

# Eigenstaendiges Testskript, kein pytest-Modul: Es laeuft beim Import und endet mit sys.exit.
# Ein "pytest" im Projekt-Root wuerde es sonst einsammeln und mit INTERNALERROR abbrechen.
if __name__ != "__main__":
    import pytest
    pytest.skip("Eigenstaendiges Testskript: mit 'python scripts/" + __name__.rsplit('.', 1)[-1] + ".py' starten",
                allow_module_level=True)

import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TESTROOT = os.path.join(tempfile.gettempdir(), "metrik_test_buendelung")
TESTMETRICS = os.path.join(TESTROOT, "metrics")

shutil.rmtree(TESTROOT, ignore_errors=True)
os.makedirs(TESTMETRICS)

LAUF = "TEST_20261019_030000"
t0 = datetime(2026, 10, 19, 3, 0, 0)
uhr = [0.0]


def ts(offset):
    return (t0 + timedelta(seconds=offset)).strftime("%Y-%m-%dT%H:%M:%S") + "+02:00"


def mess(kategorie, aktion, dauer, *, hook=True, notiz="", status="ok", batch=1,
         menge=None):
    start = uhr[0]
    uhr[0] += dauer
    e = {
        "lauf_id": LAUF, "batch": batch,
        "ts_start": ts(start), "ts_end": ts(uhr[0]), "dauer_s": float(dauer),
        "kategorie": kategorie, "aktion": aktion,
        "menge": menge if menge is not None else {"aufrufe": 1},
        "methode": "einzeln", "status": status,
        "dauer_quelle": "gemessen" if hook else "rekonstruiert_aus_dateistempel",
        "notiz": notiz,
    }
    if hook:
        e["quelle"] = "hook"
    return e


eintraege = [{
    "typ": "lauf_start", "lauf_id": LAUF, "projekt": "Test",
    "nutzer": "bernd", "agent": "Test", "ts_start": ts(0),
}]

# Turn 1: Nutzereingabe -> 3x Bash, dann 1x Grep, dann 2x Bash
eintraege += [
    mess("denken", "Deliberation vor Bash", 2, notiz="Luecke zwischen Nutzereingabe und diesem Aufruf"),
    mess("tool", "Bash", 1),
    mess("denken", "Deliberation vor Bash", 1, notiz="Luecke zwischen vorigem Werkzeugende und diesem Aufruf"),
    mess("tool", "Bash", 2),
    mess("denken", "Deliberation vor Bash", 1, notiz="Luecke zwischen vorigem Werkzeugende und diesem Aufruf"),
    mess("tool", "Bash", 3, status="fehler"),
    mess("tool", "Grep", 1),
    mess("tool", "Bash", 1),
    mess("tool", "Bash", 1),
]
# Turn 2: neue Nutzereingabe -> denken darf NICHT mit Turn 1 verschmelzen
eintraege += [
    mess("denken", "Deliberation vor Write", 5, notiz="Luecke zwischen Nutzereingabe und diesem Aufruf"),
    mess("coding", "Write", 2),                    # coding: nie buendeln
    mess("coding", "Write", 2),
    mess("web", "WebFetch", 3),                    # web: nie buendeln
    mess("web", "WebFetch", 3),
]
# api: 4 Calls -> unter der Schwelle, bleibt einzeln
eintraege += [mess("api", "mcp__x__y", 1) for _ in range(4)]
# api: 12 Calls in 12 s -> 60/min, ueber der Schwelle, wird gebuendelt
eintraege += [mess("api", "mcp__a__b", 1, batch=2) for _ in range(12)]
# Von Hand erfasste Eintraege (kein Hook) duerfen nie gebuendelt werden
eintraege += [mess("tool", "Handarbeit", 4, hook=False, batch=2) for _ in range(3)]

eintraege.append({"typ": "lauf_ende", "lauf_id": LAUF, "ts_end": ts(uhr[0]),
                  "zusammenfassung": {"test": 1}})

jsonl = os.path.join(TESTMETRICS, "messungen.jsonl")
with open(jsonl, "w", encoding="utf-8", newline="\n") as fh:
    for e in eintraege:
        fh.write(json.dumps(e, ensure_ascii=False) + "\n")

# Generator mit umgebogenen Pfaden laden
spec = importlib.util.spec_from_file_location(
    "gen", os.path.join(ROOT, "scripts", "metrics_protokoll_generieren.py"))
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)
gen.ROOT = TESTROOT
gen.JSONL = jsonl
sys.argv = ["x", LAUF]
gen.main()

bericht = os.path.join(TESTMETRICS, "Test_Verarbeitungsprotokoll_20261019_030000.md")
text = open(bericht, encoding="utf-8").read()

roh = [e for e in eintraege if "kategorie" in e]
# Gebuendelte Zeilen an der Methode-Spalte erkennen, nicht am Aktionstext:
# die denken-Buendelung tragt eine eigene Beschriftung.
zeilen = [l for l in text.splitlines()
          if l.startswith("| ") and l.rstrip().endswith("|")
          and "gebündelt" in l]

print("=== Gebuendelte Zeilen im Bericht ===")
for l in zeilen:
    sp = [x.strip() for x in l.split("|")]
    print(f"  {sp[2][:58]:58} kat={sp[3]:7} dauer={sp[5]:>4} methode={sp[6]}")

print()
pruefungen = []


def pruef(name, bedingung):
    pruefungen.append((name, bool(bedingung)))


pruef("3x Bash gebuendelt (Turn 1, erste Serie)",
      any("Bash - 3x gebuendelt" in l for l in zeilen))
pruef("2x Bash separat gebuendelt (nach Grep, Serie bricht ab)",
      any("Bash - 2x gebuendelt" in l for l in zeilen))
pruef("Grep bleibt einzeln", "| Grep |" in text)
pruef("denken Turn 1 = 3 Pausen gebuendelt",
      any("Deliberation in einem Agenten-Turn - 3 Pausen" in l for l in zeilen))
pruef("denken-Buendel nicht nach dem ersten Werkzeug benannt",
      not any("Deliberation vor Bash - " in l for l in zeilen))
pruef("denken Turn 2 nicht mit Turn 1 verschmolzen",
      "Deliberation vor Write |" in text or "Deliberation vor Write  |" in text
      or re.search(r"Deliberation vor Write\s*\|", text) is not None)
pruef("coding nie gebuendelt", not any("Write - " in l for l in zeilen))
pruef("web nie gebuendelt", not any("WebFetch - " in l for l in zeilen))
pruef("api unter der Schwelle bleibt einzeln",
      not any("mcp__x__y - " in l for l in zeilen))
pruef("api ueber der Schwelle wird gebuendelt",
      any("mcp__a__b - 12x gebuendelt" in l for l in zeilen))
pruef("Handarbeit ohne Hook bleibt einzeln",
      not any("Handarbeit - " in l for l in zeilen))
pruef("Fehlerstatus in der Buendelung sichtbar",
      any("fehler" in l for l in zeilen))

# Summen muessen unveraendert bleiben: je Batch gegen die Rohdaten pruefen
for b in (1, 2):
    roh_b = [e for e in roh if e["batch"] == b]
    abschnitt = text.split(f"### Zwischensumme Batch {b}")[1].split(chr(10) + "---" + chr(10))[0]
    m = re.search(r"\| \*\*gesamt\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", abschnitt)
    pruef(f"Batch {b}: Zwischensumme Aktionen = Rohdaten ({m.group(1)} == {len(roh_b)})",
          int(m.group(1)) == len(roh_b))
    pruef(f"Batch {b}: Zwischensumme Zeit = Rohdaten "
          f"({m.group(2)} == {sum(e['dauer_s'] for e in roh_b):.0f})",
          abs(int(m.group(2)) - sum(e["dauer_s"] for e in roh_b)) <= 1)

gesamt_abschnitt = text.split("## Gesamtsumme")[1]
m = re.search(r"\| \*\*gesamt\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", gesamt_abschnitt)
pruef(f"Gesamtsumme Aktionen = alle Rohdaten ({m.group(1)} == {len(roh)})",
      int(m.group(1)) == len(roh))
pruef(f"Gesamtsumme Zeit = alle Rohdaten ({m.group(2)} == {sum(e['dauer_s'] for e in roh):.0f})",
      abs(int(m.group(2)) - sum(e["dauer_s"] for e in roh)) <= 1)

# Laufende ohne lauf_ende: "noch offen" (Hook-Zustand vorhanden) vs. "ohne Abschluss"
pruef("mit lauf_ende: weder Hinweis noch Warnung zum Laufende",
      "Lauf noch offen" not in text and "ohne Abschluss" not in text)
with open(jsonl, "w", encoding="utf-8", newline="\n") as fh:
    for e in eintraege[:-1]:
        fh.write(json.dumps(e, ensure_ascii=False) + "\n")
gen.main()
ohne_ende = open(bericht, encoding="utf-8").read()
pruef("ohne lauf_ende, ohne Zustand: Warnung 'ohne Abschluss' mit letztem Eintrag",
      "ohne Abschluss beendet" in ohne_ende and f"letzte Eintrag ({ts(uhr[0])})" in ohne_ende)
os.makedirs(os.path.join(TESTMETRICS, ".hookstate"))
with open(os.path.join(TESTMETRICS, ".hookstate", "sitzung.json"), "w", encoding="utf-8") as fh:
    json.dump({"lauf_id": LAUF, "offen": {}}, fh)
with open(os.path.join(TESTMETRICS, ".hookstate", "fremd.json"), "w", encoding="utf-8") as fh:
    json.dump({"lauf_id": "ANDERER_LAUF"}, fh)
gen.main()
offen = open(bericht, encoding="utf-8").read()
pruef("ohne lauf_ende, mit Zustand: 'Lauf noch offen', keine Abbruch-Warnung",
      "Lauf noch offen" in offen and "sitzung.json" in offen and "ohne Abschluss" not in offen
      and "fremd.json" not in offen)

# Laeufe ohne (gueltige) Messeintraege und Zuordnung der Anmerkungen
shutil.rmtree(os.path.join(TESTMETRICS, ".hookstate"))


def anm(notiz, bezug="Auftrag", art="sonstiges", **extra):
    return {"typ": "anmerkung", "lauf_id": LAUF, "ts": ts(1), "art": art,
            "bezug": bezug, "text": notiz, **extra}


def erzeuge(*inhalt, zusammenfassung=None):
    ende = {"typ": "lauf_ende", "lauf_id": LAUF, "ts_end": ts(60)}
    if zusammenfassung is not None:
        ende["zusammenfassung"] = zusammenfassung
    roh_text = "".join(json.dumps(e, ensure_ascii=False) + "\n"
                       for e in [eintraege[0], *inhalt, ende])
    with open(jsonl, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(roh_text)
    gen.main()
    with open(jsonl, encoding="utf-8", newline="") as fh:
        assert fh.read() == roh_text, "Generator hat die Rohdaten veraendert"
    with open(bericht, encoding="utf-8") as fh:
        return fh.read()


def ohne_messung(t):
    return ("Keine auswertbaren Messeintraege" in t and "Dauern sind gemessen" not in t
            and "**~0**" not in t and "| **gesamt** | **0** | **nicht erfasst** |" in t)


leer = erzeuge(anm("NOTIZ_A"), anm("NOTIZ_B", "tool / Batch 7", "effizienzhinweis"),
               anm("NOTIZ_C", art="unbekannte_art", begruendung="GRUND_C"))
pruef("ohne Messeintraege: Zeit und Tokens 'nicht erfasst' statt 0", ohne_messung(leer))
pruef("ohne Messeintraege: jede Anmerkung genau einmal, auch unbekannte Art",
      all(leer.count(w) == 1 for w in ("NOTIZ_A", "NOTIZ_B", "NOTIZ_C", "GRUND_C")))
pruef("ohne Messeintraege: kein erfundener Batch", "## Batch" not in leer)

null = erzeuge(mess("tool", "Nullmessung", 0))
pruef("echte Nullmessung bleibt ein Messwert",
      "Dauern sind gemessen" in null and "| **gesamt** | **1** | **0** |" in null)

zehn = erzeuge(mess("tool", "Eins", 1), mess("tool", "Zehn", 1, batch=10),
               anm("NOTIZ_ZEHN", "tool / Batch 10"), anm("NOTIZ_EINS", batch=1),
               anm("NOTIZ_FREMD", "Batch 5"))
abschnitt_eins = zehn.split("## Batch 1\n")[1].split("## Batch 10\n")[0]
pruef("Anmerkung zu Batch 10 steht nicht auch bei Batch 1",
      zehn.count("NOTIZ_ZEHN") == 1 and "NOTIZ_ZEHN" not in abschnitt_eins
      and "NOTIZ_EINS" in abschnitt_eins)
pruef("Anmerkung zu nicht vorhandenem Batch geht nicht verloren",
      zehn.count("NOTIZ_FREMD") == 1)

verworfen = erzeuge(mess("tool", "Verworfen", 2), anm("NOTIZ_V", "Batch 1"),
                    {"typ": "korrektur", "lauf_id": LAUF, "ts": ts(5), "grund": "Test",
                     "betrifft": {"lauf_id": LAUF, "umfang": "nur batch 1"},
                     "ersetzt_durch": None})
pruef("alle Batches verworfen: keine Nullsumme, Anmerkung bleibt",
      ohne_messung(verworfen) and "NOTIZ_V" in verworfen)

freitext = erzeuge(zusammenfassung="Teil A | Teil B\nZeile 2")
pruef("zusammenfassung als Freitext bricht nicht ab und bleibt eine Tabellenzeile",
      "| Zusammenfassung | Teil A \\| Teil B Zeile 2 | aus `lauf_ende` |" in freitext)

print("=== Pruefungen ===")
for name, ok in pruefungen:
    print(f"  [{'ok ' if ok else 'FEHLER'}] {name}")
print()
print(f"{sum(1 for _, ok in pruefungen if ok)}/{len(pruefungen)} bestanden")
print()
print("=== Herkunftszeile ===")
for l in text.splitlines():
    if l.startswith("**Herkunft"):
        print("  " + l)
shutil.rmtree(TESTROOT, ignore_errors=True)
sys.exit(0 if all(ok for _, ok in pruefungen) else 1)
