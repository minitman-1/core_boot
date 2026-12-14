"""Test fuer scripts/hook_messung.py.

Prueft die beiden Faelle, die im Echtbetrieb am 2026-10-19 schiefgegangen sind:
Aktivierung mitten in einer laufenden Sitzung und parallele Werkzeugaufrufe.
Schreibt ausschliesslich in ein temporaeres Verzeichnis.
"""

# Eigenstaendiges Testskript, kein pytest-Modul: Es laeuft beim Import und endet mit sys.exit.
# Ein "pytest" im Projekt-Root wuerde es sonst einsammeln und mit INTERNALERROR abbrechen.
if __name__ != "__main__":
    import pytest
    pytest.skip("Eigenstaendiges Testskript: mit 'python scripts/" + __name__.rsplit('.', 1)[-1] + ".py' starten",
                allow_module_level=True)

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(ROOT, "scripts", "hook_messung.py")
TMP = os.path.join(tempfile.gettempdir(), "metrik_test_hook")

pruefungen = []


def pruef(name, bedingung):
    pruefungen.append((name, bool(bedingung)))


def lauf(jsonl, ereignisse, pause=0.4):
    """Spielt eine Ereignisfolge durch und gibt die geschriebenen Zeilen zurueck."""
    umgebung = dict(os.environ, METRIK_JSONL=jsonl, METRIK_DIR=TMP)
    for e in ereignisse:
        if e["hook_event_name"] in ("PreToolUse", "UserPromptSubmit"):
            time.sleep(pause)
        r = subprocess.run([sys.executable, HOOK], input=json.dumps(e),
                           capture_output=True, text=True, env=umgebung)
        pruef(f"{e['hook_event_name']}: Exit 0", r.returncode == 0)
        pruef(f"{e['hook_event_name']}: stdout leer", r.stdout == "")
    if not os.path.exists(jsonl):
        return []
    return [json.loads(l) for l in open(jsonl, encoding="utf-8") if l.strip()]


shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP)
# Eigene Konfiguration in TMP (METRIK_DIR) - die des Projekts bleibt unberuehrt.
with open(os.path.join(TMP, "metrik_config.json"), "w", encoding="utf-8") as fh:
    json.dump({"kuerzel": "TEST", "projekt": "Hooktest", "nutzer": "test",
               "agent": "Claude Code"}, fh)

# ---------------------------------------------------------------- Szenario 1
# Hook mitten in der Sitzung aktiviert: kein SessionStart, erstes Ereignis ist
# ein PreToolUse. Live fuehrte das zu 24 verschiedenen lauf_id ohne lauf_start.
jsonl1 = os.path.join(TMP, "mitten.jsonl")
zeilen = lauf(jsonl1, [
    {"hook_event_name": "PreToolUse", "session_id": "s1", "tool_name": "Bash"},
    {"hook_event_name": "PostToolUse", "session_id": "s1", "tool_name": "Bash",
     "tool_response": {"stdout": "ok"}},
    {"hook_event_name": "PreToolUse", "session_id": "s1", "tool_name": "Read"},
    {"hook_event_name": "PostToolUse", "session_id": "s1", "tool_name": "Read",
     "tool_response": {"stdout": "x"}},
    {"hook_event_name": "SessionEnd", "session_id": "s1", "reason": "exit"},
])
starts = [e for e in zeilen if e.get("typ") == "lauf_start"]
enden = [e for e in zeilen if e.get("typ") == "lauf_ende"]
ids = {e["lauf_id"] for e in zeilen}
pruef("Szenario 1: genau ein lauf_start", len(starts) == 1)
pruef("Szenario 1: genau ein lauf_ende", len(enden) == 1)
pruef("Szenario 1: alle Eintraege teilen eine lauf_id", len(ids) == 1)
pruef("Szenario 1: lauf_start als nachtraeglich eroeffnet markiert",
      bool(starts) and "nachtraeglich" in starts[0].get("notiz", ""))

