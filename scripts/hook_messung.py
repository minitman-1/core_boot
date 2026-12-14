#!/usr/bin/env python
"""Live-Instrumentierung nach Messmethodik_v2.md, Abschnitt 10.

Wird von Claude Code als Hook aufgerufen und schreibt gemessene Zeiten nach
metrics/messungen.jsonl. Die Hook-Nutzdaten kommen als JSON auf stdin.

Aufruf (siehe scripts/hook_settings_vorschlag.json):
    python scripts/hook_messung.py

Der ausgewertete Hook ergibt sich aus dem Feld hook_event_name der Eingabe:

    SessionStart     -> schreibt lauf_start
    UserPromptSubmit -> setzt die Turn-Grenze (beendet die Nutzer-Wartezeit)
    PreToolUse       -> merkt den Startzeitpunkt, traegt die vorangegangene
                        Denkzeit als Eintrag der Kategorie `denken` nach
    PostToolUse      -> schreibt den Messeintrag mit dauer_quelle "gemessen"
    SessionEnd/Stop  -> schreibt lauf_ende

Grundregeln (Messmethodik_v2.md, Abschnitt 10):
  * blockiert niemals einen Werkzeugaufruf - Exit-Code immer 0, stdout bleibt leer
  * schreibt ausschliesslich anhaengend
  * protokolliert KEINE Werkzeugparameter oder -ergebnisse, nur Metadaten
  * Fehler landen still in metrics/hook_fehler.log

Parallele Werkzeugaufrufe: Claude Code ruft mehrere Werkzeuge gleichzeitig auf.
Deshalb werden offene Startzeitpunkte je Werkzeugname in einer FIFO-Schlange
gehalten (ein einzelnes Feld wuerde vom zweiten Aufruf ueberschrieben), und eine
Denkpause wird nur EINMAL abgerechnet, auch wenn danach mehrere Aufrufe parallel
starten.
"""
import json
import os
import sys
from datetime import datetime, timezone

HIER = os.path.dirname(os.path.abspath(__file__))
PROJEKT_ROOT = os.path.dirname(HIER)
# METRIK_DIR lenkt Konfiguration, Zustand und Fehlerlog um (fuer Tests).
METRICS = os.environ.get("METRIK_DIR") or os.path.join(PROJEKT_ROOT, "metrics")
JSONL = os.environ.get("METRIK_JSONL") or os.path.join(METRICS, "messungen.jsonl")
STATE_DIR = os.path.join(METRICS, ".hookstate")
FEHLERLOG = os.path.join(METRICS, "hook_fehler.log")
CONFIG = os.path.join(METRICS, "metrik_config.json")

# Werkzeugname -> Kategorie nach Messmethodik_v2.md Abschnitt 2.
# Zentral hier, nicht verstreut (Abschnitt 10, Anforderung 4).
KATEGORIE = {
    "Bash": "tool", "PowerShell": "tool", "Glob": "tool", "Grep": "tool",
    "Read": "coding", "Write": "coding", "Edit": "coding", "NotebookEdit": "coding",
    "WebFetch": "web", "WebSearch": "web",
    "Task": "api", "Agent": "api",
}
# Denkzeiten unterhalb dieser Schwelle sind Rauschen, oberhalb fast sicher
# eine Pause und keine Deliberation.
DENKEN_MIN_S = 0.3
DENKEN_MAX_S = 900.0


def jetzt():
    return datetime.now(timezone.utc).astimezone()


def iso(dt):
    offset = dt.strftime("%z")
    return (dt.strftime("%Y-%m-%dT%H:%M:%S.") + f"{dt.microsecond // 1000:03d}"
            + offset[:3] + ":" + offset[3:])


def fehler(text):
    try:
        os.makedirs(METRICS, exist_ok=True)
        with open(FEHLERLOG, "a", encoding="utf-8") as fh:
            fh.write(f"{iso(jetzt())}\t{text}\n")
    except Exception:
        pass


