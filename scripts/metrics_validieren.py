"""Prueft metrics/messungen.jsonl auf formale und inhaltliche Fehler.

Entstanden, weil ein Nutzerhinweis auf Zeile 58 Zeitstempel in der Zukunft
aufgedeckt hat. Vor jedem Protokollauf ausfuehren.

Exit-Code 0 = sauber, 1 = Befunde. Fehlt messungen.jsonl noch (neues Projekt, vor der
ersten lauf_start-Zeile), gibt es nichts zu pruefen: Hinweis und Exit 0.
"""
import json
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSONL = os.environ.get("METRIK_JSONL") or os.path.join(ROOT, "metrics", "messungen.jsonl")
PFLICHT_MESS = {"lauf_id", "ts_start", "ts_end", "dauer_s", "kategorie", "aktion",
                "menge", "methode", "status", "notiz"}
KATEGORIEN = {"coding", "tool", "web", "hardware", "api", "denken", "verifikation"}
ARTEN = {"effizienzhinweis", "kategorie_erweiterung", "sonstiges"}

befunde = []


def f(zeile, text):
    befunde.append(f"Zeile {zeile}: {text}")


jetzt = datetime.now(timezone.utc).astimezone()
if not os.path.exists(JSONL):
    print(f"{JSONL}")
    print("  noch keine Messdaten: Datei fehlt (entsteht mit der ersten lauf_start-Zeile)")
    print()
    print("keine Befunde")
    sys.exit(0)
zeilen = [l for l in open(JSONL, encoding="utf-8").read().splitlines() if l.strip()]
eintraege = []
for i, l in enumerate(zeilen, 1):
    try:
        eintraege.append((i, json.loads(l)))
    except json.JSONDecodeError as exc:
        f(i, f"kein gueltiges JSON: {exc}")

# Welche Laeufe/Batches sind durch Korrekturen fuer ungueltig erklaert?
ungueltig_lauf, ungueltig_batch = set(), set()
for i, o in eintraege:
    if o.get("typ") == "korrektur":
        b = o.get("betrifft", {})
        # ersetzt_durch darf null sein (Messmethodik_v2.md Abschnitt 5:
        # "Gibt es keinen Ersatz, null") - das Feld muss aber vorhanden sein.
        if not o.get("grund") or "ersetzt_durch" not in o:
            f(i, "korrektur ohne grund oder ohne Feld ersetzt_durch")
        if b.get("umfang", "").startswith("nur batch"):
            ungueltig_batch.add((b["lauf_id"], int(b["umfang"].split()[-1])))
        else:
            # betrifft kann einen einzelnen Lauf oder eine Liste nennen
            for lid in ([b["lauf_id"]] if b.get("lauf_id") else b.get("lauf_ids", [])):
                ungueltig_lauf.add(lid)


def ist_ungueltig(o):
    return (o.get("lauf_id") in ungueltig_lauf
            or (o.get("lauf_id"), o.get("batch")) in ungueltig_batch)


laeufe = {}
for i, o in eintraege:
    typ = o.get("typ")
    if not o.get("lauf_id"):
        f(i, "Pflichtfeld lauf_id fehlt")
        continue
    if typ == "lauf_start":
        laeufe.setdefault(o["lauf_id"], {})["start"] = (i, o)
        for feld in ("projekt", "nutzer", "agent", "ts_start"):
            if not o.get(feld):
                f(i, f"lauf_start ohne {feld}")
        if str(o.get("nutzer", "")).lower() in ("", "unbekannt", "unknown", "n/a"):
            f(i, "nutzer ist ein Platzhalter - Messmethodik verlangt Rueckfrage")
    elif typ == "lauf_ende":
        laeufe.setdefault(o["lauf_id"], {})["ende"] = (i, o)
    elif typ == "anmerkung":
        if o.get("art") not in ARTEN:
            f(i, f"unbekannte art: {o.get('art')!r}")
        if not o.get("bezug"):
            f(i, "anmerkung ohne bezug (Pflichtfeld)")
        if o.get("art") == "kategorie_erweiterung" and not o.get("begruendung"):
            f(i, "kategorie_erweiterung ohne begruendung (Pflichtfeld)")
    elif typ == "korrektur":
        pass
    else:                                   # Messeintrag
        fehlt = PFLICHT_MESS - set(o)
        if fehlt:
            f(i, f"Pflichtfelder fehlen: {sorted(fehlt)}")
        if o.get("kategorie") not in KATEGORIEN:
            f(i, f"unbekannte kategorie: {o.get('kategorie')!r}")
        if o.get("methode") not in ("einzeln", "gebündelt", "gebuendelt"):
            f(i, f"unbekannte methode: {o.get('methode')!r}")
        if "ts_start" in o and "ts_end" in o:
            a = datetime.fromisoformat(o["ts_start"])
            b = datetime.fromisoformat(o["ts_end"])
            if b < a:
                f(i, "ts_end liegt vor ts_start")
            elif abs((b - a).total_seconds() - o.get("dauer_s", -1)) > 1:
                f(i, f"dauer_s={o.get('dauer_s')} passt nicht zu den Zeitstempeln "
                     f"({(b-a).total_seconds():.0f} s)")

    # Zeitstempel in der Zukunft - der Fehler, der diesen Validator ausgeloest hat
    for feld in ("ts", "ts_start", "ts_end"):
        if feld in o and datetime.fromisoformat(o[feld]) > jetzt:
            if ist_ungueltig(o):
                continue                    # bekannt und als ungueltig markiert
            f(i, f"{feld}={o[feld]} liegt in der ZUKUNFT (jetzt "
                 f"{jetzt.strftime('%Y-%m-%dT%H:%M:%S%z')})")