# ---------------------------------------------------------------- Szenario 2
# Parallele Werkzeugaufrufe: zwei PreToolUse vor den PostToolUse. Live wurden
# dabei Startzeitpunkte ueberschrieben und Denkpausen doppelt abgerechnet.
jsonl2 = os.path.join(TMP, "parallel.jsonl")
zeilen = lauf(jsonl2, [
    {"hook_event_name": "SessionStart", "session_id": "s2", "source": "startup"},
    {"hook_event_name": "UserPromptSubmit", "session_id": "s2"},
    {"hook_event_name": "PreToolUse", "session_id": "s2", "tool_name": "Bash"},
    {"hook_event_name": "PreToolUse", "session_id": "s2", "tool_name": "Write"},
    {"hook_event_name": "PreToolUse", "session_id": "s2", "tool_name": "Bash"},
    {"hook_event_name": "PostToolUse", "session_id": "s2", "tool_name": "Bash",
     "tool_response": {"stdout": "a"}},
    {"hook_event_name": "PostToolUse", "session_id": "s2", "tool_name": "Write",
     "tool_response": {"stdout": "b"}},
    {"hook_event_name": "PostToolUse", "session_id": "s2", "tool_name": "Bash",
     "tool_response": {"stdout": "c"}},
    {"hook_event_name": "SessionEnd", "session_id": "s2", "reason": "exit"},
])
denken = [e for e in zeilen if e.get("kategorie") == "denken"]
werkzeuge = [e for e in zeilen if e.get("kategorie") in ("tool", "coding", "api")]
pruef("Szenario 2: genau EINE Denkpause fuer drei parallele Starts",
      len(denken) == 1)
pruef("Szenario 2: Denkpause nach Nutzereingabe als Turn-Beginn markiert",
      bool(denken) and "Nutzereingabe" in denken[0].get("notiz", ""))
pruef("Szenario 2: alle drei Werkzeugaufrufe erfasst", len(werkzeuge) == 3)
pruef("Szenario 2: zwei Bash-Aufrufe getrennt gemessen",
      sum(1 for e in werkzeuge if e["aktion"] == "Bash") == 2)
pruef("Szenario 2: jede Dauer groesser null",
      all(e["dauer_s"] > 0 for e in werkzeuge))
pruef("Szenario 2: FIFO - erster Bash-Start gehoert zum ersten Bash-Ende",
      len([e for e in werkzeuge if e["aktion"] == "Bash"]) == 2
      and werkzeuge[0]["ts_start"] <= werkzeuge[-1]["ts_start"])
pruef("Szenario 2: Parallelitaet in der notiz vermerkt",
      any("parallel" in e.get("notiz", "") for e in werkzeuge))
pruef("Szenario 2: genau ein lauf_start",
      sum(1 for e in zeilen if e.get("typ") == "lauf_start") == 1)
pruef("Szenario 2: keine Dauer ohne dauer_quelle gemessen",
      all(e.get("dauer_quelle") == "gemessen" for e in zeilen if "dauer_s" in e))

# ---------------------------------------------------------------- Szenario 3
# Keine Werkzeugparameter oder -inhalte in der Datei.
roh = open(jsonl2, encoding="utf-8").read()
pruef("Szenario 3: keine Werkzeugparameter protokolliert", "tool_input" not in roh)
pruef("Szenario 3: keine Werkzeugausgabe protokolliert",
      '"stdout"' not in roh and '"a"' not in roh.replace('"aufrufe"', ""))

# ---------------------------------------------------------------- Szenario 4
# Offene, aber ruhende Sitzung: Ohne SessionEnd bleibt der Zustand des Hooks
# liegen. Der Validator muss den Lauf daran als laufend erkennen, auch wenn der
# letzte Eintrag laenger als 15 min zurueckliegt (beobachtet in Project_Pivot).
jsonl4 = os.path.join(TMP, "offen.jsonl")
zeilen = lauf(jsonl4, [
    {"hook_event_name": "SessionStart", "session_id": "s4", "source": "startup"},
    {"hook_event_name": "PreToolUse", "session_id": "s4", "tool_name": "Bash"},
    {"hook_event_name": "PostToolUse", "session_id": "s4", "tool_name": "Bash",
     "tool_response": {"stdout": "x"}},
])
zustand = os.path.join(TMP, ".hookstate", "s4.json")
pruef("Szenario 4: ohne SessionEnd bleibt der Zustand mit lauf_id liegen",
      os.path.exists(zustand)
      and json.load(open(zustand, encoding="utf-8")).get("lauf_id") == zeilen[0]["lauf_id"])

