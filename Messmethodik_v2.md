# Messmethodik für Agenten-Protokolle — Version 2

Verbindliche, **projektübergreifende** Richtlinie zur Selbstprotokollierung von Zeit-, Mengen- und Aufwandsdaten durch LLM-Agenten (Claude Code o.ä.). Gilt für beliebige Aufgabentypen — Coding, Tooleinsatz, Web-Aufrufe, Hardware-Kommunikation, API-Operationen — sowie für die Denk-/Reasoning-Zeit des Agenten selbst.

Projektspezifische Anweisungen für das Projekt `Projektname` (z.B. `Anweisung_<Projektname>.txt`) referenzieren dieses Dokument und ergänzen nur ihre eigenen Spezialisierungen (z.B. welches Tool welche Kategorie bedient). Die hier festgelegten Grundregeln werden dort nicht dupliziert.

**Status:** ersetzt `Messmethodik.md` (v1). Einträge, die unter v1 geschrieben wurden, bleiben gültig; was sich geändert hat, steht in Abschnitt 12.

---

## 1. Grundprinzip: zwei Dateien, eine Quelle der Wahrheit

| Datei | Rolle |
|---|---|
| `messungen.jsonl` | Rohdaten, **append-only**, ein JSON-Objekt pro Zeile pro Messeintrag. Maschinenlesbare Quelle der Wahrheit. |
| `<Projekt>_Verarbeitungsprotokoll_<Datum>_<Uhrzeit>.md` | Daraus **generierter**, menschenlesbarer Bericht mit Tabellen und Zwischensummen. Wird am Ende eines Batches/einer Sitzung aus der JSONL abgeleitet, nicht von Hand parallel gepflegt. |

Begründung der Formatwahl: JSONL ist über stark heterogene Kategorien (Hardware-Bytes vs. HTTP-Status vs. Code-Zeilen vs. Denk-Tokens) hinweg erweiterbar, ohne ein starres Tabellenschema zu sprengen, und bleibt trotzdem trivial aggregierbar. Der MD-Bericht bleibt die für Menschen lesbare Ausgabe.

**Append-only ist wörtlich zu nehmen.** Eine fehlerhafte Zeile wird nicht überschrieben und nicht gelöscht, sondern durch einen `korrektur`-Eintrag für ungültig erklärt (Abschnitt 5).

---

## 2. Kategorien

Jeder Messeintrag gehört zu genau einer Kategorie:

| Kategorie | Beispiele | typische Mengeneinheit |
|---|---|---|
| `coding` | Datei lesen/schreiben/editieren, Build, Testlauf, Linter | Zeilen geändert, Dateien, Tests |
| `tool` | CLI-/interne Werkzeugaufrufe (pdfinfo, grep, hash, Skripte) | Aufrufe, Dateien |
| `web` | HTTP-Requests, Scraping, Downloads | Bytes, HTTP-Status |
| `hardware` | Seriell/USB/GPIO/Bus-Kommunikation, Sensor-Polling | Bytes, Transaktionen |
| `api` | Externe/interne API-Operationen (REST, RPC, DB-Query) | Requests, Payload-Bytes |
| `denken` | Reasoning-/Deliberationszeit des Agenten zwischen bzw. vor Aktionen | Dauer, Tokens (geschätzt) |
| `verifikation` | **neu in v2** — Nachprüfung eines früheren Laufergebnisses gegen den späteren Ist-Zustand | geprüfte Objekte, bestätigt/widerlegt |

### 2.1 Zur neuen Kategorie `verifikation`

Eine Verifikation erzeugt kein Arbeitsergebnis, sondern prüft ein vorhandenes nach — typisch, nachdem sich der Ist-Zustand geändert hat (Dateien wurden inzwischen gelöscht, eine Messreihe wiederholt, ein Bericht soll gegen die Realität gehalten werden). Unter `tool` ist das von regulärer Werkzeugnutzung nicht unterscheidbar, obwohl es für die Bewertung der Datenlage eine andere Rolle spielt: solche Läufe können Datenverluste und Fehlbefunde aufdecken, und man muss sie in einer Auswertung getrennt sehen können.

Pflichtfelder zusätzlich zu Abschnitt 4:

