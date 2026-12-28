"""Generiert aus metrics/messungen.jsonl den menschenlesbaren Bericht
metrics/<Projekt>_Verarbeitungsprotokoll_<Datum>_<Uhrzeit>.md.

Nach Messmethodik_v2.md ist die JSONL die Quelle der Wahrheit; dieser Bericht wird
daraus abgeleitet und nicht von Hand parallel gepflegt. Datei-/Objektkennzahlen
werden bewusst frisch aus dem Dateisystem gezaehlt, nicht aus Zwischensummen
aufaddiert.

Aufruf:  python scripts/metrics_protokoll_generieren.py [lauf_id]

Projektwurzel ist der Ordner ueber scripts/. Die JSONL laesst sich wie beim Hook
mit der Umgebungsvariable METRIK_JSONL umlenken. Batch-Ueberschriften stehen
optional in metrics/metrik_config.json unter "batch_titel":
    {"batch_titel": {"<lauf_id>": {"1": "Titel von Batch 1", ...}}}
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSONL = os.environ.get("METRIK_JSONL") or os.path.join(ROOT, "metrics", "messungen.jsonl")
# Beim Zaehlen der Objektkennzahlen ausgelassen: Git-Interna und die Sperrzonen
# aus AGENTS.md Abschnitt 3 (.forbidden darf nicht einmal aufgelistet werden).
NICHT_ZAEHLEN = {".git", ".forbidden", ".private", ".not_necessary"}
ART_TITEL = {
    "effizienzhinweis": "Effizienzhinweis",
    "kategorie_erweiterung": "Kategorie-Erweiterung",
    "sonstiges": "Anmerkung",
}


def fmt_bytes(b):
    b = float(b)
    for grenze, einheit in ((1 << 30, "GB"), (1 << 20, "MB"), (1 << 10, "KB")):
        if b >= grenze:
            return f"{b/grenze:.2f} {einheit}".replace(".", ",")
    return f"{int(b)} B"


def menge_text(menge):
    if not menge:
        return "-"
    teile = []
    for k, v in menge.items():
        if k in ("bytes", "bytes_gelesen"):
            teile.append(f"{k}: {fmt_bytes(v)}")
        else:
            teile.append(f"{k}: {v:,}".replace(",", "."))
    return ", ".join(teile)


def tokens_erzeugt(e):
    """Groben Schaetzwert fuer die vom Agenten ERZEUGTEN Tokens nach der
    Textfaustregel (4 Zeichen ~ 1 Token). Konsumierte Werkzeugausgabe und
    Reasoning-Tokens sind nicht erfasst - siehe Genauigkeitshinweis."""
    menge = e.get("menge") or {}
    if e["kategorie"] == "coding":
        if "zeilen" in menge:
            return int(menge["zeilen"] * 55 / 4)
        return 100
    return 100 * int(menge.get("aufrufe", 1))


# ------------------------------------------------------------------ Buendelung
# Messmethodik_v2.md Abschnitt 8: Live-Instrumentierung ueber Hooks erzeugt
# zwangslaeufig Einzeleintraege. Die Buendelung findet deshalb hier bei der
# Berichtsgenerierung statt und nicht beim Schreiben - die JSONL bleibt
# feingranular, sie ist die Quelle und nicht die Darstellung.
BUENDELBAR = {"tool", "denken"}                 # Default-Buendelung je Kategorie
NIE_BUENDELN = {"coding", "web", "hardware", "verifikation"}
API_MIN_ANZAHL = 10                             # api: nur bei >10 gleichartigen
API_MIN_RATE_PRO_MIN = 10.0                     #      Calls pro Minute
TURN_MARKER = "Nutzereingabe"


def _dt(wert):
    return datetime.fromisoformat(wert)


def turn_index(denken_eintraege):
    """Ordnet jedem denken-Eintrag einen Agenten-Turn zu.

    Der Hook vermerkt in notiz, ob die gemessene Luecke an einer Nutzereingabe
    beginnt (= neuer Turn) oder am vorigen Werkzeugende (= derselbe Turn). Damit
    laesst sich die Vorgabe "ein denken-Eintrag pro Turn" im Bericht einhalten,
    obwohl der Hook pro Werkzeugaufruf schreiben muss.
    """
    idx, turn = {}, 0
    for e in denken_eintraege:
        if turn == 0 or TURN_MARKER in (e.get("notiz") or ""):
            turn += 1
        idx[id(e)] = turn
    return idx


def darf_buendeln(e):
    """Nur live instrumentierte Einzeleintraege werden zusammengefasst.

    Von Hand erfasste Eintraege folgen der Policy aus Abschnitt 8 bereits beim
    Schreiben; sie noch einmal zu buendeln wuerde sie verfaelschen.
    """
    return (e.get("quelle") == "hook"
            and e.get("methode") == "einzeln"
            and e["kategorie"] not in NIE_BUENDELN)


def buendel_schluessel(e, turns):
    if e["kategorie"] == "denken":
        return ("denken", turns.get(id(e)))
    return (e["kategorie"], e["aktion"])


def qualifiziert(gruppe):
    kat = gruppe[0]["kategorie"]
    if kat in BUENDELBAR:
        return True
    if kat == "api":
        spanne_min = max((_dt(gruppe[-1]["ts_end"])
                          - _dt(gruppe[0]["ts_start"])).total_seconds() / 60, 1e-9)
        return (len(gruppe) >= API_MIN_ANZAHL
                and len(gruppe) / spanne_min > API_MIN_RATE_PRO_MIN)
    return False


def menge_summe(eintraege):
    summe = {}
    for e in eintraege:
        for k, v in (e.get("menge") or {}).items():
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                continue
            summe[k] = summe.get(k, 0) + v
    return summe


def status_summe(eintraege):
    zaehler = Counter(e["status"] for e in eintraege)
    if set(zaehler) == {"ok"}:
        return "ok"
    return ", ".join(f"{n}x {st}" for st, n in zaehler.most_common())


def zu_zeile(eintraege, ordnung):
    """Formt aus 1..n Eintraegen eine Berichtszeile.

    Bei gebuendelten Zeilen zeigt dauer_s die SUMME, damit die Zwischensummen
    aufgehen; der Durchschnitt wandert in die Aktionsspalte.
    """
    e0 = eintraege[0]
    dauer = sum(e["dauer_s"] for e in eintraege)
    quellen = {e.get("dauer_quelle", "unbekannt") for e in eintraege}
    mehrere = len(eintraege) > 1
    return {
        "ordnung": ordnung,
        "anzahl": len(eintraege),
        "kategorie": e0["kategorie"],
        # denken wird pro Agenten-Turn gebuendelt, nicht pro Werkzeug - der Name
        # des ersten Werkzeugs waere fuer die ganze Gruppe irrefuehrend.
        "aktion": ((f"Deliberation in einem Agenten-Turn - {len(eintraege)} Pausen, "
                    f"Durchschnitt {dauer/len(eintraege):.2f} s"
                    if e0["kategorie"] == "denken" else
                    f"{e0['aktion']} - {len(eintraege)}x gebuendelt, "
                    f"Durchschnitt {dauer/len(eintraege):.2f} s je Aktion")
                   if mehrere else e0["aktion"]),
        "menge": menge_summe(eintraege) if mehrere else e0.get("menge"),
        "dauer_s": dauer,
        "methode": "gebündelt" if mehrere else e0["methode"],
        "status": status_summe(eintraege) if mehrere else e0["status"],
        "dauer_quelle": quellen.pop() if len(quellen) == 1 else "gemischt",
        "notiz": e0.get("notiz", ""),
        "ts_start": min(e["ts_start"] for e in eintraege),
        "ts_end": max(e["ts_end"] for e in eintraege),
    }


def buendeln(bm):
    """Fasst gleichartige aufeinanderfolgende Eintraege je Kategorie zusammen.

    Gruppiert wird innerhalb einer Kategorie, nicht ueber den gesamten Strom:
    denken und tool wechseln sich bei Live-Instrumentierung ab, strikte
    Nachbarschaft im Gesamtstrom wuerde jede Buendelung verhindern.
    """
    bm = sorted(bm, key=lambda e: e["ts_start"])
    turns = turn_index([e for e in bm if e["kategorie"] == "denken"])
    pos = {id(e): i for i, e in enumerate(bm)}

    laeufe, offen = [], {}

    def abschliessen(kat):
        if kat in offen:
            _, gruppe = offen.pop(kat)
            laeufe.append((pos[id(gruppe[0])], gruppe))

    for e in bm:
        kat = e["kategorie"]
        if not darf_buendeln(e):
            abschliessen(kat)
            laeufe.append((pos[id(e)], [e]))
            continue
        schluessel = buendel_schluessel(e, turns)
        if kat in offen and offen[kat][0] == schluessel:
            offen[kat][1].append(e)
        else:
            abschliessen(kat)
            offen[kat] = (schluessel, [e])
    for kat in list(offen):
        abschliessen(kat)

    zeilen = []
    for ordnung, gruppe in laeufe:
        if len(gruppe) > 1 and qualifiziert(gruppe):
            zeilen.append(zu_zeile(gruppe, ordnung))
        else:
            for e in gruppe:
                zeilen.append(zu_zeile([e], pos[id(e)]))
    zeilen.sort(key=lambda z: z["ordnung"])
    return zeilen


def herkunft_zeile(mess):
    """Verteilung der dauer_quelle-Werte (Messmethodik_v2.md Abschnitt 12)."""
    if not mess:
        return None
    zaehler = Counter(e.get("dauer_quelle", "unbekannt") for e in mess)
    gesamt = sum(e["dauer_s"] for e in mess)
    teile = []
    for q, n in zaehler.most_common():
        zeit = sum(e["dauer_s"] for e in mess
                   if e.get("dauer_quelle", "unbekannt") == q)
        anteil = f", {zeit/gesamt*100:.0f} % der Zeit" if gesamt else ""
        teile.append(f"{q}: {n} Eintraege{anteil}")
    return "; ".join(teile)


def batch_titel(lauf_id, nr):
    try:
        with open(os.path.join(os.path.dirname(JSONL), "metrik_config.json"),
                  encoding="utf-8") as fh:
            titel = json.load(fh).get("batch_titel") or {}
        return (titel.get(lauf_id) or {}).get(str(nr))
    except Exception:
        return None


def zeitzone_text(ts):
    off = ts.strftime("%z")
    if not off:
        return "ohne Offset angegeben"
    return f"UTC{off[:3]}:{off[3:]} (Offset des lauf_start), durchgaengig als ISO-8601 mit Offset"


def genauigkeit(mess):
    """Hinweise zur Genauigkeit, abgeleitet aus den Daten selbst
    (Messmethodik_v2.md Abschnitt 12: Abweichungen benennen, nicht weglassen)."""
    if not mess:
        return [
            "**Keine auswertbaren Messeintraege vorhanden.** Einzelzeiten sind nicht "
            "erfasst; eine gemessene Dauer von null ist damit nicht nachgewiesen.",
            "**Kategorie `denken` ist nicht erfasst.** Denkzeiten werden nicht aus "
            "Anmerkungen oder der Laufzeitspanne rekonstruiert.",
            "**Tokenaufwand nicht erfasst.** Ohne Messeintraege wird keine "
            "Token-Schaetzung abgeleitet; fehlende Werte sind keine Nullwerte.",
        ]
    punkte = []
    quellen = Counter(e.get("dauer_quelle", "unbekannt") for e in mess)
    nicht_gemessen = {q: n for q, n in quellen.items() if q != "gemessen"}
    if not nicht_gemessen:
        punkte.append("**Dauern sind gemessen.** Alle Eintraege tragen "
                      "`dauer_quelle: \"gemessen\"`.")
    else:
        liste = ", ".join(f"`{q}` ({n} Eintraege)"
                          for q, n in sorted(nicht_gemessen.items(), key=lambda x: -x[1]))
        punkte.append(f"**Nicht alle Dauern sind gemessen:** {liste}. Rekonstruierte "
                      "Zeitfenster enthalten Werkzeuglaufzeit und Agentenlatenz zusammen.")
    denken = [e for e in mess if e["kategorie"] == "denken"]
    if not denken:
        punkte.append("**Kategorie `denken` ist leer.** Nachtraeglich ist sie nicht "
                      "rekonstruierbar (Messmethodik_v2.md Abschnitt 9); die Luecke ist "
                      "deklariert statt gefuellt.")
    elif any(e.get("quelle") == "hook" for e in denken):
        punkte.append("**`denken` ist die Luecke zwischen Werkzeugaufrufen**, gemessen vom "
                      "Hook. Sie enthaelt auch das Schreiben der Antwort; Pausen ueber 15 min "
                      "sind nicht gezaehlt. Reasoning-Tokens sind nicht einsehbar.")
    if any(e.get("quelle") == "hook" for e in mess):
        punkte.append("**Parallele Werkzeugaufrufe ueberlappen sich zeitlich.** Die Summe "
                      "der Dauern kann deshalb groesser sein als die Wanduhrzeit.")
    punkte.append("**Tokenangaben sind unvollstaendig.** Geschaetzt ist nur der vom Agenten "
                  "*erzeugte* Text (4 Zeichen ~ 1 Token bzw. Pauschalen nach Abschnitt 11). "
                  "Konsumierte Werkzeugausgabe und Reasoning-Tokens sind nicht erfasst - die "
                  "tatsaechliche Gesamtzahl liegt deutlich hoeher.")
    return punkte


def anmerkung_batch(anmerkung):
    """Explizites Batch-Feld oder exakte Batch-Nummer im Bezug; sonst ungebunden."""
    if "batch" in anmerkung:
        return anmerkung["batch"]
    treffer = re.search(r"\bBatch\s+(\d+)\b", anmerkung.get("bezug") or "", re.I)
    return int(treffer.group(1)) if treffer else None


def offener_zustand(lauf_id):
    """Zustandsdatei des Hooks zu diesem Lauf (metrics/.hookstate/<session>.json).

    Der Hook loescht sie bei SessionEnd. Existiert sie, fuehrt er die Sitzung noch -
    ein fehlendes lauf_ende heisst dann "laeuft noch", nicht "abgebrochen".
    Rueckgabe: (Dateiname, letzte Aenderung als ISO-Zeit) oder None."""
    ordner = os.path.join(os.path.dirname(JSONL), ".hookstate")
    if not os.path.isdir(ordner):
        return None
    for name in sorted(os.listdir(ordner)):
        pfad = os.path.join(ordner, name)
        try:
            with open(pfad, encoding="utf-8") as fh:
                if json.load(fh).get("lauf_id") != lauf_id:
                    continue
        except (OSError, ValueError, AttributeError):
            continue
        geaendert = datetime.fromtimestamp(os.path.getmtime(pfad)).astimezone()
        return name, geaendert.isoformat(timespec="milliseconds")
    return None


def main():
    if not os.path.exists(JSONL):
        print(f"{JSONL}")
        print("  noch keine Messdaten: Datei fehlt - kein Bericht erzeugt "
              "(erst lauf_start und Eintraege nach Messmethodik_v2.md schreiben)")
        sys.exit(1)
    with open(JSONL, encoding="utf-8") as fh:
        eintraege = [json.loads(l) for l in fh if l.strip()]

    # Korrektur-Eintraege einsammeln: welche Laeufe/Batches sind fuer ungueltig erklaert?
    korrekturen = [e for e in eintraege if e.get("typ") == "korrektur"]
    ungueltige_laeufe, ungueltige_batches = {}, {}
    for k in korrekturen:
        b = k["betrifft"]
        if b.get("umfang", "").startswith("nur batch"):
            nr = int(b["umfang"].split()[-1])
            ungueltige_batches[(b["lauf_id"], nr)] = k
        else:
            # betrifft kann einen einzelnen Lauf oder eine Liste nennen
            for lid in ([b["lauf_id"]] if b.get("lauf_id") else b.get("lauf_ids", [])):
                ungueltige_laeufe[lid] = k

    lauf_id = sys.argv[1] if len(sys.argv) > 1 else None
    if lauf_id is None:
        starts = [e for e in eintraege if e.get("typ") == "lauf_start"]
        gueltig = [s for s in starts if s["lauf_id"] not in ungueltige_laeufe]
        lauf_id = (gueltig or starts)[-1]["lauf_id"]

    if lauf_id in ungueltige_laeufe:
        k = ungueltige_laeufe[lauf_id]
        raise SystemExit(
            f"ABBRUCH: Lauf {lauf_id} ist durch eine Korrektur fuer ungueltig erklaert.\n"
            f"  Grund:          {k['grund']}\n"
            f"  Ersetzt durch:  {k['ersetzt_durch']}\n"
            f"  Fuer diesen Lauf wird kein Protokoll erzeugt.")

    eintraege = [e for e in eintraege if e.get("lauf_id") == lauf_id]

    start = next(e for e in eintraege if e.get("typ") == "lauf_start")
    ende = next((e for e in eintraege if e.get("typ") == "lauf_ende"), None)
    mess = [e for e in eintraege if "kategorie" in e
            and (lauf_id, e.get("batch", 0)) not in ungueltige_batches]
    verworfen = [e for e in eintraege if "kategorie" in e
                 and (lauf_id, e.get("batch", 0)) in ungueltige_batches]
    anmerkungen = [e for e in eintraege if e.get("typ") == "anmerkung"]

    ts = datetime.fromisoformat(start["ts_start"])
    name = (f"{start['projekt']}_Verarbeitungsprotokoll_"
            f"{ts.strftime('%Y%m%d')}_{ts.strftime('%H%M%S')}.md")
    pfad = os.path.join(ROOT, "metrics", name)

    # Ohne lauf_ende: noch offen (Hook fuehrt die Sitzung) oder ohne Abschluss beendet.
    # Das Ende ist dann nur durch den letzten Eintrag belegt.
    zustand = None if ende else offener_zustand(lauf_id)
    letzter = max((e.get("ts_end") or e.get("ts") or e.get("ts_start") for e in eintraege
                   if e.get("ts_end") or e.get("ts") or e.get("ts_start")), key=_dt)
    if ende:
        bis = ende["ts_end"]
    elif zustand:
        bis = f"(offen; letzter Eintrag {letzter})"
    else:
        bis = f"(kein lauf_ende; letzter Eintrag {letzter})"

    L = []
    def W(zeile):
        # Explizite Markdown-Umbrueche statt Git-beanstandeter Endleerzeichen.
        L.append(zeile.rstrip() + "<br>" if zeile.endswith("  ") else zeile)

    def schreibe_anmerkungen(liste):
        # Bekannte Arten in fester Reihenfolge; unbekannte zuletzt statt gar nicht.
        reihenfolge = list(ART_TITEL)
        for a in sorted(liste, key=lambda x: reihenfolge.index(x["art"])
                        if x.get("art") in ART_TITEL else len(reihenfolge)):
            titel = ART_TITEL.get(a.get("art")) or f"Anmerkung, Art {a.get('art', 'fehlt')}"
            W(f"**{titel}** ({a.get('bezug') or 'ohne Bezug'}): {a.get('text', '')}")
            if a.get("begruendung"):
                W("")
                W(f"> *Begruendung:* {a['begruendung']}")
            W("")

    W(f"# {start['projekt']} - Verarbeitungsprotokoll")
    W("")
    W(f"**Lauf:** `{lauf_id}` — **Nutzer:** {start['nutzer']} — **Agent:** {start['agent']}  ")
    W(f"**Zeitraum:** {start['ts_start']} bis {bis}  ")
    W(f"**Zeitzone:** {zeitzone_text(ts)}  ")
    W(f"**Quelle:** `metrics/messungen.jsonl` — generiert von "
      f"`scripts/metrics_protokoll_generieren.py`, nicht von Hand gepflegt  ")
    W("**Methodik:** `Messmethodik_v2.md`  ")
    _herkunft = herkunft_zeile(mess)
    if _herkunft:
        W(f"**Herkunft der Zeitangaben:** {_herkunft}")
    else:
        W("**Messdaten:** Keine auswertbaren Messeintraege; Zeit- und Tokenaufwand "
          "sind nicht erfasst.")
    W("")
    if zustand:
        W(f"> **Hinweis:** Lauf noch offen - der Hook fuehrt die Sitzung noch "
          f"(`metrics/.hookstate/{zustand[0]}`, zuletzt geaendert {zustand[1]}). "
          f"Dieser Bericht ist vorlaeufig; `lauf_ende` schreibt der Hook beim Sitzungsende "
          f"(SessionEnd), danach den Bericht neu erzeugen. Bleibt die Datei nach dem Ende "
          f"der Sitzung liegen, wurde SessionEnd nicht ausgeloest - dann den Lauf wie "
          f"einen abgebrochenen behandeln.")
        W("")
    elif ende is None:
        W(f"> **Warnung:** kein `lauf_ende`-Eintrag und kein offener Sitzungszustand - der "
          f"Lauf wurde ohne Abschluss beendet (abgebrochen oder Sitzung ohne SessionEnd "
          f"geschlossen). Belegtes Ende ist der letzte Eintrag ({letzter}); bei Bedarf als "
          f"`lauf_ende` mit `\"quelle\": \"nachtrag\"` und diesem `ts_end` nachtragen.")
        W("")
    for (lid, nr), k in sorted(ungueltige_batches.items()):
        if lid != lauf_id:
            continue
        W(f"> **Batch {nr} dieses Laufs ist durch eine Korrektur fuer ungueltig erklaert "
          f"und hier nicht enthalten.**  ")
        W(f"> Grund: {k['grund']}  ")
        W(f"> Ersetzt durch Lauf `{k['ersetzt_durch']}`.")
        W("")
    for k in korrekturen:
        if k.get("ersetzt_durch") == lauf_id:
            b = k["betrifft"]
            ziel = (b["lauf_id"] + (f" / {b['umfang']}"
                                    if b.get("umfang", "").startswith("nur") else "")
                    if b.get("lauf_id")
                    else f"{len(b.get('lauf_ids', []))} Laeufe")
            W(f"> Dieser Lauf **ersetzt** `{ziel}` (fuer ungueltig erklaert um "
              f"{k['ts']}, entdeckt durch: {k.get('entdeckt_durch', '-')}).")
            W("")
    W("---")
    W("")

    batches = sorted({e.get("batch", 0) for e in mess})
    gezeigte_anmerkungen = set()
    for b in batches:
        bm = [e for e in mess if e.get("batch", 0) == b]
        titel = batch_titel(lauf_id, b)
        W(f"## Batch {b}" + (f" - {titel}" if titel else ""))
        W("")
        W(f"**Lauf:** `{lauf_id}` — **Nutzer:** {start['nutzer']} — "
          f"**Agent:** {start['agent']}  ")
        W(f"**Zeitraum:** {min(e['ts_start'] for e in bm)} bis "
          f"{max(e['ts_end'] for e in bm)}")
        W("")
        zeilen = buendeln(bm)
        W("| # | Aktion | Kategorie | Menge | Dauer (s) | Methode | Status |")
        W("|---:|---|---|---|---:|---|---|")
        for i, z in enumerate(zeilen, 1):
            aktion = z["aktion"]
            if z["anzahl"] == 1 and z["status"] != "ok" and z.get("notiz"):
                aktion += f" **[{z['notiz']}]**"
            W(f"| {i} | {aktion} | {z['kategorie']} | {menge_text(z.get('menge'))} "
              f"| {z['dauer_s']:.0f} | {z['methode']} | {z['status']} |")
        W("")
        gebuendelte = [z for z in zeilen if z["anzahl"] > 1]
        if gebuendelte:
            eingeflossen = sum(z["anzahl"] for z in gebuendelte)
            W(f"{eingeflossen} Einzeleintraege der Live-Instrumentierung sind hier zu "
              f"{len(gebuendelte)} Zeilen zusammengefasst (Messmethodik_v2.md "
              f"Abschnitt 8). Bei diesen Zeilen zeigt die Spalte Dauer die **Summe**, "
              f"der Durchschnitt steht in der Aktionsspalte. Die JSONL selbst bleibt "
              f"feingranular.")
            W("")

        # Anmerkungen ohne Batch-Bezug stehen beim letzten Batch.
        ba = [a for a in anmerkungen
              if anmerkung_batch(a) == b
              or (b == batches[-1] and anmerkung_batch(a) is None)]
        schreibe_anmerkungen(ba)
        gezeigte_anmerkungen.update(id(a) for a in ba)

        W(f"### Zwischensumme Batch {b}")
        W("")
        nach_kat = defaultdict(lambda: [0, 0.0, 0])
        for e in bm:
            k = nach_kat[e["kategorie"]]
            k[0] += 1
            k[1] += e["dauer_s"]
            k[2] += tokens_erzeugt(e)
        W("| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |")
        W("|---|---:|---:|---:|---:|")
        for kat in sorted(nach_kat):
            n, s, tk = nach_kat[kat]
            W(f"| {kat} | {n} | {s:.0f} | {s/60:.1f} | ~{tk:,} |".replace(",", "."))
        for kat in ("denken",):
            if kat not in nach_kat:
                W(f"| {kat} | 0 | - | - | nicht erfasst (s. Genauigkeitshinweis) |")
        gn = sum(v[0] for v in nach_kat.values())
        gs = sum(v[1] for v in nach_kat.values())
        gt = sum(v[2] for v in nach_kat.values())
        W(f"| **gesamt** | **{gn}** | **{gs:.0f}** | **{gs/60:.1f}** | **~{gt:,}** |"
          .replace(",", "."))
        W("")
        fehl = [e for e in bm if e["status"] != "ok"]
        if fehl:
            W(f"Davon nicht glatt gelaufen: {len(fehl)} "
              f"({', '.join(sorted({e['status'] for e in fehl}))}).")
            W("")
        W("---")
        W("")

    # Auch reine Anmerkungslaeufe und Hinweise auf nicht vorhandene/verworfene
    # Mess-Batches behalten ihre Inhalte, ohne dafuer Messdaten zu erfinden.
    rest = [a for a in anmerkungen if id(a) not in gezeigte_anmerkungen]
    if rest:
        W("## Anmerkungen")
        W("")
        W("Diese Hinweise haben keinen zugeordneten auswertbaren Mess-Batch. "
          "Daraus werden keine Zeit- oder Tokenwerte abgeleitet.")
        W("")
        schreibe_anmerkungen(rest)

    # ---------------------------------------------------- Gesamtsumme / Ist-Zustand
    W("## Gesamtsumme")
    W("")
    W("### Zeit und Aufwand (Summe der JSONL-Eintraege)")
    W("")
    nach_kat = defaultdict(lambda: [0, 0.0, 0])
    for e in mess:
        k = nach_kat[e["kategorie"]]
        k[0] += 1
        k[1] += e["dauer_s"]
        k[2] += tokens_erzeugt(e)
    if mess:
        W("| Kategorie | Aktionen | Zeit (s) | Zeit (min) | Tokens erzeugt (geschaetzt) |")
        W("|---|---:|---:|---:|---:|")
        for kat in sorted(nach_kat):
            n, s, tk = nach_kat[kat]
            W(f"| {kat} | {n} | {s:.0f} | {s/60:.1f} | ~{tk:,} |".replace(",", "."))
        if "denken" not in nach_kat:
            W("| denken | 0 | - | - | nicht erfasst |")
        gn = sum(v[0] for v in nach_kat.values())
        gs = sum(v[1] for v in nach_kat.values())
        gt = sum(v[2] for v in nach_kat.values())
        W(f"| **gesamt** | **{gn}** | **{gs:.0f}** | **{gs/60:.1f}** | **~{gt:,}** |"
          .replace(",", "."))
    else:
        W("Keine auswertbaren Messeintraege vorhanden. Die Zahl 0 bezeichnet hier "
          "nur die Anzahl der Messeintraege, nicht eine gemessene Arbeitsdauer.")
        W("")
        W("| Kategorie | Messeintraege | Zeit (s) | Zeit (min) | Tokenaufwand |")
        W("|---|---:|---|---|---|")
        W("| **gesamt** | **0** | **nicht erfasst** | **nicht erfasst** | **nicht erfasst** |")
    W("")
    if ende:
        W(f"Wanduhrzeit vom Laufbeginn bis Laufende: "
          f"{(datetime.fromisoformat(ende['ts_end']) - ts).total_seconds()/60:.0f} min "
          f"(Zeitspanne aus lauf_start/lauf_ende; kann Pausen enthalten und ist "
          f"kein Ersatz fuer fehlende Einzelmessungen).")
    else:
        W(f"Zeitspanne vom Laufbeginn bis zum letzten Eintrag: "
          f"{(datetime.fromisoformat(letzter) - ts).total_seconds()/60:.0f} min "
          f"(kein abgeschlossenes Laufzeitmass und keine Einzelmessung).")
    W("")

    W("### Objektkennzahlen (frisch aus dem Dateisystem gezaehlt)")
    W("")
    dateien = verzeichnisse = 0
    gesamt_bytes = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in NICHT_ZAEHLEN]
        verzeichnisse += len(dirnames)
        for fn in filenames:
            dateien += 1
            try:
                gesamt_bytes += os.path.getsize(os.path.join(dirpath, fn))
            except OSError:
                pass
    W("| Kennzahl | Wert | Quelle |")
    W("|---|---:|---|")
    W(f"| Dateien im Projekt (ohne .git und Sperrzonen) | {dateien:,} | jetzt gezaehlt |"
      .replace(",", "."))
    W(f"| Verzeichnisse | {verzeichnisse:,} | jetzt gezaehlt |".replace(",", "."))
    W(f"| Gesamtbelegung | {fmt_bytes(gesamt_bytes)} | jetzt gezaehlt |")
    if ende:
        # Das Schema erlaubt Freitext ebenso wie Kennzahlen (Schluessel: Wert).
        zusammenfassung = ende.get("zusammenfassung") or {}
        if not isinstance(zusammenfassung, dict):
            zusammenfassung = {"Zusammenfassung": zusammenfassung}
        for k, v in zusammenfassung.items():
            if k in ("messeintraege", "zeit_gesamt_s"):
                continue            # stehen schon in der Zeittabelle
            if k.endswith("_bytes"):
                txt = fmt_bytes(v)
            elif isinstance(v, list):
                txt = ", ".join(f"`{x}`" for x in v)
            elif isinstance(v, int):
                txt = f"{v:,}".replace(",", ".")
            else:
                txt = " ".join(str(v).split()).replace("|", "\\|")
            label = k.replace("_", " ")
            if "verlust" in k or "geloescht" in k:
                W(f"| **{label}** | **{txt}** | aus `lauf_ende` |")
            else:
                W(f"| {label} | {txt} | aus `lauf_ende` |")
    W("")
    W("Weicht eine hier gezaehlte Zahl von der im Lauf ausgewiesenen ab, ist die "
      "Abweichung zu erklaeren und nicht zu glaetten (Messmethodik_v2.md Abschnitt 12).")
    W("")

    W("## Methodik / Hinweis zur Genauigkeit")
    W("")
    for i, punkt in enumerate(genauigkeit(mess), 1):
        W(f"{i}. {punkt}")
    W("")

    with open(pfad, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write("\n".join(L))
    print(f"Protokoll geschrieben: {pfad}")
    print(f"  Zeilen: {len(L)}, Groesse: {os.path.getsize(pfad)/1024:.1f} KB")
    print(f"  Messeintraege: {len(mess)}, Anmerkungen: {len(anmerkungen)}, Batches: {len(batches)}")


if __name__ == "__main__":
    main()
