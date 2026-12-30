# 06_EXPORTVORLAGE

**Projekt:** Clothing_Analysator  
**Dokumenttyp:** Export- und Dokumentationsvorlage  
**Version:** 1.0  
**Stand:** 2026-06-01  
**Zweck:** Standardvorlage für die dokumentierte Ausgabe von Bekleidungsanalysen als Markdown, DOCX oder PDF.

---

## 1. Zweck der Exportvorlage

Diese Vorlage wird verwendet, wenn eine Bekleidungsanalyse dokumentiert werden soll. Häufiger Zielaufbau:

1. oben das Foto oder die Bildreferenz
2. darunter der ursprüngliche Nutzerinput
3. darunter die Assistentenantwort unverändert Wort-für-Wort
4. optional ein Aktivitätsprotokoll
5. optional Metadaten, Tags und Dateihinweise

Wichtig: Wenn Wortlauttreue verlangt ist, darf die ursprüngliche Antwort nicht nachträglich korrigiert oder stilistisch verbessert werden.

---

## 2. Dateinamen-Konvention

Empfohlenes Dateinamenschema:

```text
YYYY-MM-DD_Bekleidungsanalyse_Kurzbeschreibung.md
YYYY-MM-DD_Bekleidungsanalyse_Kurzbeschreibung.docx
YYYY-MM-DD_Bekleidungsanalyse_Kurzbeschreibung.pdf
```

Beispiele:

```text
2026-06-01_Bekleidungsanalyse_Casual_Look.md
2026-06-01_Bekleidungsanalyse_Damenjacke_Schneiderpuppe.docx
2026-06-01_Bekleidungsanalyse_Cafe_Outfit.pdf
```

---

## 3. Standardvorlage Markdown

```markdown
# Dokumentierte Bekleidungsanalyse

**Projekt:** Clothing_Analysator  
**Datum:** YYYY-MM-DD  
**Dokumenttyp:** Dokumentation einer Bekleidungsanalyse  
**Quelle:** ChatGPT-Chat / Projektchat / hochgeladenes Bild  
**Exportformat:** Markdown  

---

## 1. Foto / Bild

![Hochgeladenes Foto](pfad-oder-dateiname-des-bildes)

**Hinweis:** Falls das Bild aus technischen Gründen nicht eingebettet werden kann, hier die Bildreferenz dokumentieren:

- Dateiname:
- Upload-Kontext:
- sichtbarer Bildinhalt:

---

## 2. Ursprünglicher Nutzerinput

```text
[Hier den ursprünglichen Nutzerinput wortgetreu einfügen.]
```

---

## 3. Assistentenantwort unverändert Wort-für-Wort

```text
[Hier die ursprüngliche Antwort des Assistenten wortgetreu einfügen.]
```

---

## 4. Optional: Strukturierte Tags

`Tag_1`, `Tag_2`, `Tag_3`

---

## 5. Optional: Hinweise zur Dokumentation

- Wurde das Bild direkt eingebettet? ja / nein
- Wurde der Nutzerinput wortgetreu übernommen? ja / nein
- Wurde die Assistentenantwort wortgetreu übernommen? ja / nein
- Fehlende Inhalte:
- Technische Einschränkungen:
```

---

## 4. Vorlage mit gesamtem Chatverlauf

Wenn der Nutzer sagt: „Wichtig: den gesamten Chat berücksichtigen“, wird nicht nur ein einzelner Input dokumentiert, sondern der sichtbare Verlauf.

```markdown
# Dokumentierte Bekleidungsanalyse mit Chatverlauf

**Projekt:** Clothing_Analysator  
**Datum:** YYYY-MM-DD  
**Dokumenttyp:** Chat- und Analyseprotokoll  

---

## 1. Bild(er)

### Bild 1

![Bild 1](pfad-oder-dateiname)

### Bild 2

![Bild 2](pfad-oder-dateiname)

---

## 2. Sichtbarer Chatverlauf

### Nutzerinput 1

```text
[Wortlaut]
```

### Assistentenantwort 1

```text
[Wortlaut]
```

### Nutzerinput 2

```text
[Wortlaut]
```

### Assistentenantwort 2

```text
[Wortlaut]
```

[Weitere sichtbare Turns ergänzen.]

---

## 3. Zusammenfassung der dokumentierten Inhalte

- Anzahl Nutzerinputs:
- Anzahl Assistentenantworten:
- Anzahl Bilder:
- Berücksichtigte Dateien:
- Nicht verfügbare Inhalte:

---

## 4. Protokollhinweis

Diese Dokumentation enthält nur Inhalte, die im aktuellen Chat oder in bereitgestellten Dateien sichtbar waren. Nicht sichtbare frühere Projekt-Chats wurden nicht rekonstruiert.
```