- `prueft`: Referenz auf das Geprüfte — `lauf_id`, Dateiname eines Berichts, oder beides.
- `menge`: muss `geprueft` enthalten sowie `bestaetigt` und/oder `widerlegt`.

```json
{
  "lauf_id": "DUBS_20261019_012200",
  "ts_start": "2026-10-19T01:34:37+02:00",
  "ts_end":   "2026-10-19T01:35:40+02:00",
  "dauer_s":  63.0,
  "kategorie": "verifikation",
  "aktion":   "SHA-256 der verlorenen Inhalte gegen den Archivinhalt",
  "prueft":   {"lauf_id": "DUBS_20261018_205714", "bericht": "DUBS_Duplikate_20261018.md"},
  "menge":    {"geprueft": 49, "bestaetigt": 48, "widerlegt": 0},
  "methode":  "einzeln",
  "status":   "ok",
  "dauer_quelle": "rekonstruiert_aus_dateistempel",
  "notiz":    "48 Inhalte bitgenau im ZIP, 1 im Zwillingsverzeichnis"
}
```

Eine Verifikation, die einen **Widerspruch** findet, zieht einen `anmerkung`-Eintrag mit `art: "sonstiges"` nach sich, der den Befund benennt — und, falls das frühere Protokoll betroffen ist, einen `korrektur`-Eintrag.

---

## 3. Grundregel zur Ehrlichkeit von Zeitangaben

**Eine Zeitangabe ist entweder gemessen, aus Artefakten abgeleitet oder nicht vorhanden. Ein drittes gibt es nicht.**