VALIDATOR = os.path.join(ROOT, "scripts", "metrics_validieren.py")
VAL = os.path.join(TMP, "val")
os.makedirs(os.path.join(VAL, ".hookstate"))
alt = "ALT_20261019_030000"
with open(os.path.join(VAL, "messungen.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
    for e in ({"typ": "lauf_start", "lauf_id": alt, "projekt": "Hooktest", "nutzer": "test",
               "agent": "Claude Code", "ts_start": "2026-10-19T03:00:00+02:00"},
              {"lauf_id": alt, "ts_start": "2026-10-19T03:00:01+02:00",
               "ts_end": "2026-10-19T03:00:02+02:00", "dauer_s": 1.0, "kategorie": "tool",
               "aktion": "Bash", "menge": {"aufrufe": 1}, "methode": "einzeln",
               "status": "ok", "dauer_quelle": "gemessen", "notiz": "", "quelle": "hook"}):
        fh.write(json.dumps(e) + "\n")


def validiere():
    return subprocess.run([sys.executable, VALIDATOR], capture_output=True, text=True,
                          env=dict(os.environ, METRIK_JSONL=os.path.join(VAL, "messungen.jsonl")))


with open(os.path.join(VAL, ".hookstate", "fremd.json"), "w", encoding="utf-8") as fh:
    json.dump({"lauf_id": "ANDERER_LAUF"}, fh)
r = validiere()
pruef("Szenario 4: ruhender Lauf ohne eigenen Zustand ist ein Befund",
      r.returncode == 1 and "gilt als abgebrochen" in r.stdout)
with open(os.path.join(VAL, ".hookstate", "sitzung.json"), "w", encoding="utf-8") as fh:
    json.dump({"lauf_id": alt, "offen": {}}, fh)
r = validiere()
pruef("Szenario 4: ruhender Lauf mit Zustand: Hinweis 'laeuft noch', kein Befund",
      r.returncode == 0 and "laeuft noch" in r.stdout and "sitzung.json" in r.stdout)

# ---------------------------------------------------------------- Szenario 5
# Neues Projekt ohne messungen.jsonl (Fehler vom 2026-12-06: FileNotFoundError)
GENERATOR = os.path.join(ROOT, "scripts", "metrics_protokoll_generieren.py")
fehlt = dict(os.environ, METRIK_JSONL=os.path.join(TMP, "gibt_es_nicht", "messungen.jsonl"))
r = subprocess.run([sys.executable, VALIDATOR], capture_output=True, text=True, env=fehlt)
pruef("Szenario 5: Validator ohne JSONL: Hinweis, Exit 0, kein Traceback",
      r.returncode == 0 and "Datei fehlt" in r.stdout and "Traceback" not in r.stderr)
r = subprocess.run([sys.executable, GENERATOR], capture_output=True, text=True, env=fehlt)
pruef("Szenario 5: Generator ohne JSONL: Hinweis, Exit 1, kein Traceback",
      r.returncode == 1 and "Datei fehlt" in r.stdout and "Traceback" not in r.stderr)

print("=== Pruefungen ===")
for name, ok in pruefungen:
    if not ok:
        print(f"  [FEHLER] {name}")
bestanden = sum(1 for _, ok in pruefungen if ok)
print(f"  {bestanden}/{len(pruefungen)} bestanden")
if bestanden == len(pruefungen):
    print("\nalle Pruefungen ok")
shutil.rmtree(TMP, ignore_errors=True)
sys.exit(0 if bestanden == len(pruefungen) else 1)