def config():
    try:
        with open(CONFIG, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        # Kein Platzhalter fuer `nutzer` (Messmethodik_v2.md Abschnitt 6): ohne
        # Konfiguration wird nicht geraten, sondern nichts geschrieben.
        return None


def anhaengen(eintrag):
    os.makedirs(METRICS, exist_ok=True)
    with open(JSONL, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(eintrag, ensure_ascii=False) + "\n")


def state_pfad(session_id):
    os.makedirs(STATE_DIR, exist_ok=True)
    sicher = "".join(c for c in str(session_id) if c.isalnum() or c in "-_")[:64]
    return os.path.join(STATE_DIR, f"{sicher or 'ohne_id'}.json")


def state_lesen(session_id):
    try:
        with open(state_pfad(session_id), encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return {}


def state_schreiben(session_id, state):
    with open(state_pfad(session_id), "w", encoding="utf-8") as fh:
        json.dump(state, fh)


def lauf_sichern(cfg, state, session, now, quelle_text=""):
    """Stellt sicher, dass genau EIN lauf_start je Sitzung existiert.

    Wird der Hook mitten in einer laufenden Sitzung aktiviert, feuert SessionStart
    nie. Ohne diese Absicherung erfindet dann jeder Eintrag seine eigene lauf_id,
    und es gibt weder lauf_start noch lauf_ende - der Lauf ist nicht auswertbar.
    """
    if state.get("lauf_id"):
        return state["lauf_id"]
    lid = f"{cfg['kuerzel']}_{now.strftime('%Y%m%d_%H%M%S')}"
    eintrag = {
        "typ": "lauf_start", "lauf_id": lid, "projekt": cfg["projekt"],
        "nutzer": cfg["nutzer"], "agent": cfg["agent"], "ts_start": iso(now),
        "quelle": "hook",
    }
    if quelle_text:
        eintrag["session_quelle"] = quelle_text
    else:
        eintrag["notiz"] = ("nachtraeglich eroeffnet - der Hook war beim "
                            "SessionStart dieser Sitzung noch nicht aktiv")
    anhaengen(eintrag)
    state["lauf_id"] = lid
    return lid


def denkzeit_nachtragen(cfg, state, bis, daten):
    """Luecke seit dem letzten Werkzeugende bzw. der letzten Nutzereingabe.

    Die Nutzereingabe ist die wichtigere der beiden Grenzen: ohne sie wuerde die
    Wartezeit auf den Nutzer als Denkzeit des Agenten gezaehlt.

    Die Grenze wird nach dem Schreiben in JEDEM Fall verbraucht - sonst rechnen
    mehrere gleichzeitig startende Werkzeugaufrufe dieselbe Pause mehrfach ab.
    """
    turn_start = state.pop("turn_start", None)
    tool_ende = state.pop("letztes_tool_ende", None)
    seit = turn_start or tool_ende
    if not seit:
        return
    # Der Generator erkennt Turn-Grenzen am Wort "Nutzereingabe" in der notiz
    # (metrics_protokoll_generieren.py, turn_index) - der Wortlaut ist Schnittstelle.
    grenze = "Nutzereingabe" if turn_start else "vorigem Werkzeugende"
    try:
        start = datetime.fromisoformat(seit)
    except ValueError:
        return
    dauer = (bis - start).total_seconds()
    if not (DENKEN_MIN_S <= dauer <= DENKEN_MAX_S):
        if dauer > DENKEN_MAX_S:
            fehler(f"denken uebersprungen: {dauer:.0f}s > {DENKEN_MAX_S}s (Pause?)")
        return
    anhaengen({
        "lauf_id": state["lauf_id"],
        "ts_start": iso(start), "ts_end": iso(bis), "dauer_s": round(dauer, 3),
        "kategorie": "denken",
        "aktion": "Deliberation vor " + (daten.get("tool_name") or "Werkzeugaufruf"),
        "menge": {},
        "methode": "einzeln",
        "status": "ok",
        "dauer_quelle": "gemessen",
        "notiz": f"Luecke zwischen {grenze} und diesem Aufruf; Tokens nicht einsehbar",
        "quelle": "hook",
    })


def kategorie_fuer(tool_name):
    if not tool_name:
        return "tool"
    if tool_name.startswith("mcp__"):
        return "api"
    return KATEGORIE.get(tool_name, "tool")


def menge_fuer(tool_name, daten):
    """Nur Metadaten - niemals Werkzeugparameter oder -inhalte."""
    menge = {"aufrufe": 1}
    antwort = daten.get("tool_response")
    if antwort is not None:
        try:
            menge["antwort_bytes"] = len(json.dumps(antwort, ensure_ascii=False))
        except Exception:
            pass
    if kategorie_fuer(tool_name) == "coding":
        menge["dateien"] = 1
    return menge


def main():
    rohdaten = sys.stdin.read()
    daten = json.loads(rohdaten) if rohdaten.strip() else {}
    ereignis = daten.get("hook_event_name") or os.environ.get("METRIK_EVENT") or ""
    session = daten.get("session_id") or "ohne_id"

    cfg = config()
    if cfg is None:
        fehler("metrics/metrik_config.json fehlt oder ist unlesbar - nichts geschrieben")
        return
    for feld in ("kuerzel", "projekt", "nutzer", "agent"):
        if not cfg.get(feld):
            fehler(f"metrik_config.json ohne Feld {feld} - nichts geschrieben")
            return

    now = jetzt()
    state = state_lesen(session)

    if ereignis == "SessionStart":
        lauf_sichern(cfg, state, session, now, daten.get("source") or "unbekannt")
        state["turn_start"] = iso(now)
        state_schreiben(session, state)

    elif ereignis == "UserPromptSubmit":
        # Turn-Grenze: ab hier zaehlt Zeit wieder als Denkzeit, nicht als Wartezeit.
        lauf_sichern(cfg, state, session, now)
        state["turn_start"] = iso(now)
        state.pop("letztes_tool_ende", None)
        state_schreiben(session, state)

    elif ereignis == "PreToolUse":
        lauf_sichern(cfg, state, session, now)
        denkzeit_nachtragen(cfg, state, now, daten)
        # FIFO je Werkzeugname: parallele Aufrufe duerfen sich nicht ueberschreiben.
        offen = state.setdefault("offen", {})
        offen.setdefault(daten.get("tool_name", ""), []).append(iso(now))
        state_schreiben(session, state)

    elif ereignis == "PostToolUse":
        lid = lauf_sichern(cfg, state, session, now)
        tool = daten.get("tool_name") or ""
        offen = state.setdefault("offen", {})
        warteschlange = offen.get(tool) or []
        if warteschlange:
            start_iso = warteschlange.pop(0)
            if not warteschlange:
                offen.pop(tool, None)
        else:
            fehler(f"PostToolUse({tool}) ohne offenen PreToolUse - Dauer unbekannt")
            state["letztes_tool_ende"] = iso(now)
            state_schreiben(session, state)
            return
        start = datetime.fromisoformat(start_iso)
        antwort = daten.get("tool_response")
        fehlgeschlagen = isinstance(antwort, dict) and (
            antwort.get("is_error") or antwort.get("error"))
        anhaengen({
            "lauf_id": lid,
            "ts_start": iso(start), "ts_end": iso(now),
            "dauer_s": round((now - start).total_seconds(), 3),
            "kategorie": kategorie_fuer(tool),
            "aktion": tool or "unbekanntes Werkzeug",
            "menge": menge_fuer(tool, daten),
            "methode": "einzeln",
            "status": "fehler" if fehlgeschlagen else "ok",
            "dauer_quelle": "gemessen",
            # Parallel laufende Aufrufe ueberlappen sich zeitlich - das ist korrekt
            # und kein Widerspruch zu Messmethodik_v2.md Abschnitt 4.1, Regel 5.
            "notiz": "parallel zu anderen Aufrufen" if offen else "",
            "quelle": "hook",
        })
        state["letztes_tool_ende"] = iso(now)
        state_schreiben(session, state)

    elif ereignis in ("SessionEnd", "Stop"):
        lid = state.get("lauf_id")
        if not lid:
            return
        if ereignis == "Stop":
            # Stop feuert je Antwortende, nicht je Sitzung: nur Turn-Grenze setzen.
            state["turn_start"] = iso(now)
            state_schreiben(session, state)
            return
        anhaengen({
            "typ": "lauf_ende", "lauf_id": lid, "ts_end": iso(now),
            "quelle": "hook",
            "zusammenfassung": {"grund": daten.get("reason", "")},
        })
        try:
            os.remove(state_pfad(session))
        except OSError:
            pass


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:                      # nie den Werkzeugaufruf stoeren
        fehler(f"{type(exc).__name__}: {exc}")
    sys.exit(0)