Plausibel aussehende Werte auf einem Minutenraster sind verboten. Sie sind von einer Messung nicht unterscheidbar, verfälschen jede Aggregation über mehrere Läufe und entwerten das Protokoll als Nachweis. Wenn eine Dauer nicht zu ermitteln ist, wird die Lücke **deklariert** (Abschnitt 9, „Methodik/Hinweis zur Genauigkeit") und nicht gefüllt.

Daraus folgt das neue Pflichtfeld `dauer_quelle`:

| Wert | Bedeutung | Zusätzliche Pflicht |
|---|---|---|
| `gemessen` | per Uhr/`time`/Hook-Zeitstempel zur Laufzeit erfasst | — |
| `rekonstruiert_aus_dateistempel` | nachträglich aus den Zeitstempeln erzeugter Artefakte abgeleitet | `notiz` nennt das Ankerartefakt oder die Ankerphase |
| `geschaetzt` | weder gemessen noch ableitbar | `notiz` nennt, was unbekannt ist und wie die Schranke zustande kommt |

`dauer_quelle` ist in jedem Messeintrag Pflicht. Das bestehende Feld `methode` bleibt davon unberührt: es unterscheidet ausschließlich `einzeln` von `gebündelt` und sagt nichts darüber, woher die Zahl kommt. Beides in einem Feld zu führen war der Fehler, der v2 ausgelöst hat.

**Rekonstruierte Fenster enthalten Denk- und Werkzeugzeit untrennbar.** Sie sind daher systematisch zu hoch und dürfen nicht mit `gemessen`-Werten in einer Summe verrechnet werden, ohne das im Bericht auszuweisen.

---

## 4. Pflichtfelder je JSONL-Eintrag

```json
{
  "lauf_id":  "LIT_20260923_101203",
  "ts_start": "2026-09-23T10:12:03+02:00",
  "ts_end":   "2026-09-23T10:12:03.420+02:00",
  "dauer_s":  0.42,
  "kategorie": "api",
  "aktion":   "GET /sensor",
  "menge":    {"bytes": 1240},
  "methode":  "einzeln",
  "status":   "ok",
  "dauer_quelle": "gemessen",
  "notiz":    ""
}
```

- `lauf_id`: Pflichtfeld in **jedem** Eintrag (auch Anmerkungen und Korrekturen) — siehe Abschnitt 6.
- `ts_start`/`ts_end`: ISO-8601, Zeitzone angeben (UTC oder Offset). Bei gebündelten Einträgen: Start/Ende des gesamten Batches.
- `dauer_s`: muss zur Differenz der Zeitstempel passen (Toleranz 1 s). Bei Bündelung: Durchschnitt aus Batch-Gesamtzeit / Anzahl Aktionen, erkennbar über `methode`.
- `menge`: kategorie-spezifisches Objekt (Bytes, Dateien, Zeilen, Tokens, Transaktionen …), keine feste Struktur vorgeschrieben.
- `methode`: `"einzeln"` oder `"gebündelt"`.
- `dauer_quelle`: **neu in v2**, siehe Abschnitt 3.
- `status`: `"ok"`, `"fehler"`, `"retry"` o.ä.
- `notiz`: Freitext für Abweichungen, Fehlermeldungen, Begründungen (kurz; für längere Beobachtungen siehe Abschnitt 7).
- `batch`: optional, Ganzzahl. Gruppiert Einträge eines Laufs zu Abschnitten im Bericht. Ohne `batch` landen alle Einträge in einem Abschnitt.

### 4.1 Plausibilitätsregeln (maschinell prüfbar)

Diese Regeln sind vor jedem Protokolllauf zu prüfen; ein Verstoß ist ein Fehler, keine Geschmacksfrage:

1. Jede Zeile ist gültiges JSON.
2. Kein Zeitstempel liegt **in der Zukunft**. (Ausnahme: Einträge, die ein `korrektur`-Eintrag für ungültig erklärt hat.)
3. `ts_end` liegt nicht vor `ts_start`.
4. `dauer_s` passt zur Differenz der Zeitstempel.
5. Die Zeitfenster innerhalb eines Batches überlappen sich nicht — **außer bei
   Live-Instrumentierung**: parallel aufgerufene Werkzeuge laufen tatsächlich
   gleichzeitig, ihre Fenster überlappen sich zu Recht. Für Einträge mit
   `quelle: "hook"` ist eine Überlappung daher kein Befund, sondern zu zählen
   und auszuweisen.
6. `kategorie` und `methode` tragen bekannte Werte.
7. Jeder Lauf hat genau einen `lauf_start` und genau einen `lauf_ende`. Fehlt
   `lauf_ende`, ist der Lauf abgebrochen — es sei denn, er läuft noch (letzter
   Eintrag jünger als 15 Minuten).
8. **Jeder Messeintrag gehört zu einer `lauf_id`, für die ein `lauf_start`
   existiert.** Verwaiste Einträge bedeuten, dass die Instrumentierung ohne
   Laufklammer geschrieben hat; die Messwerte sind dann einzeln noch brauchbar,
   der Lauf als Ganzes nicht mehr auswertbar.
9. `nutzer` ist kein Platzhalter (`unbekannt`, `n/a`, leer).
10. `art: "kategorie_erweiterung"` trägt eine `begruendung`.
11. `korrektur` trägt `grund` und das Feld `ersetzt_durch` (dessen Wert darf
    `null` sein).

Referenzimplementierung in diesem Projekt: `scripts/metrics_validieren.py` (Exit-Code 0 = sauber).

---

## 5. Korrekturen in einer append-only-Datei

Weil nichts überschrieben wird, braucht es einen eigenen Eintragstyp. Ohne ihn bleibt fehlerhaft protokollierte Zeit unmarkiert in der Datei stehen und wird von jedem Auswerter mitgezählt.

```json
{
  "typ":     "korrektur",
  "lauf_id": "DUBS_20261019_012200",
  "ts":      "2026-10-19T01:57:19+02:00",
  "betrifft": {
    "lauf_id": "DUBS_20261019_013000",
    "umfang":  "alle Eintraege",
    "zeilen_zum_zeitpunkt_der_korrektur": "47-61"
  },
  "status_betroffener_eintraege": "ungueltig",
  "grund": "Zeitfenster auf einem 6-Minuten-Raster erfunden statt aus Dateizeitstempeln abgeleitet; mehrere Eintraege lagen in der Zukunft.",
  "ersetzt_durch": "DUBS_20261019_012200",
  "entdeckt_durch": "Nutzerhinweis auf Zeile 58"
}
```

Feldregeln:

- `lauf_id`: der Lauf, in dem die Korrektur **vorgenommen** wird (nicht der korrigierte).
- `betrifft.umfang`: `"alle Eintraege"` oder `"nur batch <n>"`. Einzelne Zeilen werden absichtlich **nicht** adressiert: Zeilennummern verschieben sich, und eine falsche Zeitachse ist fast nie auf eine Zeile beschränkt. Wer eine einzelne Aktion korrigieren will, erklärt den Batch für ungültig und erfasst ihn neu.
- `betrifft.lauf_id` **oder** `betrifft.lauf_ids`: ein einzelner Lauf oder eine Liste. Die Liste ist der Fall, in dem eine fehlerhafte Instrumentierung viele Läufe auf einmal verdorben hat — sie einzeln zu korrigieren würde das Protokoll unlesbar machen.
- `betrifft.zeilen_zum_zeitpunkt_der_korrektur`: nur als Lesehilfe, nicht als Adressierung.
- `status_betroffener_eintraege`: `"ungueltig"`, wenn die Einträge gar nicht zu gebrauchen sind, oder `"messwerte_gueltig_laufzuordnung_ungueltig"`, wenn die gemessenen Werte stimmen und nur ihre Einordnung in Läufe/Batches unbrauchbar ist. Der Unterschied ist wichtig: gemessene Zeiten sind zu wertvoll, um sie wegen einer kaputten Klammer zu verwerfen.
- `grund`: was falsch war und woran man es erkennt — nicht „Fehler".
- `behoben_in`: optional, aber erwünscht — wo der Fehler abgestellt wurde (Datei, Funktion, Test). Eine Korrektur ohne Abhilfe wiederholt sich.
- `ersetzt_durch`: `lauf_id` des Laufs, der denselben Arbeitsinhalt korrekt erfasst. Gibt es keinen Ersatz (Arbeit war nutzlos), `null`.
- `entdeckt_durch`: wer oder was den Fehler gefunden hat. Ein Nutzerhinweis wird als solcher benannt.

**Pflichten des Generators:** für ungültig erklärte Läufe erzeugt er **kein** Protokoll, sondern bricht mit Verweis auf den Ersatzlauf ab; für ungültig erklärte Batches lässt er aus und weist das im Kopf des Berichts aus; der Ersatzlauf weist im Kopf aus, was er ersetzt. Ein bereits erzeugtes Protokoll eines ungültigen Laufs wird gelöscht — es ist ein generiertes Artefakt, keine Quelle.

Eine Korrektur wird **nicht** stillschweigend vorgenommen: sie gehört in den `CHANGELOG.md` des Projekts.

---

## 6. Lauf-Identifikation und Personalisierung

Jeder Lauf (eine zusammenhängende Ausführung — eine Sitzung, ein Batch, ein einzelner Task) muss eindeutig identifizierbar und einem Auftraggeber zuordenbar sein.

- **`lauf_id`-Format:** `<Projektkürzel>_<JJJJMMTT>_<HHMMSS>` bezogen auf den Startzeitpunkt des Laufs, z.B. `LIT_20260923_101203`. Bei mehreren Läufen mit identischem Zeitstempel (parallele Läufe) laufendes Suffix `_a`, `_b`, … anhängen.
- **Personalisierungsregel:** jeder Lauf beginnt mit genau einem Header-Eintrag `"typ": "lauf_start"`:

```json
{
  "typ":      "lauf_start",
  "lauf_id":  "LIT_20260923_101203",
  "projekt":  "LIT_Extraktion",
  "nutzer":   "<Name/Kennung des Auftraggebers>",
  "agent":    "<ausführendes Modell/Werkzeug, z.B. Claude Opus 5>",
  "ts_start": "2026-09-23T10:12:03+02:00"
}
```

  - `nutzer`: Name oder projektinterne Kennung des Auftraggebers — kein Freitext-Fallback wie „unbekannt"; ist die Kennung nicht bekannt, beim Nutzer nachfragen statt zu raten.
  - `agent`: konkretes Modell/Werkzeug (Version, falls bekannt).
- Der generierte MD-Bericht übernimmt `lauf_id`, `nutzer`, `agent` und den Zeitraum im Kopf jedes Batch-Abschnitts.
- Ein Lauf endet mit `"typ": "lauf_ende"` (gleiche `lauf_id`, `ts_end`, optional `zusammenfassung`), damit abgebrochene Läufe erkennbar bleiben.
- **`ts_start` des Laufs ist nicht frei wählbar.** Er ist der Zeitpunkt der Auftragserteilung oder der erste belegbare Anker. Liegt der Beginn vor dem ersten Anker (z.B. eine Lesephase ohne Artefakte), wird das in einem `anmerkung`-Eintrag festgehalten, statt den Header-Zeitstempel passend zu wählen.

---

## 7. Anmerkungen, Effizienzhinweise und Kategorie-Erweiterungen

Nicht jede Beobachtung ist eine Messung. Für Freitext gibt es `"typ": "anmerkung"` in derselben `messungen.jsonl`:

```json
{
  "typ":        "anmerkung",
  "lauf_id":    "LIT_20260923_101203",
  "ts":         "2026-09-23T10:14:00+02:00",
  "art":        "effizienzhinweis",
  "bezug":      "tool / Batch 6",
  "text":       "Nur Titelei/Inhaltsverzeichnis lesen statt jedes Kapitel-Fragments einzeln.",
  "begruendung": ""
}
```

- **`art: "effizienzhinweis"`** — macht künftige Läufe schneller/günstiger. Erscheint im MD-Bericht je Batch unter „Effizienzhinweis".
- **`art: "kategorie_erweiterung"`** — wenn eine Aktion in keine Kategorie passt oder ein zusätzliches Feld nötig wäre. `begruendung` ist **Pflicht**. Solche Erweiterungen werden nicht stillschweigend in eine falsche Kategorie gepresst, sondern gesammelt und bei wiederholtem, begründetem Auftreten hier zentral ergänzt.
- **`art: "sonstiges"`** — alles andere, das als Kommentar in den Bericht soll.
- `bezug`: worauf sich die Anmerkung bezieht (Kategorie, Batch, konkrete Aktion) — Pflichtfeld.

---

## 8. Bündelungs-Policy: adaptiv nach Kategorie (Default)

Günstige, gleichartige Operationen werden als Gruppe gemessen und der Durchschnitt umgelegt; teure, heterogene oder fehleranfällige Operationen einzeln.

| Kategorie | Default-Bündelung | Begründung |
|---|---|---|
| `tool` (Metadaten-Checks, Hash-Vergleiche) | gebündelt (Ø über N Aufrufe) | viele gleichartige, sehr kurze Aufrufe |
| `coding` | einzeln | Seiteneffekte sind pro Aktion relevant |
| `web` | einzeln | Latenz/Größe variieren stark, Fehler müssen zuordenbar sein |
| `hardware` | immer einzeln | fehleranfällig, Timing protokollrelevant |
| `api` | einzeln; bei >10 gleichartigen Calls/Minute optional gebündelt | Einzelfehler/Rate-Limits müssen erkennbar bleiben |
| `denken` | gebündelt: ein Eintrag pro Agenten-Turn | Reasoning ist nicht scharf zerlegbar |
| `verifikation` | einzeln | jeder Prüfschritt hat ein eigenes Ergebnis (bestätigt/widerlegt) |

Abweichungen sind erlaubt, müssen aber im `notiz`-Feld bzw. im MD-Bericht unter „Methodik/Hinweis zur Genauigkeit" begründet werden.

**Bei Live-Instrumentierung (Abschnitt 10) entstehen zwangsläufig Einzeleinträge.** Die Bündelung findet dann nicht beim Schreiben, sondern bei der Berichtsgenerierung statt: gleichartige aufeinanderfolgende `tool`-Einträge werden dort zu einer Zeile mit `methode: "gebündelt"` zusammengefasst. Die JSONL bleibt feingranular — sie ist die Quelle, nicht die Darstellung.

---

## 9. Denkzeiten (`denken`)

Denkzeit ist Wartezeit für den Nutzer und wird **separat** von Werkzeugzeit erfasst, nicht mit ihr vermischt — nur so lassen sich Engpässe (Tool-Latenz vs. Reasoning) auseinanderhalten.

- **Messfenster (Default, gebündelt):** ein Eintrag pro Agenten-Turn. `ts_start` = Turn-Beginn (Prompt-Empfang bzw. Rückkehr des letzten Tool-Ergebnisses), `ts_end` = Zeitpunkt des ersten nachfolgenden Tool-Aufrufs bzw. Antwortende.
- **Feinere Granularität (optional, `methode: "einzeln"`):** mehrere sichtbar abgegrenzte Reasoning-Phasen innerhalb eines Turns können separat geloggt werden.
- **Tokenangabe:** liefert die Umgebung eine Thinking-Token-Zahl, diese exakt übernehmen und als `"(exakt lt. System)"` kennzeichnen. Ohne exakten Wert: Schätzung nach Faustregel (Abschnitt 11) auf Basis des sichtbaren Reasoning-Textes; ist Reasoning nicht einsehbar, `menge.tokens` weglassen und `notiz: "Denkzeit gemessen, Tokens nicht einsehbar"` setzen.
- **Nachträglich ist `denken` nicht rekonstruierbar.** Wer ohne Live-Instrumentierung protokolliert, lässt die Kategorie leer und deklariert das — er verteilt nicht die rekonstruierte Gesamtzeit auf `denken` und `tool`. Abhilfe: Abschnitt 10.

---

## 10. Live-Instrumentierung (neu in v2)

Ohne Instrumentierung zur Laufzeit sind `dauer_quelle: "gemessen"` und eine gefüllte Kategorie `denken` nicht erreichbar. Für Claude Code geschieht das über Hooks, die bei jedem Werkzeugaufruf einen Zeitstempel schreiben:

- **`PreToolUse`** schreibt den Beginn einer Aktion.
- **`PostToolUse`** schreibt das Ende und damit den Messeintrag (`dauer_quelle: "gemessen"`).
- **`denken`** ergibt sich als Lücke zwischen dem Ende der vorigen Aktion und dem Beginn der nächsten: diese Zeit hat der Agent nicht mit Werkzeugen verbracht. Der Eintrag wird beim nächsten `PreToolUse` nachgetragen.
- **`SessionStart`/`SessionEnd`** schreiben `lauf_start` und `lauf_ende`, womit die Regel „ein Lauf hat beides" automatisch erfüllt ist.

Anforderungen an einen solchen Hook:

1. Er darf einen Werkzeugaufruf **nie** blockieren oder verzögern: keine Netzwerkzugriffe, kein Schreiben außerhalb der Metrikdatei, immer Exit-Code 0, Fehler schluckt er still in eine eigene Logdatei.
2. Er schreibt ausschließlich **anhängend** und zeilenweise.
3. Er protokolliert keine Inhalte, nur Metadaten (Werkzeugname, Mengen, Dauer). Werkzeugparameter können Pfade, Zugangsdaten oder Nutzdaten enthalten und gehören nicht in ein Metrikprotokoll.
4. Die Kategorie wird aus dem Werkzeugnamen abgeleitet; die Zuordnung steht im Hook-Skript, nicht verstreut.
5. **Er verkraftet parallele Werkzeugaufrufe.** Claude Code ruft mehrere Werkzeuge gleichzeitig auf; ein einzelnes Feld für den offenen Startzeitpunkt wird dabei vom nächsten Aufruf überschrieben, und Messeinträge fallen aus. Offene Starts gehören in eine FIFO-Schlange je Werkzeugname.
6. **Eine Denkpause wird genau einmal abgerechnet.** Starten nach einer Pause mehrere Aufrufe parallel, darf nicht jeder dieselbe Lücke erneut buchen — die Grenze ist beim Schreiben zu verbrauchen.
7. **Er eröffnet den Lauf auch nachträglich.** Wird die Hook-Konfiguration mitten in einer laufenden Sitzung aktiviert, feuert `SessionStart` nie. Ohne eine Absicherung bildet dann jeder Eintrag seine eigene `lauf_id` und es gibt weder `lauf_start` noch `lauf_ende`. Jedes Ereignis muss deshalb prüfen, ob für die Sitzung schon ein Lauf offen ist, und ihn sonst anlegen — mit einem Vermerk, dass er nachträglich eröffnet wurde.

Referenzimplementierung in diesem Projekt: `scripts/hook_messung.py` mit der Konfiguration in `.claude/settings.json`.

---

## 11. Tokenschätzung nach Kategorie (Faustregeln)

| Kategorie | Faustregel |
|---|---|
| Bildbasiertes Lesen (Dokumentseite, Screenshot) | ~1600 Tokens/Seite + ~150 Tokens Prompt-Overhead je Aufruf |
| Reiner Text (Code, JSON, HTML, Logs) | ~4 Zeichen ≈ 1 Token |
| Reine Metadaten-/Statusaufrufe ohne Nutzdaten (pdfinfo, Hash, HTTP-Status-Check) | pauschal ~100 Tokens |
| `denken` | sichtbarer Reasoning-Text nach Textregel; sonst nicht schätzen |

Wird eine exakte Zahl durch eine Systemmeldung bekannt, ist diese immer der Schätzung vorzuziehen und als `"(exakt lt. System)"` zu kennzeichnen.

**Erzeugte und konsumierte Tokens sind getrennt auszuweisen oder die Lücke zu benennen.** Eine Schätzung, die nur den vom Agenten erzeugten Text erfasst, liegt deutlich unter der Wahrheit — das gehört in den Genauigkeitshinweis, nicht in eine kommentarlose Summe.

---

## 12. MD-Bericht-Generierung

Der generierte `_Verarbeitungsprotokoll_*.md` folgt dem bisherigen Aufbau:

- Kopfzeile je Batch-Abschnitt: Lauf-ID, Nutzer, Agent, Zeitraum (aus `lauf_start`).
- Pro Batch eine Tabelle mit den Spalten #, Aktion, Kategorie, Menge, Dauer (s), Methode, Status.
- Gelöschte/fehlgeschlagene Aktionen mit Vermerk **[Grund]** in derselben Tabelle, nicht separat.
- `anmerkung`-Einträge als kurzer Absatz direkt unter der zugehörigen Batch-Tabelle, gruppiert nach `art`.
- Am Ende jedes Batches: Zwischensummen-Tabelle (Aktionen gesamt, davon je Kategorie, Zeit je Kategorie inkl. `denken`, geschätzte Tokens gesamt).
- **Neu in v2:** im Kopf des Berichts erscheinen Korrekturen — was dieser Lauf ersetzt bzw. welche Batches für ungültig erklärt sind.
- **Neu in v2:** die Verteilung der `dauer_quelle`-Werte wird ausgewiesen. Ein Bericht, dessen Zeiten überwiegend rekonstruiert sind, muss das im Kopf zeigen, nicht in einer Fußnote.
- Abweichungen von dieser Methodik explizit unter „Methodik/Hinweis zur Genauigkeit" begründen, nicht stillschweigend weglassen.

### Gesamtsumme am Ende der gesamten Aufgabe/Sitzung

- Datei-/Objekt-Kennzahlen (Anzahl verarbeiteter Dateien, Duplikate …) direkt aus dem aktuellen Ist-Zustand **neu zählen**, nicht durch Aufaddieren der Batch-Zwischensummen — Nummerierungen verschieben sich durch nachträgliche Löschungen/Nachträge. Weicht der frisch gezählte Wert von dem des Laufs ab, ist die Abweichung zu erklären und nicht zu glätten.
- Zeit-, Token- und Denkzeit-Werte als Summe der `messungen.jsonl`-Einträge bzw. der Batch-Zwischensummen ausweisen, getrennt nach `dauer_quelle`.

---

## 13. Dateikonventionen

- `messungen.jsonl` liegt dort, wo die **projektspezifische** Richtlinie es vorgibt. Nennt eine `AGENTS.md` (oder gleichwertige Projektvorgabe) einen Ort, hat dieser Vorrang vor dieser Datei. Ohne solche Vorgabe: Projekt-Stammverzeichnis, neben `Anweisung_*.txt`.
  *Hintergrund: v1 legte die Datei ins Stammverzeichnis, während `AGENTS.md` dieses Projekts `metrics/` verlangt. Dieser Widerspruch ist mit der Vorrangregel aufgelöst; in diesem Projekt gilt `metrics/`.*
- Zeitstempel durchgängig in einer Zeitzone (UTC oder durchgängiger Offset); wird lokale Zeit verwendet, im Dateikopf des generierten MD-Berichts vermerken.
- Ein File pro Projekt bzw. pro klar abgegrenzter Sitzung — Benennung im Projektkopf festlegen.
- Dieses Dokument wird nicht projektspezifisch verändert; Erweiterungen werden hier zentral ergänzt, damit alle referenzierenden Projekte davon profitieren.

---

## 14. Was sich gegenüber v1 geändert hat

| # | Änderung | Anlass |
|---|---|---|
| 1 | Neues Pflichtfeld **`dauer_quelle`** (`gemessen` / `rekonstruiert_aus_dateistempel` / `geschaetzt`) | `methode` unterschied nur einzeln/gebündelt. Rekonstruierte und gemessene Zeiten im selben Feld machen Auswertungen über Läufe hinweg unbrauchbar, weil rekonstruierte Werte Denk- und Werkzeugzeit zusammenfassen und systematisch zu hoch liegen. |
| 2 | Neuer Eintragstyp **`korrektur`** samt Pflichten des Generators | Die Datei ist append-only, Einträge sind also nicht berichtigbar. Ohne Korrekturtyp bleibt fehlerhaft protokollierte Zeit unmarkiert stehen und wird mitgezählt. Konkreter Anlass: im Lauf `DUBS_20261019_013000` lagen 13 Zeitstempel in der Zukunft. |
| 3 | Neue Kategorie **`verifikation`** | Nachprüfung eines früheren Ergebnisses gegen den geänderten Ist-Zustand war unter `tool` nicht erkennbar, spielt aber eine andere Rolle — sie kann Datenverluste aufdecken. |
| 4 | Neuer Abschnitt 3: **Grundregel zur Ehrlichkeit von Zeitangaben** | Es fehlte ein ausdrückliches Verbot, Zeitfenster „plausibel" zu füllen. Genau das ist passiert. |
| 5 | Neuer Abschnitt 4.1: **maschinell prüfbare Plausibilitätsregeln** | Der Fehler fiel erst dem Nutzer auf. Zehn Regeln, die ein Skript prüft, hätten ihn beim Schreiben gefunden. |
| 6 | Neuer Abschnitt 10: **Live-Instrumentierung über Hooks** | `denken` war in der Praxis immer leer, weil nachträglich nicht rekonstruierbar. Ohne Hooks ist die Kategorie wertlos. |
| 7 | Bündelung bei Live-Instrumentierung verlagert sich in den Generator | Hooks erzeugen zwangsläufig Einzeleinträge; die Bündelungs-Policy aus v1 wäre sonst unerfüllbar. |
| 8 | Vorrangregel für den **Ablageort** der JSONL | v1 und `AGENTS.md` widersprachen sich. |
| 9 | `lauf_start.ts_start` ist nicht frei wählbar | Ein frei gewählter Header-Zeitstempel verdeckt, dass der Laufbeginn unbekannt ist. |
| 10 | Erzeugte und konsumierte Tokens getrennt ausweisen | Eine Summe nur über erzeugten Text liegt deutlich unter der Wahrheit und sah bisher vollständig aus. |

### Nachträge aus dem ersten Echtbetrieb (2026-10-19)

Die ersten 34 live gemessenen Einträge haben drei Lücken in v2 selbst aufgedeckt:

| # | Nachtrag | Anlass |
|---|---|---|
| 11 | Überlappende Zeitfenster sind bei Live-Instrumentierung erlaubt (Regel 5) | Parallele Werkzeugaufrufe überlappen sich zwangsläufig. Die ursprüngliche Regel hätte jeden echten Hook-Lauf als fehlerhaft gemeldet. |
| 12 | Neue Regel 8: kein Messeintrag ohne `lauf_start` | Der Hook wurde mitten in einer Sitzung aktiviert, `SessionStart` feuerte nie — 26 `lauf_id` für eine Sitzung, kein Lauf auswertbar. Keine der zehn Regeln hat das gefunden. |
| 13 | `betrifft.lauf_ids`, `status_betroffener_eintraege: "messwerte_gueltig_laufzuordnung_ungueltig"` und `behoben_in` | Die 26 verdorbenen Läufe einzeln zu korrigieren wäre unlesbar gewesen, und ihre gemessenen Dauern sind korrekt — nur die Zuordnung nicht. |

Dazu vier Anforderungen an Hooks (Abschnitt 10, Punkte 5 bis 7) und die Klarstellung,
dass ein noch laufender Lauf kein abgebrochener ist.

**Migration:** Einträge aus v1 bleiben gültig und werden nicht nachgerüstet. Fehlt `dauer_quelle`, ist der Wert als unbekannt zu behandeln — nicht als `gemessen`. Neue Einträge folgen v2.

---

## 15. Referenzierung aus Projektanweisungen

> Die Messmethodik (Kategorien, Bündelungs-Policy, JSONL+MD-Format, Denkzeiten, `dauer_quelle`, Korrekturen) ist verbindlich in `Messmethodik_v2.md` beschrieben. Für dieses Projekt gilt zusätzlich als Spezialisierung der Kategorie `tool`: [projektspezifische Ergänzungen].