---

## 5. Aktivitätsprotokoll-Vorlage

Wenn der Nutzer zusätzlich ein Protokoll der Aktivität oder App-Reaktionen verlangt:

```markdown
# Aktivitätsprotokoll zur Bekleidungsanalyse

**Projekt:** Clothing_Analysator  
**Datum:** YYYY-MM-DD  
**Zugehörige Dokumentation:** [Dateiname]

---

## 1. Auftrag

```text
[Wortlaut des Nutzerauftrags]
```

---

## 2. Durchgeführte Schritte

| Schritt | Aktion | Ergebnis |
|---:|---|---|
| 1 | Bild/Datei geprüft | sichtbar / nicht sichtbar / teilweise sichtbar |
| 2 | bisherigen Chatverlauf geprüft | relevante Inhalte identifiziert |
| 3 | Dokumentstruktur erstellt | Foto, Input, Antwort, Protokoll |
| 4 | Exportdatei erzeugt | Markdown / DOCX / PDF |
| 5 | Downloadlink bereitgestellt | ja / nein |

---

## 3. Technische Hinweise

- Bild direkt eingebettet: ja / nein
- Dateipfad genutzt:
- Konvertierung durchgeführt:
- Fehlermeldungen:
- Einschränkungen:

---

## 4. Qualitätsprüfung

- [ ] Foto/Bild oben eingefügt oder referenziert
- [ ] ursprünglicher Nutzerinput wortgetreu übernommen
- [ ] Assistentenantwort wortgetreu übernommen
- [ ] keine nachträgliche inhaltliche Änderung
- [ ] Exportdatei gespeichert
- [ ] Downloadlink bereitgestellt
```

---

## 6. Regeln für Wortlauttreue

Bei Formulierungen wie:

- „unverändert Wort-für-Wort“
- „keinen Input und keinen Output übersehen“
- „den gesamten Chat berücksichtigen“
- „oben mein Foto, darunter mein ursprünglicher Input, darunter deine Antwort“

muss gelten:

1. Inhalte nicht paraphrasieren.
2. Tippfehler im Original nicht korrigieren.
3. Keine neue Analyse anstelle der alten Antwort schreiben.
4. Fehlende Inhalte offen markieren.
5. Reihenfolge des Chats beibehalten.
6. Wenn mehrere Assistentenantworten existieren, alle relevanten Antworten aufnehmen.

---

## 7. Umgang mit Bildern im Export

### 7.1 Bild direkt verfügbar

Wenn das Bild als Datei verfügbar ist:

```markdown
![Analysebild](dateiname.jpg)
```

### 7.2 Bild nicht direkt einbettbar

Wenn nur eine Referenz oder ein nicht eingebetteter Upload vorliegt:

```markdown
**Bildreferenz:** [Dateiname oder Upload-ID]  
**Hinweis:** Das Bild konnte in dieser Markdown-Datei nicht direkt eingebettet werden.
```

### 7.3 Mehrere Bilder

```markdown
## Bild 1
![Bild 1](bild1.jpg)

## Bild 2
![Bild 2](bild2.jpg)
```

---

## 8. Vorlage für reine Analyse-Exports ohne Chatwortlaut

Wenn der Nutzer nur eine saubere Analyse als Dokument möchte:

```markdown
# Bekleidungsanalyse

**Datum:** YYYY-MM-DD  
**Projekt:** Clothing_Analysator  

---

## Bild

![Bild](dateiname.jpg)

---

## Kurzbeschreibung

...

## Kontext

...

## Erkannte Bekleidungsobjekte

...

## Detailanalyse

...

## Stilistische Einordnung

...

## Tags

...

## Unsicherheiten

...
```

---

## 9. Checkliste vor Download

- [ ] Dateiname verständlich
- [ ] Format wie gewünscht: Markdown / DOCX / PDF
- [ ] Bild enthalten oder korrekt referenziert
- [ ] Nutzerinput vollständig
- [ ] Assistentenantwort vollständig
- [ ] Wortlauttreue eingehalten
- [ ] Keine unbeabsichtigten Ergänzungen in Originalabschnitten
- [ ] Downloadlink funktioniert
