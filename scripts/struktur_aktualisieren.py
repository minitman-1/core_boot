#!/usr/bin/env python
"""Haelt den Verzeichnisbaum in STRUKTUR.md aktuell (agent_stack v10, ADR 005).

STRUKTUR.md hat zwei Teile:
  * von Hand gepflegt: Zweck je Ordner der obersten Ebene (Tabelle "| `ordner/` | ... |")
  * erzeugt: der Baum zwischen <!-- baum:start --> und <!-- baum:ende -->

Aufruf:
    python scripts/struktur_aktualisieren.py            Baum neu schreiben
    python scripts/struktur_aktualisieren.py --pruefen  nichts schreiben; Exit 1, wenn der
                                                        Baum veraltet ist oder ein Ordner der
                                                        obersten Ebene keine Zweckzeile hat
    --root <pfad>                                       anderes Projekt (Standard: Ordner
                                                        ueber scripts/)

Was der Baum zeigt:
  * Nie betreten: .git, Caches, metrics/.hookstate. Sperrzonen .forbidden und .private
    erscheinen nur mit ihrem Namen (AGENTS.md Abschnitt 3: .forbidden nicht auflisten).
  * Datenordner (Standard: data/runtime, data/external, docs/05_Referenzmaterial_Extern,
    models, metrics, .not_necessary) nur mit Unterordnern und README/INDEX/MANIFEST,
    damit Laufzeitdaten den Baum nicht staendig veralten lassen. Weitere Ordner je Projekt
    in STRUKTUR.md:  <!-- baum:zusammenfassen: pfad/a, pfad/b -->
"""
import argparse
import os
import re
import sys

START = "<!-- baum:start -->"
ENDE = "<!-- baum:ende -->"
# Nur am Zeilenanfang - ein Beispiel im Fliesstext (in Backticks) zaehlt nicht
ZUSAMMENFASSEN_MARKE = re.compile(r"^<!--\s*baum:zusammenfassen:\s*(.*?)\s*-->", re.M)

NIE_BETRETEN = {".git", "__pycache__", "node_modules", ".venv", "venv", "env",
                ".pytest_cache", ".mypy_cache", ".ruff_cache", ".hookstate"}
NUR_NAME = {".forbidden": "Sperrzone, nicht aufgelistet",
            ".private": "vertraulich, Inhalt nicht aufgelistet"}
ZUSAMMENFASSEN_STANDARD = ["data/runtime", "data/external", "docs/05_Referenzmaterial_Extern",
                           "models", "metrics", ".not_necessary"]
BEHALTEN = {"README.md", "INDEX.md", "MANIFEST.md", "metrik_config.json"}
HINWEIS_ZUSAMMENGEFASST = "nur Ordner und README/INDEX/MANIFEST"


def sortiert(pfad):
    eintraege = os.listdir(pfad)
    ordner = sorted((e for e in eintraege if os.path.isdir(os.path.join(pfad, e))
                     and e not in NIE_BETRETEN), key=str.lower)
    dateien = sorted((e for e in eintraege if os.path.isfile(os.path.join(pfad, e))),
                     key=str.lower)
    return ordner, dateien


def baum(root, zusammenfassen):
    zeilen = ["./"]

    def ast(pfad, rel, praefix, zusammengefasst):
        ordner, dateien = sortiert(pfad)
        if zusammengefasst:
            dateien = [d for d in dateien if d in BEHALTEN]
        eintraege = [(o, True) for o in ordner] + [(d, False) for d in dateien]
        for i, (name, ist_ordner) in enumerate(eintraege):
            letzter = i == len(eintraege) - 1
            zweig = "└── " if letzter else "├── "
            weiter = "    " if letzter else "│   "
            if not ist_ordner:
                zeilen.append(f"{praefix}{zweig}{name}")
                continue
            kind_rel = f"{rel}/{name}" if rel else name
            if name in NUR_NAME and not rel:
                zeilen.append(f"{praefix}{zweig}{name}/  [{NUR_NAME[name]}]")
                continue
            kind_zus = zusammengefasst or kind_rel in zusammenfassen
            marke = f"  [{HINWEIS_ZUSAMMENGEFASST}]" if kind_zus and not zusammengefasst else ""
            zeilen.append(f"{praefix}{zweig}{name}/{marke}")
            ast(os.path.join(pfad, name), kind_rel, praefix + weiter, kind_zus)

    ast(root, "", "", False)
    return "\n".join(zeilen)


def oberste_ordner(root):
    return [o for o in sortiert(root)[0]]


def zweck_zeilen(text):
    """Ordnernamen aus der Zwecktabelle: Zeilen wie | `src/` | ... |"""
    vor_baum = text.split(START, 1)[0]
    return set(re.findall(r"^\|\s*`([^`/]+)/`\s*\|", vor_baum, flags=re.M))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pruefen", action="store_true")
    parser.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    pfad = os.path.join(root, "STRUKTUR.md")
    if not os.path.exists(pfad):
        print(f"FEHLER: {pfad} fehlt")
        return 1
    with open(pfad, encoding="utf-8", newline="") as fh:
        text = fh.read()
    if text.count(START) != 1 or text.count(ENDE) != 1 or text.index(START) > text.index(ENDE):
        print(f"FEHLER: {START} und {ENDE} muessen genau einmal und in dieser Reihenfolge vorkommen")
        return 1

    zus = list(ZUSAMMENFASSEN_STANDARD)
    for treffer in ZUSAMMENFASSEN_MARKE.findall(text):
        zus += [p.strip().strip("/") for p in treffer.split(",") if p.strip()]

    vorher, rest = text.split(START, 1)
    _, nachher = rest.split(ENDE, 1)
    neu = f"{vorher}{START}\n```text\n{baum(root, set(zus))}\n```\n{ENDE}{nachher}"

    befunde = []
    fehlend = [o for o in oberste_ordner(root) if o not in zweck_zeilen(text)]
    if fehlend:
        befunde.append("ohne Zweckzeile in STRUKTUR.md: " + ", ".join(f"{o}/" for o in fehlend))

    if args.pruefen:
        if neu != text:
            befunde.insert(0, "Baum veraltet - python scripts/struktur_aktualisieren.py ausfuehren")
        for b in befunde:
            print(f"BEFUND: {b}")
        if not befunde:
            print("STRUKTUR.md ist aktuell")
        return 1 if befunde else 0

    if neu != text:
        with open(pfad, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(neu)
        print(f"Baum aktualisiert: {pfad}")
    else:
        print("Baum war bereits aktuell")
    for b in befunde:
        print(f"HINWEIS: {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