# Ein Lauf ohne lauf_ende gilt als abgebrochen - es sei denn, er laeuft noch.
# Beleg dafuer ist die Zustandsdatei des Hooks (metrics/.hookstate/<session>.json,
# geloescht bei SessionEnd), wie im Protokollgenerator. Eine offene, aber ruhende
# Sitzung ist damit kein Befund. Ohne Zustandsdatei (z. B. Handerfassung) gilt ein
# Lauf weiter LAUFEND_S Sekunden nach dem letzten Eintrag als laufend.
LAUFEND_S = 900
offene_sitzungen = {}
_state_dir = os.path.join(os.path.dirname(JSONL), ".hookstate")
if os.path.isdir(_state_dir):
    for _name in sorted(os.listdir(_state_dir)):
        try:
            with open(os.path.join(_state_dir, _name), encoding="utf-8") as _fh:
                offene_sitzungen.setdefault(json.load(_fh).get("lauf_id"), _name)
        except (OSError, ValueError, AttributeError):
            continue
letzte_aktivitaet = {}
for _i, o in eintraege:
    for feld in ("ts", "ts_end", "ts_start"):
        if feld in o and o.get("lauf_id"):
            ts = datetime.fromisoformat(o[feld])
            lid = o["lauf_id"]
            if lid not in letzte_aktivitaet or ts > letzte_aktivitaet[lid]:
                letzte_aktivitaet[lid] = ts

for lid, d in laeufe.items():
    if "start" not in d:
        befunde.append(f"Lauf {lid}: kein lauf_start")
    if "ende" not in d:
        alter = (jetzt - letzte_aktivitaet.get(lid, jetzt)).total_seconds()
        if lid in offene_sitzungen:
            print(f"  Hinweis: Lauf {lid} laeuft noch (Sitzung offen laut "
                  f".hookstate/{offene_sitzungen[lid]}, letzte Aktivitaet vor "
                  f"{alter:.0f} s) - kein lauf_ende erwartet")
        elif alter <= LAUFEND_S:
            print(f"  Hinweis: Lauf {lid} laeuft noch "
                  f"(letzte Aktivitaet vor {alter:.0f} s) - kein lauf_ende erwartet")
        else:
            befunde.append(f"Lauf {lid}: kein lauf_ende - Lauf gilt als abgebrochen")

# Verwaiste Messeintraege: lauf_id ohne lauf_start. Genau das ist passiert,
# als der Hook mitten in einer Sitzung aktiviert wurde - jeder Eintrag erfand
# seine eigene lauf_id und kein Lauf war auswertbar.
mit_start = {lid for lid, d in laeufe.items() if "start" in d}
verwaist = {}
for i, o in eintraege:
    if "kategorie" in o and not ist_ungueltig(o) and o["lauf_id"] not in mit_start:
        verwaist.setdefault(o["lauf_id"], []).append(i)
for lid, zeilennummern in sorted(verwaist.items()):
    f(zeilennummern[0], f"lauf_id {lid} hat keinen lauf_start "
                        f"({len(zeilennummern)} Messeintrag/e betroffen)")

# Ueberlappende Zeitfenster. Parallele Werkzeugaufrufe ueberlappen sich
# legitim - Claude Code ruft mehrere Werkzeuge gleichzeitig auf. Deshalb gilt
# die Regel nur fuer von Hand erfasste Eintraege; bei Hook-Eintraegen wird
# die Parallelitaet nur gezaehlt.
nach_batch = {}
for i, o in eintraege:
    if "kategorie" in o and not ist_ungueltig(o):
        nach_batch.setdefault((o["lauf_id"], o.get("batch")), []).append((i, o))
parallel = 0
for key, items in nach_batch.items():
    items.sort(key=lambda x: x[1]["ts_start"])
    for (i1, a), (i2, b) in zip(items, items[1:]):
        if datetime.fromisoformat(b["ts_start"]) < datetime.fromisoformat(a["ts_end"]):
            if a.get("quelle") == "hook" or b.get("quelle") == "hook":
                parallel += 1
                continue
            f(i2, f"Zeitfenster ueberlappt mit Zeile {i1} "
                 f"({key[0]} batch {key[1]})")

print(f"{JSONL}")
print(f"  Zeilen: {len(zeilen)}   Laeufe: {len(laeufe)}   "
      f"ungueltig erklaert: {len(ungueltig_lauf)} Laeufe, {len(ungueltig_batch)} Batches")
if parallel:
    print(f"  {parallel} ueberlappende Zeitfenster aus parallelen Werkzeugaufrufen "
          f"(erwartet, kein Befund)")
if befunde:
    print(f"\n{len(befunde)} Befund(e):")
    for b in befunde:
        print(f"  - {b}")
    sys.exit(1)
print("\nkeine Befunde")
